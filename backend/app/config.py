from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
    )

    database_url: str
    redis_url: str
    celery_broker_url: str

    secret_key: SecretStr
    token_expire_minutes: int = 60 * 24  # 24 hours

    admin_username: SecretStr
    admin_email: SecretStr
    admin_password: SecretStr

    smtp_host: str = ""
    smtp_port: int = 587
    smtp_user: str = ""
    smtp_password: str = ""

    cache_seconds: int = 300  # 5 minutes
    cors_origins: list[str] = ["http://localhost:5173"]


settings = Settings()
