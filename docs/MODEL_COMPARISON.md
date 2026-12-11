# Exploratory model comparison

Local run: scikit-learn 1.8.0, pandas 2.2.3. Five-fold stratified CV, shuffle enabled, seed 42. Median imputation and scaling are fitted within folds. No hyperparameter search or independent holdout. Values are mean scores rounded to four decimals.

| Classifier | Accuracy | Balanced accuracy | F1 | ROC-AUC |
|---|---:|---:|---:|---:|
| Dummy | .6141 | .5000 | .7609 | .5000 |
| Logistic regression | .7968 | .7860 | .8339 | .8811 |
| Decision tree | .9856 | .9853 | .9882 | .9881 |
| Random forest | .9856 | .9864 | .9882 | .9966 |
| Extra trees | .9128 | .9097 | .9282 | .9722 |
| HistGradientBoosting | .9856 | .9857 | .9882 | .9940 |
| SVM | .7346 | .7175 | .7854 | .8208 |
| KNN | .6482 | .6369 | .7052 | .6931 |
| Gaussian NB | .6846 | .7421 | .6517 | .8641 |

## Feature ablation: mean accuracy

| Classifier | All eight features | Without biomarkers | Biomarkers only |
|---|---:|---:|---:|
| Dummy | .6141 | .6141 | .6141 |
| Logistic regression | .7968 | .6490 | .8021 |
| Decision tree | .9856 | .6338 | .9818 |
| Random forest | .9856 | .6217 | .9841 |

The strong biomarker dependence is consistent with several possibilities, including current-event measurement or label-construction leakage. It does not prove the label-generation mechanism. No clinical performance claims or model release. Results are distinct from the supplied manuscript; original results have not been replicated.
