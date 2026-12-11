# Installation

## Prerequisites
Use Python 3.11 in an isolated environment with JupyterLab. Allow sufficient local disk space for the scientific Python stack. Python 3.11 is a proposed supported target; the complete dependency matrix has not been verified.

## Setup
```sh
git clone https://github.com/brajesh31-dev/HeartAttack-Prediction-Lab.git
cd HeartAttack-Prediction-Lab
python -m venv .venv
```
Activate the environment with `source .venv/bin/activate` on POSIX or `.venv\Scripts\Activate.ps1` in PowerShell. Then:
```sh
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip check
python -m jupyter lab
```
Dependency ranges in requirements.txt are not a lockfile. Capture the resolved package versions for each run and compare them with the documented experimental environment.

## Data
Place an authorized local copy of Heart_Attack_Risk_Levels_Dataset.csv under data/. Do not download an arbitrary similarly named dataset: column semantics and labels may differ. Do not commit the file. The source manuscript and notebook are not included.

## Run
Open notebooks in numeric order and use Restart Kernel and Run All. Each notebook is designed to load the CSV independently. Review every assertion, warning and figure before reporting results. The explainability notebook writes generated outputs under reports/generated/. These are excluded from version control.

## Troubleshooting
- FileNotFoundError: confirm the filename and start Jupyter from the repository root.
- Import errors: verify the selected notebook kernel points to the virtual environment and run pip check.
- Schema or target assertion: stop; compare column names and labels to DATA_DICTIONARY.md. Do not substitute or fabricate fields.
- SHAP incompatibility: capture the SHAP/NumPy/scikit-learn versions and traceback; avoid disabling additivity verification to force a pass.
- Slow evaluation: keep the prescribed folds and grids for comparable results; smaller runs must be labeled smoke tests.

Do not use the notebook outputs for medical decisions.
