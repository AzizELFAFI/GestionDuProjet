#!/bin/bash
set -eu
cd "$(dirname "$0")"
source "$HOME/k8s/atelier7/env.sh"
export NODE_IP=$(minikube -p atelier78 ip)
if ! curl -sf http://127.0.0.1:19120/metrics >/dev/null; then
 nohup python3 exporter.py > ../../preuves/sondes.log 2>&1 </dev/null &
fi
(umask 077; test -f ../../prive/grafana || openssl rand -hex 22 > ../../prive/grafana)
export GF_PASSWORD=$(cat ../../prive/grafana)
docker compose up -d --pull never
