# Research figures and reports

Run notebooks/06_explainability.ipynb using an authorized local dataset to generate the following files in reports/generated:

| File | Content |
|---|---|
| permutation.png | Held-out permutation importance |
| shap.png | Aggregate absolute SHAP importance |
| pdp.png | First-fold partial dependence plots |
| calibration.png | Pooled out-of-fold calibration diagram |
| feature_importance.csv | Aggregate feature metrics |
| calibration_metrics.csv | Raw and calibrated evaluation metrics |

All generated outputs are ignored by Git. No individual observations or fitted model are published. See docs/EXPLAINABLE_ML.md for the measured aggregate results and limitations.
