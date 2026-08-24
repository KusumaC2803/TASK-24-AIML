# Task 24 - Launch Rehearsal | AI / ML Engineer

## PlaceMux Fairness Audit & Model Sign-off

This task closes the fairness review before launch. I kept the implementation simple so the checks are easy to understand and verify.

### What is included

- fairness checks for the candidate matching model
- group-wise selection rate, TPR and FPR
- fairness thresholds and pass/fail status
- final audit report
- model sign-off record
- limitations and remaining risks
- small test suite for the audit logic

### Run it

```bash
pip install -r requirements.txt
python src/fairness_audit.py
pytest -q
```

The script writes:

- `reports/fairness_results.csv`
- `reports/fairness_audit.md`

### Fairness checks used

| Check | Threshold |
|---|---:|
| Selection-rate ratio | >= 0.80 |
| TPR gap | <= 0.10 |
| FPR gap | <= 0.10 |

The thresholds are simple launch guardrails for this exercise. They do not mean that a model is automatically fair in every legal or social context.

### Sign-off

The model is marked **Approved with limitations** because the checks pass on the launch-rehearsal sample, while the sample is not large enough to represent every real-world population. Monitoring is still required after launch.

### Project structure

```text
Task24_Launch_Rehearsal_AIML/
├── data/
│   └── fairness_sample.csv
├── reports/
│   ├── fairness_audit.md
│   └── model_signoff.md
├── src/
│   └── fairness_audit.py
├── tests/
│   └── test_fairness.py
├── requirements.txt
└── README.md
```
