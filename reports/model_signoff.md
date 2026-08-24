# PlaceMux Model Sign-off

**Task:** 24 - Launch Rehearsal  
**Area:** AI / ML  
**Model use:** Candidate-to-job matching / shortlist recommendation  
**Review status:** **APPROVED WITH LIMITATIONS**  
**Review date:** 24 August 2026

## Sign-off checklist

- [x] Fairness dataset reviewed
- [x] Group-wise selection rates checked
- [x] True-positive-rate gap checked
- [x] False-positive-rate gap checked
- [x] Fairness thresholds documented
- [x] Audit result recorded
- [x] Known limitations documented
- [x] Launch monitoring requirement documented

## Final decision

The launch-rehearsal fairness gate passed. The model can move to launch from the fairness-review point of view, with the limitations below carried into production monitoring.

## Remaining limitations / risks

1. The rehearsal dataset is small and should not be treated as a full population study.
2. Only the available group field is evaluated in this exercise. Intersectional groups need a larger dataset.
3. Fairness metrics can change as applicant and job distributions change.
4. A passing statistical check does not prove that the model is fair in every context.
5. Production performance and fairness should be reviewed after launch and after major model/data changes.

## Launch conditions

- Keep the current model version traceable to the registry entry from the previous MLOps task.
- Run the same fairness checks on the production validation sample before a new model is promoted.
- Re-open the sign-off if any fairness gate fails or if the input population changes materially.
- Keep audit outputs with the model release evidence.

**ML Engineer:** Kusuma C  
**Decision:** Approved with limitations
