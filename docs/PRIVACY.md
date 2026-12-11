# Privacy

This repository is intended for local notebook research. No hosted patient-input form, medical inference API, database or telemetry system is currently provided.

Use only an authorized dataset for the agreed purpose. Do not commit source data, patient identifiers, individual predictions, fitted model files, notebook outputs containing records or private provenance documents. The gitignore excludes the local data directory (except its README), generated reports and common model artifacts; ignore rules are not a complete privacy control. Review staged changes and notebook outputs before every commit.

Aggregate figures should be reviewed for disclosure risks before publication. Avoid exposing rare combinations or individual-level explanations. Do not send records to external AI services. Store local files with access controls appropriate to their sensitivity and follow the data provider's retention terms.

If restricted material is accidentally committed, stop further publication, notify the maintainer privately and assess exposure; deleting a current file does not remove Git history or existing clones. See SECURITY.md for reporting.
