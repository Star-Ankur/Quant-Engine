from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from configs.settings import load_settings
from src.breeze.auth import BreezeAuthClient
from src.breeze.history import get_historical_data
from src.logger import configure_logger, logger
from src.storage.parquet_writer import write_partitioned_parquet


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Fetch RELIANCE OHLCV data from Breeze")
    parser.add_argument("--days", type=int, default=30, help="Number of trailing days to fetch")
    return parser.parse_args()


def main() -> int:
    try:
        args = parse_args()
        settings = load_settings()
        configure_logger(settings.log_dir)

        auth = BreezeAuthClient(settings)
        breeze_client = auth.authenticate()

        df, raw_response = get_historical_data(
            breeze_client=breeze_client,
            symbol="RELIANCE",
            interval="1day",
            days=args.days,
        )

        if df.empty:
            logger.warning("No rows returned for RELIANCE")
            print("No data returned for RELIANCE")
            return 2

        snapshot_name = f"reliance_{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')}.json"
        snapshot_path = settings.raw_breeze_dir / snapshot_name
        snapshot_path.write_text(json.dumps(raw_response, default=str, indent=2), encoding="utf-8")

        written = write_partitioned_parquet(df=df, base_path=settings.parquet_dir)

        logger.info("Rows fetched: {}", len(df))
        logger.info("Raw snapshot written to {}", snapshot_path)
        logger.info("Parquet files written: {}", len(written))

        print(f"Rows fetched: {len(df)}")
        print(f"Raw snapshot: {snapshot_path}")
        print("Columns:", ", ".join(df.columns))
        for p in written:
            print(f"Parquet: {p}")

        return 0
    except Exception as exc:
        print(f"FAIL: Fetch pipeline failed. Details: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
