#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
python3 config/ci/job.py run
python3 - <<'PY'
from config.ci.api import call
import json,time,subprocess
for _ in range(120):
 data=json.loads(call('job/GestionDeProjet/lastBuild/api/json'))
 if data['building']:
  subprocess.run(['python3','-u','config/ci/livrer.py',str(data['number'])],check=True)
  break
 time.sleep(3)
else: raise SystemExit('Aucun build actif')
PY
bash config/monitoring/suivre.sh
