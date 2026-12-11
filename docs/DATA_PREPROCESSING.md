# Data preprocessing

## Feature contract
Use only Age, Gender, Heart rate, Systolic blood pressure, Diastolic blood pressure, Blood sugar, CK-MB and Troponin as candidate predictors. Encode Result negative as 0 and positive as 1. Exclude Risk_Level and Recommendation. Reject unknown target labels and nonnumeric predictors.

## Quality checks
Inspect missing values, full-row duplicates and duplicate feature vectors. Duplicate feature vectors trigger assertions in modelling notebooks; grouped evaluation would be required if rows correspond to the same patient. Lack of duplicate vectors does not prove independent patients. Verify extreme measurements against the source rather than silently correcting them.

## Training boundaries
For notebooks 01, 03, 04 and 05, fit median imputation and standardization on training partitions only. Use imbalanced-learn pipelines when resampling. Never oversample validation folds or preprocess the complete dataset before cross-validation. Notebook 06 expects complete numeric data and uses an unscaled tree.

## Categorical and clinical semantics
Gender is numerically encoded but the category semantics remain unknown. Standard SMOTE can create fractional values; this is a limitation of the current exploratory benchmark. A future categorical-aware pipeline should explicitly preserve category semantics and be separately evaluated. Clinical units and timing are unknown; no conversion, medical cutoff or imputation rule is justified without source documentation.

## Leakage controls
Use an explicit allowlist, report biomarker ablation, keep preprocessing inside folds and tune within inner folds. This mitigates some procedural leakage but does not resolve label-definition leakage, measurement timing or patient overlap.
