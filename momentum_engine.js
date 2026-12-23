/* Shared by the offline dashboard and Node tests. No market-data requests in the browser. */
(function(root) {
'use strict';
const STRATEGIES=['Top 1','Top 3','Top 5','Top 10','Top 1 (10x Filter)','Top 3 (10x Filter)','SPY','QQQ'];
const defaults={initial:10000,start:2010,end:2026,multiplier:10,nonpositive:'skip',empty:'cash',fewer:'equal',mode:'total',riskFree:0,shortTax:0.37,longTax:0.20,dividendTax:0.24,liquidateYTD:false};
function validate(c){
 for(const k of ['initial','multiplier'])if(!Number.isFinite(c[k])||c[k]<=0)throw Error(`${k} must be positive`);
 for(const k of ['shortTax','longTax','dividendTax'])if(!Number.isFinite(c[k])||c[k]<0||c[k]>1)throw Error(`${k} must be between 0 and 100%`);
 if(!Number.isFinite(c.riskFree)||c.riskFree<=-1)throw Error('Invalid risk-free rate');
 if(!Number.isInteger(c.start)||!Number.isInteger(c.end)||c.start<2010||c.end>2026||c.start>c.end)throw Error('Choose a valid 2010–2026 date range');
 for(const [k,options] of Object.entries({nonpositive:['skip','absolute','original'],empty:['cash','SPY','QQQ'],fewer:['equal','cash','SPY'],mode:['price','total']}))if(!options.includes(c[k]))throw Error(`Invalid ${k} option`);
}
function allocation(strategy, ranked, marketReturn, config){
 const c={...defaults,...config};
 if(strategy==='SPY'||strategy==='QQQ')return {weights:{[strategy]:1},count:null,threshold:null,reason:'Benchmark'};
 const n=Number(strategy.match(/Top (\d+)/)[1]),filtered=strategy.includes('Filter');
 let eligible=ranked,threshold=null,reason='Unfiltered ranking';
 if(filtered){
  if(!Number.isFinite(marketReturn))throw Error('Prior-year SPY return is unavailable');
  if(marketReturn<=0){
   if(c.nonpositive==='skip')return {weights:{CASH:1},count:0,threshold:null,reason:'Prior-year SPY ≤ 0: skip (cash)'};
   if(c.nonpositive==='absolute'){threshold=1;eligible=ranked.filter(r=>r.return>=threshold);reason='SPY ≤ 0: require an absolute 100% return';}
   else reason='SPY ≤ 0: use original unfiltered momentum';
  } else {threshold=c.multiplier*marketReturn;eligible=ranked.filter(r=>r.return>=threshold);reason=`Require ${c.multiplier} × SPY`;}
 }
 const selected=eligible.slice(0,n),count=filtered&&threshold!==null?eligible.length:null;
 if(!selected.length){
  if(!filtered)throw Error('No ranked stocks available');
  return {weights:{[c.empty==='cash'?'CASH':c.empty]:1},count,threshold,reason:`${reason}; no qualifiers → ${c.empty}`};
 }
 if(!filtered&&selected.length<n)throw Error(`Need ${n} rankable stocks`);
 const denominator=filtered&&selected.length<n&&c.fewer!=='equal'?n:selected.length;
 const weights={};for(const r of selected)weights[r.ticker]=(weights[r.ticker]||0)+1/denominator;
 if(denominator>selected.length)weights[c.fewer==='cash'?'CASH':'SPY']=(weights[c.fewer==='cash'?'CASH':'SPY']||0)+(denominator-selected.length)/denominator;
 return {weights,count,threshold,reason};
}
function stats(points, annual, initial, elapsed, rf){
 let peak=initial,dd=0,previous=initial;const daily=[],drawdowns=[];
 for(const p of points){if(p.anchor){drawdowns.push(0);continue;}peak=Math.max(peak,p.value);const fall=p.value/peak-1;drawdowns.push(fall);dd=Math.min(dd,fall);daily.push(p.value/previous-1);previous=p.value;}
 const mean=daily.reduce((a,b)=>a+b,0)/daily.length;
 const sd=Math.sqrt(daily.reduce((s,r)=>s+(r-mean)**2,0)/Math.max(1,daily.length-1));
 const dailyRF=(1+rf)**(1/252)-1;
 const final=points.at(-1)?.value??initial;
 const best=annual.reduce((a,b)=>a.return>b.return?a:b),worst=annual.reduce((a,b)=>a.return<b.return?a:b);
 return {final,profit:final-initial,totalReturn:final/initial-1,cagr:(final/initial)**(1/elapsed)-1,maxDrawdown:dd,volatility:sd*Math.sqrt(252),sharpe:sd?(mean-dailyRF)/sd*Math.sqrt(252):null,best,worst,drawdowns};
}
function taxRate(start,end,c){const anniversary=new Date(start+'T00:00:00Z');anniversary.setUTCFullYear(anniversary.getUTCFullYear()+1);return new Date(end+'T00:00:00Z')>anniversary?c.longTax:c.shortTax;}
function simulate(data,strategy,c){
 let balance=c.initial,netBalance=c.initial,totalTax=0,elapsed=0;const points=[],annual=[],trades=[];
 points.push({date:`${c.start}-01-01`,value:balance,anchor:true});
 for(let year=c.start;year<=c.end;year++){
  const yr=data.years[String(year)];if(!yr)throw Error(`No data for ${year}`);
  const y=yr[c.mode];const plan=allocation(strategy,y.ranked,y.market.SPY,c);
  const entries=Object.entries(plan.weights);const factors=new Array(yr.dates.length).fill(0),netFactors=new Array(yr.dates.length).fill(0),taxes=new Array(yr.dates.length).fill(0);
  for(const [ticker,weight]of entries){
   const curve=ticker==='CASH'?{values:yr.dates.map(()=>1),start:yr.dates[0],end:yr.dates.at(-1)}:y.curves[ticker];
   if(!curve||curve.issue)throw Error(`${year} ${ticker}: ${curve?.issue||'daily execution series unavailable'}`);
   if(curve.values.length!==yr.dates.length||curve.values.some(v=>!Number.isFinite(v)||v<=0))throw Error(`${year} ${ticker}: invalid valuation series`);
   curve.values.forEach((v,i)=>factors[i]+=weight*v);
   const saleDate=curve.cashDate||(!yr.partial||c.liquidateYTD?yr.dates.at(-1):null);
   let assetTax=0,net=1,basis=1,previous=1,sold=false;
   curve.values.forEach((value,i)=>{
    const dividendYield=c.mode==='total'&&!sold?(curve.dividends?.[i]||0):0;
    const growth=value/previous;
    net*=growth/(1+dividendYield);
    const distribution=net*dividendYield;
    const dividendTax=distribution*c.dividendTax;
    assetTax+=dividendTax;
    net+=distribution-dividendTax;
    basis+=distribution-dividendTax;
    if(ticker!=='CASH'&&!sold&&saleDate&&yr.dates[i]>=saleDate){
     const capitalTax=Math.max(0,net-basis)*taxRate(curve.start||yr.dates[0],saleDate,c);
     assetTax+=capitalTax;net-=capitalTax;sold=true;
    }
    netFactors[i]+=weight*net;taxes[i]+=weight*assetTax;previous=value;
   });
   trades.push({year,strategy,ticker,weight,allocation:balance*weight,profit:balance*weight*(curve.values.at(-1)-1),return:curve.values.at(-1)-1,start:yr.dates[0],end:yr.dates.at(-1),cashDate:curve.cashDate||null,taxEstimate:netBalance*weight*assetTax,source:curve.source||'cash'});
  }
  if(Math.abs(entries.reduce((s,[,w])=>s+w,0)-1)>1e-10)throw Error('Allocation weights do not total 100%');
  factors.forEach((v,i)=>points.push({date:yr.dates[i],value:balance*v,afterTax:netBalance*netFactors[i]}));
  const before=balance;balance*=factors.at(-1);const annualTax=netBalance*taxes.at(-1);totalTax+=annualTax;netBalance*=netFactors.at(-1);
  annual.push({year,start:before,end:balance,return:balance/before-1,count:plan.count,threshold:plan.threshold,reason:plan.reason,weights:plan.weights,tax:annualTax,partial:yr.partial,quality:y.gaps.length,afterTax:netBalance});
  elapsed+=yr.dates.length/yr.fullSessions;
 }
 const metrics=stats(points,annual,c.initial,elapsed,c.riskFree);
 return {strategy,points,annual,trades,...metrics,afterTax:netBalance,totalTax};
}
function run(data,config={},strategies=STRATEGIES){const c={...defaults,...config};validate(c);const results={};for(const strategy of strategies){try{results[strategy]=simulate(data,strategy,c);}catch(e){results[strategy]={strategy,error:e.message};}}
 for(const r of Object.values(results))if(!r.error){for(const benchmark of ['SPY','QQQ']){const b=results[benchmark];r['beats'+benchmark]=b&&!b.error?r.annual.filter(a=>a.return>b.annual.find(x=>x.year===a.year).return).length:null;}}
 return {config:c,results};}
function sensitivities(data,config){const rows=[];for(const nonpositive of ['skip','absolute','original'])for(const empty of ['cash','SPY','QQQ'])for(const fewer of ['equal','cash','SPY']){const r=run(data,{...config,nonpositive,empty,fewer},['Top 1 (10x Filter)','Top 3 (10x Filter)']);for(const v of Object.values(r.results))rows.push({nonpositive,empty,fewer,strategy:v.strategy,final:v.final,drawdown:v.maxDrawdown,error:v.error});}return rows;}
const api={STRATEGIES,defaults,allocation,stats,simulate,run,sensitivities,validate,taxRate};root.Momentum=api;if(typeof module!=='undefined')module.exports=api;
})(globalThis);
