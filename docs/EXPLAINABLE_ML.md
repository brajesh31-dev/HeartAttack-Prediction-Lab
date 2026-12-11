# Explainable machine learning

## Protocol
Five stratified folds, shuffle seed 42; depth-four decision tree, seed 42; all eight numeric features, no missing values in the supplied data. Permutation importance uses held-out rows, balanced accuracy and ten permutations per feature. Tree SHAP uses the positive-class probability output; reconstruction tolerance 1e-6 verified on all 1,319 held-out observations. No patient identifiers available for grouped validation.

| Feature | Mean absolute SHAP | Mean permutation score decrease |
|---|---:|---:|
| Troponin | .375211 | .386641 |
| CK-MB | .178507 | .189515 |
| Gender | .008204 | .006909 |
| Blood sugar | .001811 | -.000058 |
| Diastolic blood pressure | .001047 | .000309 |
| Systolic blood pressure | .000761 | .000000 |
| Age | .000000 | .000000 |
| Heart rate | .000000 | .000000 |

Troponin and CK-MB account for approximately 97.9% of the total mean absolute SHAP importance. Feature dependence may reflect label construction or measurement timing; it is not causal evidence. A negative permutation score may reflect noise. Partial dependence averages over feature combinations which may not be physiologically plausible.

## Calibration
Sigmoid calibration uses a three-fold stratified inner split (seed 17) within each outer training fold. The metrics below pool out-of-fold probabilities.

| Model | Brier | Log loss | ROC-AUC | Balanced accuracy |
|---|---:|---:|---:|---:|
| Raw | .013336 | .320621 | .987224 | .985351 |
| Sigmoid | .013345 | .064980 | .988736 | .982404 |

Log loss improves, but Brier score and default-threshold balanced accuracy do not. No external validation, clinical probability interpretation or medical threshold recommendation.

## Reproduction
The equivalent local analysis script was rerun successfully with SHAP 0.50.0, scikit-learn 1.8.0, NumPy 2.3.5, pandas 2.2.3 and matplotlib 3.10.8. Four charts rendered. The notebook version is newly authored and requires end-to-end execution verification. Local data and generated files are not redistributed.
