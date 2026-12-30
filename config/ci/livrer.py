from api import call
import subprocess as sp,json,sys,time,pathlib,zipfile,hashlib
P=pathlib.Path
def run(*args): sp.run(args,check=True)
job='job/GestionDeProjet/'
n=int(sys.argv[1])
while True:
 b=json.loads(call(job+str(n)+'/api/json'))
 if not b['building']: break
 time.sleep(20)
if b['result']!='SUCCESS':sys.exit('Livraison bloquée par Jenkins')
url=job+str(n)+'/artifact/backend/target/backend-1.0.0.jar'
dest=P('build-'+str(n))
dest.mkdir(exist_ok=True)
jar=dest/'app.jar'
jar.write_bytes(call(url))
with zipfile.ZipFile(jar) as z:
 assert b'spring.datasource.password' not in z.read('BOOT-INF/classes/application.properties')
print('SHA256',hashlib.sha256(jar.read_bytes()).hexdigest())
assert sp.check_output(['git','-C','source','rev-parse','HEAD']).decode().strip()=='840c2ff0f914d17c301efc63e7b8add9f65cc3c8'
run('docker','build','-t','gestionlocal/frontend:840c2ff','source/frontend')
run('docker','build','-f','config/ci/Dockerfile.backend','-t','gestionlocal/backend:840c2ff',str(dest))
tags=[]
for name in ['frontend','backend']:
 tag='aziz36/gestionprojet-'+name+':840c2ff'
 tags.append(tag)
 local='gestionlocal/'+name+':840c2ff'
 lookup=sp.run(['docker','manifest','inspect',tag],capture_output=True,text=True)
 if 'no such manifest' in lookup.stderr.lower():
  run('docker','tag',local,tag)
  run('docker','push',tag)
 elif lookup.returncode==0:
  assert json.loads(lookup.stdout)['config']['digest']==sp.check_output(['docker','inspect','--type=image','-f','{{.Id}}',local]).decode().strip(), 'Tag déjà occupé'
  run('docker','tag',local,tag)
 else: sys.exit('Vérification Docker Hub impossible')
with sp.Popen(['docker','save']+tags,stdout=sp.PIPE) as save:
 sp.run(['docker','exec','-i','atelier78','ctr','-n','k8s.io','images','import','-'],stdin=save.stdout,check=True)
 assert save.wait()==0
run('bash','config/k8s/deployer.sh')
