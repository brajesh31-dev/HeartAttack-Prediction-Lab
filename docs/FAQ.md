# Frequently asked questions

## Why is the dataset missing?
Redistribution rights remain unresolved. Place a lawfully obtained copy at the documented local path.

## Is this the original manuscript experiment?
No. The original notebook expects a different filename and target. The new notebooks evaluate the supplied CSV's Result label.

## Why exclude Risk_Level and Recommendation?
They are closely related to the target and may reveal the label. The explicit feature allowlist avoids using them.

## Does high accuracy mean reliable heart attack prediction?
No. The internal scores describe observed labels. Measurement timing, label construction, patient grouping and external validity are unresolved.

## Why use nested cross-validation?
It separates inner hyperparameter selection from outer evaluation. It does not replace independent or prospective validation.

## Why do some metrics disagree?
Accuracy weights observations equally; balanced accuracy weights classes equally; macro F1 averages class F1 scores. Pooled and fold-mean metrics also differ.

## Can I use the model on patient data?
No clinical or patient-specific use is intended. No fitted model is released.

## Why are figures not committed?
They are generated locally and must be reviewed for disclosure risks. See reports/README.md.

## Is the project released under MIT?
Yes, the newly developed project code and original documentation are MIT-licensed under Brajesh Kumar. The supplied original materials are excluded and require independent permission verification. See [licensing scope](LICENSING.md).
