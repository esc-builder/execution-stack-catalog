"""Local HTTP contract; no real Windows actions or network outside localhost."""
import pathlib,sys,unittest,urllib.request,urllib.error,tempfile,hashlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/'private-target'))
from serve import TargetServer,ASSETS
class TestTargetServer(unittest.TestCase):
    def test_routes(self):
        with tempfile.TemporaryDirectory() as t:
            root=pathlib.Path(t)
            for n in ASSETS:(root/n).write_text(n)
            (root/'SHA256SUMS').write_text(''.join(hashlib.sha256((root/n).read_bytes()).hexdigest()+'  '+n+'\n' for n in ASSETS))
            with TargetServer(root) as s:
                with urllib.request.urlopen(s.url) as r:
                    self.assertEqual(r.read(),b'index.html');self.assertIn("connect-src 'self'",r.headers['Content-Security-Policy'])
                with urllib.request.urlopen(s.url+'hangtime-status') as r:
                    self.assertIn(b'not configured',r.read())
                for url,headers,data,code in [(s.origin+'/wrong/',{},None,404),(s.url+'../index.html',{},None,404),(s.url+'target-packet.js',{'Origin':'http://other.invalid'},None,403),(s.url,{'Host':'other.invalid'},None,403),(s.url+'stop',{},b'{}',403),(s.url+'show',{},b'{}',403),(s.url+'stack-spec.json',{},None,404)]:
                    with self.assertRaises(urllib.error.HTTPError) as err:urllib.request.urlopen(urllib.request.Request(url,data=data,headers=headers))
                    self.assertEqual(err.exception.code,code)
            (root/'target-packet.js').write_text('changed')
            with self.assertRaises(ValueError):TargetServer(root)
if __name__=='__main__':unittest.main()
