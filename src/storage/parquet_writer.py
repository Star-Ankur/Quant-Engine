from __future__ import annotations

from pathlib import Path

import pandas as pd


def write_partitioned_parquet(df: pd.DataFrame, base_path: Path) -> list[Path]:
    if df.empty:
        return []

    frame = df.copy()
    frame["year"] = frame["datetime"].dt.year
    frame["month"] = frame["datetime"].dt.month

    written_paths: list[Path] = []
    for (symbol, year, month), group in frame.groupby(["symbol", "year", "month"], dropna=False):
        out_dir = base_path / f"symbol={symbol}" / f"year={int(year)}" / f"month={int(month):02d}"
        out_dir.mkdir(parents=True, exist_ok=True)
        out_file = out_dir / "data.parquet"
        group.drop(columns=["year", "month"]).to_parquet(out_file, engine="pyarrow", index=False)
        written_paths.append(out_file)

    return written_paths
