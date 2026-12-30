"""Build a private target viewer from an exact ordinary static catalog cut."""
import argparse,hashlib,json,pathlib,re
def digest(b):return hashlib.sha256(b).hexdigest()
def verified(folder,name):
    rows=dict((n,h) for h,n in (l.split('  ',1) for l in (folder/'SHA256SUMS').read_text().splitlines()))
    p=folder/name
    if not p.is_file() or p.is_symlink():raise ValueError('Invalid file: '+name)
    data=p.read_bytes()
    if digest(data)!=rows.get(name):raise ValueError('Hash mismatch: '+name)
    return data
def build(base,target,out):
    if out.exists():raise ValueError('Output must be new')
    if out.resolve().is_relative_to(pathlib.Path(__file__).resolve().parent.parent):raise ValueError('Output must be outside the repository')
    names=['stack-spec.json','stack-spec.md','target-requirements.json','PRIVATE-BUILDER-HANDOFF.md']
    raw={n:verified(target,n).decode('utf-8') for n in names}
    spec=json.loads(raw[names[0]]); req=json.loads(raw[names[2]])
    if not isinstance(spec.get('spec_id'),str) or not isinstance(spec.get('title'),str) or not isinstance(spec.get('instances'),list) or not isinstance(spec.get('choices'),list):raise ValueError('Invalid stack projection fields')
    if not isinstance(req.get('groups'),list) or not isinstance(req.get('baseline'),dict):raise ValueError('Expected generic requirement groups and baseline')
    group_ids=set(); row_ids=set()
    for g in req['groups']:
        if not isinstance(g,dict) or not isinstance(g.get('id'),str) or not re.fullmatch(r'[a-zA-Z0-9_-]+',g['id']) or g['id'] in group_ids or not isinstance(g.get('title'),str) or not isinstance(g.get('requirements'),list):raise ValueError('Invalid requirement group')
        group_ids.add(g['id'])
        for r in g['requirements']:
            if not isinstance(r,dict) or not isinstance(r.get('id'),str) or not re.fullmatch(r'[a-zA-Z0-9_-]+',r['id']) or (g['id'],r['id']) in row_ids or not isinstance(r.get('title'),str):raise ValueError('Invalid requirement row')
            row_ids.add((g['id'],r['id']))
    data=verified(base,'data.js'); index=verified(base,'index.html').decode()
    d=json.loads(json.loads(data.decode().split('JSON.parse(',1)[1].rsplit(');',1)[0]))
    if d.get('commit')!=spec['catalog_ref']:raise ValueError('Catalog cut does not match target')
    if 'ESC_PRIVATE_TARGET' in index or 'tray-fixture.js' in index:raise ValueError('Expected ordinary static viewer')
    payload={'spec':spec,'requirements':req,'hashes':{n:digest(raw[n].encode()) for n in names},'raw':raw}
    def once(a,b):
        nonlocal index
        if index.count(a)!=1:raise ValueError('Unexpected viewer structure')
        index=index.replace(a,b)
    once('<button type="button" role="tab" id="tab-builder"','<button type="button" role="tab" id="tab-target" aria-controls="view-target" aria-selected="false" tabindex="-1">Private target</button>\n<button type="button" role="tab" id="tab-builder"')
    once('<main id="views">','<main id="views">\n<section id="view-target" role="tabpanel" aria-labelledby="tab-target" hidden><h2>Private stack library</h2><p role="status" id="private-target-status"></p><div id="private-target-body"></div></section>')
    once("const VIEWS = ['builder', 'templates', 'architecture', 'readiness'];","const VIEWS = ['target', 'builder', 'templates', 'architecture', 'readiness'];")
    if 'function inspectHistoryFile(' not in index: raise ValueError('Expected public historical spec inspection interface')
    once('  initViews();','  window.ESC_PRIVATE_TARGET.mount({open(raw){showView("builder",false);$("history-inspection").open=true;inspectHistoryFile(new File([raw],"stack-spec.json",{type:"application/json"}));}});\n  initViews();')
    once("showView(m ? m[1] : 'builder', true);","showView(m ? m[1] : 'target', true);")
    once('<script src="data.js"></script>','<script src="data.js"></script>\n<script src="target-packet.js"></script>\n<script src="target-model.js"></script>\n<script src="target-view.js"></script>')
    once('<meta name="viewport"','<meta http-equiv="Content-Security-Policy" content="default-src \'none\'; script-src \'self\' \'unsafe-inline\'; style-src \'unsafe-inline\'; img-src data: blob:; connect-src \'self\'; base-uri \'none\'; form-action \'none\'">\n<meta name="viewport"')
    root=pathlib.Path(__file__).parent
    files={'index.html':index.encode(),'data.js':data,'target-packet.js':('window.ESC_PRIVATE_TARGET_PACKET = JSON.parse('+json.dumps(json.dumps(payload,ensure_ascii=True),ensure_ascii=True)+');\n').encode(),'target-model.js':(root/'model.js').read_bytes(),'target-view.js':(root/'view.js').read_bytes()}
    files.update({n:raw[n].encode() for n in names})
    files['README-local.txt']=b'PRIVATE TARGET. Open index.html locally. No network, installation, runtime or order authority. Preserve source files. Never publish this directory.\n'
    out.mkdir()
    for n,b in files.items():(out/n).write_bytes(b)
    (out/'SHA256SUMS').write_text(''.join(digest(b)+'  '+n+'\n' for n,b in sorted(files.items())))
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('base',type=pathlib.Path);ap.add_argument('target',type=pathlib.Path);ap.add_argument('out',type=pathlib.Path);a=ap.parse_args();build(a.base,a.target,a.out)
