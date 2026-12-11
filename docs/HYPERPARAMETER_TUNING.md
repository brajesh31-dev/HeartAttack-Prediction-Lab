# Nested hyperparameter tuning

Outer evaluation: five stratified folds, shuffled with seed 42. Inner grid search: three stratified folds, shuffled with seed 17, optimized for balanced accuracy. All preprocessing is fitted within the appropriate training fold. No resampling in this search.

Logistic grid: C in {0.1,1,10}, class_weight in {None,balanced}. Decision tree grid: max_depth in {2,4,6,None}, min_samples_leaf in {1,5,15}. All five logistic outer fits selected C=10; two selected balanced weights. Four tree fits selected depth 4 and one selected depth 2. Three selected min_samples_leaf=5 and two selected 1.

| Model | Balanced accuracy | Macro F1 | ROC-AUC | Mean fold AP | Pooled AP |
|---|---:|---:|---:|---:|---:|
| Logistic | .8069 | .7951 | .8965 | .9376 | .9388 |
| Tree | .9869 | .9864 | .9867 | .9867 | .9886 |

Confusion matrices at default probability threshold 0.5, rows actual negative/positive and columns predicted negative/positive:

- Logistic: [[425,84],[179,631]]
- Tree: [[502,7],[10,800]]

The matrices use pooled out-of-fold predictions from separately fitted models. Mean fold metrics can differ from pooled metrics. Results are exploratory and no external test set or patient-group identifier is available. Threshold 0.5 is not a clinical operating point. No validated estimate of future heart attack risk. Core evaluation executed locally with scikit-learn 1.8.0 and imbalanced-learn 0.14.1; full notebook execution and plots remain unverified.
