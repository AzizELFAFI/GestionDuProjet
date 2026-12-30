"""Configurer exclusivement GestionDeProjet, en conservant les autres propriétés du job."""
from api import call
from pathlib import Path
import json,sys,time
import xml.etree.ElementTree as ET

job='job/GestionDeProjet/'
url='https://github.com/AzizELFAFI/GestionDuProjet.git'
action=sys.argv[1]
if action=='log':
    print(call(job+'lastBuild/consoleText').decode()[-1500:])
    sys.exit()
if action not in ('run','create','update'):
    sys.exit('Action inconnue')
if action in ('create','update'):
    root=ET.Element('flow-definition')
    if action=='update':
        old=call(job+'config.xml')
        root=ET.fromstring(old)
        if root.tag!='flow-definition' or not root.findtext('description','').startswith('GestionDeProjet'):
            sys.exit('Ce job ne correspond pas au projet attendu.')
        backup=Path('prive')/('jenkins-'+str(time.time_ns())+'.xml')
        backup.write_bytes(old)
        backup.chmod(0o600)
        root.remove(root.find('definition'))
    else:
        ET.SubElement(root,'description')
    root.find('description').text='GestionDeProjet | AzizELFAFI/GestionDuProjet | main'
    definition=ET.SubElement(root,'definition',{'class':'org.jenkinsci.plugins.workflow.cps.CpsScmFlowDefinition'})
    scm=ET.SubElement(definition,'scm',{'class':'hudson.plugins.git.GitSCM'})
    ET.SubElement(scm,'configVersion').text='2'
    remote=ET.SubElement(ET.SubElement(scm,'userRemoteConfigs'),'hudson.plugins.git.UserRemoteConfig')
    ET.SubElement(remote,'url').text=url
    branch=ET.SubElement(ET.SubElement(scm,'branches'),'hudson.plugins.git.BranchSpec')
    ET.SubElement(branch,'name').text='*/main'
    ET.SubElement(scm,'extensions')
    ET.SubElement(definition,'scriptPath').text='config/ci/Jenkinsfile'
    ET.SubElement(definition,'lightweight').text='true'
    path='createItem?name=GestionDeProjet' if action=='create' else job+'config.xml'
    call(path,ET.tostring(root,encoding='utf-8'))
    print('SCM configuré',url)
info=json.loads(call(job+'api/json?tree=nextBuildNumber,inQueue'))
if info['inQueue']: sys.exit('Job déjà en attente')
call(job+'build',b'','application/x-www-form-urlencoded')
print(info['nextBuildNumber'])
