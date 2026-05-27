from __future__ import annotations

from datetime import datetime, timedelta
from typing import Any

import pandas as pd

from src.logger import logger
from src.retry import broker_retry


REQUIRED_COLUMNS = ["datetime", "open", "high", "low", "close", "volume", "symbol"]


def _normalize_rows(rows: list[dict[str, Any]], symbol: str) -> pd.DataFrame:
    df = pd.DataFrame(rows)

    if df.empty:
        return pd.DataFrame(columns=REQUIRED_COLUMNS)

    rename_map = {
        "datetime": "datetime",
        "open": "open",
        "high": "high",
        "low": "low",
        "close": "close",
        "volume": "volume",
    }
    df = df.rename(columns=rename_map)

    for col in ["datetime", "open", "high", "low", "close", "volume"]:
        if col not in df.columns:
            df[col] = None

    df["datetime"] = pd.to_datetime(df["datetime"], errors="coerce")
    for col in ["open", "high", "low", "close", "volume"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df["symbol"] = symbol
    return df[REQUIRED_COLUMNS].dropna(subset=["datetime"]).sort_values("datetime")


@broker_retry(max_attempts=5)
def get_historical_data(
    breeze_client,
    symbol: str,
    interval: str = "1day",
    days: int = 30,
    exchange_code: str = "NSE",
) -> tuple[pd.DataFrame, dict[str, Any]]:
    to_date = datetime.utcnow()
    from_date = to_date - timedelta(days=days)

    try:
        response = breeze_client.get_historical_data_v2(
            interval=interval,
            from_date=from_date.strftime("%Y-%m-%dT%H:%M:%S.000Z"),
            to_date=to_date.strftime("%Y-%m-%dT%H:%M:%S.000Z"),
            stock_code=symbol,
            exchange_code=exchange_code,
            product_type="cash",
        )
    except Exception as exc:
        logger.exception("Historical API call failed for {}: {}", symbol, exc)
        raise

    rows = []
    if isinstance(response, dict):
        rows = response.get("Success") or response.get("success") or []
    if not isinstance(rows, list):
        rows = []

    df = _normalize_rows(rows, symbol=symbol)
    logger.info("Fetched {} rows for symbol={} interval={} days={}", len(df), symbol, interval, days)
    return df, response if isinstance(response, dict) else {"raw": str(response)}
