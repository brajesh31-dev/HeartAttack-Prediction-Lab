# Security policy

## Scope
Report exposed credentials, restricted research data, unsafe deserialization, dependency vulnerabilities, malicious notebook content or other code security issues. Clinical validity limitations are described separately in docs/MODEL_CARD.md.

## Reporting
Use GitHub private vulnerability reporting if enabled. Otherwise contact the repository maintainer privately using an established channel. Do not post secrets, patient data or exploit payloads in public issues. Include affected commit, environment, impact and minimal sanitized reproduction steps.

## Safe development
Use isolated environments, trusted dependencies and authorized data. Inspect notebooks before execution. Never load untrusted pickle/joblib artifacts. Keep credentials and private records out of Git. Do not use real patient records in CI. Review dependency changes and run pip check.

## Supported versions
The repository is under development; no stable release or support guarantee has been published. Remediation and disclosure timelines depend on issue severity and maintainer availability. No clinical service is operated.
