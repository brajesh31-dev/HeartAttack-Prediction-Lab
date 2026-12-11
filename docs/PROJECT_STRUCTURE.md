# Project structure

| Location | Responsibility |
|---|---|
| README.md | Entry point and research scope |
| requirements.txt | Python dependencies |
| .gitignore | Excludes local data, caches and generated artifacts |
| data/README.md | Authorized local dataset placement |
| notebooks/01_classification_baseline.ipynb | Initial five-classifier evaluation |
| notebooks/02_exploratory_data_analysis.ipynb | Data checks and descriptive plots |
| notebooks/03_model_comparison.ipynb | Extended benchmarking and feature ablation |
| notebooks/04_class_imbalance.ipynb | Training-only resampling and weighting |
| notebooks/05_nested_tuning.ipynb | Nested grid search, ROC/PR and confusion matrices |
| notebooks/06_explainability.ipynb | SHAP, permutation importance, PDP and calibration |
| reports/README.md | Generated-output specification |
| docs/ | Research and repository documentation |

Keep original source material outside public version control until permissions are verified. New notebooks should use numbered names, clear Markdown interpretation, no embedded individual records and empty output cells in public commits. Tests, scripts and a showcase are planned additions; do not treat them as existing functionality.
