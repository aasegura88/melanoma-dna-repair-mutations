from __future__ import annotations

from pathlib import Path
import pandas as pd

def read_table(path: str | Path, **kwargs) -> pd.DataFrame:
    """Read a CSV/TSV with sensible defaults."""
    path = Path(path)
    if path.suffix.lower() in {".tsv", ".tab"}:
        return pd.read_csv(path, sep="\t", **kwargs)
    return pd.read_csv(path, **kwargs)

def write_table(df: pd.DataFrame, path: str | Path, index: bool = False, **kwargs) -> None:
    """Write a table to CSV/TSV based on file extension."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.suffix.lower() in {".tsv", ".tab"}:
        df.to_csv(path, sep="\t", index=index, **kwargs)
    else:
        df.to_csv(path, index=index, **kwargs)
