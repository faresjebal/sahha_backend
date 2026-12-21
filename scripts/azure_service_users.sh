#!/bin/bash
# One-time identity setup. No homes, service starts, secrets or sudo grants.
set -euo pipefail

if [[ $(uname -s) != Linux || $(id -u) != 0 || $(hostname -s) != sahha-demo-vm ]]; then
    echo 'STOP: run with sudo on sahha-demo-vm only.' >&2
    exit 1
fi

services=(auth organisation patient scheduling clinical communication notification file audit gateway discovery config)

# Check every name before creating anything. Never alter an existing account.
for service in "${services[@]}"; do
    account="sahha-$service"
    if getent passwd "$account" >/dev/null || getent group "$account" >/dev/null; then
        echo "STOP: account or group $account already exists; inspect before continuing." >&2
        exit 1
    fi
done

for service in "${services[@]}"; do
    account="sahha-$service"
    useradd --system --user-group --no-create-home --home-dir /nonexistent --shell /usr/sbin/nologin "$account"
    printf 'Created %s\n' "$account"
done

echo 'PASS: twelve service accounts created; review identities and password-lock status next.'
