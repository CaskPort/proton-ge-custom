#!/usr/bin/env bash
# Diagnostic runner only: target the exact run-owned name, never global cleanup.
set -euo pipefail
name="${1:?container name}"
[[ "$name" =~ ^proton18-diag-[0-9]+-1$ ]]
query() {
    timeout --kill-after=5s 20s docker ps -a --filter "name=^/${name}$" --format '{{.ID}}'
}
id="$(query)"
if [[ -n "$id" ]]; then
    [[ "$id" =~ ^[a-f0-9]{12,64}$ ]]
    owner="$(timeout --kill-after=5s 20s docker inspect --format '{{index .Config.Labels "io.caskport.proton18.run"}}' "$id")"
    [[ "$owner" == "$name" ]]
    # --rm can remove it during stopping; only an independent query proves absence.
    timeout --kill-after=5s 35s docker stop --time 10 "$id" || true
    id="$(query)"
    if [[ -n "$id" ]]; then
        [[ "$id" =~ ^[a-f0-9]{12,64}$ ]]
        owner="$(timeout --kill-after=5s 20s docker inspect --format '{{index .Config.Labels "io.caskport.proton18.run"}}' "$id")"
        [[ "$owner" == "$name" ]]
        timeout --kill-after=5s 25s docker rm -f "$id" || true
    fi
fi
id="$(query)"
[[ -z "$id" ]]
echo 'PROTON18_CONTAINER_QUIESCENT'
