# Quality checks for network telemetry

![Quality checks for network telemetry](cover.png)

Which data faults can be caught before they reach a model?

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

The method is in `src/gate/core.py`, with a short note on each function. The tests in `tests/` check it against small cases worked out by hand and against cases that should fail.

## Limits

Thresholds are fixed. Live data would need limits that follow the season.

All data is simulated. This repository contains no employer or customer data.
