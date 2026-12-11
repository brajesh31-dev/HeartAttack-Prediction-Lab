# Research architecture

The current system is a collection of independently executable notebooks, not a deployed prediction service.

```mermaid
flowchart TD
  A[Authorized local CSV] --> B[Schema and quality checks]
  B --> C[Explicit feature allowlist]
  B --> D[Exploratory analysis]
  C --> E[Stratified outer folds]
  E --> F[Fold-local preprocessing]
  F --> G[Optional training-only resampling]
  G --> H[Classifier or inner grid search]
  H --> I[Held-out evaluation]
  I --> J[Aggregate metrics and research figures]
  H --> K[Held-out explainability and calibration]
  K --> J
```

## Boundaries
The data layer contains eight numeric candidate predictors, one target and two excluded label-related columns. Notebooks 01–05 use pipeline-based preprocessing; notebook 06 requires complete numeric features and uses a decision tree on unscaled inputs. Scaling is unnecessary for the tree's split order. Each outer fold isolates held-out labels from fitting and tuning. Calibration uses inner training folds.

## Components
01 establishes baseline metrics; 02 inspects schema, distributions and anomalies; 03 compares classifiers and feature subsets; 04 compares balancing methods; 05 tunes two classifiers and plots out-of-fold curves; 06 measures held-out feature explanations and calibration. The docs directory describes methods and recorded local runs. Generated reports remain local.

## Future architecture
Shared validation utilities, automated synthetic-fixture tests and a static research showcase are planned, not implemented. No database, patient API, authentication or inference endpoint currently exists. Avoid adding a service solely to wrap an unvalidated model.
