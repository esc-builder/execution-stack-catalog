import hashlib,json,pathlib,sys,tempfile,unittest
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/'private-target'))
from build import build,verified
def write(root,files):
    root.mkdir()
    for n,v in files.items():(root/n).write_text(v,encoding='utf-8')
    (root/'SHA256SUMS').write_text(''.join(hashlib.sha256((root/n).read_bytes()).hexdigest()+'  '+n+'\n' for n in files))
class BuildTest(unittest.TestCase):
    def test_build(self):
        with tempfile.TemporaryDirectory() as t:
            root=pathlib.Path(t); base=root/'base'; target=root/'target'; out=root/'out'
            html="""<meta name="viewport"><button type="button" role="tab" id="tab-builder"><main id="views"><script src="data.js"></script>
const VIEWS = ['builder', 'templates', 'architecture', 'readiness'];
function inspectHistoryFile(file) {}
  initViews();
showView(m ? m[1] : 'builder', true);"""
            write(base,{'data.js':'window.ESC_DATA = JSON.parse('+json.dumps(json.dumps({'commit':'fixture'}))+');','index.html':html})
            write(target,{'stack-spec.json':json.dumps({'catalog_ref':'fixture','spec_id':'fixture','title':'Fixture','instances':[],'choices':[]}),'stack-spec.md':'fixture','target-requirements.json':json.dumps({'baseline':{'status':'unknown'},'groups':[]}),'PRIVATE-BUILDER-HANDOFF.md':'fixture'})
            build(base,target,out)
            self.assertIn(b'private-target-body',verified(out,'index.html'))
            self.assertEqual(verified(out,'stack-spec.json'),verified(target,'stack-spec.json'))
            with self.assertRaises(ValueError):build(base,target,out)
            (target/'stack-spec.json').write_text('tampered')
            with self.assertRaises(ValueError):build(base,target,root/'bad')
if __name__=='__main__':unittest.main()
