# ClamAV verification (research date 2026-12-01)

Legend: V = page fetched; S = search snippet only; U = unavailable (fetch 404 / not found on page).
Note: V results came through a summarising fetch tool, so quotes are as returned by it, not raw page bytes. Anything not found is marked UNVERIFIED.

## 1. clamd INSTREAM protocol

| Fact | URL | Status | Finding |
|---|---|---|---|
| Command string | https://docs.clamav.net/manual/Usage/ClamdProtocol.html | V | `zINSTREAM\0` (NUL-terminated) or `nINSTREAM\n` (newline-terminated). Legacy un-prefixed form is rejected inside IDSESSION. Reply uses the same terminator style as the command. |
| Chunk framing | same | V | Each chunk = 4-byte unsigned length, network byte order (big endian), then that many data bytes. |
| Terminator | same | V | Zero-length chunk `00 00 00 00`. |
| Max size of a single chunk | same | UNVERIFIED | Not stated in what was fetched. Must stay under StreamMaxLength in total. |
| Reply OK | same | V | `stream: OK` |
| Reply infected | same | V | `stream: Eicar-Signature FOUND` (form `stream: <Name> FOUND`) |
| Limit exceeded | same | V (partly) | clamd replies with an `INSTREAM size limit exceeded` error. The exact full line (I recall `stream: INSTREAM size limit exceeded. ERROR`) is UNVERIFIED. Per clamd.conf.sample, clamd also closes the connection when the limit is exceeded. |
| Default StreamMaxLength | https://raw.githubusercontent.com/Cisco-Talos/clamav/main/etc/clamd.conf.sample | V | Default 100M. Comment: "Close the connection when the data size limit is exceeded. The value should match your MTA's limit for a maximum attachment size." |
| Other error replies (read timeout, etc.) | - | UNVERIFIED | Not fetched. Related timeouts from sample conf: ReadTimeout 120 s, CommandReadTimeout 30 s (V). |
| PING | ClamdProtocol.html | V | Replies `PONG`. |
| VERSION | same | V | Prints program + database version. Can be disabled with `EnableVersionCommand`; then replies `COMMAND UNAVAILABLE`. |
| Files over 2 GB | https://github.com/Cisco-Talos/clamav/issues/1274 | S | Issue title says ClamAV cannot scan files over 2 GB. Not relevant at 200 MB. Detail UNVERIFIED. |

## 2. Official Docker image

Source: https://docs.clamav.net/manual/Installing/Docker.html (V) and https://hub.docker.com/r/clamav/clamav (V, thin).

- Image: `clamav/clamav`. Tags: `<version>` (signatures preloaded), `<version>_base` (no signatures), `<MAJOR.MINOR>`, `stable`, `latest` (both = 1.5 at fetch time), `unstable` (main branch). Docs recommend using the feature-release tag (e.g. `1.5`) rather than a patch tag. Docker Hub page showed only `latest`, size about 152.7 MB.
- Signatures: plain image is preloaded. With the `_base` image and no mounted volume, "FreshClam [will] download the entire database set each time you start a new container." "freshclam will always run at least once during container startup if there is no virus database."
- During run: freshclam daemon runs by default in the same container (disable with `CLAMAV_NO_FRESHCLAMD=true`). `FRESHCLAM_CHECKS` = daily update frequency, default once per day. clamd "will occasionally check" for newer signatures in the mounted volume and reloads (SelfCheck default 600 s per sample conf). Multi-container setup: docs describe `docker exec <c> clamdscan --reload` after an update.
- Readiness: Docker "will on occasion send a ping to clamd on the default port" (built-in healthcheck; results via `docker inspect`). Exact healthcheck script/interval: UNVERIFIED. For own checks use `PING` -> `PONG` (and `VERSION`, if enabled).
- Port: clamd 3310 (publish `--publish 3310:3310`). Docs warn: "Extreme caution is to be taken when using clamd over TCP as there are no protections on that level." Milter 7357 (off by default).
- Env vars (V): `CLAMAV_NO_CLAMD` (false), `CLAMAV_NO_FRESHCLAMD` (false), `CLAMAV_NO_MILTERD` (true), `CLAMD_STARTUP_TIMEOUT` (default 1800 s), `FRESHCLAM_CHECKS` (once per day).
- Startup time: no typical duration documented. UNVERIFIED. Only the 1800 s timeout is documented. Startup with a first-time database download will be longer.
- Docker Hub page lacks ports/env/healthcheck info (V, nothing found there). The Docker README in the GitHub repo was not located (no separate fetch succeeded).

## 3. Memory / CPU

Source: Docker.html (V); https://docs.clamav.net/faq/faq-troubleshoot.html (V).

- Recommended RAM: minimum 3 GiB, preferred 4 GiB.
- "ClamAV uses upwards of 1.2 GiB of RAM simply to load the signature definitions"; reload can briefly need about 2.4 GiB (old + new DB in memory); freshclam database testing adds more.
- Lower-memory options: `ConcurrentDatabaseReload no` in clamd.conf (blocks scanning during reload), `TestDatabases no` in freshclam.conf (risk of keeping broken DB).
- Troubleshooting FAQ: "ClamAV requires a lot of memory in order to function properly"; containers may lack memory for clamd to reload after daily update.
- sample conf: `ConcurrentDatabaseReload` default yes (V), `MaxThreads` default 10 (V).
- CPU: no documented requirement found. UNVERIFIED.
- Docs say containers too small cause failed reloads: planning inference is that a ~4 GiB limit per clamd instance, plus headroom for scan buffers, is the documented basis. Per-scan memory for 200 MB files: UNVERIFIED.

## 4. Configuration for ~200 MB uploads

Source: clamd.conf.sample (V). Defaults and exact comments:

- `StreamMaxLength` default 100M. Total INSTREAM bytes accepted. Must be raised above 200M (e.g. to cover the app's max upload) or clamd rejects the stream.
- `MaxFileSize` default 100M. "Files larger than this limit won't be scanned. Affects the input file itself as well as files contained inside it." 0 disables. For 200 MB uploads raise above 200M. Otherwise the file is skipped (reported clean unless AlertExceedsMax is on; see 8). Note clamscan doc: files larger than max are "skipped and assumed clean" (V, Scanning.html).
- `MaxScanSize` default 400M. Total data scanned per input file, including extraction of archives. Needs to exceed expected unpacked size.
- `PCREMaxFileSize` 100M, `MaxEmbeddedPE` 40M (V): secondary limits; effect on 200 MB files UNVERIFIED beyond comments.
- Docker image: how to inject a custom clamd.conf (volume mount path / env var) not verified here. UNVERIFIED.
- Exact recommended values for 200 MB: not documented. The values above are only what must be exceeded, not official recommendations.

## 5. EICAR

- String (V, https://www.eicar.org/download-anti-malware-testfile/), 68 chars:
  `X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*`
- ClamAV detects it as `Eicar-Signature` (shown in the INSTREAM example reply `stream: Eicar-Signature FOUND`, V). The sigtool example in SignatureManagement.html uses `Win.Test.EICAR` (V), a different signature name.
- EICAR safe-testing guidance (V): non-viral; use a controlled/isolated lab; scanners may quarantine/block the file. Recommended test method: send the 68-byte string via INSTREAM to clamd (do not store it on a host with a resident AV). ClamAV-specific recommended method: UNVERIFIED (no docs.clamav.net EICAR FAQ found; faq-eicar.html returned 404, U).

## 6. freshclam rate limits / mirror policy

- https://docs.clamav.net/faq/faq-freshclam.html (V): 429 = rate limited ("downloading too fast or too much"). Shared hosting (AWS, Google Cloud, Oracle, Azure) "will most likely be rate limited"; try a different external IP. 403/503/1020 from Cloudflare can mean explicit block, end-of-life ClamAV version, or incorrect download method. "Use of Wget, Curl, or other command line tools that are scripted are explicitly denied." Use FreshClam or cvdupdate. "freshclam will refuse to check for updates more often than 6 times per day" when engine is outdated by more than 3 functionality levels.
- https://docs.clamav.net/appendix/CvdPrivateMirror.html (V): "At present we rate-limit CVD downloads by IP address." freshclam should not be rate-limited fetching CDIFF patches. Many clients each downloading their own copy wastes bandwidth. Private mirror options: cvdupdate, freshclam serving whole files, HTTP proxy. "Please do NOT use cvdupdate if you don't need to host a private database mirror."
- https://docs.clamav.net/faq/faq-troubleshoot.html (V): can check as often as 4 times per hour with `DNSDatabaseInfo current.cvd.clamav.net` and `DatabaseMirror database.clamav.net`.
- https://docs.clamav.net/manual/Usage/Configuration.html (V): cron example advice: avoid minute multiples of 10; use minute 3-57.
- Cool-down: web search (S) citing blog 2021 (https://blog.clamav.net/2021/): 0.103.2+ stores a retry-after timestamp in mirrors.dat after 429; a separate 24-hour cool-down for 403. Exact durations: UNVERIFIED (blog not fetched; mailing-list reports of 4 h to 24 h are unofficial).
- Running many instances: official guidance is the private mirror/shared volume. Many containers each starting from `_base` or an empty volume each download the full DB and risk 429. Docs: "Try not to download the entire database set or the larger ClamAV database images on a regular basis" (Docker.html, V). Mounting a shared/persistent signature volume is documented.

## 7. RELOAD / SELFCHECK

Source: ClamdProtocol.html (V).

- `RELOAD`: requests DB reload. Available only when `EnableReloadCommand` is on in clamd.conf; otherwise `COMMAND UNAVAILABLE`. Default of that option: UNVERIFIED.
- `SELFCHECK`: "checks whether the loaded databases are current." Requires `EnableSelfCheckCommand`; otherwise `COMMAND UNAVAILABLE`. Success reply text (I recall `RELOADING` for a needed reload): UNVERIFIED.
- Alternative: `SIGUSR2` reloads the database (Scanning.html, V); `clamdscan --reload` (Docker.html, V).
- `STATS` (V): format not stable; read until `END`. `IDSESSION` (V): multiple requests per socket, replies prefixed with request ID, may arrive out of order.

## 8. Archives and PDFs

Source: clamd.conf.sample (V) unless noted.

- `MaxRecursion` default 17 (max 100): nesting depth of archives.
- `MaxFiles` default 10000: files within an archive/document/container; 0 disables.
- `MaxScanSize` 400M, `MaxFileSize` 100M (apply to contained files too).
- `ScanArchive` default yes; `ScanPDF` default yes. When off, original file is still scanned without unpacking/decoding.
- Reporting on exceed: only if `AlertExceedsMax` is set (default no): files exceeding MaxFileSize, MaxScanSize, or MaxRecursion are flagged with a virus name starting `Heuristics.Limits.Exceeded`. With the option off, over-limit content is not flagged (scan is silently partial/skipped). Sub-variants (e.g. `Heuristics.Limits.Exceeded.MaxFiles`, MaxRecursion) added in 0.104.1; ZIP false MaxFiles alerts fixed in 1.5.1 (S, from search results, official release-note wording not fetched). The sample comment lists MaxFileSize, MaxScanSize, MaxRecursion explicitly; MaxFiles behaviour from the snippet only.
- Raising limits too far can cause serious problems (S, sample conf warning via search snippet).
- Encrypted archives / PDF-specific limits: UNVERIFIED (not covered).

## 10-line summary

1. INSTREAM: send `zINSTREAM\0` or `nINSTREAM\n`, then chunks of [4-byte big-endian length][data], end with `00 00 00 00`; replies `stream: OK` / `stream: <Name> FOUND` (V).
2. Default StreamMaxLength 100M; over-limit gives an `INSTREAM size limit exceeded` error and connection close; exact full error line UNVERIFIED.
3. For 200 MB uploads raise StreamMaxLength, MaxFileSize (default 100M) and MaxScanSize (default 400M) above the file/unpacked size; no official "recommended value" exists.
4. Docker: `clamav/clamav`, tags `<ver>`, `<ver>_base`, `<MAJOR.MINOR>`, stable/latest(=1.5), unstable; port 3310; freshclam daemon runs inside, `FRESHCLAM_CHECKS` default once per day; `CLAMD_STARTUP_TIMEOUT` default 1800 s.
5. Readiness: image pings clamd; use `PING` -> `PONG` (and `VERSION`). Typical startup duration UNVERIFIED.
6. Memory: min 3 GiB, preferred 4 GiB; about 1.2 GiB to load signatures, about 2.4 GiB peak on reload (`ConcurrentDatabaseReload no` trades blocking for memory). CPU requirements UNVERIFIED.
7. EICAR: `X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*`; ClamAV reports `Eicar-Signature`; test by streaming the 68 bytes, do not store it on hosts with resident AV.
8. freshclam: 429 = IP rate limit on CVD downloads (cloud IPs likely limited); cool-down stored after 429; scripted curl/wget denied; use a persistent shared volume or private mirror for many instances; exact cool-down times UNVERIFIED.
9. RELOAD and SELFCHECK exist but only if `EnableReloadCommand` / `EnableSelfCheckCommand` are enabled, else `COMMAND UNAVAILABLE`; also `SIGUSR2` and `clamdscan --reload`.
10. Archives: MaxRecursion 17, MaxFiles 10000; exceeding is flagged `Heuristics.Limits.Exceeded*` only when `AlertExceedsMax yes` (default no), so enable it to avoid silent partial scans.
