# Purple Team validation

Labeled synthetic test data; not production SIEM accuracy.

| Metric | Baseline | Tuned |
|---|---:|---:|
| TP | 3 | 5 |
| FP | 2 | 0 |
| FN | 2 | 0 |
| TN | 5 | 7 |
| PRECISION | 0.6 | 1.0 |
| RECALL | 0.6 | 1.0 |

## Technique-level regression

| ATT&CK | Baseline FN | Baseline FP | Tuned FN | Tuned FP |
|---|---:|---:|---:|---:|
| T1059 | 0 | 1 | 0 | 0 |
| T1078 | 1 | 0 | 0 | 0 |
| T1087 | 0 | 1 | 0 | 0 |
| T1110 | 1 | 0 | 0 | 0 |

## Changes
- Lowered repeated-failure marker threshold and excluded the approved fixture source.
- Added approved-context checks for interpreter and directory markers.
- Added an unexpected-zone authentication rule.

## Remaining gaps
Independent holdout data and real authorized telemetry are not supplied. Validate exceptions and drift before deployment.
