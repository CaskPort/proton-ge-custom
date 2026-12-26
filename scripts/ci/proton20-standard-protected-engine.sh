#!/usr/bin/env bash
# Upgrade only known obsolete Docker on a disposable GitHub-hosted runner,
# using the signed official stable apt repository and pinned current version.
# Never alter daemon security configuration or use an override profile.
set -euo pipefail
receipt="${1:?receipt}"
[[ "${GITHUB_REPOSITORY:-}" == CaskPort/proton-ge-custom &&
   "${GITHUB_REF_NAME:-}" == dot/diag-proton20-standard-socket-fixed &&
   "${GITHUB_EVENT_NAME:-}" == push && "${GITHUB_RUN_ATTEMPT:-}" == 1 &&
   "${RUNNER_ENVIRONMENT:-}" == github-hosted ]]
source /etc/os-release
[[ "$ID" == ubuntu && "$VERSION_ID" == 26.04 && "$VERSION_CODENAME" == resolute &&
   "$(dpkg --print-architecture)" == amd64 ]]
before="$(docker version --format '{{.Server.Version}}')"
printf 'DOCKER_SERVER_BEFORE %s\n' "$before" | tee "$receipt"
[[ "$before" == 29.4.2 || "$before" == 29.10.2 ]] || { echo "Unexpected runner engine version; no installation" | tee -a "$receipt"; exit 1; }
if [[ "$before" == 29.4.2 ]]; then
    active="$(docker ps -q)"
    [[ -z "$active" ]] || { echo "Active containers; no installation" | tee -a "$receipt"; exit 1; }
    [[ "$(dpkg-query -W -f='${db:Status-Status}\n' docker-ce docker-ce-cli)" == $'installed\ninstalled' ]]
    # The exact published stable packages and version; apt authenticates
    # repository metadata and package hashes from the official signed source.
    target='5:29.10.2-1~ubuntu.26.04~resolute'
    keyring=/etc/apt/keyrings/proton18-docker-official.asc
    repo=/etc/apt/sources.list.d/proton18-docker-official.list
    [[ ! -e "$keyring" && ! -e "$repo" ]]
    temp="$(mktemp -d)"
    clean() { sudo rm -f "$repo" "$keyring"; rm -rf "$temp"; }
    trap clean EXIT
    curl --proto '=https' --tlsv1.2 -fsSL --max-time 60 https://download.docker.com/linux/ubuntu/gpg -o "$temp/docker.asc"
    fingerprint="$(gpg --batch --show-keys --with-colons "$temp/docker.asc" | awk -F: '$1=="pub" {primary=1} $1=="fpr" && primary {print $10; primary=0}')"
    [[ "$fingerprint" == 9DC858229FC7DD38854AE2D88D81803C0EBFCD88 ]]
    sudo install -d -m 0755 /etc/apt/keyrings
    sudo install -m 0644 "$temp/docker.asc" "$keyring"
    printf 'deb [arch=amd64 signed-by=%s] https://download.docker.com/linux/ubuntu resolute stable\n' "$keyring" | sudo tee "$repo" >/dev/null
    apt_opts=(-o "Dir::Etc::sourcelist=$repo" -o Dir::Etc::sourceparts=-)
    sudo timeout --kill-after=15s 180s apt-get "${apt_opts[@]}" update
    for package in docker-ce docker-ce-cli; do
        apt-cache "${apt_opts[@]}" madison "$package" | awk -F'|' -v target="$target" '
          {gsub(/^[ \t]+|[ \t]+$/, "", $2)}
          $2==target && $3 ~ /https:\/\/download.docker.com\/linux\/ubuntu resolute\/stable amd64 Packages/ {found=1}
          END {exit !found}'
    done
    # No uninstall, unrelated upgrades, or held-package override.
    sudo apt-get "${apt_opts[@]}" -s --no-remove --only-upgrade --no-install-recommends install "docker-ce=$target" "docker-ce-cli=$target" > "$temp/plan"
    awk '$1=="Remv" {bad=1} $1=="Inst" && $2 !~ /^(docker-ce|docker-ce-cli|docker-ce-rootless-extras|containerd.io)$/ {bad=1} END{exit bad}' "$temp/plan"
    sudo timeout --kill-after=15s 300s apt-get "${apt_opts[@]}" -y --no-remove --only-upgrade --no-install-recommends install "docker-ce=$target" "docker-ce-cli=$target"
    sudo timeout --kill-after=5s 60s systemctl restart docker.service
fi
after="$(docker version --format '{{.Server.Version}}')"
client="$(docker version --format '{{.Client.Version}}')"
printf 'DOCKER_SERVER_AFTER %s\nDOCKER_CLIENT_AFTER %s\n' "$after" "$client" | tee -a "$receipt"
[[ "$after" == 29.10.2 && "$client" == 29.10.2 ]]
# Inspect default engine security; actual container checks independently verify enforcement.
docker info --format '{{json .SecurityOptions}}' > "$receipt.options"
python3 - "$receipt.options" <<'PY' | tee -a "$receipt"
import json,sys
options=json.load(open(sys.argv[1]))
# Docker 29.10.2 reports the explicit default profile in SecurityOptions.
# Accept only the default label(s); the ordinary witness independently
# checks docker-default enforcement and seccomp mode in the container.
def default_apparmor(values):
    matches=[x for x in values if x == "name=apparmor" or x.startswith("name=apparmor,")]
    return len(matches)==1 and matches[0] in ("name=apparmor", "name=apparmor,profile=default")
assert default_apparmor(["name=apparmor"])
assert default_apparmor(["name=apparmor,profile=default", "name=seccomp,profile=builtin"])
assert not default_apparmor(["name=apparmor,profile=unconfined"])
assert not default_apparmor(["name=apparmor", "name=apparmor,profile=unconfined"])
assert not default_apparmor(["name=seccomp,profile=builtin"])
assert default_apparmor(options), options
assert any("name=seccomp,profile=builtin"==x for x in options), options
print("DOCKER_ENGINE_DEFAULT_SECURITY apparmor=yes seccomp=builtin")
PY
