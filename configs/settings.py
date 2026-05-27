from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv


ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT_DIR / "data"
RAW_BREEZE_DIR = DATA_DIR / "raw" / "breeze"
PARQUET_DIR = DATA_DIR / "parquet"
LOG_DIR = DATA_DIR / "logs"


@dataclass(frozen=True)
class Settings:
    breeze_api_key: str
    breeze_secret_key: str
    breeze_session_id: str
    root_dir: Path = ROOT_DIR
    data_dir: Path = DATA_DIR
    raw_breeze_dir: Path = RAW_BREEZE_DIR
    parquet_dir: Path = PARQUET_DIR
    log_dir: Path = LOG_DIR


def _validate_non_empty(value: str | None, key: str) -> str:
    if not value or value.startswith("your_"):
        raise ValueError(f"Missing or placeholder environment variable: {key}")
    return value


def load_settings() -> Settings:
    load_dotenv(ROOT_DIR / ".env")

    api_key = _validate_non_empty(os.getenv("BREEZE_API_KEY"), "BREEZE_API_KEY")
    secret_key = _validate_non_empty(os.getenv("BREEZE_SECRET_KEY"), "BREEZE_SECRET_KEY")
    session_id = _validate_non_empty(os.getenv("BREEZE_SESSION_ID"), "BREEZE_SESSION_ID")

    RAW_BREEZE_DIR.mkdir(parents=True, exist_ok=True)
    PARQUET_DIR.mkdir(parents=True, exist_ok=True)
    LOG_DIR.mkdir(parents=True, exist_ok=True)

    return Settings(
        breeze_api_key=api_key,
        breeze_secret_key=secret_key,
        breeze_session_id=session_id,
    )
