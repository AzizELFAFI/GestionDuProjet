from api import call
import re,sys,pathlib,json
number=int(sys.argv[1])
base='job/GestionDeProjet/'+str(number)+'/'
log=call(base+'consoleText').decode()
d=pathlib.Path('preuves')
fields=('Started by','[Pipeline] { (','[INFO] Tests run:', 'BUILD SUCCESS','QUALITY GATE STATUS','ANALYSIS SUCCESSFUL','Finished:','files indexed','source files to be analyzed','files analyzed','Sensor JavaScript/TypeScript','Sensor JavaSensor','Sensor JaCoCo')
clean=[line[:250] for line in log.splitlines() if any(f in line for f in fields) and not re.search(r'password|secret|token',line,re.I)]
(d/'jenkins.txt').write_text('GestionDeProjet #'+str(number)+'\n'+'\n'.join(clean)+'\n')
print(clean[-6:])
