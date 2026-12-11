# Testing and verification

## Evidence recorded so far
Previous development records describe local execution of core baseline, comparison, resampling, nested tuning and explanation scripts. The explanation phase generated four charts and recorded a SHAP additivity pass. Notebook 06 was fetched from GitHub and its JSON structure checked. These earlier checks were followed by a successful GitHub Actions end-to-end fictional-data execution.

## Required next checks
| Check | Current state |
|---|---|
| Notebook format validation for every file | Passed on verified commit 23ee353 |
| Syntax compilation of every code cell | Passed on verified commit 23ee353 |
| Fresh environment install and pip check | Passed on verified commit 23ee353 |
| End-to-end execution with synthetic fixture | All six notebooks and six report artifacts passed on 23ee353 |
| Authorized-data notebook run | Pending |
| Fold-local preprocessing and resampling regression tests | Pending |
| Documentation link validation | 91 local references passed on 23ee353; external URLs and fragments not checked |
| GitHub Actions CI | Passed on 23ee353; subsequent commits require rerun |
| Static showcase browser tests | Passed at 1440×900 and 390×844 on 23ee353 |

## Acceptance criteria
A successful notebook run must finish without exceptions, preserve the feature allowlist, report correct label counts, generate expected artifacts and avoid publishing individual data. CI should use a deterministic fictional fixture with no medical interpretation and sufficient class support for nested CV and SMOTE. Synthetic scores must never be presented as real study results. Verify that unknown labels and duplicate feature vectors fail clearly.

## Release evidence
Record exact commit, commands, dependencies, outcomes and remaining limitations. Do not label pending tests as passed. A research-only code release may be considered separately from publication of restricted materials or any clinical use.

## Automation commands
See [WORKFLOWS.md](WORKFLOWS.md) for CI, browser tests, dependency updates and deployment setup. Initial Pages configuration failed because the Pages site was not enabled; this is separate from the research CI.

## Verified CI evidence — 2026-12-11
- [Research CI](https://github.com/brajesh31-dev/HeartAttack-Prediction-Lab/actions/runs/48773205522): successful notebooks and showcase jobs.
- [Dependency audit](https://github.com/brajesh31-dev/HeartAttack-Prediction-Lab/actions/runs/48773205754): no known vulnerabilities found in resolved dependencies.
- Verified commit: 23ee353222d3789277c458b649ab0e8e8014b73a.
- New dependency changes after this commit require fresh verification. Actual-data notebook execution, comprehensive security scanning and live Pages checks are distinct outstanding tasks.
