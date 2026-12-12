# Document extraction decision

A synthetic team has one week to improve extraction from multi-page invoices. A reviewer needs to trace each exported line to its original page. The team can spend the week on page joining, correcting annotations or adapting the model. A higher aggregate row count can hide a costly error when a continuation becomes a duplicate charge.

## Evidence that could change the choice

Read the page-level predictions and final export side by side on the same development documents. Include both a wrapped line across pages and two genuine purchases with the same description. Preserve disagreement about which fields establish continuity. Ask a reviewer to show the evidence they rely on for each call.

- If both page predictions are correct and the join drops a row, prioritize the join. Check that correcting the drop preserves repeated purchases.
- If the page image already omits a row after preprocessing, inspect the crop before funding labels. The model never saw the missing line.
- If the image is legible and page predictions are wrong, separate annotation ambiguity from extraction error. Try a small labeling increment only when the team has the rights and the reviewer can explain what counts as correct.

## Proposed Goal

Prioritize tracing the failures through export on existing development documents. Reserve untouched document families for a later comparison. Track missing rows and duplicate charges separately. If the reviewers disagree on whether wrapped entries should merge, preserve both readings and have the export owner settle the convention. Defer any training spend until page-level errors remain after correcting input and annotation problems. The first deliverable is a set of reviewed examples locating the loss. If no join failure is found, redirect the investigation to the earlier stages.
