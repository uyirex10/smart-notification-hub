from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Centralized application configuration.

    Loads environment variables from .env
    and validates them with proper types.
    """

    # =========================
    # Application Settings
    # =========================
    APP_NAME: str = "Smart Notification Hub"
    APP_ENV: str = "development"
    APP_DEBUG: bool = True

    # =========================
    # Database Settings
    # =========================
    DATABASE_URL: str

    # =========================
    # Logging Settings
    # =========================
    LOG_LEVEL: str = "INFO"

    # =========================
    # AI / Ollama Settings
    # =========================
    OLLAMA_MODEL: str = "phi"
    OLLAMA_BASE_URL: str = "http://localhost:11434"

    # =========================
    # Notification Feature Flags
    # =========================
    EMAIL_ENABLED: bool = False
    SLACK_ENABLED: bool = False

    # =========================
    # Pydantic Settings Config
    # =========================
    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=True
    )

    # =========================
    # Email Settings
    # =========================
    SMTP_HOST: str = "smtp.gmail.com"
    SMTP_PORT: int = 587
    SMTP_USERNAME: str = ""
    SMTP_PASSWORD: str = ""
    EMAIL_FROM: str = ""

    # =========================
    # Slack Settings
    # =========================
    SLACK_WEBHOOK_URL: str = ""

    # =========================
    # Retry Settings
    # =========================
    MAX_DELIVERY_RETRIES: int = 3


settings = Settings()