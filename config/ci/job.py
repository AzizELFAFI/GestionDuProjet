from api import call
from pathlib import Path
import json,sys,html,base64
d=Path('config/ci')
script=(d/'Jenkinsfile').read_text().replace('// FICHIERS_CI','\n'.join("writeFile file: '%s', encoding: 'Base64', text: '%s'"%(f,base64.b64encode((d/f).read_bytes()).decode()) for f in ['prepare.py','EntrepriseTest.java','app.spec.ts']))
xml='<flow-definition><description>GestionDeProjet • 840c2ff • CI</description><definition class="org.jenkinsci.plugins.workflow.cps.CpsFlowDefinition"><script>'+html.escape(script)+'</script><sandbox>true</sandbox></definition><disabled>false</disabled></flow-definition>'
job='job/GestionDeProjet/'
if sys.argv[1]=='create':call('createItem?name=GestionDeProjet',xml.encode())
if sys.argv[1]=='update':
 assert '840c2ff' in call(job+'config.xml').decode()
 call(job+'config.xml',xml.encode())
if sys.argv[1]=='log':
 print(call(job+'lastBuild/consoleText').decode()[-1250:])
else:
 call(job+'build',b'','application/x-www-form-urlencoded')
 print('Build envoyé')
