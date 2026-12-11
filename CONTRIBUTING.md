# Contributing

Contributions to HeartAttack Prediction Lab should preserve reproducibility and the research-only scope.

## Workflow
Open an issue describing the change, its rationale and evidence. Use a focused branch, make small meaningful commits and include validation results in the pull request. Avoid mixing new algorithms with unrelated formatting changes. For notebooks, use clear Markdown cells, deterministic seeds, empty committed outputs and explicit feature selection. Keep preprocessing and resampling inside training folds.

## Review checklist
- Explain the research question and evaluation protocol.
- Document dependency changes and actual test commands.
- Distinguish exploratory results from independent validation.
- Check privacy, licensing and attribution for all material.
- Do not publish restricted source data or rewrite existing research authorship.
- Do not add diagnostic claims, clinical thresholds or real-patient inference features.

If results change, update the relevant experiment document and explain the difference. Never invent metrics or mark unrun checks as successful. Automated checks and full notebook execution are planned. Maintainer: Brajesh Kumar.
