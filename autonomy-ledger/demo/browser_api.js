// Stands in for the Python program in the shareable demo. Same rule, held in memory, nothing is saved or sent.
const POLICY={line:.05,stop:.2,confidence:.95,min_planted:20,min_catch:.8},NAMES={sample:"Check a sample",all:"Check everything",stop:"Stop using the agent for this",wait:"Not enough evidence yet"};
function atMost(n,k,p){let term=n*Math.log1p(-p),sum=0;const odds=Math.log(p)-Math.log1p(-p);for(let i=0;i<=k;i++){sum+=Math.exp(term);term+=Math.log(n-i)-Math.log(i+1)+odds}return sum}
function upper(n,k,a){if(!n||k>=n)return 1;if(!k)return 1-Math.pow(a,1/n);let lo=k/n,hi=1;for(let i=0;i<40;i++){const m=(lo+hi)/2;if(atMost(n,k,m)>a)lo=m;else hi=m}return hi}
const lower=(n,k,a)=>n?1-upper(n,n-k,a):0;
function suggest(reviews,mistakes,planted,caught){const a=(1-POLICY.confidence)/2,low=lower(reviews,mistakes,a),c=lower(planted,caught,a),high=c>0?Math.min(1,upper(reviews,mistakes,a)/c):1,w=x=>Math.round(x*100)+"%";
 const out=(level,reason)=>({level,label:NAMES[level],reason,reviews,mistakes,planted,caught,low,high});
 if(low>=POLICY.stop)return out("stop",`At least ${w(low)} of this work is likely to be wrong.`);
 if(low>POLICY.line)return out("all",`The mistake rate is above the ${w(POLICY.line)} line.`);
 if(planted<POLICY.min_planted)return out("wait",`Reviewers have seen ${planted} of the ${POLICY.min_planted} planted mistakes needed to show that their checks work.`);
 if(caught<POLICY.min_catch*planted)return out("all",`Reviewers caught ${caught} of ${planted} planted mistakes. Improve the reviews before trusting the agent more.`);
 if(high<=POLICY.line)return out("sample",`The mistake rate is likely to be ${(high*100).toFixed(1)}% or lower, even allowing for mistakes that reviewers miss.`);
 return out("wait",`The mistake rate could still be as high as ${w(high)}. It must be shown to be ${w(POLICY.line)} or lower.`)}
function makeApi(data){const cases=new Map(data.cases.map(c=>[c.id,c])),verdicts=new Map(data.verdicts),decisions=[];let next=null;
 const kinds=[...new Set(data.cases.filter(c=>!c.planted).map(c=>c.kind))].sort(),level=k=>decisions.find(d=>d.kind===k)?.level||"all";
 const waiting=()=>data.cases.filter(c=>!verdicts.has(c.id)&&(c.planted||level(c.kind)!=="sample"||c.share<.2));
 const team=()=>{const seen=data.cases.filter(c=>c.planted&&verdicts.has(c.id)),missed=seen.filter(c=>verdicts.get(c.id)==="right");return{planted:seen.length,caught:seen.length-missed.length,missed:missed.map(({id,kind,mistake})=>({id,kind,mistake}))}};
 const track=kind=>{const v=[...verdicts].filter(([id])=>!cases.get(id).planted&&cases.get(id).kind===kind).slice(-400),t=team();return{kind,level:level(kind),level_label:NAMES[level(kind)],suggestion:suggest(v.length,v.filter(x=>x[1]!=="right").length,t.planted,t.caught)}};
 return async(path,b)=>{
  if(path==="/api/state")return{tracks:kinds.map(track),reviewers:team(),waiting:waiting().filter(c=>!c.planted).length,reviewed:verdicts.size,decisions:[...decisions],policy:POLICY};
  if(path==="/api/next"){const all=waiting(),real=all.filter(c=>!c.planted),traps=all.filter(c=>c.planted);if(!next||!all.includes(next)){const from=traps.length&&Math.random()<.15?traps:real;next=real.length?from[Math.floor(Math.random()*from.length)]:null}
   return{case:next&&{id:next.id,kind:next.kind,request:next.request,rule:next.rule,work:next.work,facts:next.facts.split(" | ")}}}
  if(path==="/api/review"){if(b.verdict!=="right"&&!b.reason.trim())throw Error("Say what was wrong.");verdicts.set(b.id,b.verdict);return{ok:true}}
  if(!b.name.trim()||!b.reason.trim())throw Error("A decision needs a name and a reason.");
  if(!b.review_on)throw Error("Choose a next review date.");
  if(b.review_on<=new Date().toISOString().slice(0,10))throw Error("The next review date must be in the future.");
  const t=track(b.kind);decisions.unshift({number:decisions.length+1,kind:b.kind,before:t.level,level:b.level,level_label:NAMES[b.level],by:b.name.trim(),reason:b.reason.trim(),review_on:b.review_on,at:new Date().toISOString(),evidence:t.suggestion,followed:t.suggestion.level===b.level});return{number:decisions.length}}}
