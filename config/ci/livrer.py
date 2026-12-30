"""Contrôler les artefacts d'un build. --publish active la publication et le déploiement."""
from api import call
import subprocess as sp,json,sys,time,pathlib,zipfile,hashlib,re,tempfile,shutil
P=pathlib.Path
def run(*args): sp.run(args,check=True)
n=int(sys.argv[1])
job=f'job/GestionDeProjet/{n}/'
while True:
    b=json.loads(call(job+'api/json'))
    if not b['building']: break
    time.sleep(15)
if b['result']!='SUCCESS':sys.exit('Livraison bloquée par Jenkins')
rev=call(job+'artifact/revision.txt').decode().strip()
if not re.fullmatch('[0-9a-f]{40}',rev):sys.exit('Révision invalide')
jars=[a['relativePath'] for a in b['artifacts'] if re.fullmatch(r'source/backend/target/[\w.-]+\.jar',a['relativePath'])]
if len(jars)!=1:sys.exit('JAR absent ou ambigu')
tag=f'{rev[:12]}-{n}'
with tempfile.TemporaryDirectory(prefix='gestion-ci-') as tmp:
    root=P(tmp)
    src=root/'repo'
    run('git','clone','--single-branch','--branch','main','--no-checkout','https://github.com/AzizELFAFI/GestionDuProjet.git',str(src))
    run('git','-C',str(src),'merge-base','--is-ancestor',rev,'origin/main')
    run('git','-C',str(src),'checkout','--detach',rev)
    backend=root/'backend'
    backend.mkdir()
    jar=backend/'app.jar'
    jar.write_bytes(call(job+'artifact/'+jars[0]))
    with zipfile.ZipFile(jar) as z:
        if z.testzip() or b'spring.datasource.password' in z.read('BOOT-INF/classes/application.properties'):
            sys.exit('JAR invalide ou mot de passe embarqué')
    print('Commit',rev,'JAR SHA256',hashlib.sha256(jar.read_bytes()).hexdigest())
    run('docker','build','-t','gestionlocal/frontend:'+tag,str(src/'source/frontend'))
    run('docker','build','-f',str(src/'config/ci/Dockerfile.backend'),'-t','gestionlocal/backend:'+tag,str(backend))
    tags=[]
    for name in ['frontend','backend']:
        image='aziz36/gestionprojet-'+name+':'+tag
        tags.append(image)
        manifest=src/'config/k8s'/(name.replace('backend','spring')+'-deployment.yaml')
        old='aziz36/gestionprojet-'+name+':840c2ff'
        data=manifest.read_text()
        if data.count(old)!=1:sys.exit('Image de référence absente')
        manifest.write_text(data.replace(old,image))
    if '--publish' not in sys.argv:
        for path in (src/'config/k8s').glob('*.yaml'):
            run('kubectl','--context=atelier78','apply','--dry-run=server','-f',str(path))
        print('Vérification terminée sans publication ni modification du cluster.')
        sys.exit(0)
    for name,image in zip(('frontend','backend'),tags):
        lookup=sp.run(['docker','manifest','inspect',image],capture_output=True,text=True)
        if 'no such manifest' not in lookup.stderr.lower():sys.exit('Tag existant ou registre indisponible')
        run('docker','tag','gestionlocal/'+name+':'+tag,image)
        run('docker','push',image)
    with sp.Popen(['docker','save']+tags,stdout=sp.PIPE) as save:
        sp.run(['docker','exec','-i','atelier78','ctr','-n','k8s.io','images','import','-'],stdin=save.stdout,check=True)
        if save.wait():sys.exit('Erreur import')
    run('bash',str(src/'config/k8s/deployer.sh'))
