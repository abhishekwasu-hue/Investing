#!/usr/bin/env bash
# Security gate for the runtime images. Usage: image_security_gate.sh <api-image> <web-image> <outdir> [extra-image ...]
# Extra images (nginx, postgres, redis, clamav) get the same vulnerability gate and SBOM; the package-manager hygiene check applies to api/web only.
# Fails (exit 1) on ANY fixable HIGH/CRITICAL vulnerability. Findings with no upstream fix are not hidden: they are written to
# <outdir>/unfixed_high_critical_<name>.txt for the report. Also writes a CycloneDX SBOM per image and asserts that package managers are absent.
set -euo pipefail
API=$1; WEB=$2; OUT=${3:-image-security}; shift 3 || shift $#; EXTRA=("$@"); mkdir -p "$OUT"
TRIVY=${TRIVY_CMD:-docker run --rm -v /var/run/docker.sock:/var/run/docker.sock -v trivycache:/root/.cache aquasec/trivy:0.58.1}
rc=0
pairs=("api:$API" "web:$WEB"); for e in "${EXTRA[@]:-}"; do [ -n "$e" ] && pairs+=("$(echo "$e" | sed -E 's#^amw-([a-z]+).*#\1#'):$e"); done
for pair in "${pairs[@]}"; do
  n=${pair%%:*}; img=${pair#*:}
  echo "=== $n ($img)"
  $TRIVY image --quiet --format cyclonedx "$img" > "$OUT/amw-$n.cdx.json"
  $TRIVY image --quiet --scanners vuln --severity HIGH,CRITICAL --format json "$img" > "$OUT/full_$n.json"
  python3 - "$n" "$OUT" <<'PY' || rc=1
import json, sys
n, out = sys.argv[1:3]
d = json.load(open(f"{out}/full_{n}.json"))
fixable, unfixed = [], []
for r in d.get("Results", []):
    for v in r.get("Vulnerabilities") or []:
        row = f'{v["PkgName"]} {v["InstalledVersion"]} {v["VulnerabilityID"]} {v["Severity"]} status={v.get("Status")} fixed={v.get("FixedVersion") or "-"}'
        (fixable if v.get("FixedVersion") else unfixed).append(row)
open(f"{out}/unfixed_high_critical_{n}.txt", "w").write("\n".join(sorted(unfixed)) + "\n")
print(f"{n}: fixable HIGH/CRITICAL = {len(fixable)}; no-upstream-fix HIGH/CRITICAL (documented, not gated) = {len(unfixed)}")
for r in fixable: print("  FIXABLE:", r)
sys.exit(1 if fixable else 0)
PY
  :
done
echo "=== runtime hygiene: no package managers in the runtime images"
docker run --rm --entrypoint sh "$API" -c '! command -v pip && ! command -v pip3 && ! python -m pip --version >/dev/null 2>&1 && ! ls /usr/local/lib/python3*/site-packages | grep -qiE "^(pip|setuptools|wheel)"' || { echo "FAIL: pip/setuptools present in api image"; rc=1; }
docker run --rm --entrypoint sh "$WEB" -c '! command -v npm && ! command -v npx && ! command -v yarn && ! command -v corepack && [ ! -d /usr/local/lib/node_modules ]' || { echo "FAIL: npm/yarn/corepack present in web image"; rc=1; }
[ $rc -eq 0 ] && echo "IMAGE SECURITY GATE PASSED" || echo "IMAGE SECURITY GATE FAILED"
exit $rc
