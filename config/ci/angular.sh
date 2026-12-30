#!/bin/bash
set -euo pipefail
name=node-v24.24.0-linux-x64
cache="$HOME/.cache/gestionduprojet"
mkdir -p "$cache"
if [[ ! -x "$cache/$name/bin/node" ]]; then
  file=$(mktemp "$cache/download.XXXXXXXX")
  trap 'rm -f "$file"' EXIT
  curl --retry 3 -fsSL "https://nodejs.org/dist/v24.24.0/$name.tar.xz" -o "$file"
  echo "e18f625c59096773a08eabc889e41a9b44a265478ca3ad36441b66f8216dde17  $file" | sha256sum -c -
  tar -xJf "$file" -C "$cache"
fi
export PATH="$cache/$name/bin:$PATH" NG_CLI_ANALYTICS=false NG_BUILD_MAX_WORKERS=1 CI=true
cd source/frontend
node -v
npm ci --no-audit --no-fund
npm test -- --watch=false
npm run build -- --configuration production
test -s dist/frontend/browser/index.html
