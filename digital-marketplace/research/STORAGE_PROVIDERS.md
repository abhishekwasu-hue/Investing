# STORAGE_PROVIDERS.md — Object storage options for a digital-product catalogue

Research date / access date for every entry: **2026-12-01**. Read-only research; no purchase recommendation.
Legend: **V** = verified on an official page fetched on the access date; **S** = stated by an official page but only via a secondary official path (e.g. AWS public price-list JSON, official docs of the same vendor) or derived by simple arithmetic from a V number; **U** = UNVERIFIED (page did not state it / could not be fetched / only third-party sources). Nothing marked U is used in the cost illustration as a fact.
Currency as published (USD or EUR). Taxes/VAT excluded unless stated. Prices change; re-check before any decision.

---

## 1. Amazon S3 (AWS)

| Item | Value | Status | Source |
|---|---|---|---|
| Pricing page | https://aws.amazon.com/s3/pricing/ (accessed 2026-12-01) | — | — |
| Storage, S3 Standard, Mumbai (ap-south-1) | $0.025/GB-month first 50 TB; $0.024 next 450 TB; $0.023 over 500 TB | S (AWS official price-list JSON `pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonS3/current/ap-south-1/index.json`, publicationDate 2026-11-29; the HTML pricing page itself did not render the Standard table) | price list |
| Storage, S3 Standard, Singapore (ap-southeast-1) | $0.025 / $0.024 / $0.023 (same tiers) | S (same JSON, ap-southeast-1) | price list |
| Requests | PUT/COPY/POST/LIST $0.005 per 1,000; GET and others $0.004 per 10,000 (= $0.0004 per 1,000) — same in Mumbai and Singapore | S (price list); GET $0.0004/1,000 also V on the pricing page (Object Lambda example) | price list |
| Egress to internet | Pricing page: "first 100GB per month" of data transfer out to the internet is free (V). Beyond that, Mumbai: $0.1093/GB first 10 TB, $0.085 next 40 TB, $0.082 next 100 TB, $0.080 above 150 TB. Singapore: $0.120/GB first 10 TB, then $0.085 / $0.082 / $0.080 | S (official `AWSDataTransfer` price-list JSON, ap-south-1 and ap-southeast-1; descriptions say "beyond the global free tier") | price list |
| Free tier | Pricing page: new customers get "up to $200 in AWS Free Tier credits"; free plan 6 months, credits usable 12 months (terms as of July 15, 2025) | V | pricing page |
| Minimum duration / size | None for S3 Standard on the pages read. (Other classes have minimums; not researched.) | U for completeness | — |
| Presigned URLs | Supported. Created locally by anyone with credentials; IAM user + SigV4 up to 7 days; console 1 min–12 h; role/STS credentials expire with the session; URL is a bearer token; usable multiple times until expiry | V (https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html) | docs |
| Private by default | "By default, new buckets, access points, and objects don't allow public access"; Block Public Access has four settings (BlockPublicAcls, IgnorePublicAcls, BlockPublicPolicy, RestrictPublicBuckets) | V (https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html) | docs |
| Server-side encryption | SSE-S3 (AES-256) applied to all new objects since 2023-01-05, no extra cost, cannot be disabled; SSE-KMS optional | V (https://docs.aws.amazon.com/AmazonS3/latest/userguide/default-encryption-faq.html) | docs |
| India regions | Asia Pacific (Mumbai) ap-south-1 and Asia Pacific (Hyderabad) (Hyderabad seen in price-list region codes, e.g. APS5); Singapore ap-southeast-1 | S (price-list data; Hyderabad price not fetched) | price list |
| Notes | Egress is the dominant cost beyond the free 100 GB. Per-region price differs for egress (Mumbai vs Singapore). Cost of CloudFront/other CDN not researched (U). |

## 2. Cloudflare R2

| Item | Value | Status |
|---|---|---|
| Pricing page | https://developers.cloudflare.com/r2/pricing/ (2026-12-01) | — |
| Storage (Standard) | $0.015/GB-month; Infrequent Access $0.01/GB-month | V |
| Egress | Free (Standard and IA) | V |
| Requests | Standard: Class A $4.50/million, Class B $0.36/million. IA: Class A $9.00/million, Class B $0.90/million; IA data retrieval $0.01/GB | V |
| Free tier (Standard only) | 10 GB-month storage, 1M Class A, 10M Class B per month | V |
| Minimums | Standard: none. IA: 30-day minimum. Usage rounded up to the next billing unit (e.g. 1.1 GB-month billed as 2). First 100,000 buckets included, then $0.10/bucket-month | V |
| Presigned URLs | Supported: GET, HEAD, PUT, DELETE; expiry 1 s to 7 days; POST not supported; only on the S3 API domain, not custom domains; CORS needed for browser use (https://developers.cloudflare.com/r2/api/s3/presigned-urls/) | V |
| S3 compatibility | "R2 implements the S3 API"; feature implementation "in progress". NOT implemented: bucket policy, versioning, tagging, ACLs, object lock, non-SSE-C server-side-encryption headers on PutObject (https://developers.cloudflare.com/r2/api/s3/api/) | V |
| Private by default | "By default, buckets are never publicly accessible" (https://developers.cloudflare.com/r2/buckets/public-buckets/) | V |
| Server-side encryption | All objects incl. metadata encrypted at rest with AES-256 (GCM preferred), automatic (https://developers.cloudflare.com/r2/reference/data-security/) | V |
| India region | No India or Singapore region. Location hints: wnam, enam, weur, eeur, apac, oc; hints are "best effort, not a guarantee" (https://developers.cloudflare.com/r2/reference/data-location/) | V |
| Notes | Egress-free is the main differentiator. Bucket-policy/versioning absence matters if app depends on them (the research did not check the app). |

## 3. Backblaze B2

| Item | Value | Status |
|---|---|---|
| Pricing page | https://www.backblaze.com/cloud-storage/pricing (2026-12-01); transactions https://www.backblaze.com/cloud-storage/transaction-pricing | — |
| Storage | From $6.95/TB/month ("$6.95/TB/30-days"); per GB ≈ $0.00695 (derived, 1 TB = 1000 GB assumed; Backblaze unit definition not checked) | V (TB) / S (per GB) |
| Egress | Free up to 3x average monthly stored data; beyond that $0.01/GB | V |
| Requests | Class A, B, C free (pay-as-you-go); Class D $0.004 per 10,000 after the first 2,500 calls/day free | V |
| Minimums | No minimum file size fee, no minimum storage duration; first 10 GB storage always free | V |
| Presigned URLs | "supports pre-signed URLs for downloading and uploading" (https://www.backblaze.com/docs/cloud-storage-s3-compatible-api) | V |
| Private by default | Not stated as a default. Docs say "Select a privacy setting: Private or Public"; files in private buckets require authentication (https://www.backblaze.com/docs/cloud-storage-create-and-manage-buckets) | U (default) |
| Server-side encryption | SSE-B2 and SSE-C supported; SSE-B2 can be enabled as bucket default (not stated as on by default) (https://www.backblaze.com/docs/cloud-storage-server-side-encryption) | V |
| Regions | US East (Reston), US West (Sacramento/Phoenix), EU Central (Amsterdam), CA East (Toronto). No Asia/India region found (https://www.backblaze.com/docs/cloud-storage-data-regions) | V |
| Notes | Egress allowance is tied to stored volume (3x), so a small catalogue gets a small free allowance. |

## 4. Wasabi

| Item | Value | Status |
|---|---|---|
| Pricing page | https://wasabi.com/pricing and https://wasabi.com/pricing/faq (2026-12-01) | — |
| Storage | From $7.99/TB/month, pay-as-you-go | V |
| Egress / requests | "No fees for egress or API requests", but the FAQ says the fit is where monthly egress is ≤ active storage volume; regular excess "may" lead to limiting or suspension | V |
| Minimums | Minimum monthly charge tied to 1 TB active storage per account; 90-day minimum storage duration (pay-as-you-go; earlier deletes billed for remaining days); Reserved Capacity 30 days | V |
| Presigned URLs, private default, SSE | Page fetch for the security doc returned HTTP 404; not confirmed from an official page | U |
| Regions | APAC: Tokyo, Osaka, Singapore (ap-southeast-1), Sydney. No India region. Also US, CA, EU regions (https://docs.wasabi.com/v1/docs/what-are-the-service-urls-for-wasabi-s-different-storage-regions) | V |
| Notes | Whether the 1 TB minimum-billed volume counts as "active storage" for the egress rule is not stated: U. |

## 5. Hetzner Object Storage

| Item | Value | Status |
|---|---|---|
| Pricing page | https://www.hetzner.com/storage/object-storage/ (2026-12-01) | — |
| Price | Base €6.49/month (hourly €0.0104, capped monthly), excl. VAT, billed for each hour with at least one bucket | V |
| Included | 1 TB storage and 1 TB egress per month, shared across buckets, unused quota expires monthly | V |
| Overage | Storage €0.0087 per TB-hour (≈ €6.47/TB-month if 744 h; derived). Egress overage: page text read "€ 1.0000 per hour, excl. VAT per TB" — ambiguous | V (storage) / U (egress) |
| Requests | PUT/GET/DELETE free; ingress and internal eu-central traffic free | V |
| Minimums | Minimum billable object size 64 KB; up to 100 buckets, 100 TB/bucket, 50M objects | V |
| Presigned URLs | Not mentioned on the supported-actions page (https://docs.hetzner.com/storage/object-storage/supported-actions) | U |
| Private by default | Visibility has `private`/`public`; default not stated | U |
| Server-side encryption | Only SSE-C listed as supported; SSE at rest by default not mentioned | V (SSE-C) / U (default) |
| Regions | Falkenstein, Nuremberg (DE), Helsinki (FI). No India/Singapore | V |
| Notes | Docs list unsupported: custom domains for buckets, website, replication, tagging, logging, notifications. |

## 6. DigitalOcean Spaces

| Item | Value | Status |
|---|---|---|
| Pricing | https://www.digitalocean.com/pricing/spaces-object-storage and https://docs.digitalocean.com/products/spaces/details/pricing/ (2026-12-01) | — |
| Price | $5/month base incl. 250 GiB storage and 1 TiB (1,024 GiB) outbound transfer; overage storage $0.02/GiB, transfer $0.01/GiB | V |
| Cold Storage | $0.007/GiB-month; retrieval $0.01/GiB; 30-day minimum retention; objects <128 KiB billed as 128 KiB | V |
| Requests | Not mentioned on pricing pages | U |
| Presigned URLs | Not named on the pages read; docs mention "signed S3 requests" | U |
| Private by default | Not stated on the page read | U |
| Server-side encryption | Not mentioned on page read | U |
| Regions | BLR1 (Bangalore, Standard Storage only) and SGP1 (Singapore, Standard + Cold) (https://docs.digitalocean.com/products/spaces/details/availability/) | V |
| Notes | S3-compatible (AWS CLI, s3cmd). Bangalore region is the only India-located option among the managed providers here besides AWS. |

## 7. Self-hosted options

Self-hosting cost (servers, disks, bandwidth, backups, labour) was not priced: U. Licence/maintenance below.

### MinIO — community edition status (important)
- https://github.com/minio/minio (accessed 2026-12-01) states: "This repository was archived by the owner on Apr 25, 2026. It is now read-only." and "THIS REPOSITORY IS NO LONGER MAINTAINED." (V)
- README: "The MinIO community edition is now distributed as source code only. We will no longer provide pre-compiled binary releases for the community version." Historical binaries "remain available for reference but are no longer maintained... will not receive updates." No prebuilt community Docker image; users must build from the Dockerfile. (V)
- Licence AGPLv3 for source. Alternatives pointed to: "AIStor Free" (free licence) and "AIStor Enterprise" (commercial). (V)
- Corroboration (third-party, U-grade): news reports (It's FOSS, Linuxiac) say Docker images and binaries stopped around Oct 2025; community forks exist, scope and quality not assessed.
- Conclusion: MinIO community images/binaries are **not** currently distributed or updated; do not treat it as a maintained default. https://www.min.io/ itself said nothing on this (V that it was silent).

### SeaweedFS
- https://github.com/seaweedfs/seaweedfs: Apache-2.0 (V). Latest release seen: 4.56, tagged Latest, 2026-11-30 (V, releases page). Binaries (tar.gz) on GitHub releases; Docker Hub `chrislusf/seaweedfs` (V).
- README: S3 gateway with presigned URLs (V), SSE-S3/SSE-KMS/SSE-C and AES256-GCM encryption at rest (V). Default-private behaviour for buckets not checked: U.

### Garage (Deuxfleurs)
- Docs (garagehq.deuxfleurs.fr S3 compatibility page): presigned URLs implemented (V); only SSE-C; bucket-encryption endpoints missing; no versioning; ACL/policy endpoints missing, uses own per-key permissions; page last updated 2022-05-25 (stale) (V).
- Licence AGPLv3 and latest release 2.4.1 come from web search / docs.rs only; official git site blocked (Anubis), release date not confirmed: U. Docker images on Docker Hub (`dxflrs/garage`) per the official download page (V).
- Private by default: its own permission model is per access key; default not checked: U.

---

## 8. Cost illustration — 10 GB stored, 50 GB/month downloaded

Only V/S numbers used. Request charges are **excluded** because the request count is an unknown input (U); per-request prices are given above. Taxes, CDN, currency conversion, and tier-rounding excluded. 1 GB treated as 1 GiB where providers mix units (error negligible here).

| Provider | Arithmetic | Monthly total |
|---|---|---|
| AWS S3 Mumbai | Storage 10 × $0.025 = $0.25. Egress 50 GB < 100 GB free allowance (page statement) = $0. If the free allowance did NOT apply: 50 × $0.1093 = $5.465 → total $5.715 | **$0.25** (with free allowance) / $5.72 (without) |
| AWS S3 Singapore | Storage $0.25. Egress free as above. Without allowance: 50 × $0.12 = $6.00 → $6.25 | **$0.25** / $6.25 |
| Cloudflare R2 | Storage 10 GB covered by 10 GB-month free tier = $0 (otherwise 10 × 0.015 = $0.15). Egress $0 | **$0** (or $0.15 without free tier) |
| Backblaze B2 | Storage: first 10 GB free = $0 (otherwise 10 × $0.00695 = $0.0695, derived). Egress allowance 3 × 10 = 30 GB; overage 20 GB × $0.01 = $0.20. Whether the free 10 GB counts toward the 3x base is not stated (U) | **≈ $0.20** ($0.27 without free storage) |
| Wasabi | Minimum monthly charge tied to 1 TB: 1 × $7.99 = $7.99; egress/requests $0. Egress 50 GB vs billed 1 TB: policy compares with "active storage volume" (10 GB actual → 50 GB would exceed it; whether the 1 TB minimum counts is U). Also 90-day minimum duration | **$7.99** (egress-policy fit U) |
| Hetzner | Base €6.49 includes 1 TB storage + 1 TB egress; usage within quota | **€6.49** |
| DigitalOcean Spaces | Base $5 includes 250 GiB + 1 TiB transfer; usage within quota | **$5.00** |
| Self-hosted (SeaweedFS/Garage) | Software free; server/bandwidth/ops cost not researched | U |

Observations (arithmetic only): at this small size, fixed base/minimum charges (Wasabi, Hetzner, DO) dominate; usage-priced providers cost under about $0.30 if free allowances apply; AWS is the only one where the result depends heavily on the egress free-allowance (which the pricing page states) and region.

## 9. Decision matrix (neutral; ✔ = verified supports, ✖ = verified lacks, ? = unverified)

| Criterion | AWS S3 | R2 | B2 | Wasabi | Hetzner | DO Spaces | SeaweedFS | Garage | MinIO CE |
|---|---|---|---|---|---|---|---|---|---|
| Presigned URLs | ✔ | ✔ (S3 domain only) | ✔ | ? | ? | ? | ✔ | ✔ | n/a (unmaintained) |
| Private by default | ✔ | ✔ | ? | ? | ? | ? | ? | ? | n/a |
| Server-side encryption default | ✔ (SSE-S3) | ✔ (AES-256) | optional | ? | SSE-C only | ? | ✔ available | SSE-C only | n/a |
| India-located region | ✔ Mumbai/Hyderabad | ✖ (apac hint) | ✖ | ✖ (Singapore) | ✖ | ✔ Bangalore | self-placed | self-placed | self-placed |
| Singapore region | ✔ | ✖ (apac hint) | ✖ | ✔ | ✖ | ✔ | self-placed | self-placed | — |
| Egress cost for download-heavy use | per-GB after 100 GB free | free | free to 3x stored, then $0.01 | free within policy | 1 TB incl. | 1 TiB incl., then $0.01/GiB | server bandwidth | server bandwidth | — |
| Fixed minimum | none | none | none | 1 TB min + 90 days | €6.49 base | $5 base | server cost | server cost | — |
| Actively maintained / distributed | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ (4.56, 2026-11-30) | likely (U date) | ✖ archived, source-only |
| S3 feature gaps noted | — | no bucket policy/versioning | not checked | not checked | several listed | not checked | not checked | no versioning/policy | — |

## 10. Summary (10 lines)

1. All official-page access dates: 2026-12-01; AWS storage/request/egress numbers came from AWS's official price-list JSON (HTML page did not render them) and are marked S.
2. AWS S3 Mumbai/Singapore Standard storage: $0.025/GB-month; first 100 GB/month egress free; beyond that $0.1093 (Mumbai) / $0.12 (Singapore) per GB.
3. Cloudflare R2: $0.015/GB-month, free egress, 10 GB free, presigned URLs (S3 domain only, up to 7 days), private by default, AES-256 at rest, no India/Singapore region.
4. Backblaze B2: ~$6.95/TB-month, egress free to 3x stored then $0.01/GB, presigned URLs supported, no Asian region; default privacy unverified.
5. Wasabi: $7.99/TB-month, 1 TB minimum charge, 90-day minimum, egress free only while ≤ stored volume; Singapore region, no India; security docs unverified (404).
6. Hetzner: €6.49 base incl. 1 TB + 1 TB egress, EU-only, only SSE-C; presigned URLs and default privacy unverified. DigitalOcean Spaces: $5 base incl. 250 GiB + 1 TiB, Bangalore and Singapore regions; request fees/presigned/default privacy unverified.
7. MinIO community edition: repo archived 2026-04-25, source-only, no prebuilt binaries or Docker images, legacy binaries not updated; AIStor Free/Enterprise are the vendor's alternatives.
8. SeaweedFS: Apache-2.0, release 4.56 on 2026-11-30, binaries + Docker Hub, presigned URLs and SSE supported. Garage: AGPLv3 (unconfirmed from official page), presigned URLs yes, SSE-C only, no versioning.
9. For 10 GB stored / 50 GB egress per month (requests excluded): AWS ≈ $0.25, R2 ≈ $0, B2 ≈ $0.20, DO $5, Hetzner €6.49, Wasabi $7.99; self-hosted cost not researched.
10. No purchase recommendation made; unverified items (U) should be confirmed on the vendor's page or by a test bucket before any decision.
