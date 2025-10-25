"""
Global configuration loader.
Loads environment variables from `.env` using Pydantic Settings.

This ensures all sensitive credentials (SMTP, API keys, etc.)
are stored outside the source code.
"""

from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field

class Settings(BaseSettings):
    # --- Core App ---
    APP_NAME: str = Field(..., description="Application name")
    APP_ENV: str = Field("development", description="Environment: dev/test/prod")
    SECRET_KEY: str = Field(..., description="Secret key for tokens and signing")

    # --- Email ---
    SMTP_SERVER: str = Field(..., description="SMTP server address")
    SMTP_PORT: int = Field(..., description="SMTP server port")
    SMTP_USER: str = Field(..., description="SMTP username or sender email")
    SMTP_PASSWORD: str = Field(..., description="SMTP password or app-specific token")

    # --- Storage ---
    UPLOAD_DIR: str = Field(..., description="Local or cloud upload directory")
    # Enable sending real emails (e.g. Mailtrap). Default False for tests.
    SEND_EMAILS: bool = Field(False, description="Enable sending real SMTP emails")

    # --- AI / LLM (future use) ---
    GEMINI_API_KEY: str | None = None

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


# Initialize global settings instance
settings = Settings()
