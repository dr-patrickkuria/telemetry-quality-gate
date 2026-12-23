# Quality checks for network telemetry

![Quality checks for network telemetry](cover.png)

Which data faults can be caught before they reach a model?

## Why it matters

A forecasting model will accept bad data without complaint. Late, duplicated or incomplete batches then turn into confident, wrong forecasts. It is cheaper to stop them at the door.

## Result

The gate caught 89% of damaged batches and raised 0 false alarms on 200 clean ones. Wrong units were hardest to spot: it caught 60% of them, because small shifts look like ordinary change.

| Damaged batches caught | |
|---|---|
| Duplicates | 100% |
| Missing rows | 91% |
| Wrong units | 60% |

## Run it

```bash
pip install -e ".[test]"
pytest
python run.py
```

`run.py` repeats the experiment with a fixed seed and writes `results.json`.

## How it works

1. State what a good daily batch looks like: sites, hours, ranges, lateness and usual level.
2. Check each batch and list the reasons for any rejection in plain words.
3. Damage simulated batches in five ways, from mild to severe.
4. Count the faults caught and the false alarms on clean batches.

## Where it could be used

- A check before a forecasting or reporting job
- Monitoring sensor, network or meter data
- A starting point for data contracts

## What is in the repository

| File | Purpose |
|---|---|
| `src/gate/core.py` | The method and the experiment |
| `tests/` | Small cases worked out by hand, and cases that should fail |
| `run.py` | Repeats the experiment with a fixed seed |
| `results.json` | The figures reported above |
| `CITATION.cff` | How to cite this work |

## Limits

Thresholds are fixed. Live data would need limits that follow the season.

All data is simulated. This repository contains no employer or customer data.

## Author

Dr. Patrick Kuria, data scientist and researcher. [Portfolio](https://dr-patrickkuria.github.io)
