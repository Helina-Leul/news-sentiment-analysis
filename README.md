# News Sentiment Analysis — Nova Financial Solutions

Predicting price moves with news sentiment.

## Structure
- `notebooks/` — EDA, technical indicators, correlation analysis
- `src/` — reusable modules (loaders, indicators, sentiment, stats)
- `tests/` — unit tests (pytest)
- `scripts/` — CLI scripts
- `.github/workflows/` — CI (lint + tests)

## Setup
```bash
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
```

## Tasks
1. Task 1 — EDA on FNSPID financial news (`notebooks/01_eda.ipynb`)
2. Task 2 — Technical indicators with TA-Lib & PyNance (`notebooks/02_indicators.ipynb`)
3. Task 3 — Sentiment vs returns correlation (`notebooks/03_correlation.ipynb`)

Branches: `task-1`, `task-2`, `task-3` → merged into `main` via PRs.
