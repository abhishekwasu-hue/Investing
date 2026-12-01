# Object storage setup (S3-compatible, private)
Source research: `research/STORAGE_PROVIDERS.md` (official pages, access date 2026-12-01; V/S/U marks inside). **No paid storage is activated or recommended for purchase here** — the owner decides. Today the default is local disk (`AMW_STORAGE_BACKEND=local`, private directory outside any web root, files mode 0600).
## What the software does (verified by tests)
| Property | Local disk | S3-compatible (`AMW_STORAGE_BACKEND=s3`) |
|---|---|---|
| Keys | server-generated random keys (`ab/abcdef…`), never user-supplied paths | same |
| Privacy | files outside web root, owner-only permissions | objects are private; delivery by **presigned URL** (302, lifetime ≤ 5 min, `attachment` disposition) after authorisation and download counting; covers/previews/shop images served through the API |
| Integrity | SHA-256 stored per file; downloads compared against it in tests | same (`test_s3_integration`: stored object hash = uploaded hash = downloaded hash) |
| Upload limits | extension allow-list, magic-byte check, size cap (`AMW_MAX_UPLOAD_BYTES`), scan before store | same |
| Versioning | each product version = separate file rows/objects; old versions kept until purged | same; provider-side bucket versioning is an additional safety net |
| Access isolation | entitlement checked per file; other users get 404; token bound to user | same |
| Outage | storage error on upload → HTTP 503, **no database row**, retry works after recovery (tested) | same (tested with an injected S3 failure) |
| Rescan | `read(key)` from storage → scanner → status update (tested against the object store) | same |
Not covered by tests: real provider behaviour (only moto in CI), multi-part uploads (not used; 200 MB cap is single PUT), lifecycle rules.
## Configure (environment only, no code change)
```
AMW_STORAGE_BACKEND=s3
AMW_S3_BUCKET=<private bucket name>
AMW_S3_ENDPOINT_URL=<empty for AWS; otherwise the provider's S3 endpoint>
AMW_S3_SSE=                      # set AES256 only if the provider accepts the header (AWS encrypts new objects by default; some S3-compatible stores reject it)
AWS_ACCESS_KEY_ID=…  AWS_SECRET_ACCESS_KEY=…  AWS_DEFAULT_REGION=…
```
Create the bucket **private** (AWS: keep Block Public Access on). Use a key pair limited to that bucket (list/get/put/delete). Do not put keys in git; they live in `deploy/.env.production` (chmod 600).
## Provider facts gathered (neutral; confirm before deciding)
| | AWS S3 (Mumbai/Singapore) | Cloudflare R2 | Backblaze B2 | Wasabi | DO Spaces | Hetzner |
|---|---|---|---|---|---|---|
| Storage | $0.025/GB-mo (S: price list) | $0.015/GB-mo (V) | $6.95/TB-mo (V) | $7.99/TB-mo, 1 TB minimum (V) | $5 base incl. 250 GiB (V) | €6.49 base incl. 1 TB (V) |
| Egress | 100 GB/mo free then ≈ $0.11–0.12/GB | free | free to 3× stored, then $0.01/GB | free within policy | 1 TiB incl. | 1 TB incl. |
| Presigned URLs | ✔ | ✔ (S3 domain only) | ✔ | ? | ? | ? |
| India/Asia region | Mumbai, Hyderabad, Singapore | none (hint only) | none | Singapore | Bangalore, Singapore | EU only |
Illustration for 10 GB stored and 50 GB/month downloaded (requests excluded; arithmetic in the research file): AWS ≈ $0.25 within the free egress allowance; R2 ≈ $0; B2 ≈ $0.20; DO $5; Hetzner €6.49; Wasabi $7.99. These are inputs for a decision, not a recommendation. Unverified items (marked ? / U in the research file) must be confirmed on the vendor's page or with a test bucket.
## Self-hosting
MinIO community edition: repository archived 2026-04-25, source-only, no prebuilt images (S, vendor announcement) — **do not plan on it**. SeaweedFS (Apache-2.0, current release 4.56 on 2026-11-30, S) supports presigned URLs and SSE; Garage supports presigned URLs but only SSE-C and no versioning. Self-hosting on the shared VPS adds disk and operations load; the current need (9 MB of files) is far below any provider's minimums, so local disk with backups is adequate for staging and the first launch.
## Backup and restoration
- Local disk: `scripts/prod_backup.sh` archives the private-files volume with checksums (optionally encrypted — see FINAL_SECURITY_AUDIT.md); restore with `prod_restore.sh` (CI-verified for the database; the file archive restore command is printed and rehearsed in staging).
- S3: rely on the provider (bucket versioning + cross-region/second-bucket replication or periodic `aws s3 sync` to a separate account). The database holds the SHA-256 of every file, so a restored object can be verified (`python -m app.cli scan-pending` re-reads and rescans objects).
