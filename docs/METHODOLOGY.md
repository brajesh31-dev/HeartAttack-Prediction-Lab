# Research methodology

## Research question
How do selected classifiers, training-only balancing strategies and feature subsets differ in their ability to reproduce the supplied binary Result label? The study is not designed to estimate future heart attack incidence or clinical benefit.

## Experimental design
1. Inspect the supplied CSV schema, class distribution, numeric ranges and duplicates.
2. Define eight candidate predictors and explicitly exclude Risk_Level and Recommendation.
3. Establish a majority-class dummy baseline and compare logistic regression, trees and other classifiers using shuffled five-fold stratified CV (seed 42).
4. Repeat selected classifiers on all features, biomarkers only, and without biomarkers.
5. Compare original training distribution, balanced class weights, SMOTE and random undersampling with identical outer splits.
6. Tune logistic regression and decision tree using three inner stratified folds (seed 17), balanced accuracy selection and five outer folds.
7. Explain held-out predictions from a depth-four tree using SHAP and permutation importance. Evaluate sigmoid calibration trained only on outer training data.

## Reporting
Report fold means, dispersion where implemented, positive-class F1 versus macro F1 distinctly, and pooled out-of-fold confusion matrices with their aggregation identified. Record parameters, versions and data provenance. See MODEL_COMPARISON.md, CLASS_IMBALANCE.md, HYPERPARAMETER_TUNING.md and EXPLAINABLE_ML.md for recorded results.

## Validity
Repeated comparison on the same dataset is exploratory, even when individual folds are held out. Nested CV controls selection within a specified search but not the broader choice of research hypotheses. External and temporal validation, patient grouping and label construction are unresolved. The original study has not been replicated because its expected dataset and target differ.
