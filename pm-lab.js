/* Fictional delivery simulator; no data is transmitted or persisted. */
(function(){
'use strict';
const stages=['Discovery & scope','Design approval','Development','QA & UAT'];
const ranges=[[1,5],[6,10],[11,22],[23,30]];
const scenarios={
 normal:{health:'On track',progress:[100,100,25,0],forecast:30,spent:6000,estimate:9600,risks:[['Risk','QA readiness','QA lead','Prepare coverage by D22; escalate if mandatory tests cannot be prepared.'],['Dependency','API availability','Tech lead','Confirm integration access by D15.'],['Assumption','Approver availability','PM','Confirm UAT reviewer by D22.']],action:'Maintain the delivery cadence, confirm dependencies and prepare UAT.'},
 delayed:{health:'At risk',progress:[100,75,5,0],forecast:36,spent:7200,estimate:11500,risks:[['Issue','Approval overdue','Client approver','Escalate to sponsor today; set approver decision due next working day.'],['Risk','Budget overrun','PM','Review remaining work and forecast today; escalate baseline breach.'],['Dependency','API credentials','Tech lead','Secure access before dependent build; review tomorrow.'],['Risk','Reduced QA window','QA lead','Review remaining coverage before UAT; do not skip tests.']],action:'Escalate approvals, protect the QA gate, assess options and agree a recovery plan with the sponsor.'},
 recovery:{health:'Recovering',progress:[100,100,85,35],forecast:32,spent:8400,estimate:10400,risks:[['Risk','Regression defects','QA lead','Retest affected integration before release; escalate regression.'],['Dependency','Final UAT sign-off','Client approver','Confirm acceptance session before revised release forecast.']],action:'Track the agreed recovery milestones, validate regression coverage and confirm sponsor sign-off on the revised forecast.'}
};
const $=id=>document.getElementById(id);
const scenario=$('scenario'),change=$('change-decision');
if(!scenario||!change)return;
const money=n=>new Intl.NumberFormat('en-US',{style:'currency',currency:'USD',maximumFractionDigits:0}).format(n);
const node=(tag,text,cls)=>{const n=document.createElement(tag);if(text!==undefined)n.textContent=text;if(cls)n.className=cls;return n;};
function card(label,value,detail){const el=node('article',undefined,'impact-card');el.append(node('p',label,'impact-k'),node('p',value,'impact-v impact-qual'),node('p',detail));return el;}
function record(title,detail){const el=node('article');el.append(node('h4',title),node('p',detail));return el;}
function render(){
 const s=scenarios[scenario.value]||scenarios.normal,decision=change.value,approved=decision==='approve';
 const baseline=10000+(approved?750:0),due=30+(approved?3:0),forecast=s.forecast+(approved?3:0),estimate=s.estimate+(approved?750:0);
 const progress=Math.round(s.progress.reduce((a,b)=>a+b,0)/s.progress.length),riskCount=s.risks.filter(r=>r[0]==='Risk').length;
 $('lab-metrics').replaceChildren(card('Milestone progress',progress+'%','Simple average of four delivery stages.'),card('Schedule',s.health,'Forecast day '+forecast+' vs current baseline day '+due+' (original day 30); variance '+(forecast-due)+' days.'),card('Budget spent',money(s.spent),'Current baseline '+money(baseline)+'; forecast '+money(estimate)+'; original $10,000.'),card('Open risks',String(riskCount),s.risks.length+' total RAID entries.'));
 $('lab-timeline').replaceChildren(...stages.map((name,i)=>{const el=node('article');const prog=node('progress');prog.max=100;prog.value=s.progress[i];prog.setAttribute('aria-label',name+' completion');el.append(node('h4',name),node('p','Baseline days '+ranges[i][0]+'–'+(ranges[i][1]+(approved&&i===3?3:0))+' · '+s.progress[i]+'%'),prog);return el;}));
 const gantt=$('lab-gantt'),chart=node('div',undefined,'gantt-grid');
 const chartDays=due;const axis=node('div',undefined,'gantt-axis');
 axis.append(node('span','Baseline days'),node('span','Day 1 → '+chartDays));chart.append(axis);
 stages.forEach((name,i)=>{const row=node('div',undefined,'gantt-row'),track=node('div',undefined,'gantt-track'),bar=node('span',undefined,'gantt-bar'),fill=node('span',undefined,'gantt-done');const start=ranges[i][0],end=ranges[i][1]+(approved&&i===3?3:0);bar.style.left=(100*(start-1)/chartDays)+'%';bar.style.width=(100*(end-start+1)/chartDays)+'%';fill.style.width=s.progress[i]+'%';bar.append(fill);track.append(bar);track.setAttribute('aria-hidden','true');row.append(node('p',name+' · days '+start+'–'+end+' · '+s.progress[i]+'%'),track);chart.append(row);});
 gantt.replaceChildren(chart);gantt.hidden=false;
 const columns=[['Done',v=>v===100],['In progress',v=>v>0&&v<100],['To do',v=>v===0]];
 $('lab-board').replaceChildren(...columns.map(([title,filter])=>{const el=node('div');el.append(node('h4',title));const list=node('ul');stages.forEach((name,i)=>{if(filter(s.progress[i]))list.append(node('li',name));});if(!list.children.length)list.append(node('li','None'));el.append(list);return el;}));
 $('lab-raid').replaceChildren(...s.risks.map(r=>record(r[0]+' · '+r[1],r[2]+' — '+r[3])));
 $('lab-stakeholders').replaceChildren(record('Sponsor',scenario.value==='delayed'?'Escalation and recovery decision today.':'Weekly status and approval decisions.'),record('Delivery team','Daily milestone and blocker review.'),record('Client approver',scenario.value==='delayed'?'Confirm approval deadline and reschedule UAT.':'Confirm design / UAT approval gates.'));
 const decisionText={review:'Pending approval. Maintain baseline until the sponsor decides.',approve:'Approved in simulation. The sponsor adds 3 days and $750 to the baseline and forecast. Pre-existing schedule and cost variances remain; retain the original commitment and approval record.',defer:'Deferred to a later release. No current baseline change.',reject:'Rejected in simulation. Record rationale and maintain approved scope.'}[decision];
 $('change-result').textContent=decisionText;
 $('lab-action').textContent=s.action;
 $('lab-report').textContent=['FICTIONAL PROJECT — EXECUTIVE UPDATE','Scenario: '+s.health,'Milestone completion: '+progress+'%','Original baseline: day 30; $10,000','Schedule: day '+forecast+' forecast vs day '+due+' current baseline; variance '+(forecast-due)+' days','Budget: '+money(s.spent)+' spent; '+money(estimate)+' forecast vs '+money(baseline)+' current baseline; variance '+money(estimate-baseline),'RAID: '+s.risks.map(r=>r[0]+': '+r[1]+' ('+r[2]+')').join('; '),'Change CR-01: '+decisionText,'Next PM action: '+s.action,'Demonstration data only.'].join('\n');
 $('copy-status').textContent='';
}
scenario.addEventListener('change',render);change.addEventListener('change',render);
$('reset-lab').addEventListener('click',()=>{scenario.value='normal';change.value='review';render();});
$('download-report').addEventListener('click',()=>{const url=URL.createObjectURL(new Blob([$('lab-report').textContent+'\n'],{type:'text/plain;charset=utf-8'}));const a=node('a');a.href=url;a.download='pm-lab-sample-update.txt';document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),1000);});
$('copy-report').addEventListener('click',async()=>{try{await navigator.clipboard.writeText($('lab-report').textContent);$('copy-status').textContent='Copied.';}catch(e){$('copy-status').textContent='Clipboard unavailable. Select the update text or download it.';}});
render();['lab-controls','change-controls','report-controls'].forEach(id=>$(id).hidden=false);
})();
