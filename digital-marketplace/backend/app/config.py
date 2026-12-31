import hashlib

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="AMW_", env_file=".env", extra="ignore")

    env: str = "development"  # development | test | production
    brand_name: str = "AMW Digital Marketplace"
    db_pool_size: int = 8  # connections kept per worker process (workers x (pool+overflow) must stay below PostgreSQL max_connections)
    db_max_overflow: int = 12
    db_pool_timeout: int = 5  # seconds a request waits for a free connection before a 503
    database_url: str = "postgresql+psycopg://amw:amw@localhost:5432/amw_dev"
    secret_key: str = "dev-only-change-me-dev-only-change-me"
    download_url_ttl_seconds: int = 300
    access_token_minutes: int = 60
    default_max_downloads: int = 5
    storage_backend: str = "local"  # local | s3
    storage_root: str = "./var/private_storage"
    s3_bucket: str = ""
    s3_endpoint_url: str = ""
    s3_sse: str = ""  # e.g. "AES256" to request server-side encryption explicitly (AWS S3 encrypts new objects by default; some S3-compatible stores reject the header)
    max_upload_bytes: int = 200 * 1024 * 1024
    max_concurrent_uploads: int = 1  # uploads processed at the same time per worker process (each may hold a whole file in memory)
    upload_wait_seconds: int = 30  # how long an upload waits for its turn before a 503
    allowed_extensions: str = "pdf,epub,zip,xlsx,xls,csv,docx,png,jpg,jpeg,webp,mp3,mp4,ttf,otf,txt,json,md"
    require_clean_scan: bool = False  # production must set True (needs a running scanner; files stay quarantined otherwise)
    allow_unscanned_in_production: bool = False  # explicit risk acknowledgement; files would be distributed without antivirus scanning
    clamd_host: str = ""  # e.g. "clamav" (docker service) ; empty = no scanner (EICAR-only built-in check, files stay `unscanned`)
    clamd_port: int = 3310
    clamd_timeout_seconds: int = 120  # TOTAL time budget for one scan (connect + send + clamd processing), not per socket operation
    clamd_max_signature_age_days: int = 7  # with require_clean_scan, a signature database older than this makes scans fail closed (quarantine)
    # archive policy applied BEFORE the scanner (real clamd was observed returning 'clean' for oversized single-member zip bombs)
    archive_max_entries: int = 5000
    archive_max_total_bytes: int = 400 * 1024 * 1024  # declared uncompressed total; below clamd MaxScanSize (420M)
    archive_max_member_bytes: int = 200 * 1024 * 1024  # below clamd MaxFileSize (210M)
    archive_max_ratio: int = 200  # uncompressed/compressed for members above archive_ratio_min_bytes
    archive_ratio_min_bytes: int = 20 * 1024 * 1024
    archive_max_depth: int = 3
    clamd_stream_max_bytes: int = 200 * 1024 * 1024  # must not exceed clamd StreamMaxLength; larger files are quarantined with an error
    payment_provider: str = "sandbox"  # sandbox | razorpay
    sandbox_webhook_secret: str = "sandbox-webhook-secret"
    razorpay_api_base: str = "https://api.razorpay.com/v1"  # overridable only for tests against a local mock
    razorpay_key_id: str = ""
    razorpay_key_secret: str = ""
    razorpay_webhook_secret: str = ""
    live_payments_enabled: bool = False  # gate: legal/provider approval required
    live_settlements_enabled: bool = False  # gate: legal approval required
    factory_export_dir: str = "../../digital-product-factory/exports"
    factory_service_token: str = ""
    cors_origins: str = "http://localhost:3000"
    default_currency: str = "INR"
    supported_currencies: str = "INR,USD"
    rate_limit_per_minute: int = 20
    cookie_secure: bool = False
    login_rate_limit_per_minute: int = 10
    checkout_rate_limit_per_minute: int = 30
    lockout_threshold: int = 10  # failed logins per account within lockout_minutes before the account is temporarily locked
    lockout_minutes: int = 15
    register_rate_limit_per_minute: int = 10
    ai_provider: str = "none"  # none | anthropic | openai_compatible
    ai_api_key: str = ""
    ai_model: str = "claude-sonnet-5-5"
    ai_base_url: str = ""  # openai_compatible only
    ai_input_micro_usd_per_mtok: int = 0  # set from the provider's price list; 0 = cost not tracked
    ai_output_micro_usd_per_mtok: int = 0
    ai_daily_budget_micro_usd: int = 5_000_000  # hard daily cap ($5) unless changed
    smtp_host: str = ""  # empty = console mailer in dev/test (kept in memory, never sent); production without SMTP logs status not_configured
    smtp_starttls: bool = True
    smtp_ssl: bool = False  # implicit TLS (port 465)
    public_url: str = "http://localhost:3000"  # used for links in emails
    admin_alert_email: str = ""
    smtp_port: int = 587
    smtp_user: str = ""
    smtp_password: str = ""
    mail_from: str = "no-reply@example.com"
    reset_token_ttl_seconds: int = 3600
    redis_url: str = ""  # set to enable shared rate limiting

    @property
    def sandbox_secret(self) -> str:
        """Signing key of the sandbox webhook. The built-in default is public (it is in this repository), so hardened environments derive a private one."""
        if self.hardened and self.sandbox_webhook_secret == "sandbox-webhook-secret":
            return hashlib.sha256(f"sandbox-webhook:{self.secret_key}".encode()).hexdigest()
        return self.sandbox_webhook_secret

    @property
    def is_prod(self) -> bool:
        return self.env == "production"

    @property
    def hardened(self) -> bool:
        """production and staging both run with hardened defaults (secrets required, secure cookies, no API docs)."""
        return self.env in ("production", "staging")

    def validate_for_runtime(self) -> None:
        """Refuse to start a hardened environment with insecure defaults."""
        if not self.hardened:
            return
        problems = []
        if self.secret_key.startswith("dev-only") or len(self.secret_key) < 32:
            problems.append("AMW_SECRET_KEY must be set to a random value of at least 32 characters")
        if "amw:amw@" in self.database_url:
            problems.append("AMW_DATABASE_URL uses the default development password")
        if not self.cookie_secure:
            problems.append("AMW_COOKIE_SECURE must be true (cookies are served over HTTPS)")
        if self.is_prod and not self.require_clean_scan and not self.allow_unscanned_in_production:
            problems.append("production requires AMW_REQUIRE_CLEAN_SCAN=true with a running scanner (or an explicit AMW_ALLOW_UNSCANNED_IN_PRODUCTION=true acknowledgement)")
        if self.is_prod and self.payment_provider == "sandbox":
            problems.append("sandbox payment provider is not allowed in production")
        if problems:
            raise RuntimeError("Insecure configuration: " + "; ".join(problems))


settings = Settings()
