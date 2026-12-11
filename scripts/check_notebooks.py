"""Execute committed research notebooks using fictional data in an isolated copy."""
import os
import shutil
import tempfile
from pathlib import Path

import nbformat
import numpy as np
import pandas as pd
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]
FEATURES = ["Age", "Gender", "Heart rate", "Systolic blood pressure",
            "Diastolic blood pressure", "Blood sugar", "CK-MB", "Troponin"]


def fixture():
    rng = np.random.default_rng(42)
    n = 120
    labels = np.array(["positive"] * 72 + ["negative"] * 48)
    rng.shuffle(labels)
    # Arbitrary numerical test values, not simulated patient physiology.
    data = pd.DataFrame(rng.uniform(1, 10, size=(n, len(FEATURES))), columns=FEATURES)
    data["Gender"] = rng.integers(0, 2, size=n)
    data["Result"] = labels
    data["Risk_Level"] = np.where(labels == "positive", "High", "Low")
    data["Recommendation"] = "FICTIONAL TEST ONLY"
    assert not data[FEATURES].duplicated().any()
    return data


def validate_notebook(path):
    nb = nbformat.read(path, as_version=4)
    nbformat.validate(nb)
    for i, cell in enumerate(nb.cells):
        if cell.cell_type == "code":
            compile(cell.source, f"{path.name}:cell-{i+1}", "exec")
            assert not cell.outputs, f"Committed output: {path.name}, cell {i+1}"
    return nb


def main():
    paths = sorted((ROOT / "notebooks").glob("*.ipynb"))
    assert len(paths) >= 6, "Expected at least six research notebooks"
    os.environ.setdefault("MPLBACKEND", "Agg")
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
    with tempfile.TemporaryDirectory(prefix="heartlab-fictional-") as tmp:
        work = Path(tmp)
        (work / "data").mkdir()
        (work / "notebooks").mkdir()
        fixture().to_csv(work / "data/Heart_Attack_Risk_Levels_Dataset.csv", index=False)
        for path in paths:
            nb = validate_notebook(path)
            NotebookClient(nb, timeout=180, kernel_name="python3",
                           resources={"metadata": {"path": str(work / "notebooks")}},
                           allow_errors=False).execute()
            print(f"PASS {path.name}", flush=True)
        expected = {"permutation.png", "shap.png", "pdp.png", "calibration.png",
                    "feature_importance.csv", "calibration_metrics.csv"}
        actual = {p.name for p in (work / "reports/generated").glob("*") if p.stat().st_size}
        assert expected <= actual, f"Missing outputs: {expected - actual}"
        print("PASS all six expected report artifacts (fictional data only)")


if __name__ == "__main__":
    main()
