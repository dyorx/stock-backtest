import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import engine from './momentum_engine.js';
const root=path.dirname(fileURLToPath(import.meta.url)),out=path.join(root,'outputs/momentum');
const data=JSON.parse(fs.readFileSync(path.join(out,'dashboard_data.json'),'utf8'));
const csv=(name,rows)=>{const keys=[...new Set(rows.flatMap(Object.keys))];fs.writeFileSync(path.join(out,name+'.csv'),[keys.join(','),...rows.map(r=>keys.map(k=>'"'+String(r[k]??'').replaceAll('"','""')+'"').join(','))].join('\n')+'\n');};
const summary=r=>Object.values(r.results).map(x=>({strategy:x.strategy,final_value:x.final,profit:x.profit,cumulative_return:x.totalReturn,CAGR:x.cagr,max_drawdown:x.maxDrawdown,Sharpe:x.sharpe,annual_volatility:x.volatility,best_year:x.best?.year,worst_year:x.worst?.year,years_beating_SPY:x.beatsSPY,years_beating_QQQ:x.beatsQQQ,estimated_after_tax:x.afterTax,estimated_tax:x.totalTax,status:x.error||'Conditional available-universe result'}));
const full=engine.run(data);
let common;
for(let start=2010;start<=2026;start++){const r=engine.run(data,{start});if(Object.values(r.results).every(x=>!x.error)){common=r;break;}}
csv('summary_2010_2026',summary(full));csv('summary_common_window',summary(common));
csv('annual_returns',Object.keys(data.years).flatMap(year=>Object.values(engine.run(data,{start:Number(year),end:Number(year)}).results).map(r=>({year,strategy:r.strategy,return:r.totalReturn,qualifiers:r.annual?.[0].count,threshold:r.annual?.[0].threshold,weights:JSON.stringify(r.annual?.[0].weights),status:r.error||'Conditional'}))));
csv('trades_common_window',Object.values(common.results).flatMap(r=>r.trades));
csv('daily_common_window',Object.values(common.results).flatMap(r=>r.points.map(p=>({strategy:r.strategy,date:p.date,before_tax:p.value,estimated_after_tax:p.afterTax??common.config.initial,anchor:p.anchor||false}))));
csv('fallback_sensitivity_common_window',engine.sensitivities(data,common.config));
const legacyAnnual=fs.readFileSync(path.join(root,'baseline-2021-2026/outputs/annual_returns.csv'),'utf8');
// Read CSV with quoted stock lists without a dependency.
function parse(text){const rows=[];let row=[],cell='',quote=false;for(let i=0;i<text.length;i++){const c=text[i];if(c==='"'){if(quote&&text[i+1]==='"'){cell+='"';i++;}else quote=!quote;}else if(c===','&&!quote){row.push(cell);cell='';}else if(c==='\n'&&!quote){row.push(cell);rows.push(row);row=[];cell='';}else if(c!=='\r')cell+=c;}const keys=rows.shift();return rows.filter(r=>r.length===keys.length).map(r=>Object.fromEntries(keys.map((k,i)=>[k,r[i]])));}
const original=parse(legacyAnnual),corrected=engine.run(data,{start:2021,mode:'price'}).results;
const ledger=original.map(old=>{const a=corrected[old.strategy].annual?.find(x=>x.year===Number(old.year));return {year:old.year,strategy:old.strategy,original_stocks:old.stocks,corrected_weights:JSON.stringify(a?.weights),original_return:old.return,corrected_price_return:a?.return,return_change:a?a.return-Number(old.return):null,original_end_value:old.end_value,corrected_end_value:a?.end,note:'Expanded December archive and dated membership; splits/distributions use the archive adjusted chain with ordinary cash dividends removed. Original report preserved.'};});
csv('baseline_corrections',ledger);
const report={asOf:data.asOf,defaults:full.config,fullRange:summary(full),commonWindow:{start:common.config.start,end:common.config.end,results:summary(common)},investigation:data.investigation};
fs.writeFileSync(path.join(out,'validation_summary.json'),JSON.stringify(report,null,2)+'\n');
console.log(JSON.stringify(report,null,2));
