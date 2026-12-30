#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
source "$HOME/k8s/atelier7/env.sh"
k(){ kubectl --context=atelier78 -n gestion-projet "$@"; }
if ! k get namespace gestion-projet >/dev/null 2>&1; then
 k create namespace gestion-projet
 k label namespace gestion-projet projet=gdp840c2ff
fi
test "$(k get namespace gestion-projet -o jsonpath='{.metadata.labels.projet}')" = gdp840c2ff
if ! k get secret spring-secret >/dev/null 2>&1; then
 printf "SPRING_DATASOURCE_USERNAME=spring\nSPRING_DATASOURCE_PASSWORD=%s\n" "$(openssl rand -hex 20)" | k create secret generic spring-secret --from-env-file=/dev/stdin
fi
if ! k get secret mysql-root >/dev/null 2>&1; then
 openssl rand -hex 24 | tr -d '\n' | k create secret generic mysql-root --from-file=password=/dev/stdin
fi
for app in mysql spring frontend; do
 k apply -f "$app-deployment.yaml"
 k rollout status deployment/"$app" --timeout=600s
done
k get pods,svc,pvc
ip=$(minikube -p atelier78 ip)
curl -fsS --retry 5 --retry-all-errors -o /dev/null -w 'Angular HTTP %{http_code}\n' "http://$ip:31080/"
for endpoint in "$ip:31081/projet/all" "$ip:31080/api/entreprise/all"; do
 curl -fsS --retry 5 --retry-all-errors "http://$endpoint" | python3 -c 'import json,sys; assert isinstance(json.load(sys.stdin),list); print("HTTP OK • liste JSON valide")'
done
