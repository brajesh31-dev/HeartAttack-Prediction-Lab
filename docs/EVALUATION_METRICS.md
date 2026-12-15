# Evaluation metrics

Let TP, TN, FP and FN describe agreement with the observed binary Result label, with positive encoded as 1.

| Metric | Definition | Interpretation |
|---|---|---|
| Accuracy | (TP + TN) / total | Overall label agreement |
| Precision | TP / (TP + FP) | Fraction of positive predictions with positive labels |
| Recall | TP / (TP + FN) | Fraction of positive labels recovered |
| Specificity | TN / (TN + FP) | Fraction of negative labels recovered |
| Balanced accuracy | (recall + specificity) / 2 | Equal weighting of the two classes |
| F1 | Harmonic mean of precision and recall | Positive-class summary |
| Macro F1 | Mean of the two class-specific F1 values | Equal class weighting |
| ROC-AUC | Area under the ROC curve | Ranking discrimination |
| Average precision | Recall-weighted precision summary | Positive-label ranking performance |
| Brier score | Mean squared probability error | Probabilistic label agreement |
| Log loss | Mean negative log assigned true-label probability | Penalizes confident errors |

Undefined precision or F1 requires an explicit zero-division convention. Report class counts and the chosen convention.

## Aggregation
The model comparison reports means across five folds. Nested tuning also reports pooled out-of-fold confusion matrices. The explainability notebook pools probabilities for calibration metrics. Mean-fold and pooled metrics are not interchangeable; positive F1 is not macro F1. ROC-AUC does not establish calibration, and calibration does not establish clinical utility. No validated medical threshold exists for this project.

## Worked example: fold means and pooled counts

Use invented counts to see the arithmetic. These are not measurements, patient records, model results or a recommended threshold.

| Fold | Positive labels | True positives | Recall |
| --- | ---: | ---: | ---: |
| A | 2 | 1 | 1 / 2 = 0.50 |
| B | 8 | 8 | 8 / 8 = 1.00 |

The equal-weight mean of the two fold recalls is 0.75. Pooling their predictions gives 9 true positives from 10 positive labels, so pooled recall is 0.90. Neither calculation is inherently wrong: the first weights folds equally, the second weights by the number of positives. Always name which aggregation you used and give the denominator. This intentionally uneven two-fold example illustrates the distinction; it does not describe the notebook's actual stratified folds.

## Read an evaluation before comparing models

1. Check the target definition and positive label. Here `Result = 1` represents agreement with the observed data label, not a forecast of an event.
2. Identify whether scores are from held-out predictions or training folds. Resampling and tuning belong inside training folds; never silently balance the evaluation set.
3. Compare the same metric on the same split and aggregation basis. Accuracy can conceal minority-label behavior; ranking metrics can be high even when predicted probabilities are poorly calibrated.
4. Keep the scope of a conclusion narrow. Internal folds, calibration plots and biomarker ablation are research evidence, not threshold selection or patient-level guidance. Dataset provenance, timing and leakage risks must be resolved independently.

See [limitations](LIMITATIONS.md) and [reproducibility](REPRODUCIBILITY.md) for evidence boundaries.
