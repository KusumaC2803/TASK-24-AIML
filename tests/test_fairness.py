import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import pandas as pd
from fairness_audit import audit

def sample():
    return pd.read_csv(Path(__file__).resolve().parents[1] / "data" / "fairness_sample.csv")

def test_fairness_checks_pass():
    _, summary = audit(sample())
    assert summary["passed"] is True

def test_group_metrics_have_two_groups():
    metrics, _ = audit(sample())
    assert set(metrics["group"]) == {"A", "B"}
    assert len(metrics) == 2
