/* Mounted only in the separate private target build. */
(function(){
'use strict';
const el=(tag,text)=>{const n=document.createElement(tag);if(text!==undefined)n.textContent=text;return n;};
const btn=(text,fn)=>{const n=el('button',text);n.type='button';n.addEventListener('click',fn);return n;};
const box=(title)=>{const n=el('section');n.className='box';n.append(el('h3',title));return n;};
const down=(n,t,type)=>{const u=URL.createObjectURL(new Blob([t],{type})),a=el('a');a.href=u;a.download=n;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(u),1000);};
window.ESC_PRIVATE_TARGET=Object.freeze({mount(api){
  const data=window.ESC_PRIVATE_TARGET_PACKET, model=window.ESC_PRIVATE_TARGET_MODEL;
  const target=document.getElementById('private-target-body'), status=document.getElementById('private-target-status');
  let receipt=null,filter='all';
  async function checkHangtime(out){
    if(typeof location==='undefined'||location.protocol!=='http:'||typeof fetch!=='function'){out.textContent='Hangtime status: local viewer is not served.';return;}
    out.textContent='Reading Hangtime…';
    try{const response=await fetch(new URL('hangtime-status',location.href),{cache:'no-store',credentials:'same-origin'});if(!response.ok)throw Error('status refused');const h=await response.json();
      out.textContent=h.available?'Hangtime '+(h.version||'older version')+' · '+(!h.readable?'status unreadable; runtime unknown':h.stopped?'STOP flag observed':h.paused?'paused':'not paused or stopped')+' · '+h.observed_at+' · stack processes and Worker state not verified'+(h.last_action?' · '+h.last_action:''):'Hangtime: '+(h.reason||'unavailable')+(h.last_action?' · '+h.last_action:'');
    }catch(e){out.textContent='Hangtime status unavailable; actual runtime is unknown.';}
  }
  function render(){
    const p=model.project(data,receipt);target.replaceChildren();
    const intro=box(p.title);intro.append(el('p','Limited — current activity: '+p.activity+'. No live target observation is available here.'));
    intro.append(el('p','Historical baseline: '+p.baseline.status),el('p','Catalog revision: '+p.specRevision+' · target '+p.specDate));
    const open=btn('Inspect exact target in Builder (read-only)',()=>api.open(data.raw['stack-spec.json']));
    intro.append(open,btn('Download exact JSON',()=>down('stack-spec.json',data.raw['stack-spec.json'],'application/json')),btn('Download matching brief',()=>down('stack-spec.md',data.raw['stack-spec.md'],'text/markdown')),btn('Download source requirements',()=>down('target-requirements.json',data.raw['target-requirements.json'],'application/json')),btn('Download builder handoff',()=>down('PRIVATE-BUILDER-HANDOFF.md',data.raw['PRIVATE-BUILDER-HANDOFF.md'],'text/markdown')));
    const ht=el('p','Hangtime status not read');ht.setAttribute?.('role','status');intro.append(ht,btn('Refresh Hangtime status',()=>checkHangtime(ht)));checkHangtime(ht);
    target.append(intro);
    const parts=box('Architecture — chosen instances');for(const i of p.instances){const b=el('div');b.className='piece';b.append(el('h4',i.id+' · '+i.entry),el('p',i.piece+' · '+i.mode+' · '+i.environment),el('p','Installation: '+i.installation+' · Running: '+i.observed),el('p','Used by: '+i.uses.join(', ')),el('p','System map handle not supplied; instance ID: '+i.id));parts.append(b);}target.append(parts);
    const req=box('Implementation requirements');req.append(el('p',p.requirements.length+' source requirements · '+p.reported+' builder reports · no independent acceptance inferred.'));
    const label=el('label','Show requirements '), select=el('select');for(const [v,t] of [['all','All'],...Array.from(new Set(p.requirements.map(r=>r.group)),g=>['group:'+g,g]),['unreported','No builder report']]){const o=el('option',t);o.value=v;select.append(o);}select.value=filter;select.addEventListener('change',()=>{filter=select.value;render();document.getElementById('target-filter').focus();});select.id='target-filter';label.append(select);req.append(label);
    for(const r of p.requirements.filter(r=>filter==='all'||filter==='group:'+r.group||filter==='unreported'&&!r.reported)){
      const d=el('details');d.className='piece';d.append(el('summary',r.id+' · '+r.title+' — '+(r.reported?'reported '+r.reported.result:'not reconciled')));
      for(const [k,v] of [['Kind',r.kind],['Target',r.outcome],['Acceptance',r.acceptance],['Source',r.source+' @ '+r.sourceRevision+(r.sourceBlob?' / '+r.sourceBlob:'')],['Historical baseline',r.baseline],['Note',r.note]])if(v)d.append(el('h4',k),el('p',v));
      if(r.reported)d.append(el('p','Builder-reported, not independently verified: '+r.reported.result+' · '+r.reported.at),el('p','Scope: '+r.reported.scope),el('p','Evidence: '+r.reported.evidence));
      req.append(d);
    }target.append(req);
    const receipts=box('Builder evidence');receipts.append(el('p','Import a receipt bound to these exact two file hashes. Reported evidence never changes installation, runtime or approval.'));
    receipts.append(btn('Download receipt template',()=>down('builder-receipt.json',JSON.stringify(model.receiptTemplate(data),null,2)+'\n','application/json')));
    const lab=el('label','Open builder receipt (local JSON) '),input=el('input');input.type='file';input.accept='.json,application/json';lab.append(input);receipts.append(lab);
    input.addEventListener('change',async()=>{try{const f=input.files[0];if(!f)return;if(f.size>2*1024*1024)throw Error('Receipt too large');const next=JSON.parse(await f.text());model.project(data,next);receipt=next;status.textContent='Receipt loaded; evidence is builder-reported only.';render();}catch(e){status.textContent='Receipt rejected: '+e.message;}});
    if(receipt){receipts.append(el('p',p.receiptIdentity.builder+' · '+p.receiptIdentity.task+' · '+p.receiptIdentity.revision),btn('Clear receipt',()=>{receipt=null;status.textContent='Receipt cleared.';render();}));}target.append(receipts);

  }
  render();
  return {render};
}});
})();
