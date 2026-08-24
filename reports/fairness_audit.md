# PlaceMux Fairness Audit

Overall fairness gate: **PASS**

## Group results

| group   |   count |   selection_rate |   tpr |   fpr |
|:--------|--------:|-----------------:|------:|------:|
| A       |       8 |              0.5 |  0.75 |  0.25 |
| B       |       8 |              0.5 |  0.75 |  0.25 |

## Launch checks

- Selection-rate ratio: **1.0** (minimum 0.80)
- TPR gap: **0.0** (maximum 0.10)
- FPR gap: **0.0** (maximum 0.10)

## Result

All required fairness checks pass on the launch-rehearsal dataset.
The sample is intentionally small and is only evidence for the rehearsal. Production monitoring is still required.