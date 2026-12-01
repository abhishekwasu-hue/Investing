#!/usr/bin/env bash
# Create the staging basic-auth file (bcrypt-free apr1 hash via openssl; no extra packages). Usage (from deploy/): ../scripts/staging_make_htpasswd.sh <user>
# The password is read from the terminal (or STAGING_PASSWORD); the file is git-ignored and chmod 600.
set -euo pipefail
user="${1:?usage: staging_make_htpasswd.sh <user>}"
pw="${STAGING_PASSWORD:-}"; if [ -z "$pw" ]; then read -r -s -p "Password for $user: " pw; echo; fi
mkdir -p staging; umask 077
printf '%s:%s\n' "$user" "$(openssl passwd -apr1 "$pw")" > staging/htpasswd
chmod 600 staging/htpasswd; echo "wrote deploy/staging/htpasswd for $user"
