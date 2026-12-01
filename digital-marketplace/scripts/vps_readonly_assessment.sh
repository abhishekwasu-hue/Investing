#!/usr/bin/env bash
# AMW Marketplace — consolidated READ-ONLY VPS assessment. Run ONLY after the owner has authorised VPS access (nothing is deployed by this script).
#   ssh <vps> 'bash -s' < scripts/vps_readonly_assessment.sh > amw_vps_assessment.txt        (or run it on the VPS)
# Guarantees: no writes (stdout only), no sudo, no service restarts, no package installs, no config changes, no network calls.
# It never prints environment variables, process command lines (they can contain secrets), container env/inspect output, file contents of
# secrets/keys, or whole config files: reverse-proxy files are reduced to routing directives (listen/server_name/location/proxy_pass/upstream).
# Optional inputs (environment): AMW_HOST=staging.example.com  AMW_PORTS="18080 18081"  BACKUP_DIR=/var/backups  EXTRA_APP_DIRS="/path/one /path/two"
#   APP_HINTS="trading bagmitra"  (case-insensitive words found in container, service or process NAMES; used to attribute resource use to your existing apps)
set -u
LC_ALL=C
PORTS="${AMW_PORTS:-18080 18081}"; HOST="${AMW_HOST:-}"; BK="${BACKUP_DIR:-/var/backups}"; HINTS="${APP_HINTS:-trading bagmitra}"
# Listening TCP sockets as "address:port" lines. Prefers ss; falls back to /proc/net/tcp{,6} (state 0A = LISTEN) so a missing tool can never look like "no ports".
listen_ports() {
  if have ss; then ss -ltnH 2>/dev/null | awk '{print $4}'; return; fi
  for f in /proc/net/tcp /proc/net/tcp6; do
    [ -r "$f" ] && awk 'function h2d(x,  i,c,v,d){v=0;x=toupper(x);for(i=1;i<=length(x);i++){c=substr(x,i,1);d=index("0123456789ABCDEF",c)-1;v=v*16+d}return v}
      function ip(x){ if (length(x)==8) return h2d(substr(x,7,2)) "." h2d(substr(x,5,2)) "." h2d(substr(x,3,2)) "." h2d(substr(x,1,2)); return (x=="00000000000000000000000000000000") ? "[::]" : (x=="00000000000000000000000001000000" ? "[::1]" : "[v6]") }
      NR>1 && $4=="0A"{split($2,a,":"); printf "%s:%d\n", ip(a[1]), h2d(a[2])}' "$f" 2>/dev/null
  done
}
hr() { printf '\n==== %s ====\n' "$1"; }
have() { command -v "$1" >/dev/null 2>&1; }
WARN=0; FAIL=0; note() { printf '[%s] %s\n' "$1" "$2"; case $1 in WARN) WARN=$((WARN+1));; FAIL) FAIL=$((FAIL+1));; esac; }

hr "0. Identity of this report"
echo "generated: $(date -u +%FT%TZ)  host: $(hostname 2>/dev/null)  kernel: $(uname -sr)  user: $(id -un) (uid $(id -u))"
[ "$(id -u)" = 0 ] || echo "note: not root — some sections (other users' processes, docker socket, /etc/nginx) may be incomplete; this is expected and safe."

hr "1. CPU"
echo "vCPUs: $(nproc 2>/dev/null)"; lscpu 2>/dev/null | grep -E "Model name|^CPU\(s\)|Thread|MHz" | head -4
echo "load average (1/5/15 min): $(cut -d' ' -f1-3 /proc/loadavg)"
CPUS=$(nproc 2>/dev/null || echo 1); L1=$(cut -d' ' -f1 /proc/loadavg)
awk -v l="$L1" -v c="$CPUS" 'BEGIN{ if (l/c > 0.7) exit 1 }' || note WARN "1-minute load ($L1) is above 70% of the CPU count ($CPUS): the VPS is already busy"

hr "2. Memory and swap"
free -m 2>/dev/null
MEM_TOTAL=$(awk '/MemTotal/{print int($2/1024)}' /proc/meminfo); MEM_AVAIL=$(awk '/MemAvailable/{print int($2/1024)}' /proc/meminfo)
SW_TOTAL=$(awk '/SwapTotal/{print int($2/1024)}' /proc/meminfo); SW_FREE=$(awk '/SwapFree/{print int($2/1024)}' /proc/meminfo)
echo "RAM total ${MEM_TOTAL} MiB, available ${MEM_AVAIL} MiB; swap total ${SW_TOTAL} MiB, used $((SW_TOTAL-SW_FREE)) MiB"
[ "$SW_TOTAL" -gt 0 ] && [ $((SW_TOTAL-SW_FREE)) -gt $((SW_TOTAL/4)) ] && note WARN "swap is more than 25% used: the machine is already under memory pressure"
echo "OOM kills since boot (kernel log, if readable): $( (dmesg 2>/dev/null || journalctl -k --no-pager 2>/dev/null) | grep -ci 'out of memory\|oom-kill' )"

hr "3. Disk and backup capacity"
df -hT -x tmpfs -x devtmpfs -x squashfs -x overlay 2>/dev/null
echo "-- inodes"; df -ih / 2>/dev/null | tail -1
ROOT_AVAIL_MB=$(df -Pm / | awk 'NR==2{print $4}'); echo "free space on / : ${ROOT_AVAIL_MB} MiB"
if [ -d "$BK" ]; then echo "backup directory $BK: $(df -Pm "$BK" | awk 'NR==2{print $4}') MiB free (filesystem $(df -P "$BK" | awk 'NR==2{print $1}'))"; else echo "backup directory $BK does not exist (nothing created); free space on / would be used"; fi
echo "backups should live OFF this VPS as well (see docs/PRODUCTION_DEPLOYMENT.md); local free space only buffers them."
[ "$ROOT_AVAIL_MB" -lt 10240 ] && note WARN "less than 10 GiB free on /: images (~1.5 GiB), the database, uploaded files and encrypted backups need room"

hr "4. Docker"
if have docker; then
  echo "docker: $(docker --version 2>&1)"; echo "compose: $(docker compose version 2>&1 | head -1)"
  if docker info >/dev/null 2>&1; then
    echo "-- running containers (name, image, status, ports — no environment, no inspect)"
    docker ps --format 'table {{.Names}}\t{{.Image}}\t{{.Status}}\t{{.Ports}}' 2>&1
    echo "-- stopped/other containers: $(docker ps -a --filter status=exited -q 2>/dev/null | wc -l) exited"
    echo "-- current resource use of EXISTING containers (one sample, so AMW sizing can be compared)"
    docker stats --no-stream --format 'table {{.Name}}\t{{.CPUPerc}}\t{{.MemUsage}}\t{{.MemPerc}}' 2>&1
    echo "-- networks"; docker network ls --format '{{.Name}}\t{{.Driver}}' 2>&1
    echo "-- docker disk usage"; docker system df 2>&1
    echo "-- compose projects already present: $(docker compose ls 2>/dev/null | tail -n +2 | awk '{print $1}' | tr '\n' ' ')"
    docker ps -a --format '{{.Names}}' 2>/dev/null | grep -qiE 'amw-marketplace|amw-staging' && note WARN "an amw-marketplace/amw-staging container already exists: do not reuse project names blindly"
  else note WARN "docker is installed but this user cannot reach the daemon (run as root or a docker-group member for this section)"; fi
else note WARN "docker is NOT installed: the stack needs Docker Engine + the compose plugin (see docs/PRODUCTION_DEPLOYMENT.md §0)"; fi

hr "5. Other applications on this host (names only — AMW Trading, BagMitra, ...)"
echo "-- listening TCP ports (address:port and process name; no command lines)"
if have ss; then (ss -ltnpH 2>/dev/null || ss -ltnH 2>/dev/null) | awk '{printf "%-28s %s\n",$4,$NF}' | sort -u; else echo "(ss not installed; reading /proc/net/tcp — process names unavailable)"; listen_ports | sort -u; fi
echo "-- systemd services running (names only)"
have systemctl && systemctl list-units --type=service --state=running --no-legend --no-pager 2>/dev/null | awk '{print $1}' | grep -viE '^(systemd|dbus|getty|serial|user@|cron|rsyslog|ssh|networkd|resolved|udev|polkit|unattended|snapd|multipathd|ModemManager|packagekit)' | head -40
echo "-- top memory consumers (command NAME only, never arguments)"
ps -eo comm,rss --sort=-rss 2>/dev/null | head -8 | awk 'NR==1{print "NAME  RSS_MiB"; next}{printf "%s  %d\n",$1,$2/1024}'
for p in $PORTS; do
  if [ -z "$(listen_ports)" ]; then echo "port $p: cannot determine (no ss and /proc/net/tcp unreadable) — check manually"
  elif listen_ports | grep -qE "[:.]$p$"; then note FAIL "port $p is already in use — choose another AMW_HTTP_PORT"; else echo "port $p is free (loopback publish target for the marketplace)"; fi
done
for d in ${EXTRA_APP_DIRS:-}; do [ -d "$d" ] && echo "app dir $d exists: $(du -sh "$d" 2>/dev/null | cut -f1) (read only)"; done

hr "5b. Existing applications attributed by name (APP_HINTS: ${HINTS}) — CPU/RAM they use today"
for h in $HINTS; do
  echo "-- '$h'"
  if have docker && docker info >/dev/null 2>&1; then
    docker stats --no-stream --format '{{.Name}}|{{.CPUPerc}}|{{.MemUsage}}' 2>/dev/null | grep -i "$h" | awk -F'|' '{printf "   container %-34s cpu %-8s mem %s\n",$1,$2,$3}'
  fi
  have systemctl && systemctl list-units --type=service --state=running --no-legend --no-pager 2>/dev/null | awk '{print $1}' | grep -i "$h" | sed 's/^/   service   /'
  ps -eo comm,pcpu,rss 2>/dev/null | awk -v h="$h" 'BEGIN{IGNORECASE=1} tolower($1) ~ tolower(h) {n++; c+=$2; m+=$3} END{ if (n) printf "   processes matching name: %d, cpu %.1f%%, rss %d MiB\n", n, c, m/1024 }'
  have crontab && echo "   (cron/timer schedules are not read: they may start jobs that spike CPU/RAM at fixed times — ask the app owner or check 'systemctl list-timers' as that user)"
done
echo "-- apps that cannot be matched by name appear in sections 4 (containers), 5 (ports/services/top memory); send those lines back if the hints did not match."

hr "5c. Who owns ports 80/443 (reverse-proxy compatibility)"
for p in 80 443; do
  owner=$( (ss -ltnpH 2>/dev/null | awk -v p=":$p" '$4 ~ p"$" {print $NF}' | sort -u | tr '\n' ' ') ); 
  if [ -z "$owner" ] && ! have ss; then owner=$(listen_ports | grep -E "[:.]$p$" | sort -u | tr '\n' ' '); fi
  echo "port $p: ${owner:-nobody listening (or not visible without root)}"
done
if have docker && docker info >/dev/null 2>&1; then echo "containers publishing 80/443:"; docker ps --format '{{.Names}} {{.Ports}}' 2>/dev/null | grep -E '(:|->)(80|443)(/|->| )' | sed 's/^/   /'; fi
echo "host nginx: $(have nginx && echo present || echo absent); certbot: $(have certbot && echo present || echo absent); caddy: $(have caddy && echo present || echo absent)"
echo "compatibility: the marketplace needs only ONE new server block that proxies a hostname to 127.0.0.1:<AMW_HTTP_PORT>; it publishes nothing on 80/443 and never edits existing blocks (deploy/host-nginx-amw.conf.example)."

hr "6. Reverse proxy (routing directives only)"
for NG in /etc/nginx/nginx.conf /etc/nginx/conf.d /etc/nginx/sites-enabled; do [ -e "$NG" ] && echo "found $NG"; done
if have nginx; then echo "nginx: $(nginx -v 2>&1)"; fi
if [ -d /etc/nginx ]; then
  grep -rhsE '^\s*(listen|server_name|upstream|proxy_pass|location\s)' /etc/nginx/conf.d /etc/nginx/sites-enabled 2>/dev/null | sed 's/^\s*//' | sort | uniq -c | sort -rn | head -40
  [ -n "$HOST" ] && { grep -rlsE "server_name[^;]*\b$HOST\b" /etc/nginx/conf.d /etc/nginx/sites-enabled 2>/dev/null | sed 's/^/ALREADY CONFIGURED for '"$HOST"': /' | { grep . && note WARN "host $HOST already has a server block"; } ; }
  if [ -d /etc/letsencrypt/live ]; then echo "certificates (names only):"; ls /etc/letsencrypt/live 2>/dev/null | grep -v README; fi
fi
have caddy && echo "caddy present"; have apache2 && echo "apache2 present"; have traefik && echo "traefik present"
echo "firewall: $( (have ufw && ufw status 2>/dev/null | head -1) || (have firewall-cmd && firewall-cmd --state 2>/dev/null) || echo 'no ufw/firewalld command found or not readable')"

hr "7. Estimated requirements of the AMW marketplace (measured on the sandbox, see docs/FINAL_SECURITY_AUDIT.md and PERFORMANCE_REPORT.md)"
cat <<'TXT'
Idle resident memory (staging stack, measured): api 80-105 MiB, web 40-75 MiB, nginx 5 MiB, postgres 40 MiB, redis 4 MiB  => about 0.2 GiB without ClamAV.
ClamAV (clamd): about 1.06 GiB resident in steady state. The daily signature update (freshclam downloads, then loads the new database once more to test it) peaked at 1.55 GiB in total (measured in CI, cgroup memory.peak); the compose limit is 3 GiB (vendor minimum). Reloads of clamd itself stay at ~1.06 GiB with ConcurrentDatabaseReload=no (default would peak ~2.0 GiB).
Under load (100 simulated users, zero think time): api 110-140 MiB per process tree, Next.js 160-330 MiB, PostgreSQL connections up to 77.
Container limits in the compose files: api 768m, web 512m, db 1g, redis 192m, nginx 64m, clamav 3g  => 5.5 GiB ceiling; about 1.4 GiB typical, about 2.2 GiB while ClamAV updates its signatures.
Disk: images ~1.5 GiB; database and files grow with the catalogue; keep >= 10 GiB free plus room for encrypted backups.
TXT
NEED_MIN=1600; NEED_PEAK=2200; NEED_NOSCAN=450
echo "-- verdict against THIS host (advisory; headroom for the existing applications is not included)"
if [ "$MEM_AVAIL" -ge $((NEED_PEAK*3/2)) ]; then echo "[OK] available RAM ${MEM_AVAIL} MiB covers the signature-update peak (~${NEED_PEAK} MiB) with headroom for the existing applications"
elif [ "$MEM_AVAIL" -ge "$NEED_PEAK" ]; then note WARN "available RAM ${MEM_AVAIL} MiB covers the signature-update peak (~${NEED_PEAK} MiB) but with little headroom"
elif [ "$MEM_AVAIL" -ge "$NEED_MIN" ]; then note WARN "available RAM ${MEM_AVAIL} MiB covers the steady-state need (${NEED_MIN} MiB) but NOT the daily signature-update peak (~${NEED_PEAK} MiB): ClamAV could be OOM-killed during an update; use a larger plan or a separate scanner host"
elif [ "$MEM_AVAIL" -ge "$NEED_NOSCAN" ]; then note FAIL "available RAM ${MEM_AVAIL} MiB is enough for the marketplace WITHOUT ClamAV only; mandatory scanning (AMW_REQUIRE_CLEAN_SCAN=true) needs ~1.1 GiB more — use an external scanner host or upgrade"
else note FAIL "available RAM ${MEM_AVAIL} MiB is too small for the marketplace stack"; fi

hr "8. Summary"
echo "warnings: $WARN   blocking findings: $FAIL"
echo "This script changed nothing. Send this text (it contains no secrets) back for the staging go/no-go decision."
[ "$FAIL" -eq 0 ]
