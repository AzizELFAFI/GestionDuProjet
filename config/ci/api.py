import base64,urllib.request as u,sys,json,pathlib
def call(path,data=None,typ='application/xml'):
 req=u.Request('http://127.0.0.1:8080/'+path,data,headers={'Authorization':'Basic '+base64.b64encode(pathlib.Path('prive/jenkins').read_bytes().strip()).decode(),'Content-Type':typ})
 return u.urlopen(req,timeout=40).read()
if __name__=='__main__':
 print(json.loads(call('whoAmI/api/json'))['name'])
 print('Projet existant:',any(j['name']=='GestionDeProjet' for j in json.loads(call('api/json?tree=jobs[name]'))['jobs']))
