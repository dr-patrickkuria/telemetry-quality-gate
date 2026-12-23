# Figshare entry

Copy these into the Figshare form.

**Title:** Quality checks for network telemetry: Python code and simulated experiment

**Item type:** Software

**Authors:** Patrick Kuria

**Categories (choose the closest):** Data engineering and data science

**Keywords:** data quality, data validation, telemetry, pandas, data engineering, python, simulated data

**Licence:** MIT

**Description:**

Which data faults can be caught before they reach a model? This item contains a tested Python implementation and a repeatable experiment that answers the question on simulated data.

The gate caught 89% of damaged batches and raised 0 false alarms on 200 clean ones. Wrong units were hardest to spot: it caught 60% of them, because small shifts look like ordinary change.

Limitation: Thresholds are fixed. Live data would need limits that follow the season.

Contents: source code in src, tests in tests, run.py to repeat the experiment with a fixed seed, results.json with the reported figures, and cover.png. Requires Python 3.10 or later; the packages needed are listed in pyproject.toml. All data is simulated, and no employer or customer data is included.

**Files:** upload cover.png and a zip of this repository.
