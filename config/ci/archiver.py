from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
with ZipFile('Configurations.zip','w',ZIP_DEFLATED) as z:
 for root in ['config','preuves']:
  for p in sorted(Path(root).rglob('*')):
   if not p.is_file() or p.is_symlink() or '__pycache__' in p.parts or p.name=='Dockerfile': continue
   if root=='preuves' and p.suffix not in ['.txt','.csv','.json']:continue
   if p.name.startswith('.') or p.name.endswith('.pyc'):continue
   data=p.read_bytes()
   for secret in ['jenkins','grafana']:
    f=Path('prive')/secret
    if f.exists():
     value=f.read_bytes().strip().split(b':')[-1]
     if len(value)>10 and value in data: raise ValueError(str(p))
   z.write(p)
 print(len(z.namelist()),'fichiers')
