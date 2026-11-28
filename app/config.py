from typing import Set

from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field
from pathlib import Path
from datetime import timedelta

class Settings(BaseSettings):
    # Logging
    log_level: str = Field()
    log_dir: Path = Field()
    log_file: str = Field()
    masking_keys: str = Field()

    @property
    def masking_keys_set(self) -> Set[str]:
        return set(s.strip() for s in self.masking_keys.split(",") if s.strip())

    # Security
    secret_key: str = Field()
    algorithm: str = Field(default="HS256")
    access_token_expire_minutes: int = Field(default=15)
    refresh_token_expire_days: int = Field(default=7)

    @property
    def access_token_expire(self) -> timedelta:
        return timedelta(minutes=self.access_token_expire_minutes)

    @property
    def refresh_token_expire(self) -> timedelta:
        return timedelta(days=self.refresh_token_expire_days)

    # Database
    db_user: str = Field()
    db_pwd: str = Field()
    db_host: str = Field()
    db_port: int = Field()
    db_name: str = Field()

    @property
    def db_url(self) -> str:
        return f"postgresql+psycopg2://{self.db_user}:{self.db_pwd}@{self.db_host}:{self.db_port}/{self.db_name}"

    # api_limit
    register_limit_per_hour: int = Field()
    login_limit_per_minute: int = Field()

    # file uploads
    upload_dir: Path = Field()
    allowed_file_types: str = Field()
    max_upload_size_mb: int = Field(gt=0)

    @property
    def allowed_extensions_set(self) -> Set[str]:
        return {ext.strip().lower() for ext in self.allowed_file_types.split(",") if ext.strip()}

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding = "utf-8"
    )


# Instantiate settings to use everywhere
settings = Settings()
