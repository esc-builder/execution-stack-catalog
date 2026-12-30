/* Private guide-aligned target projection. No transport, credentials or runtime authority. */
(function(root,factory){const api=factory();if(typeof module==='object'&&module.exports)module.exports=api;else root.ESC_PRIVATE_TARGET_MODEL=api;})(globalThis,function(){
'use strict';
const requireThat=(v,m)=>{if(!v)throw new Error(m);};
const hash=x=>typeof x==='string'&&/^[a-f0-9]{64}$/.test(x);
function project(packet,receipt=null){
  const {spec,requirements,hashes}=packet;
  requireThat(spec?.spec_id&&hash(hashes?.['stack-spec.json'])&&hash(hashes?.['target-requirements.json']),'Missing target identity');
  requireThat(Array.isArray(requirements.groups),'Missing requirement groups');
  const rows=requirements.groups.flatMap(g=>{
    requireThat(typeof g.id==='string'&&typeof g.title==='string'&&Array.isArray(g.requirements),'Invalid requirement group');
    return g.requirements.map(r=>({...r,key:g.id+':'+r.id,group:g.title}));
  });
  const unique=new Set(rows.map(r=>r.key));requireThat(unique.size===rows.length,'Duplicate requirement');
  const instances=new Map(spec.instances.map(i=>[i.id,i]));requireThat(instances.size===spec.instances.length,'Duplicate instance');
  const evidence=new Map();
  if(receipt){
    requireThat(receipt.format==='esc-target-builder-receipt-1'&&receipt.spec_id===spec.spec_id&&receipt.target_sha256===hashes['stack-spec.json']&&receipt.requirements_sha256===hashes['target-requirements.json'],'Receipt does not match exact target');
    requireThat(typeof receipt.builder==='string'&&receipt.builder.trim()&&typeof receipt.task==='string'&&receipt.task.trim()&&typeof receipt.revision==='string'&&receipt.revision.trim(),'Missing builder identity, task or revision');
    requireThat(Array.isArray(receipt.results),'Missing results');
    for(const r of receipt.results){
      requireThat(unique.has(r.requirement)&&!evidence.has(r.requirement),'Unknown or duplicate requirement');
      requireThat(['pass','partial','fail','not-applicable'].includes(r.result)&&typeof r.evidence==='string'&&r.evidence.trim()&&typeof r.scope==='string'&&r.scope.trim()&&typeof r.at==='string'&&Number.isFinite(Date.parse(r.at)),'Incomplete result');
      evidence.set(r.requirement,r);
    }
  }
  const instanceRows=[...instances.values()].map(i=>({...i,observed:'unknown',installation:'unknown',uses:spec.choices.filter(c=>c.piece_modes?.some(p=>p.instance===i.id)).map(c=>c.layer)}));
  const requirementRows=rows.map(r=>({...r,reported:evidence.get(r.key)||null,verification:'not independently verified'}));
  return {specId:spec.spec_id,title:spec.title,phase:'limited',activity:'unknown',specRevision:spec.catalog_ref,specDate:spec.created,baseline:requirements.baseline,instances:instanceRows,choices:spec.choices,requirements:requirementRows,reported:evidence.size,receiptIdentity:receipt?{builder:receipt.builder,task:receipt.task,revision:receipt.revision}:null,sourceState:{catalog:'pinned target catalog',machine:'no live observation',worker:'no live observation'}};
}
function receiptTemplate(packet){return {format:'esc-target-builder-receipt-1',spec_id:packet.spec.spec_id,target_sha256:packet.hashes['stack-spec.json'],requirements_sha256:packet.hashes['target-requirements.json'],builder:'',task:'',revision:'',results:[]};}
return Object.freeze({project,receiptTemplate});
});
