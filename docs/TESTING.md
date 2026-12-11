# Testing and verification

## Evidence recorded so far
Previous development records describe local execution of core baseline, comparison, resampling, nested tuning and explanation scripts. The explanation phase generated four charts and recorded a SHAP additivity pass. Notebook 06 was fetched from GitHub and its JSON structure checked. These checks are not equivalent to executing all committed notebooks.

## Required next checks
| Check | Current state |
|---|---|
| Notebook format validation for every file | Pending |
| Syntax compilation of every code cell | Pending |
| Fresh environment install and pip check | Pending |
| End-to-end execution with synthetic fixture | Pending |
| Authorized-data notebook run | Pending |
| Fold-local preprocessing and resampling regression tests | Pending |
| Documentation link validation | Pending |
| GitHub Actions CI | Not configured |
| Static showcase browser tests | Not implemented |

## Acceptance criteria
A successful notebook run must finish without exceptions, preserve the feature allowlist, report correct label counts, generate expected artifacts and avoid publishing individual data. CI should use a deterministic fictional fixture with no medical interpretation and sufficient class support for nested CV and SMOTE. Synthetic scores must never be presented as real study results. Verify that unknown labels and duplicate feature vectors fail clearly.

## Release evidence
Record exact commit, commands, dependencies, outcomes and remaining limitations. Do not label pending tests as passed. A research-only code release may be considered separately from publication of restricted materials or any clinical use.
