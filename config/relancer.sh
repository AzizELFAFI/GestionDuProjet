#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
source config/k8s/env.sh
num=$(python3 config/ci/job.py run)
echo "Build $num"
for i in {1..90}; do
  if PYTHONPATH=config/ci python3 -c "from api import call;call('job/GestionDeProjet/$num/api/json')" 2>/dev/null; then
    python3 -u config/ci/livrer.py "$num" "$@"
    if [[ "${1:-}" = --publish ]]; then bash config/monitoring/suivre.sh; fi
    exit 0
  fi
  sleep 5
done
exit 1
