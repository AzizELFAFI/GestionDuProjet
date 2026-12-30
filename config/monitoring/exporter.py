from http.server import HTTPServer,BaseHTTPRequestHandler
from urllib.request import urlopen
import time,json,os
class Export(BaseHTTPRequestHandler):
 def do_GET(self):
  if self.path!='/metrics':return self.send_error(404)
  lines=[]
  for name,path in [('angular','31080/'),('spring','31081/projet/all'),('proxy','31080/api/entreprise/all')]:
   t=time.monotonic()
   try:
    with urlopen('http://'+os.environ['NODE_IP']+':'+path,timeout=4) as r:
     ok=r.status==200 and (b'<app-root' in r.read() if name=='angular' else isinstance(json.load(r),list))
   except Exception:ok=False
   lines.extend(['gestion_ok{service="%s"} %d'%(name,ok),'gestion_duree_seconds{service="%s"} %.4f'%(name,time.monotonic()-t)])
  data=('\n'.join(lines)+'\n').encode()
  self.send_response(200)
  self.send_header('Content-Type','text/plain; version=0.0.4')
  self.end_headers()
  self.wfile.write(data)
HTTPServer(('127.0.0.1',19120),Export).serve_forever()
