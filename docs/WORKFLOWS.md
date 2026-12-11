# GitHub Actions and automation

## Research CI
The CI workflow runs on pushes to main, pull requests and manual dispatch. It uses Python 3.11 and installs requirements.txt plus requirements-dev.txt. The notebook job runs pip check and scripts/check_notebooks.py. The script validates notebook schema, compiles code cells, rejects committed outputs, executes notebooks against 120 deterministic fictional rows in a temporary directory, and checks six expected report artifacts. It never reads the original dataset. Fictional scores are not research findings.

The showcase job checks local documentation and HTML file references, JavaScript syntax, and Chromium at 1440x900 and 390x844. It checks the metric selector, table, notebook cards, missing resources, JavaScript errors and horizontal overflow. These smoke tests do not constitute full accessibility, security or cross-browser certification. External URLs and fragment targets are not checked by the link script.

## Pages
The Pages workflow runs manually and on pushes affecting site, assets, the browser test or the workflow. It checks local links, syntax and Chromium before staging an explicit allowlist of HTML, CSS, JS and SVG assets, with a root redirect. No original CSV, notebook output, model artifact or private document is included.

Enable Pages under repository Settings > Pages > Build and deployment > Source > GitHub Actions. Then manually dispatch Deploy research showcase from Actions. The first attempted deployment failed at actions/configure-pages because GitHub returned Not Found for the Pages site. The deployment has not been verified.

## Dependencies
Dependabot is configured for weekly pip and GitHub Actions updates. Review changes and test before merging. This is not a vulnerability scan or a guarantee of secure dependencies.

## Additional security checks
CodeQL runs static analysis of Python, JavaScript/TypeScript and GitHub Actions workflows. The separate secret detection workflow uses the Gitleaks 8.30.1 CLI container with a read-only repository mount, full checkout, explicit all-reachable-history scan, redacted output and no container network access. It does not post PR comments or upload reports. The initial event-scoped Gitleaks action passed, but was replaced because its push log showed a single-commit scan; the full-history run must be independently verified. Both workflows use restricted permissions; CodeQL grants security-events write only to the analysis job. These checks were configured after the successful dependency audit at commit 66c4622; their conclusions must be verified independently. Native GitHub secret-scanning alerts and push-protection settings require repository administrative access.

## Local commands
```sh
python -m pip install -r requirements.txt -r requirements-dev.txt
python -m pip check
python scripts/check_notebooks.py
python scripts/check_links.py
node --check site/app.js
python -m playwright install chromium
python scripts/check_site.py
```

## Evidence
Review the Actions run and job logs for the specific commit before declaring success. Fictional-data checks and authorized-data execution are separate requirements. See TESTING.md and RELEASE_PROCESS.md.
