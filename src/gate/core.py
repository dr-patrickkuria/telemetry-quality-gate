"""Stop bad telemetry batches before they reach a forecasting model."""
from dataclasses import dataclass
import numpy as np
import pandas as pd


@dataclass(frozen=True)
class Contract:
    sites: int = 50
    max_missing: float = 0.05
    max_late: float = 0.05
    late_after_hours: float = 6
    max_load: float = 100
    max_shift: float = 0.25


def check(batch, contract, usual_load):
    """Return the reasons to reject one day of hourly data. Empty means accept."""
    needed = {"site", "hour", "load", "arrived"}
    if not needed <= set(batch.columns):
        return ["missing columns: " + ", ".join(sorted(needed - set(batch.columns)))]
    problems = []
    if batch.duplicated(["site", "hour"]).any():
        problems.append("duplicate site hours")
    valid = batch.dropna(subset=["load"]).drop_duplicates(["site", "hour"])
    if 1 - len(valid) / (contract.sites * 24) > contract.max_missing:
        problems.append("incomplete")
    if (batch["arrived"] - batch["hour"] > contract.late_after_hours).mean() > contract.max_late:
        problems.append("late")
    if ((valid["load"] < 0) | (valid["load"] > contract.max_load)).any():
        problems.append("load out of range")
    if len(valid) and abs(valid["load"].mean() / usual_load - 1) > contract.max_shift:
        problems.append("load level shifted")
    return problems


def clean_batch(rng, sites=50):
    site, hour = np.divmod(np.arange(sites * 24), 24)
    load = np.clip(40 + 15 * np.sin((hour - 8) * np.pi / 12) + rng.normal(0, 5, len(site)), 0, 100)
    frame = pd.DataFrame({"site": site, "hour": hour, "load": load,
                          "arrived": hour + rng.exponential(1, len(site))})
    return frame[rng.random(len(frame)) > 0.01].reset_index(drop=True)


def damage(batch, kind, rng):
    """Add one fault of random severity, including mild ones."""
    b = batch.copy()
    rows = rng.random(len(b)) < rng.uniform(0.02, 0.3)
    if kind == "missing":
        return b[~rows]
    if kind == "late":
        b.loc[rows, "arrived"] += 12
    elif kind == "duplicate":
        b = pd.concat([b, b[rows]])
    elif kind == "range":
        b.loc[rows, "load"] = -1
    elif kind == "units":
        b["load"] *= rng.uniform(0.5, 0.9)
    return b


def experiment(per_kind=100, seed=9):
    rng = np.random.default_rng(seed)
    contract, usual = Contract(), 40.0
    kinds = ("missing", "late", "duplicate", "range", "units")
    caught = {k: sum(bool(check(damage(clean_batch(rng), k, rng), contract, usual))
                     for _ in range(per_kind)) / per_kind for k in kinds}
    false = sum(bool(check(clean_batch(rng), contract, usual)) for _ in range(per_kind * 2))
    return {"batches_per_fault": per_kind, "caught": caught,
            "overall": round(float(np.mean(list(caught.values()))), 3),
            "false_alarms": false, "clean_batches": per_kind * 2}
