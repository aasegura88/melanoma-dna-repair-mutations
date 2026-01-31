from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True)
class Paths:
    """Centralized, editable project paths.

    Defaults assume you run from the repository root.
    """
    repo_root: Path = Path(__file__).resolve().parents[2]
    data_raw: Path = repo_root / "data" / "raw"
    data_interim: Path = repo_root / "data" / "interim"
    data_processed: Path = repo_root / "data" / "processed"
    figures: Path = repo_root / "figures"
    results: Path = repo_root / "results"

PATHS = Paths()
