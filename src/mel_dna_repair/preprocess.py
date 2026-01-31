from __future__ import annotations

import pandas as pd

def standardize_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Light standardization for column names."""
    out = df.copy()
    out.columns = [c.strip().replace(" ", "_") for c in out.columns]
    return out

def coerce_numeric(df: pd.DataFrame, cols: list[str]) -> pd.DataFrame:
    out = df.copy()
    for c in cols:
        if c in out.columns:
            out[c] = pd.to_numeric(out[c], errors="coerce")
    return out
