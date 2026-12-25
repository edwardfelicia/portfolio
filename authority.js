/* Fictional executive reporting and decision practice. No external requests. */
(function(){
'use strict';
const by=id=>document.getElementById(id);
const baseline=[
['Storefront launch','Green',75,12000,12000,0,'UAT','Client acceptance depends on test sign-off.'],
['Inventory integration','Amber',45,18000,20000,1,'Supplier feed','Vendor file format and owner not confirmed.'],
['Service workflow','Green',60,10000,10000,0,'Pilot','Pilot owner prepares staff training.']];
const scenarios={
baseline:{rows:baseline,decision:'Reporting D14: sponsor confirms supplier feed owner by D15; PM reviews D16. Continue UAT and pilot.'},
supplier:{rows:[['Storefront launch','Amber',75,12000,13000,1,'UAT','Launch depends on inventory feed.'],['Inventory integration','Red',45,18000,23000,2,'Supplier feed','Supplier delivery is delayed; alternate feed needs review.'],baseline[2]],decision:'Reporting D16: sponsor decides by D17 whether to fund an alternate feed or authorize a revised baseline. PM documents options and escalation.'},
recovery:{rows:[['Storefront launch','Green',85,12000,12500,0,'UAT sign-off','Test cases reviewed; release approval pending.'],['Inventory integration','Amber',70,18000,21000,1,'Feed validation','Fallback agreed; validate mapping before cutover.'],['Service workflow','Green',80,10000,10000,0,'Training','Confirm readiness and handoff.']],decision:'Reporting D18: operations owner validates feed by D19; sponsor decides cutover after mandatory gates pass. PM reviews contingency D20.'}
};
const dollars=n=>'$'+n.toLocaleString('en-US');
function renderCommand(){
 const s=scenarios[by('command-scenario').value]||scenarios.baseline;
 const rows=s.rows.map(r=>{const row=[...r],over=(row[4]-row[3])/row[3]*100;row[1]=over>20?'Red':over>5||row[5]>0?'Amber':'Green';return row;}), sum=i=>rows.reduce((a,r)=>a+r[i],0);
 const base=sum(3), forecast=sum(4), variance=(forecast-base)/base*100;
 by('cmd-count').textContent=rows.length;
 by('cmd-ontrack').textContent=rows.filter(r=>r[1]==='Green').length+' / '+rows.length;
 by('cmd-variance').textContent=(variance>0?'+':'')+Number(variance.toFixed(1))+'%';
 by('cmd-critical').textContent=sum(5);
 by('command-budget').textContent='Illustrative baseline '+dollars(base)+'; forecast '+dollars(forecast)+'.';
 by('command-decision').textContent=s.decision;
 const cards=rows.map(r=>{
  const a=document.createElement('article'),h=document.createElement('h4'),p=document.createElement('p'),bar=document.createElement('progress'),detail=document.createElement('p');
  h.textContent=r[0];p.textContent=r[1]+' · '+r[2]+'% · '+r[6];bar.max=100;bar.value=r[2];bar.setAttribute('aria-label',r[0]+' progress');detail.textContent=r[7]+' Forecast '+dollars(r[4])+' vs '+dollars(r[3])+' baseline.';
  a.append(h,p,bar,detail);return a;
 });
 by('command-projects').replaceChildren(...cards);
 return ['FICTIONAL EXECUTIVE STATUS BRIEF','Scenario: '+by('command-scenario').selectedOptions[0].text, 'On track: '+by('cmd-ontrack').textContent,'Critical risks: '+sum(5),by('command-budget').textContent,'Variance: '+by('cmd-variance').textContent,...rows.map(r=>r[0]+': '+r[1]+', '+r[2]+'%, '+r[6]+'. '+r[7]),'Decision: '+s.decision].join('\n');
}
const decisions={
supplier:['Supplier delay','A supplier forecasts a late shipment that affects product launch readiness.','Validate critical-path impact, compare alternate freight or suppliers and request a time-bound sponsor decision. Expediting may protect schedule but raises cost.'],
budget:['Budget overrun','Forecast cost exceeds the approved baseline; no additional funding is approved.','Quantify forecast variance, separate sunk and avoidable costs, compare descoping, contingency and additional funding, then seek approval.'],
scope:['Scope creep','A stakeholder requests a new feature after baseline approval.','Clarify benefit and acceptance criteria, estimate schedule and cost impact, and submit a written change decision. A later release may protect the committed date.'],
resource:['Resource conflict','Two critical initiatives require the same specialist next week.','Map critical paths and skill dependencies, propose priority or sequencing options, and request a capacity decision from the resource owner.'],
stakeholder:['Conflicting stakeholders','Sales wants an early launch while QA reports unresolved high-severity defects.','Separate business urgency from acceptance risk, present a phased launch or revised date, and obtain explicit acceptance from the authorized owner only for permitted exceptions; mandatory acceptance and critical controls remain release blockers.']
};
function renderDecision(){
 const d=decisions[by('decision-scenario').value]||decisions.supplier;
 by('decision-title').textContent=d[0];by('decision-context').textContent=d[1];
 const choice=by('decision-choice').value;
 const result=choice==='assess'?d[2]+' Record the decision, owner and review date.':choice==='commit'?'Trade-off: act immediately only for a documented delegated decision within tolerances and mandatory controls. A promise beyond authority creates unapproved cost, scope or schedule exposure. Record impact and escalate exceptions. '+d[2]:'Trade-off: deferral preserves time for analysis, but can increase delay or uncertainty. Set an explicit deadline, interim containment and an escalation trigger. '+d[2];
 by('decision-result').textContent=result;
}
by('command-controls').hidden=false;by('command-download').hidden=false;by('decision-controls').hidden=false;
by('command-scenario').addEventListener('change',renderCommand);by('decision-scenario').addEventListener('change',renderDecision);by('decision-choice').addEventListener('change',renderDecision);
by('command-download').addEventListener('click',()=>{const blob=new Blob([renderCommand()+'\n'],{type:'text/plain;charset=utf-8'});const url=URL.createObjectURL(blob);const a=document.createElement('a');a.href=url;a.download='fictional-executive-status-brief.txt';document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),1000);});
renderCommand();renderDecision();
})();
