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
