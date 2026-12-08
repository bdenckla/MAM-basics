#!/bin/sh
# SPDX-License-Identifier: GPL-3.0-only
set -eu
root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd -P)
image=haskell@sha256:3abe1175a5466fe760ed90937b32b42be340281b6707dace6d5addea2148d05e
mkdir -p "$root/.novc/sds-haskell/cache" "$root/.novc/sds-haskell/build"
if [ "${1-}" = build ] || [ "${1-}" = deps ]; then
    action=$1
    if [ ! -f "$root/.novc/sds-haskell/cache/config" ]; then
        printf '%s\n' 'repository hackage.haskell.org' '  url: https://hackage.haskell.org/' '  secure: True' 'remote-repo-cache: /cache/packages' 'store-dir: /cache/store' 'logs-dir: /cache/logs' > "$root/.novc/sds-haskell/cache/config"
    fi
    exec env -u DOCKER_HOST -u DOCKER_CONTEXT -u DOCKER_TLS -u DOCKER_TLS_VERIFY -u DOCKER_CERT_PATH \
      docker --host=unix:///var/run/docker.sock run --rm --network=host --user "$(id -u):$(id -g)" \
      --mount "type=bind,src=$root,dst=/work,readonly" \
      --mount "type=bind,src=$root/.novc/sds-haskell/cache,dst=/cache" \
      --mount "type=bind,src=$root/.novc/sds-haskell/build,dst=/build" \
      --mount type=bind,src=/etc/ssl/certs/ca-certificates.crt,dst=/run/cloud-ca.pem,readonly \
      -e SSL_CERT_FILE=/run/cloud-ca.pem -e CURL_CA_BUNDLE=/run/cloud-ca.pem -w /work/haskell \
      "$image" sh -c 'if [ "$1" = deps ]; then cabal --config-file=/cache/config update --builddir=/build && cabal --config-file=/cache/config build --builddir=/build --only-dependencies all; else cabal --config-file=/cache/config build --builddir=/build all; fi' sh "$action"
fi
exec env -u DOCKER_HOST -u DOCKER_CONTEXT -u DOCKER_TLS -u DOCKER_TLS_VERIFY -u DOCKER_CERT_PATH \
  docker --host=unix:///var/run/docker.sock run --rm -i --network=none --user "$(id -u):$(id -g)" \
  --mount "type=bind,src=$root,dst=/work,readonly" \
  --mount "type=bind,src=$root/.novc/sds-haskell/cache,dst=/cache,readonly" \
  --mount "type=bind,src=$root/.novc/sds-haskell/build,dst=/build,readonly" \
  -w /work "$image" /build/build/x86_64-linux/ghc-9.6.7/mam-sds-0.1.0.0/x/sds-haskell-cli/build/sds-haskell-cli/sds-haskell-cli "$@"
