#!/bin/bash
# Exécuter depuis le dossier contenant config/ dans une nouvelle copie.
set -euo pipefail
mkdir -p preuves
mkdir -pm700 prive
test -d source || git clone https://github.com/Alaa-Rami/DevOps-AppGestionDesProjets.git source
cd source
git checkout --detach 840c2ff0f914d17c301efc63e7b8add9f65cc3c8
cp ../config/ci/Dockerfile.frontend frontend/Dockerfile
cp ../config/ci/nginx.conf frontend/
cp ../config/ci/app.spec.ts frontend/src/app/
cp ../config/ci/EntrepriseTest.java backend/src/test/java/tn/esprit/backend/
python3 ../config/ci/prepare.py
