# Melanoma DNA Repair Mutations

Analysis code and notebooks for exploring **DNA repair pathway mutations in melanoma** across multiple cohorts (e.g., IMPACT, InterMEL) and derived feature matrices.

## Core decisions to make up front
1) **Public vs private repo**: confirm you are allowed to share any included tables.
2) **Data handling**: this repo is set up to avoid committing raw data by default. If you need data in git, use Git LFS or a private store.
3) **Reproducibility**: prefer scripts in `scripts/` and reusable code in `src/` over notebook-only logic.

## Quickstart

### 1) Create a Python environment
```bash
# Option A: conda/mamba
conda env create -f env/environment.yml
conda activate mel-dna-repair

# Option B: pip
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2) Install the local package (so scripts can import from `src/`)
```bash
pip install -e .
```

### 3) Launch notebooks
```bash
jupyter lab
```

### 4) Run the (placeholder) pipeline script
```bash
python scripts/01_make_dataset.py \
  --input_dir data/raw \
  --out_dir data/processed
```

## Data
This repo is structured to **avoid committing raw data by default** (see `.gitignore`), because biomedical datasets often have size and sharing constraints.

- Put raw files in `data/raw/`
- Derived tables go in `data/processed/`
- Figures go in `figures/`
- Final analysis artifacts go in `results/`

If you intend to version large tables, prefer **Git LFS** or **DVC**. See `docs/data_versioning.md`.

## Repo layout
```
.
├── src/mel_dna_repair/        # reusable code
├── scripts/                  # run-from-cli scripts
├── notebooks/                # exploratory notebooks
├── data/
│   ├── raw/                  # not committed by default
│   ├── interim/              # not committed by default
│   └── processed/            # not committed by default
├── figures/                  # not committed by default
├── results/                  # not committed by default
├── env/                      # environment definitions
└── docs/                     # project docs
```

## Practical next improvements
- Update notebooks to use relative paths via `mel_dna_repair.config.PATHS`
- Add a `scripts/02_*` step for the main analysis you care about (burden, pathways, survival, etc.)
- Decide whether your pathway gene sets are canonical (MSigDB/Reactome/KEGG) or custom, then document in `docs/project_notes.md`
