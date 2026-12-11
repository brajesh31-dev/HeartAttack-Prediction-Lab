# Dataset dictionary

Observed file: Heart_Attack_Risk_Levels_Dataset.csv (1,319 rows, 11 columns). Dataset is not redistributed. Names and ranges are observed; units and collection procedures remain unverified.

| Column | Role | Observed range or values |
|---|---|---|
| Age | Candidate predictor | 14–103 |
| Gender | Candidate predictor; encoding unverified | 0, 1 |
| Heart rate | Candidate predictor; outliers require review | 20–1111 |
| Systolic blood pressure | Candidate predictor | 42–223 |
| Diastolic blood pressure | Candidate predictor | 38–154 |
| Blood sugar | Candidate predictor | 35–541 |
| CK-MB | Biomarker, timing unknown | 0.321–300 |
| Troponin | Biomarker, timing unknown | 0.001–10.3 |
| Result | Binary target | positive, negative |
| Risk_Level | Excluded from predictors | High, Moderate, Low |
| Recommendation | Excluded from predictors | Text |

No missing values, duplicate complete rows or duplicate eight-feature rows were observed. This does not establish patient uniqueness. Three heart-rate values exceed 200. Source verification is required before corrections. All 810 positive rows are High, as are two negative rows. This near-deterministic association makes Risk_Level inappropriate as a predictor.
