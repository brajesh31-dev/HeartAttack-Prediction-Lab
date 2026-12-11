# Release process

## Before tagging
Validate every notebook's schema and syntax. Run the synthetic fixture suite, fresh environment installation, documentation links and CI. Where authorized, execute the full local data analysis and reconcile metrics. Review provenance, licensing, attribution and privacy. Do not publish restricted source artifacts or trained clinical models.

## Final security and repository cleanup
Review dependency audit, repository security alerts, secret scanning and code scanning where available. Remediate confirmed findings and rerun all relevant checks. Review each open pull request, including Dependabot updates; merge compatible changes or close superseded or incompatible requests with a documented reason. Before deleting non-main branches, verify that their changes are merged, superseded or explicitly no longer needed. Preserve main and any unique work that has not been resolved. Verify branch and pull request lists after cleanup. Future Dependabot runs may create new branches; do not disable security automation merely to keep the branch count at one.

## Scope
A research-code-only release is distinct from redistribution of the supplied archive or clinical deployment. State precisely which materials are included and which validation checks remain outstanding. Keep any static showcase limited to research information and aggregate metrics approved for publication.

## Versioning
Select a semantic version matching the scope of the code changes. Update CHANGELOG.md with factual additions, fixes and limitations. Tag the verified commit and prepare release notes including dependencies, test results, known issues and reproduction instructions. Do not publish a stable release while required gates for that release remain unmet.

## Post-release
Verify the tag, release page, documentation links and any published static site. Report exact commit and CI evidence. Do not use release status as a clinical endorsement.
