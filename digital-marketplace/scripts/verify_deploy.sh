#!/usr/bin/env bash
# Post-deploy verification. Usage: PUBLIC_URL=https://shop.example.com ../scripts/verify_deploy.sh   (or LOCAL_URL=http://127.0.0.1:18080)
set -uo pipefail
URL="${PUBLIC_URL:-${LOCAL_URL:-http://127.0.0.1:18080}}"; fail=0
ok(){ echo "PASS  $1"; }; bad(){ echo "FAIL  $1"; fail=1; }
chk(){ local n="$1"; shift; if "$@" >/dev/null 2>&1; then ok "$n"; else bad "$n"; fi; }
chk "healthz returns ok"                       sh -c "curl -fs $URL/healthz | grep -q ok"
chk "storefront home renders"                   sh -c "curl -fs $URL/ | grep -qi 'AMW'"
chk "25 categories seeded"                      sh -c "[ \"\$(curl -fs $URL/api/categories | python3 -c 'import sys,json;print(len(json.load(sys.stdin)))')\" = 25 ]"
chk "API docs disabled in production"           sh -c "[ \"\$(curl -s -o /dev/null -w %{http_code} $URL/docs)\" != 200 ]"
chk "sandbox payment endpoint closed"           sh -c "[ \"\$(curl -s -o /dev/null -w %{http_code} -X POST $URL/api/payments/sandbox/x/success)\" = 404 ] || [ \"\$(curl -s -o /dev/null -w %{http_code} -X POST $URL/api/payments/sandbox/x/success)\" = 401 ]"
chk "CSP header present"                        sh -c "curl -sI $URL/ | grep -qi content-security-policy"
chk "nosniff header on API"                     sh -c "curl -sI $URL/api/categories | grep -qi 'x-content-type-options: nosniff'"
chk "admin API requires auth"                   sh -c "[ \"\$(curl -s -o /dev/null -w %{http_code} $URL/api/admin/overview)\" = 401 ]"
case "$URL" in https://*) chk "HSTS present (HTTPS)" sh -c "curl -sI $URL/ | grep -qi strict-transport-security";; esac
[ $fail = 0 ] && echo "ALL CHECKS PASSED" || { echo "SOME CHECKS FAILED"; exit 1; }
