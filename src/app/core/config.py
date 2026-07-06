from typing import ClassVar, Literal
from pydantic import AnyHttpUrl, PostgresDsn, computed_field
from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache

class Settings(BaseSettings):
    project_name : str = "FastAPI Boilerplate"
    version : str = "1.0.0"
    api_v1_struct: str  = "/api/v1"

    environment: Literal["dev","prod"] ="prod"

    @computed_field
    @property
    def DEBUG(self) -> bool:
        return self.environment == "dev"

    secret_key: str = "something"

    access_token_expire_minutes: int = 60 * 24 * 8


    postgres_server : str = "localhost"
    postgres_user: str = "user"
    postgres_password: str = "1234"
    postgres_db: str  = "db"
    postgres_port: int = 1234
    
    db_pool_size: int = 20
    db_max_overflow: int  = 10


    @computed_field
    @property
    def ASYNC_DATABASE_URI(self) -> PostgresDsn:
        """Dynamically creates an asyncpg PostgreSQL connection string."""
        return PostgresDsn.build(
            scheme="postgresql+asyncpg",
            username=self.postgres_user,
            password=self.postgres_password,
            host=self.postgres_server,
            port=self.postgres_port,
            path=self.postgres_db,
        )


    backend_cors_origin: list[AnyHttpUrl] = []


    model_config: ClassVar[SettingsConfigDict] = SettingsConfigDict(
            env_file=".env",
            env_file_encoding="utf-8",
            extra="ignore"
            )



@lru_cache
def get_settings() -> Settings:
    settings = Settings()

    if settings.environment == "prod":
        if settings.secret_key == "something":
            raise ValueError("CRITICAL: SECURITY RISK. Change SECRET_KEY in production env.")
    return settings

settings = get_settings()

        


    


