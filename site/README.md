# Research showcase

Static HTML, CSS and JavaScript only. No live inference, patient input, network API, telemetry or trained model. The comparison chart displays recorded aggregate values from docs/MODEL_COMPARISON.md, not new experiments.

Preview from the repository root with `python -m http.server 8000` and open http://localhost:8000/site/. Keep site/ and assets/ as sibling folders when deploying. The Pages workflow stages an explicit static asset allowlist and root redirect. GitHub Pages was confirmed enabled on 2026-12-11. The deployment workflow triggers on changes to site/ or manually from Actions. The intended entry point is https://brajesh31-dev.github.io/HeartAttack-Prediction-Lab/site/. Verify the deployment result and live URL before treating the showcase as published.

Desktop and mobile Chromium smoke tests passed on commit 374c519ab776441aaf6e81551e9d392720426e73 (Research CI run 48774410502); subsequent commits require rerun. Comprehensive keyboard and accessibility auditing remains outstanding. The source includes semantic landmarks, skip navigation, visible focus, a data table and reduced-motion styles, but these do not establish accessibility conformance.
