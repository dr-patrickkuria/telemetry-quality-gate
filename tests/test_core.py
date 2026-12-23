import numpy as np
import pandas as pd
from gate.core import Contract, check, clean_batch


def batch():
    return clean_batch(np.random.default_rng(0))


def test_clean_batch_passes():
    assert check(batch(), Contract(), 40) == []


def test_each_fault_is_named():
    b = batch()
    assert "duplicate site hours" in check(pd.concat([b, b.head(1)]), Contract(), 40)
    assert "incomplete" in check(b.head(600), Contract(), 40)
    assert "late" in check(b.assign(arrived=b.arrived + 10), Contract(), 40)
    assert "load out of range" in check(b.assign(load=b.load.where(b.index > 0, -5)), Contract(), 40)
    assert "load level shifted" in check(b.assign(load=b.load / 2), Contract(), 40)


def test_missing_column_and_empty_batch():
    assert check(batch().drop(columns="load"), Contract(), 40) == ["missing columns: load"]
    assert "incomplete" in check(batch().head(0), Contract(), 40)
