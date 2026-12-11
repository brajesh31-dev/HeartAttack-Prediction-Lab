# Research showcase

Static HTML, CSS and JavaScript only. No live inference, patient input, network API, telemetry or trained model. The comparison chart displays recorded aggregate values from docs/MODEL_COMPARISON.md, not new experiments.

Preview from the repository root with `python -m http.server 8000` and open http://localhost:8000/site/. Keep site/ and assets/ as sibling folders when deploying. The Pages workflow stages an explicit static asset allowlist and root redirect. The initial configuration step failed with Pages site Not Found. Enable GitHub Actions as the Pages source under repository Settings > Pages, then dispatch the deployment workflow. No live deployment has been verified.

Desktop and mobile Chromium smoke tests are configured; results remain pending. Comprehensive keyboard and accessibility auditing remains outstanding. The source includes semantic landmarks, skip navigation, visible focus, a data table and reduced-motion styles, but these do not establish accessibility conformance.
