# Class imbalance experiments

The local dataset contains 810 positive and 509 negative records. Five-fold stratified CV (shuffle, seed 42) with median imputation and scaling within training folds; samplers are fitted in an imbalanced-learn pipeline only during training. No validation fold is resampled. Models: logistic regression (max_iter=2000) and depth-four decision tree (seed 42). SMOTE and random undersampling use seed 42.

| Model | Strategy | Balanced accuracy | Macro F1 | ROC-AUC | Average precision |
|---|---|---:|---:|---:|---:|
| Logistic | None | .7860 | .7860 | .8811 | .9278 |
| Logistic | Weighted | .7986 | .7719 | .8810 | .9275 |
| Logistic | SMOTE | .8055 | .7795 | .8863 | .9311 |
| Logistic | Undersample | .7904 | .7635 | .8747 | .9237 |
| Tree | None | .9853 | .9848 | .9881 | .9877 |
| Tree | Weighted | .9853 | .9848 | .9881 | .9877 |
| Tree | SMOTE | .9853 | .9848 | .9911 | .9913 |
| Tree | Undersample | .9831 | .9824 | .9827 | .9836 |

Balanced accuracy equals macro recall in this binary setting. SMOTE improved logistic balanced accuracy but reduced macro F1. Standard SMOTE can interpolate Gender into non-category values; treat it as an exploratory benchmark, not an endorsed final pipeline. Investigate SMOTENC and verify feature semantics before interpreting synthetic observations. Scores are internal label agreement, not clinical performance.

Environment: pandas 2.2.3, scikit-learn 1.8.0, imbalanced-learn 0.14.1. Core evaluation code executed locally on the supplied CSV. Full uploaded notebook execution and figure rendering remain unverified. Dataset redistribution rights remain unresolved.
