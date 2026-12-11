# Model card — experimental decision tree

## Intended use
Reproducible educational comparison of classifiers for the binary Result label in a supplied cardiovascular dataset. Maintainer: Brajesh Kumar (new implementation and repository maintenance). Not intended for patient diagnosis, prognosis, triage, treatment or clinical deployment.

## Model
Scikit-learn decision tree, max_depth=4, random_state=42. Candidate predictors: age, gender, heart rate, systolic and diastolic blood pressure, blood sugar, CK-MB and troponin. Result is the target. Risk_Level and Recommendation are excluded. The repository distributes research code, not a fitted clinical model.

## Evaluation
1,319 records; 810 positive and 509 negative labels. Five-fold internal stratified CV. No external test cohort or patient grouping information. Pooled out-of-fold balanced accuracy .985351 in the explainability experiment. Strong biomarker reliance and unknown label construction may inflate agreement. The Random Forest feature-ablation experiment also showed a pronounced drop when both biomarkers were excluded (see MODEL_COMPARISON.md).

## Risks and limitations
Clinical units, sampling, temporal sequence, data provenance, target definition, demographic encoding and patient-level independence remain unverified. Extreme values require source validation. Subgroup performance and generalization are not established. High internal performance cannot demonstrate future-event risk prediction. Calibration measures agreement with dataset labels only. Do not deploy for real patient input or decisions.

## Publication boundary
Dataset, supplied manuscript and original notebook remain outside the public repository pending redistribution permission. Preserve existing authorship. No fitted model, clinical claim or license for third-party materials is released. See RELEASE-BLOCKERS.md.
