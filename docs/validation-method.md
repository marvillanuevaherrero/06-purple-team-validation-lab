# Detection engineering and retest

The red-team model describes expected observations; the purple-team harness validates candidates against labeled positive and negative examples. Each event label answers whether the event is expected to alert in this fictional policy.

| Outcome | Meaning |
|---|---|
| TP | expected alert and detected |
| FP | benign example incorrectly alerted |
| FN | expected alert missed |
| TN | benign example correctly ignored |

Precision = TP / (TP + FP), recall = TP / (TP + FN). Undefined denominators produce null, not a misleading perfect score.

## Rule change register
| Rule | Baseline gap | Tuned change | Risk |
|---|---|---|---|
| DET-01 | misses lower threshold fixture | lower threshold, approved source exclusion | exception could suppress real events |
| DET-02 | approved interpreter false alarm | require unapproved marker | approval data quality |
| DET-03 | authorized inventory false alarm | require unapproved marker | bypass via bad labels |
| DET-04 | no valid-account coverage | unexpected source marker | normal travel/zone changes |

## Production translation (not executed)
Map the marker schema to actual authorized source fields; define time windows for aggregation and exception expiry; test positives, negatives and field-missing cases; run in audit mode before enabling alerting. Review rule ownership, deployment scope, escalation and rollback. Keep real telemetry private.

References: [MITRE ATT&CK](https://attack.mitre.org/) · [Sigma rules](https://sigmahq.io/) (this project uses its own JSON format).
