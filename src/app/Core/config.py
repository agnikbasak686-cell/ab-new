import os
import secrets
import warnings
from enum import Enum
from typing import Any, Literal
from pydantic import (
    BaseModel,
    AnyHttpUrl,
    PostgresDsn,
    field_validator,
    model_validator,
    computed_field
)
from pydantic_core.core_schema import FieldValidationInfo
from pydantic_settings import BaseSettings, SettingsConfigDict

class Mode_enum(str, Enum):
    development= "development"

class Settings(BaseSettings):
    MODE: Mode_enum= Mode_enum.development
    API_VERSION: str
    PROJECT_NAME: str

    ACCESS_TOKEN_EXPAIR_MINUTES: int= 60*24
    REFRESH_TOKEN_EXPAIR_MINUTES: int= 60*24

    SECRET_KEY: str= secrets.token_urlsafe(32)
    ENCRYPT_KEY: str= secrets.token_urlsafe(32)

    JWT_ALGORITHM: str

    DATABASE_USER: str
    DATABASE_PASSWORD: str
    DATABASE_HOST: str
    DATABASE_PORT: int
    DATABASE_NAME: str

    DB_POOL_SIZE: int
    WED_CONCURRENCY: int

    REDIS_HOST: str
    REDIS_PORT: int

    @computed_field
    @property
    def POOL_SIZE(self) -> int:
        return max(self.DB_POOL_SIZE // self.WED_CONCURRENCY, 3)
    
    ASYNC_DB_URI: PostgresDsn | str= ""
    @field_validator("ASYNC_DB_URI", mode= "after")
    def assemble_async_db_uri(cls, v: str | None, info: FieldValidationInfo) -> Any:
        data= info.data
        db_name= str(data.get("DATABASE_NAME", "")).strip("/")

        if not v:
            return PostgresDsn.build(
                scheme= "postgresql+asyncpg",
                username= data["DATABASE_USER"],
                password= data["DATABASE_PASSWORD"],
                host= data["DATABASE_HOST"],
                port= data["DATABASE_PORT"],
                path= db_name
            )
        return v
    
    REDIS_URL: str=""
    @field_validator("REDIS_URL", mode="after")
    def assemble_redis_url(cls, v: str | None, info: FieldValidationInfo) -> Any:
        data= info.data

        if not v:
            return f"redis://{data["REDIS_HOST"]}:{data["REDIS_PORT"]}"
        return v
    
    @model_validator(mode= "after")
    def chake_defult_secrates(self) -> "Settings":
        for field in ["DATABASE_PASSWORD", "DATABASE_NAME"]:

            value= getattr(self, field, None)
            if value == "changethis":
                massage= (
                    f"{field} is changethis. change hole production atke jabe"
                )

                if self.MODE == "development":
                    Warning.warn(massage)
                else:
                    raise ValueError(massage)
                
        return self
    
    model_config= SettingsConfigDict(
        env_file= os.path.expanduser(".env"),
        case_sensitive= True,
        extra= "ignore"
    )

settings= Settings()