# Limitations

- Dataset provenance, licensing, clinical units and label construction are unverified.
- The supplied manuscript's notebook references a different dataset and target.
- The 1,319 observations may not represent independent patients; patient IDs and temporal ordering are unavailable.
- Internal cross-validation does not establish external, prospective or temporal validity.
- Biomarker dependence may reflect contemporaneous diagnosis or target-definition leakage.
- Extreme heart-rate values require source validation.
- Numeric demographic encoding lacks verified semantics; standard SMOTE may create fractional categorical values.
- Repeated exploratory experiments on the same dataset may bias model selection.
- SHAP describes model contributions rather than causal effects. Partial dependence can combine unrealistic feature values.
- Subgroup performance and fairness have not been established.
- Calibration is internal and concerns the observed label only.
- Complete notebook execution, dependency resolution and automated CI remain unverified.

## Implications
Do not use this repository for diagnosis, prognosis, screening, triage, treatment or patient-specific risk scoring. A future clinical study would require an appropriate design, authorized representative data, independent validation and relevant oversight. No trained clinical model is distributed.
