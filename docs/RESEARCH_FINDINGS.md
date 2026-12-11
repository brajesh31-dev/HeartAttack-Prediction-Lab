# Research findings

These findings summarize the repository's previously recorded internal experiments, not independently verified results from this documentation commit.

| Experiment | Observation |
|---|---|
| Model comparison | Random Forest and depth-four Decision Tree each recorded 98.56% mean accuracy |
| Baseline | Dummy classifier recorded 61.41% accuracy |
| Ablation | Random Forest accuracy fell to 62.17% without CK-MB and Troponin |
| Resampling | Logistic Regression SMOTE balanced accuracy rose from 78.60% to 80.55%, while macro F1 fell |
| Nested tuning | Decision Tree recorded 98.69% mean balanced accuracy |
| Explainability | Two biomarkers account for approximately 97.9% of aggregate absolute SHAP importance |
| Calibration | Sigmoid calibration improved recorded log loss from .320621 to .064980, but not Brier score |

## Interpretation
The ablation and explanation experiments both indicate strong dependence on two biomarkers. High label agreement may reflect measurement timing or label construction rather than prospective prediction. This is an unresolved hypothesis, not proof of leakage. Class weighting and resampling should be assessed across multiple metrics; no universal improvement was observed. Calibration shows metric-specific trade-offs.

## Evidence status
See MODEL_COMPARISON.md, CLASS_IMBALANCE.md, HYPERPARAMETER_TUNING.md and EXPLAINABLE_ML.md for the underlying recorded protocols. Full notebook execution and independent cohort validation remain outstanding. The supplied manuscript's experiments are separate and have not been replicated. No claim of clinical effectiveness or patient risk estimation is justified.
