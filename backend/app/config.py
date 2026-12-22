"""Environment-based configuration. Every setting can be overridden by an RF_* variable or .env."""
from functools import lru_cache
from pathlib import Path

from pydantic import model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

ROOT = Path(__file__).resolve().parent.parent
DEV_SECRET = "dev-only-secret-change-me"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="RF_", env_file=(ROOT / ".env", ROOT.parent / ".env"), extra="ignore")

    env: str = "development"  # development | production | test
    database_url: str = "postgresql+psycopg://reelforge:reelforge@localhost:5432/reelforge"
    # Signs OAuth state and derives the key that encrypts stored provider credentials.
    secret_key: str = DEV_SECRET
    public_url: str = "http://localhost:3000"
    session_days: int = 30
    allow_signup: bool = True

    storage: str = "local"  # local | s3
    data_dir: Path = ROOT / "data"
    s3_bucket: str = ""
    s3_endpoint: str = ""
    s3_region: str = "us-east-1"
    s3_access_key: str = ""
    s3_secret_key: str = ""
    s3_cache_gb: float = 20  # local working copies kept by each worker
    max_upload_mb: int = 500

    # Platform-level provider keys. A workspace can override each with its own (Settings > Integrations).
    anthropic_api_key: str = ""
    gemini_api_key: str = ""
    kling_api_key: str = ""
    fal_api_key: str = ""
    elevenlabs_api_key: str = ""
    pexels_api_key: str = ""

    claude_model: str = "claude-opus-5-6"
    gemini_video_model: str = "gemini-omni-1.2-flash"
    gemini_image_model: str = "gemini-3.1-flash-image"
    kling_video_model: str = "kling-4.0"
    fal_video_model: str = "kling/v4/image-to-video"

    voice_model_dir: Path = ROOT / "models"

    # Billing. When off, spend is still tracked and capped, but no credit balance is enforced.
    billing_enabled: bool = False
    stripe_secret_key: str = ""
    stripe_webhook_secret: str = ""
    stripe_price_creator: str = ""
    stripe_price_studio: str = ""
    stripe_price_scale: str = ""
    stripe_price_topup: str = ""

    youtube_client_id: str = ""
    youtube_client_secret: str = ""

    worker_generate_threads: int = 6
    worker_render_threads: int = 1
    default_project_budget_usd: float = 15.0
    default_monthly_budget_usd: float = 200.0

    @model_validator(mode="after")
    def _production_guard(self):
        if self.env == "production":
            if self.secret_key == DEV_SECRET or len(self.secret_key) < 32:
                raise ValueError("RF_SECRET_KEY must be set to a random value of 32+ characters in production")
            if self.billing_enabled and not (self.stripe_secret_key and self.stripe_webhook_secret):
                raise ValueError("RF_BILLING_ENABLED needs RF_STRIPE_SECRET_KEY and RF_STRIPE_WEBHOOK_SECRET")
        return self


@lru_cache
def get_settings() -> Settings:
    return Settings()
