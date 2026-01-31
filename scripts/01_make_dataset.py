#!/usr/bin/env python
from __future__ import annotations

import argparse
from pathlib import Path

from mel_dna_repair.io import read_table, write_table
from mel_dna_repair.preprocess import standardize_columns

def main() -> None:
    p = argparse.ArgumentParser(description="Example dataset harmonization entrypoint.")
    p.add_argument("--input_dir", type=Path, default=Path("data/raw"))
    p.add_argument("--out_dir", type=Path, default=Path("data/processed"))
    args = p.parse_args()

    args.out_dir.mkdir(parents=True, exist_ok=True)

    # Example: load one file, standardize columns, re-save
    inp = args.input_dir / "MEL_DNARepair.Dataset.AS10.6.25.csv"
    if not inp.exists():
        raise FileNotFoundError(f"Missing expected input: {inp}")

    df = read_table(inp)
    df = standardize_columns(df)

    outp = args.out_dir / "MEL_DNARepair.Dataset.AS10.6.25.standardized.csv"
    write_table(df, outp)
    print(f"Wrote: {outp}  rows={len(df):,} cols={df.shape[1]:,}")

if __name__ == "__main__":
    main()
