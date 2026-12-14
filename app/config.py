"""Settings read from environment variables."""
import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    app_name: str
    version: str


def get_settings() -> Settings:
    return Settings(
        app_name=os.getenv("APP_NAME", "Todo API"),
        version=os.getenv("GIT_SHA", "dev"),
    )
