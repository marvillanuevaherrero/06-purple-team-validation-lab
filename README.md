# Purple Team Validation Lab

[![Lab validation](https://github.com/marvillanuevaherrero/06-purple-team-validation-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/marvillanuevaherrero/06-purple-team-validation-lab/actions/workflows/ci.yml)

A detection-engineering regression harness that tests candidate detection rules against labeled synthetic telemetry, reports precision/recall and coverage gaps, and compares baseline with tuned rules.

**Author:** Mar Villanueva Herrero · Cybersecurity engineering portfolio

## Scope and evidence

This is an independent, reproducible training project. All supplied organizations, accounts, hostnames, application records and telemetry are fictional. Use the tools only on your own systems or with written authorization. Sample outputs are generated from the included fixtures; they are not claims of a client engagement, production penetration test, or certification.

## Architecture — Detection regression loop

```mermaid
flowchart LR
  A[Labeled test events] --> C[Rule evaluator]
  B[Baseline and tuned rules] --> C
  C --> D[Confusion matrix]
  C --> E[Coverage gaps and retest]
```

## Quick start

Requirements: Python 3.10+ (standard library only).

From the repository root:

```bash
python -m src.validate fixtures/telemetry.jsonl rules/baseline.json rules/tuned.json --out reports/example
```

Run the automated checks:

```bash
python -m unittest discover -s tests -v
```

## Repository structure

- `rules/` — versioned typed rule definitions.
- `fixtures/` — labeled true-positive and benign events.
- `src/` — rule evaluator, confusion matrices and regression report.
- `docs/` — detection engineering methodology and gap management.
- `reports/example/` — baseline/tuned comparison, test-level evidence and metrics.

## Technical notes

Rules match fields using equality, minimum numeric thresholds, and exclusions. Labels are defined per event and technique, independent of rule output. The scoring implementation includes false positives, false negatives, precision, and recall.

## Example outcome

12 synthetic labeled examples; precision and recall improve from 0.60 to 1.00 on these fixtures only.

See [generated evidence](reports/example/) for the full results.

## Boundaries and limitations

The engine evaluates synthetic labels and a simple exact-match rule language, not a production SIEM or Sigma backend. No live attack or monitoring system is used. Good fixture metrics do not establish production accuracy; independent validation and representative negative examples are required.

## Reproducibility

The tracked sample artifacts can be regenerated using the commands above. Keep any real evidence out of public Git history. Do not publish identifying logs, credentials or customer information. The tests verify the implemented behavior, not an external environment.


## License

MIT. See [LICENSE](LICENSE).
