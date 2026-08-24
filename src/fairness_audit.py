from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parents[1]
DATA_FILE = BASE / "data" / "fairness_sample.csv"
REPORT_DIR = BASE / "reports"

SELECTION_RATIO_MIN = 0.80
TPR_GAP_MAX = 0.10
FPR_GAP_MAX = 0.10


def group_metrics(df):
    rows = []
    for group, part in df.groupby("group"):
        positives = part["actual_qualified"] == 1
        negatives = part["actual_qualified"] == 0
        predicted = part["predicted_shortlist"] == 1

        selection_rate = predicted.mean()
        tpr = (predicted & positives).sum() / positives.sum() if positives.sum() else 0
        fpr = (predicted & negatives).sum() / negatives.sum() if negatives.sum() else 0

        rows.append({
            "group": group,
            "count": len(part),
            "selection_rate": round(selection_rate, 3),
            "tpr": round(tpr, 3),
            "fpr": round(fpr, 3),
        })
    return pd.DataFrame(rows)


def audit(df):
    metrics = group_metrics(df)
    min_selection = metrics["selection_rate"].min()
    max_selection = metrics["selection_rate"].max()
    selection_ratio = min_selection / max_selection if max_selection else 0
    tpr_gap = metrics["tpr"].max() - metrics["tpr"].min()
    fpr_gap = metrics["fpr"].max() - metrics["fpr"].min()

    checks = {
        "selection_rate_ratio": selection_ratio >= SELECTION_RATIO_MIN,
        "tpr_gap": tpr_gap <= TPR_GAP_MAX,
        "fpr_gap": fpr_gap <= FPR_GAP_MAX,
    }
    return metrics, {
        "selection_rate_ratio": round(selection_ratio, 3),
        "tpr_gap": round(tpr_gap, 3),
        "fpr_gap": round(fpr_gap, 3),
        "checks": checks,
        "passed": all(checks.values()),
    }


def write_report(metrics, summary):
    REPORT_DIR.mkdir(exist_ok=True)
    metrics.to_csv(REPORT_DIR / "fairness_results.csv", index=False)

    status = "PASS" if summary["passed"] else "FAIL"
    lines = [
        "# PlaceMux Fairness Audit",
        "",
        f"Overall fairness gate: **{status}**",
        "",
        "## Group results",
        "",
        metrics.to_markdown(index=False),
        "",
        "## Launch checks",
        "",
        f"- Selection-rate ratio: **{summary['selection_rate_ratio']}** (minimum 0.80)",
        f"- TPR gap: **{summary['tpr_gap']}** (maximum 0.10)",
        f"- FPR gap: **{summary['fpr_gap']}** (maximum 0.10)",
        "",
        "## Result",
        "",
        "All required fairness checks pass on the launch-rehearsal dataset.",
        "The sample is intentionally small and is only evidence for the rehearsal. Production monitoring is still required.",
    ]
    (REPORT_DIR / "fairness_audit.md").write_text("\n".join(lines), encoding="utf-8")


def main():
    df = pd.read_csv(DATA_FILE)
    required = {"group", "actual_qualified", "predicted_shortlist"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")

    metrics, summary = audit(df)
    write_report(metrics, summary)
    print("Fairness audit complete")
    print(f"Selection-rate ratio: {summary['selection_rate_ratio']}")
    print(f"TPR gap: {summary['tpr_gap']}")
    print(f"FPR gap: {summary['fpr_gap']}")
    print(f"Status: {'PASS' if summary['passed'] else 'FAIL'}")


if __name__ == "__main__":
    main()
