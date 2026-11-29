from functools import lru_cache
from typing import Literal

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import URL


class Settings(BaseSettings):
    APP_NAME: str = "Enterprise AI Platform"
    APP_VERSION: str = "0.1.0"

    ENVIRONMENT: Literal[
        "development",
        "testing",
        "production",
    ] = "development"

    DEBUG: bool = False
    API_V1_PREFIX: str = "/api/v1"

    # Database configuration
    DATABASE_HOST: str = "127.0.0.1"
    DATABASE_PORT: int = Field(default=5433, ge=1, le=65535)
    DATABASE_NAME: str = "enterprise_ai"
    DATABASE_USER: str = "enterprise_user"
    DATABASE_PASSWORD: SecretStr

    # Connection pool configuration
    DATABASE_POOL_SIZE: int = Field(default=5, ge=1)
    DATABASE_MAX_OVERFLOW: int = Field(default=10, ge=0)
    DATABASE_POOL_TIMEOUT: int = Field(default=30, gt=0)
    DATABASE_POOL_RECYCLE: int = Field(default=1800, gt=0)
    DATABASE_ECHO: bool = False

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        frozen=True,
    )

    @property
    def database_url(self) -> URL:
        return URL.create(
            drivername="postgresql+asyncpg",
            username=self.DATABASE_USER,
            password=self.DATABASE_PASSWORD.get_secret_value(),
            host=self.DATABASE_HOST,
            port=self.DATABASE_PORT,
            database=self.DATABASE_NAME,
        )


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
