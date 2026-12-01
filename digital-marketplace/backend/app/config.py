from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="AMW_", env_file=".env", extra="ignore")

    env: str = "development"  # development | test | production
    brand_name: str = "AMW Digital Marketplace"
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
    allowed_extensions: str = "pdf,epub,zip,xlsx,xls,csv,docx,png,jpg,jpeg,webp,mp3,mp4,ttf,otf,txt,json,md"
    require_clean_scan: bool = False  # production must set True
    payment_provider: str = "sandbox"  # sandbox | razorpay
    sandbox_webhook_secret: str = "sandbox-webhook-secret"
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
    register_rate_limit_per_minute: int = 10
    ai_provider: str = "none"  # none | anthropic | openai_compatible
    ai_api_key: str = ""
    ai_model: str = "claude-sonnet-5-5"
    ai_base_url: str = ""  # openai_compatible only
    ai_input_micro_usd_per_mtok: int = 0  # set from the provider's price list; 0 = cost not tracked
    ai_output_micro_usd_per_mtok: int = 0
    ai_daily_budget_micro_usd: int = 5_000_000  # hard daily cap ($5) unless changed
    smtp_host: str = ""  # empty = console mailer (dev only; mails are logged, not sent)
    smtp_port: int = 587
    smtp_user: str = ""
    smtp_password: str = ""
    mail_from: str = "no-reply@example.com"
    reset_token_ttl_seconds: int = 3600
    redis_url: str = ""  # set to enable shared rate limiting

    @property
    def is_prod(self) -> bool:
        return self.env == "production"


settings = Settings()
