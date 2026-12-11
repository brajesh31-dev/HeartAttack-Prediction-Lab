# Testing and verification

## Evidence recorded so far
Previous development records describe local execution of core baseline, comparison, resampling, nested tuning and explanation scripts. The explanation phase generated four charts and recorded a SHAP additivity pass. Notebook 06 was fetched from GitHub and its JSON structure checked. These checks are not equivalent to executing all committed notebooks.

## Required next checks
| Check | Current state |
|---|---|
| Notebook format validation for every file | Automated check configured; result pending |
| Syntax compilation of every code cell | Automated check configured; result pending |
| Fresh environment install and pip check | Pending |
| End-to-end execution with synthetic fixture | Isolated 120-row fictional fixture configured; result pending |
| Authorized-data notebook run | Pending |
| Fold-local preprocessing and resampling regression tests | Pending |
| Documentation link validation | Local file-reference check passed in initial CI; later commits require recheck |
| GitHub Actions CI | Configured and triggered; final status pending |
| Static showcase browser tests | Chromium desktop/mobile smoke tests configured; result pending |

## Acceptance criteria
A successful notebook run must finish without exceptions, preserve the feature allowlist, report correct label counts, generate expected artifacts and avoid publishing individual data. CI should use a deterministic fictional fixture with no medical interpretation and sufficient class support for nested CV and SMOTE. Synthetic scores must never be presented as real study results. Verify that unknown labels and duplicate feature vectors fail clearly.

## Release evidence
Record exact commit, commands, dependencies, outcomes and remaining limitations. Do not label pending tests as passed. A research-only code release may be considered separately from publication of restricted materials or any clinical use.

## Automation commands
See [WORKFLOWS.md](WORKFLOWS.md) for CI, browser tests, dependency updates and deployment setup. Initial Pages configuration failed because the Pages site was not enabled; this is separate from the research CI.
