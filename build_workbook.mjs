import fs from 'node:fs/promises';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {Workbook, SpreadsheetFile} from '@oai/artifact-tool';
const root=path.dirname(fileURLToPath(import.meta.url));
const data=JSON.parse(await fs.readFile(path.join(root,'outputs/workbook_data.json'),'utf8'));
const annual = data['Annual Returns'];
const yearIndex = annual.columns.indexOf('year');
const years = [...new Set(annual.rows.map(r=>r[yearIndex]))];
const daily = data['Daily Portfolio Values'];
const asOf = daily.rows.at(-1)[0].slice(0,10);
const annualizationColumn = data.Summary.columns.indexOf('annualization_years');
const wb=Workbook.create();
for(const name of Object.keys(data)) wb.worksheets.add(name);
const col=n=>{let x=n+1,s='';while(x){s=String.fromCharCode(65+(x-1)%26)+s;x=Math.floor((x-1)/26)}return s;};
for(const [name,d] of Object.entries(data)){
 const sh=wb.worksheets.getItem(name),n=d.rows.length,m=d.columns.length;
 sh.showGridLines=false;
 sh.getRange('A2').values=[[name==='Summary'?`S&P 500 winners, ${years[0]}–${years.at(-1)} (through ${asOf})`:name]];
 sh.getRange('A2').format.font={name:'Arial',size:14,bold:true,color:'#172033'};
 sh.getRange('A3').values=[['Provisional. Missing eligible histories can change the selections and results.']];
 sh.getRange('A3').format.font={name:'Arial',size:10,color:'#946200'};
 sh.getRange(`A5:${col(m-1)}5`).values=[d.columns.map(c=>c.replaceAll('_',' '))];
 const dateCols=new Set(['buy_date','sell_date','timestamp','ranking_start','ranking_end','membership_source_date','snapshot_date','date','ranking_start_required','ranking_end_required']);
 const rows=d.rows.map(r=>r.map((v,i)=>dateCols.has(d.columns[i])? (v?new Date(String(v)):null):v));
 if(n) sh.getRange(`A6:${col(m-1)}${5+n}`).values=rows;
 const body=sh.getRange(`A5:${col(m-1)}${Math.max(6,5+n)}`);
 body.format.font={name:'Arial',size:10,color:'#172033'};
 body.format.rowHeight=22;
 body.format.verticalAlignment='center';
 const header=sh.getRange(`A5:${col(m-1)}5`);
 header.format.fill='#273951';header.format.font={name:'Arial',size:10,bold:true,color:'#ffffff'};
 header.format.rowHeight=40;header.format.wrapText=true;
 header.format.horizontalAlignment='center';
 for(let i=0;i<m;i++){
  const c=d.columns[i],r=sh.getRange(`${col(i)}6:${col(i)}${Math.max(6,5+n)}`);
  sh.getRange(`${col(i)}5:${col(i)}${Math.max(6,5+n)}`).format.columnWidth=20;
  if(['company','stocks','portfolios','scenario','notes','check','details','issue','valuation_type'].includes(c)){
   sh.getRange(`${col(i)}5:${col(i)}${Math.max(6,5+n)}`).format.columnWidth=['check','details','notes','issue'].includes(c)?60:35;
   r.format.wrapText=true;r.format.rowHeight=46;
  }else if(name==='Daily Portfolio Values' && i>=2)r.setNumberFormat('$#,##0.00;($#,##0.00);–');
  else if(c==='difference')r.setNumberFormat('0.0000');
  else if(c.includes('return')||c==='CAGR'||c.includes('volatility')||c==='max_drawdown'||c==='weight') r.setNumberFormat('0.0%;(0.0%);–');
  else if(c.includes('value')||['allocation','proceeds','profit'].includes(c))r.setNumberFormat('$#,##0;($#,##0);–');
  else if(c.includes('price')||c.endsWith('_close'))r.setNumberFormat('$0.00;($0.00);–');
  else if(c==='shares_adjusted')r.setNumberFormat('0.000000');
  else if(dateCols.has(c))r.setNumberFormat('mm/dd/yy');
  else if(c.includes('shares'))r.setNumberFormat('0.000000');
  else if(c.includes('year')||['rank','members','rankable','unresolved'].includes(c))r.setNumberFormat('0');
 }
 if(n){sh.tables.add(`A5:${col(m-1)}${5+n}`,true,name.replaceAll(' ','')+'Table');}
 if(name!=='Summary'){sh.freezePanes.freezeRows(5);sh.freezePanes.freezeColumns(1);}
 if(name==='Summary'){
  sh.tabColor='#273951';
  const ch=sh.charts.add('bar',[sh.getRange('A5:A9'),sh.getRange('C5:C9')]);
  ch.title='Final portfolio value';ch.titleTextStyle.typeface='Arial';ch.titleTextStyle.fontSize=14;
  ch.yAxis={numberFormatCode:'$#,##0',numberFormatSourceLinked:false};ch.setPosition('A12','H28');
 }
}
// Trades own transparent share and cash-flow formulas. Other views retain calculated research snapshots.
const t=wb.worksheets.getItem('Trades'),n=data.Trades.rows.length;
for(let r=6;r<6+n;r++){
 t.getRange(`I${r}`).formulas=[[`=G${r}/H${r}`]];
 t.getRange(`K${r}`).formulas=[[`=I${r}*J${r}`]];
 t.getRange(`L${r}`).formulas=[[`=K${r}-G${r}`]];
 t.getRange(`M${r}`).formulas=[[`=J${r}/H${r}-1`]];
}
const summary=wb.worksheets.getItem('Summary');
for(let r=6;r<=9;r++){
 summary.getRange(`D${r}`).formulas=[[`=C${r}/B${r}-1`]];
 summary.getRange(`E${r}`).formulas=[[`=(C${r}/B${r})^(1/${col(annualizationColumn)}${r})-1`]];
}
wb.recalculate();
const check=await wb.inspect({kind:'table',range:'Summary!A5:G9',include:'values,formulas',tableMaxRows:5,tableMaxCols:7,maxChars:3500});
console.log(check.ndjson);
const errors=await wb.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!',options:{useRegex:true,maxResults:10},maxChars:1500});
console.log(errors.ndjson);
await fs.mkdir(path.join(root,'outputs/previews'),{recursive:true});
for(const name of Object.keys(data)){
 const m=data[name].columns.length;
 const img=await wb.render({sheetName:name,range:`A1:${col(Math.min(m-1,7))}12`,scale:1.4,format:'png'});
 await fs.writeFile(path.join(root,'outputs/previews',name.replaceAll(' ','_')+'.png'),new Uint8Array(await img.arrayBuffer()));
}
const output=await SpreadsheetFile.exportXlsx(wb);
await output.save(path.join(root,'backtest_results.xlsx'));
console.log('Exported backtest_results.xlsx');
