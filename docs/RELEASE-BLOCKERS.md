# Release blockers

- Verify permission to redistribute the original manuscript, notebook and CSV independently. The source manuscript names two authors; retain authorship and notices. Do not assume an MIT license applies to those materials.
- The original notebook expects heart_attack_prediction_dataset.csv and Heart Attack Risk, neither of which is supplied. The new baseline instead studies the CSV's Result label; these are separate experiments.
- Confirm dataset origin, collection period, units, patient grouping, label construction, consent and data-use terms.
- Determine whether CK-MB and Troponin are measured before the outcome and whether they were used to assign the label. Internal scores cannot establish future-event prediction.
- Verify dependency compatibility, repeatable execution, independent evaluation and limitations before any release.
- Keep original source and real data out of public commits until permissions are verified. No clinical deployment or diagnostic claims.
