<p align="center">
  <img src="assets/branding/banner.svg" alt="HeartAttack Prediction Lab — comparative machine learning research" width="100%">
</p>

<h1 align="center">HeartAttack Prediction Lab</h1>

<p align="center"><strong>Exploratory data analysis · Comparative modelling · Explainable machine learning</strong></p>

<p align="center">
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&amp;logo=python&amp;logoColor=white" alt="Python"></a>
  <a href="https://jupyter.org/"><img src="https://img.shields.io/badge/Jupyter-F37626?style=flat-square&amp;logo=jupyter&amp;logoColor=white" alt="Jupyter"></a>
  <a href="https://scikit-learn.org/"><img src="https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&amp;logo=scikitlearn&amp;logoColor=white" alt="scikit-learn"></a>
  <a href="https://pandas.pydata.org/"><img src="https://img.shields.io/badge/pandas-150458?style=flat-square&amp;logo=pandas&amp;logoColor=white" alt="pandas"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-16a34a?style=flat-square" alt="MIT license"></a>
  <img src="https://img.shields.io/badge/Scope-Research%20only-475569?style=flat-square" alt="Research only">
</p>

<p align="center">
  <a href="https://brajesh31-dev.github.io/HeartAttack-Prediction-Lab/">Research showcase</a> ·
  <a href="#overview">Overview</a> ·
  <a href="#notebook-collection">Notebooks</a> ·
  <a href="#recorded-research-results">Results</a> ·
  <a href="#getting-started">Installation</a> ·
  <a href="docs/README.md">📚 Documentation</a> ·
  <a href="docs/REPRODUCIBILITY.md#what-can-be-reproduced-without-data">🧪 Synthetic verification</a>
</p>

> [!IMPORTANT]
> This project evaluates an observed heart-attack-related dataset label. It is **not** a clinically validated predictor of future heart attacks, a diagnostic tool or medical advice. No fitted clinical model or real-patient inference service is provided.

## Overview

HeartAttack Prediction Lab is a Python and Jupyter research workspace maintained by [Brajesh Kumar](https://github.com/brajesh31-dev). Its focus is reproducible comparison of classification methods, examination of dataset quality, training-only class balancing, nested hyperparameter search and held-out model interpretation.

The newly implemented experiments use the supplied CSV's binary `Result` label. They are distinct from the supplied research manuscript and original notebook, which expect another dataset filename and target. The original study has not been replicated. Original artifacts and their existing authorship remain unchanged in the private source copy.

### Research at a glance

| Dataset records | Candidate features | Extended benchmark models | Research notebooks |
|---:|---:|---:|---:|
| 1,319 | 8 | 9 | 6 |

The counts and scores on this page come from the repository's recorded local experiments. All six notebooks passed end-to-end fictional-data CI on commit 23ee353; full authorized-data execution and independent cohort validation remain outstanding.

## Research objectives

- Inspect numerical distributions, label imbalance, duplicates and extreme measurements.
- Compare classifiers against a dummy baseline using stratified cross-validation.
- Exclude target-related fields and fit preprocessing and resampling within training folds.
- Assess feature dependence through biomarker ablation, permutation importance and SHAP.
- Separate inner hyperparameter selection from outer evaluation.
- Compare discrimination, classification errors and probability calibration without implying clinical validity.

## Notebook collection

| Notebook | Research focus |
|---|---|
| [01 — Classification baseline](notebooks/01_classification_baseline.ipynb) | Initial classifier comparison and fold-local preprocessing |
| [02 — Exploratory data analysis](notebooks/02_exploratory_data_analysis.ipynb) | Dataset structure, distributions, correlations and anomalies |
| [03 — Model comparison](notebooks/03_model_comparison.ipynb) | Nine classifiers and feature ablation |
| [04 — Class imbalance](notebooks/04_class_imbalance.ipynb) | Class weights, SMOTE and random undersampling |
| [05 — Nested tuning](notebooks/05_nested_tuning.ipynb) | Inner grid search, ROC/PR curves and confusion matrices |
| [06 — Explainability](notebooks/06_explainability.ipynb) | Held-out SHAP, permutation importance, partial dependence and calibration |

## Dataset and feature contract

The recorded local dataset inspection describes 810 positive and 509 negative labels, with 11 columns. Only eight numeric columns are candidate predictors.

| Role | Fields |
|---|---|
| Candidate demographic and vital features | Age, Gender, Heart rate, Systolic blood pressure, Diastolic blood pressure, Blood sugar |
| Candidate biomarkers | CK-MB, Troponin |
| Target | Result (negative = 0, positive = 1) |
| Excluded | Risk_Level, Recommendation |

The measurement units, category semantics, patient grouping, collection period and label-generation procedure remain unverified. Extreme values require investigation against the source. The dataset is not publicly redistributed here; obtain authorized access independently.

See [data dictionary](docs/DATA_DICTIONARY.md), [provenance](docs/DATA_PROVENANCE.md) and [preprocessing](docs/DATA_PREPROCESSING.md).

## Research architecture

```mermaid
flowchart TD
    A[Authorized local CSV] --> B[Schema and data quality]
    B --> C[Feature allowlist and target]
    B --> D[Exploratory analysis]
    C --> E[Stratified outer folds]
    E --> F[Training-only preprocessing]
    F --> G[Optional balancing or inner tuning]
    G --> H[Classifier fit]
    H --> I[Held-out evaluation]
    H --> J[Held-out explanations]
    I --> K[Aggregate reports]
    J --> K
```

The system consists of independent notebooks and aggregate research documentation. No database, web API or patient-facing model endpoint exists. [Architecture details](docs/ARCHITECTURE.md) and [methodology](docs/METHODOLOGY.md).

## Recorded research results

### Comparative model benchmark

<img src="assets/charts/model-comparison.svg" alt="Recorded five-fold accuracy: Random Forest, Decision Tree and HistGradientBoosting 98.56 percent; dummy baseline 61.41 percent." width="100%">

| Model | Accuracy | Balanced accuracy | Positive F1 | ROC-AUC |
|---|---:|---:|---:|---:|
| Random Forest | 98.56% | 98.64% | .9882 | .9966 |
| Decision Tree | 98.56% | 98.53% | .9882 | .9881 |
| HistGradientBoosting | 98.56% | 98.57% | .9882 | .9940 |
| Extra Trees | 91.28% | 90.97% | .9282 | .9722 |
| Logistic Regression | 79.68% | 78.60% | .8339 | .8811 |
| SVM | 73.46% | 71.75% | .7854 | .8208 |
| Gaussian Naive Bayes | 68.46% | 74.21% | .6517 | .8641 |
| KNN | 64.82% | 63.69% | .7052 | .6931 |
| Dummy baseline | 61.41% | 50.00% | .7609 | .5000 |

Source: [recorded model comparison](docs/MODEL_COMPARISON.md). Mean five-fold scores, not an independent test result.

### Biomarker ablation

<img src="assets/charts/feature-ablation.svg" alt="Random Forest accuracy: all features 98.56 percent, without both biomarkers 62.17 percent, biomarkers only 98.41 percent." width="100%">

Strong biomarker dependence raises questions about measurement timing and label construction. It does not establish a reliable prospective prediction system.

### Class balancing and nested optimization

The recorded Logistic Regression experiment improved balanced accuracy from 78.60% to 80.55% with SMOTE, while macro F1 fell from .7860 to .7795. Standard SMOTE can interpolate categorical encodings; categorical-aware resampling remains a potential extension.

Nested cross-validation uses five outer folds and three inner folds for model selection. The recorded tuned Decision Tree mean balanced accuracy was 98.69%. These are internal exploratory measurements.

[Class imbalance experiments](docs/CLASS_IMBALANCE.md) · [Nested tuning](docs/HYPERPARAMETER_TUNING.md) · [Metric definitions](docs/EVALUATION_METRICS.md)

### Explainability and calibration

| Feature | Mean absolute SHAP contribution |
|---|---:|
| Troponin | .375211 |
| CK-MB | .178507 |
| Gender | .008204 |
| Blood sugar | .001811 |
| Diastolic blood pressure | .001047 |
| Systolic blood pressure | .000761 |
| Age | .000000 |
| Heart rate | .000000 |

Two biomarkers account for approximately 97.9% of aggregate absolute SHAP importance in the recorded tree experiment. SHAP describes model reliance, not causation. Sigmoid calibration improved recorded log loss, but not Brier score or default-threshold balanced accuracy.

[Explainable ML](docs/EXPLAINABLE_ML.md) · [Model card](docs/MODEL_CARD.md) · [Generated report specification](reports/README.md)

## Technology stack

| Layer | Tools |
|---|---|
| Language and environment | Python, JupyterLab |
| Data processing | pandas, NumPy |
| Classification and validation | scikit-learn |
| Resampling | imbalanced-learn |
| Interpretation | SHAP, permutation importance |
| Visualization | matplotlib, repository SVG assets |
| Documentation | Markdown, Mermaid |

## Getting started

Clone the research code and create an isolated environment:

```bash
git clone https://github.com/brajesh31-dev/HeartAttack-Prediction-Lab.git
cd HeartAttack-Prediction-Lab
python -m venv .venv
```

Activate with `source .venv/bin/activate` on POSIX or `.venv\Scripts\Activate.ps1` on PowerShell.

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip check
python -m jupyter lab
```

Place an authorized local copy of `Heart_Attack_Risk_Levels_Dataset.csv` under `data/`. Run the notebooks in numeric order using a fresh kernel for each. The public repository does not supply this file. Dependency ranges are not a complete lockfile; a clean Python 3.11 CI installation and pip check passed on commit 23ee353. Subsequent changes require fresh checks.

[Installation guide](docs/INSTALLATION.md) · [Reproducibility checklist](docs/REPRODUCIBILITY.md)

## Repository structure

```text
HeartAttack-Prediction-Lab/
├── assets/       # Local branding and aggregate SVG charts
├── data/         # Local dataset placement guide
├── docs/         # Research and technical documentation
├── notebooks/    # Six research notebooks
├── reports/      # Generated output specification
├── requirements.txt
├── README.md
├── CHANGELOG.md
├── CONTRIBUTING.md
├── SECURITY.md
└── ROADMAP.md
```

## Documentation

| Category | Guides |
|---|---|
| Setup | [Installation](docs/INSTALLATION.md), [Structure](docs/PROJECT_STRUCTURE.md), [FAQ](docs/FAQ.md) |
| Research | [Methodology](docs/METHODOLOGY.md), [Findings](docs/RESEARCH_FINDINGS.md), [Metrics](docs/EVALUATION_METRICS.md) |
| Data | [Dictionary](docs/DATA_DICTIONARY.md), [Provenance](docs/DATA_PROVENANCE.md), [Preprocessing](docs/DATA_PREPROCESSING.md) |
| Evaluation | [Comparison](docs/MODEL_COMPARISON.md), [Resampling](docs/CLASS_IMBALANCE.md), [Tuning](docs/HYPERPARAMETER_TUNING.md) |
| Responsible research | [Model card](docs/MODEL_CARD.md), [Limitations](docs/LIMITATIONS.md), [Privacy](docs/PRIVACY.md) |
| Engineering | [Architecture](docs/ARCHITECTURE.md), [Testing](docs/TESTING.md), [Release process](docs/RELEASE_PROCESS.md) |
| Community | [Contributing](CONTRIBUTING.md), [Security](SECURITY.md), [Support](SUPPORT.md), [Conduct](CODE_OF_CONDUCT.md) |

[Browse the full documentation index](docs/README.md).

## Verification and release status

| Area | Status |
|---|---|
| Notebook implementation | Six notebooks present |
| Core local experiments | Previously recorded as executed |
| Full committed notebook execution | Passed on fictional data; authorized-data run pending |
| CI and automated smoke suite | Passed on deployed commit 452a057; subsequent changes require recheck |
| Dependency audit | No known vulnerabilities found on 452a057 |
| CodeQL analysis | Python, JavaScript and Actions jobs passed; native alerts require review |
| Full-history secret detection | 87 commits scanned, no leaks detected on 452a057 |
| Independent clinical validation | Not established |
| Research showcase | GitHub Pages deployment passed; independent live access unverified |
| Original source permissions | Unresolved |
| Versioned release | Not published |

See [Pages deployment](https://github.com/brajesh31-dev/HeartAttack-Prediction-Lab/actions/runs/48775200373), [CodeQL](https://github.com/brajesh31-dev/HeartAttack-Prediction-Lab/actions/runs/48775200365), [secret detection](https://github.com/brajesh31-dev/HeartAttack-Prediction-Lab/actions/runs/48775200343), [Research CI](https://github.com/brajesh31-dev/HeartAttack-Prediction-Lab/actions/runs/48775200392), [dependency audit](https://github.com/brajesh31-dev/HeartAttack-Prediction-Lab/actions/runs/48775200379), [testing evidence](docs/TESTING.md), [release blockers](docs/RELEASE-BLOCKERS.md) and [roadmap](ROADMAP.md).

## License

The newly developed project code and accompanying original documentation are available under the [MIT License](LICENSE), copyright (c) 2026 Brajesh Kumar. Third-party dependencies retain their own licenses. The license does not cover the supplied original manuscript, original notebook or dataset, which are not redistributed here. See [licensing scope](docs/LICENSING.md).

## Maintainer and provenance

**Brajesh Kumar** — repository maintenance and new development. [GitHub profile](https://github.com/brajesh31-dev).

The supplied original manuscript, notebook and dataset remain outside the public repository while their redistribution rights are unresolved. Their original authorship and notices are preserved. The current repository does not assert ownership of those materials or apply a blanket MIT license to them. No clinical model is distributed.

<p align="center"><img src="assets/branding/logo.svg" width="64" alt="HeartAttack Prediction Lab mark"></p>
<p align="center"><strong>Analyze carefully. Evaluate transparently. Explain responsibly.</strong></p>
