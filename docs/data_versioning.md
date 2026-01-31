# Data versioning options (recommended)

## If data is small and shareable
Commit to git and keep it simple.

## If data is large but shareable
Use **Git LFS** for `*.csv`, `*.tsv`, `*.parquet`:
```bash
git lfs install
git lfs track "*.csv" "*.tsv" "*.parquet"
git add .gitattributes
```

## If data is large and not shareable
Keep raw data outside git and use a pointer mechanism:
- DVC
- a private object store (S3/GCS/Azure)
- institutional storage with documented retrieval steps

Key rule: the repo should contain enough metadata and scripts to reproduce `data/processed/`.
