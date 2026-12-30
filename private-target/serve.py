"""Private target viewer and filtered Hangtime status, over a secret local path."""
import argparse,hashlib,hmac,http.server,json,pathlib,secrets,sys,threading
from hangtime import HangtimeControl,unknown
ASSETS={'index.html':'text/html; charset=utf-8','data.js':'application/javascript','target-packet.js':'application/javascript','target-model.js':'application/javascript','target-view.js':'application/javascript'}
CSP="default-src 'none'; script-src 'self' 'unsafe-inline'; style-src 'unsafe-inline'; img-src data: blob:; connect-src 'self'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'"
class TargetServer:
    def __init__(self,root,control=None):
        from build import verified
        self.assets={n:verified(root,n) for n in ASSETS};self.control=control
        self.capability=secrets.token_urlsafe(32);parent=self
        class Handler(http.server.BaseHTTPRequestHandler):
            server_version='ESCPrivateTarget';sys_version=''
            def log_message(self,*args):pass
            def answer(self,code,body=b'',mime='text/plain; charset=utf-8'):
                self.send_response(code);self.send_header('Content-Type',mime);self.send_header('Content-Length',str(len(body)));self.send_header('Cache-Control','no-store');self.send_header('Content-Security-Policy',CSP);self.send_header('X-Content-Type-Options','nosniff');self.send_header('Referrer-Policy','no-referrer');self.send_header('X-Frame-Options','DENY');self.end_headers();self.wfile.write(body)
            def do_GET(self):
                if self.client_address[0]!='127.0.0.1' or self.headers.get('Host')!=parent.host or self.headers.get('Origin') not in (None,parent.origin) or self.headers.get('Sec-Fetch-Site') not in (None,'none','same-origin'):return self.answer(403)
                parts=self.path.split('/')
                if len(parts)!=3 or parts[0] or not hmac.compare_digest(parts[1].encode(),parent.capability.encode()):return self.answer(404)
                name=parts[2] or 'index.html'
                if name=='hangtime-status':
                    state=parent.control.status() if parent.control else unknown()
                    return self.answer(200,json.dumps(state).encode(),'application/json; charset=utf-8')
                if name not in ASSETS:return self.answer(404)
                self.answer(200,parent.assets[name],ASSETS[name])
            def do_POST(self):self.answer(403)
            def do_OPTIONS(self):self.answer(403)
        self.server=http.server.ThreadingHTTPServer(('127.0.0.1',0),Handler);self.server.daemon_threads=True
        self.host='127.0.0.1:'+str(self.server.server_port);self.origin='http://'+self.host
        self.thread=None
    @property
    def url(self):return self.origin+'/'+self.capability+'/'
    def __enter__(self):
        self.thread=threading.Thread(target=self.server.serve_forever,daemon=True);self.thread.start();return self
    def __exit__(self,*exc):
        self.server.shutdown();self.server.server_close();self.thread.join(5)
def main():
    ap=argparse.ArgumentParser();ap.add_argument('private_build',type=pathlib.Path);ap.add_argument('--tray',action='store_true');ap.add_argument('--hangtime-control',type=pathlib.Path);ap.add_argument('--hangtime-sha256');ap.add_argument('--hangtime-python',type=pathlib.Path,default=pathlib.Path(sys.executable));a=ap.parse_args()
    if a.tray and sys.platform!='win32':raise SystemExit('Tray requires Windows')
    if (a.hangtime_control is None)!=(a.hangtime_sha256 is None):raise SystemExit('Supply both installed Hangtime control path and verified hash')
    control=HangtimeControl(a.hangtime_control,a.hangtime_sha256,python=a.hangtime_python) if a.hangtime_control else None
    with TargetServer(a.private_build,control) as s:
        if a.tray:
            sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent.parent/'private-shell'))
            from windows_tray import run_target_tray
            run_target_tray(s.url,control)
        else:
            print(s.url,flush=True)
            try:threading.Event().wait()
            except KeyboardInterrupt:pass
if __name__=='__main__':main()
