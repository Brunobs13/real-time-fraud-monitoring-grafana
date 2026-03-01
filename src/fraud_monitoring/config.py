from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class DatabaseSettings:
    host: str
    port: int
    name: str
    user: str
    password: str


@dataclass(frozen=True)
class RuntimeSettings:
    batch_size: int
    sleep_seconds: int
    log_level: str


@dataclass(frozen=True)
class AppSettings:
    database: DatabaseSettings
    runtime: RuntimeSettings

    @classmethod
    def from_env(cls) -> "AppSettings":
        database = DatabaseSettings(
            host=os.getenv("DB_HOST", "").strip(),
            port=int(os.getenv("DB_PORT", "5432")),
            name=os.getenv("DB_NAME", "postgres").strip() or "postgres",
            user=os.getenv("DB_USER", "").strip(),
            password=os.getenv("DB_PASSWORD", "").strip(),
        )

        runtime = RuntimeSettings(
            batch_size=int(os.getenv("BATCH_SIZE", "10")),
            sleep_seconds=int(os.getenv("SLEEP_SECONDS", "15")),
            log_level=os.getenv("LOG_LEVEL", "INFO").upper(),
        )

        return cls(database=database, runtime=runtime)


def validate_settings(settings: AppSettings) -> None:
    missing = []
    if not settings.database.host:
        missing.append("DB_HOST")
    if not settings.database.user:
        missing.append("DB_USER")
    if not settings.database.password:
        missing.append("DB_PASSWORD")

    if missing:
        raise ValueError(
            "Missing database configuration: "
            + ", ".join(missing)
            + ". Configure environment variables before running."
        )

    if settings.runtime.batch_size <= 0:
        raise ValueError("BATCH_SIZE must be greater than zero.")

    if settings.runtime.sleep_seconds < 0:
        raise ValueError("SLEEP_SECONDS cannot be negative.")
