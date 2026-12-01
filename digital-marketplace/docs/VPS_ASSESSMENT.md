# VPS read-only assessment — status: NOT YET RUN (no authorised access from this environment)
This environment has no SSH key, no VPS address and no attached owner computer, so the script could not be executed on the Hostinger VPS. **No VPS data is claimed anywhere in this repository.** Nothing was modified there.
## The one command for the owner (run from the computer that holds the repository checkout; nothing is written on the VPS)
```
ssh <user>@<vps-address> 'APP_HINTS="trading bagmitra" AMW_HOST=staging.<your-domain> bash -s' < digital-marketplace/scripts/vps_readonly_assessment.sh > amw_vps_assessment.txt
```
Use `root` or a user in the `docker` group so the Docker sections work. If the existing apps are not recognisable by the words `trading`/`bagmitra` in their container/service/process names, change `APP_HINTS` (space-separated). `BACKUP_DIR=/path` can be added if backups will live somewhere other than `/var/backups`.
What the script guarantees (tested): no writes, no sudo, no restarts, no installs, no network calls; never prints environment variables, process arguments, container environments or secret files; reverse-proxy files are reduced to `listen`/`server_name`/`location`/`proxy_pass` lines. Send the text file back (it contains no secrets). Output sections: CPU · memory/swap (with OOM kill count) · disk/inodes/backup directory · Docker (containers, current CPU/RAM per container, networks, disk use, existing compose projects) · other applications (listening ports, services, top memory by name) · **5b the named apps' CPU/RAM today** · **5c who owns ports 80/443 and whether nginx/certbot/caddy are on the host** · reverse-proxy routing lines · requirement estimate and a verdict.
## What the answer will be judged against (fixed rules — security controls are never reduced to fit)
| Requirement (measured by me) | Value | Rule |
|---|---|---|
| ClamAV steady state | ≈ 1.0 GiB (1,086,132,224 B) | included in the total below |
| ClamAV peak (first start incl. signature download + test) | **1.55 GiB** (1,666,244,608 B; limit 3 GiB) | must fit **at the same time as the rest of the stack** |
| Rest of staging stack at idle | api ≈ 105–160 MiB, web ≈ 50 MiB, db ≈ 40–67 MiB, redis ≈ 4 MiB, nginx ≈ 5 MiB (≈ 0.25–0.3 GiB) | |
| **Staging total need** | ≈ 1.4 GiB typical, **≈ 2.2 GiB at ClamAV peak** | `MemAvailable` ≥ **2200 MiB** *measured while AMW Trading and BagMitra are in their busiest period*, otherwise staging is **not feasible on this VPS as is** |
| Disk | images ≈ 1.5–2.6 GiB, volumes small at staging scale, encrypted backups | ≥ 10 GiB free |
| Ports | loopback 18081 (and 18080 later for production) | must be free |
| Docker | engine + compose plugin | must exist (installing Docker is a change to the VPS: needs its own approval) |
| Reverse proxy | one new `server` block proxying a hostname to 127.0.0.1:18081 | compatible with host nginx/Caddy/Traefik; if ports 80/443 are owned by a **container** proxy, the block is added to that proxy's config instead |
If the verdict is "not enough RAM": options that keep every control — a larger VPS plan, or a separate small host only for ClamAV (`AMW_CLAMD_HOST=<private address>`; clamd has no authentication, so private network/VPN only). Disabling or skipping scanning is not offered.
## Existing applications
Resource needs of AMW Trading and BagMitra are **unknown to me** (no data in the repository, no access). Section 5b records what they use at the moment of the run; for peaks, run the command again during their busiest period (the script is a single read-only sample).
