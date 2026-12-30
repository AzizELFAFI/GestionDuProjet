#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
test -f source/backend/pom.xml
test -f source/frontend/package-lock.json
mkdir -p preuves
mkdir -pm700 prive
echo "Sources du dépôt prêtes. Aucun clonage supplémentaire nécessaire."
