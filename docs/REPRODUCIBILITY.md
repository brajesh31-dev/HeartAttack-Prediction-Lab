# Reproducibility

## Recorded experiment environment
The previous local experiment records identify pandas 2.2.3, scikit-learn 1.8.0, imbalanced-learn 0.14.1, SHAP 0.50.0, NumPy 2.3.5 and matplotlib 3.10.8. These are reported versions, not a tested complete dependency lock. Record Python, OS and all resolved dependencies when repeating experiments.

## Procedure
1. Obtain the authorized CSV and privately record its SHA-256, origin and version.
2. Clone the repository and record git rev-parse HEAD.
3. Follow INSTALLATION.md, run pip check and save pip freeze locally.
4. Run all six notebooks with fresh kernels in numeric order.
5. Verify shape, class counts, schema assertions and fold definitions. Expected seeds are 42 for outer folds and most models, 17 for inner tuning and calibration.
6. Compare results to the research documents, noting package differences, rounding and pooled versus mean-fold aggregation.
7. Inspect chart outputs and confirm no patient-level records or fitted models are added to Git.

## Reproduction standard
Reproduction of the recorded private-data research remains separate from CI. The automated suite executes the notebooks on fictional rows and must not be treated as an independent reproduction on the supplied records. Matching a previously recorded number does not independently validate the dataset or model. Any discrepancy must be logged rather than overwritten. Keep run date, commands, environment, warnings and output hashes in a private run record. The original manuscript uses a different target and dataset filename, and its experiments have not been reproduced.


## What can be reproduced without data

Use the [installation instructions](INSTALLATION.md) and the testing environment to check source notebook execution on the generated fixture:

```sh
python -m pip check
python scripts/check_notebooks.py
```

The check runs the authored notebooks against synthetic examples and enforces repository boundaries. Make this the first step when reporting a build or notebook error. The only evidence to publish is the dependency versions, commit, commands, test result, and a reproducible fixture or redacted error. Do not publish the original archive, local source CSV, individual predictions, sensitive charts or a fitted model. A passing run verifies the research workflow mechanically; it makes no claim about clinical accuracy or the quantitative result on the restricted dataset.
