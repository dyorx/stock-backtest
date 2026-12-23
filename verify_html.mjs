import {chromium} from 'playwright';
import path from 'node:path';
import fs from 'node:fs';
import {fileURLToPath,pathToFileURL} from 'node:url';
const root=path.dirname(fileURLToPath(import.meta.url));
const browser=await chromium.launch({headless:true,executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'});
const expected=['The Big Picture','How Your Money Grew','Year-by-Year Results','Which Stocks Were Bought?','Winners and Losers','What We Learned','Important Limitations'];
const results=[];
fs.mkdirSync(path.join(root,'outputs/previews'),{recursive:true});
const data=JSON.parse(fs.readFileSync(path.join(root,'outputs/workbook_data.json'),'utf8'));
const records=name=>data[name].rows.map(row=>Object.fromEntries(data[name].columns.map((col,i)=>[col,row[i]])));
const currency=value=>'$'+Number(value).toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:2});
try {
 for(const [name,width] of [['desktop',1440],['tablet',768],['mobile',390]]) {
  const page=await browser.newPage({viewport:{width,height:1000}});const errors=[];page.on('pageerror',e=>errors.push(e.message));
  await page.goto(pathToFileURL(path.join(root,'backtest_report.html')).href);
  await page.waitForSelector('#daily-chart .main-svg');
  if(await page.locator('#big-picture details').count())throw Error('Summary card stock lists remain');
  const summaryValues=await page.locator('#big-picture .value').allTextContents();
  if(JSON.stringify(summaryValues)!==JSON.stringify(records('Summary').map(r=>currency(r.final_value))))throw Error('Summary values changed');
  const best=await page.locator('#annual .annual-best').allTextContents();
  if(best.length!==new Set(records('Annual Returns').map(r=>r.year)).size)throw Error('Missing annual best highlights');
  const winnerColumns=await page.locator('#annual .annual-best').evaluateAll(cells=>cells.map(el=>el.cellIndex));
  if(JSON.stringify(winnerColumns)!==JSON.stringify([...new Set(records('Annual Returns').map(r=>r.year))].map(year=>{const rows=records('Annual Returns').filter(r=>r.year===year);return 1+['Top 1','Top 3','Top 5','SPY'].indexOf(rows.reduce((a,b)=>a.return>=b.return?a:b).strategy);})))throw Error('Annual winner calculation mismatch');
  const stockTrades=records('Trades').filter(r=>r.strategy==='Top 5');
  for(const t of stockTrades){
   const row=page.locator(`.stock-row[data-year="${t.year}"][data-ticker="${t.ticker}"]`);
   if(await row.locator('.buy-price').evaluate(el=>el.firstChild.textContent)!==currency(t.actual_buy_price_reconstructed))throw Error('January price mismatch');
   if(await row.locator('.sell-price').evaluate(el=>el.firstChild.textContent)!==currency(t.actual_sell_price_reconstructed))throw Error('December price mismatch');
  }
  const headings=await page.locator('h2').allTextContents();
  if(JSON.stringify(headings)!==JSON.stringify(expected))throw Error('Unexpected section order');
  const metrics=await page.evaluate(()=>({bodyWidth:document.body.scrollWidth,viewport:innerWidth,chartWidth:document.querySelector('#daily-chart').getBoundingClientRect().width,traces:document.querySelector('#daily-chart').data.length,chartCount:document.querySelectorAll('.plotly-graph-div').length,stockRows:document.querySelectorAll('.stock-row').length}));
  if(metrics.bodyWidth>width||metrics.chartCount!==1||metrics.traces!==4||metrics.stockRows!==records('Stock Selections').length||errors.length)throw Error(JSON.stringify({name,metrics,errors}));
  await page.screenshot({path:path.join(root,`outputs/previews/report-${name}.png`)});
  await page.locator('#growth').screenshot({path:path.join(root,`outputs/previews/growth-${name}.png`)});
  await page.locator('#annual').screenshot({path:path.join(root,`outputs/previews/annual-${name}.png`)});
  await page.locator('#limitations').screenshot({path:path.join(root,`outputs/previews/limits-${name}.png`)});
  await page.locator('#stocks details').last().locator('summary').click();
  if(!await page.locator('#stocks details').last().getAttribute('open').then(v=>v!==null))throw Error('Stock expansion failed');
  await page.locator('#stocks details').last().screenshot({path:path.join(root,`outputs/previews/stocks-${name}.png`)});
  if(name==='mobile'){await page.locator('#stocks details').last().locator('.scroll').evaluate(el=>el.scrollLeft=el.scrollWidth);await page.locator('#stocks details').last().screenshot({path:path.join(root,'outputs/previews/stocks-mobile-right.png')});}
  await page.locator('#daily-chart .legendtoggle').first().click();
  await page.waitForFunction(()=>document.querySelector('#daily-chart').data[0].visible==='legendonly');
  const hidden=await page.evaluate(()=>document.querySelector('#daily-chart').data[0].visible==='legendonly');
  if(!hidden)throw Error('Legend toggle failed');
  results.push({name,...metrics,errors,stockExpansion:true,legendToggle:true});await page.close();
 }
 console.log(JSON.stringify(results,null,2));
} finally {await browser.close();}
