# QC thresholds (example values; use your facility's)

| Metric (from summary.csv) | PASS | WARN | FAIL |
|---|---|---|---|
| `q30_rate_after` | ≥ 0.85 | 0.75–0.85 | < 0.75 |
| `reads_after` | ≥ 1,000,000 | 500,000–1,000,000 | < 500,000 |
| `duplication_rate` | ≤ 0.30 | 0.30–0.50 | > 0.50 |
| `adapter_trimmed_fraction` | ≤ 0.10 | 0.10–0.25 | > 0.25 |
| `r1_r2_count_match` | TRUE | — | FALSE |

A sample's status is the worst status across its metrics.

## Things that are always true

- `reads_after` ≤ `reads_before` for every sample.
- The number of samples in `summary.csv` equals the number of pairs found by
  `check_inputs.py`.

If either is false, the pipeline has a bug: stop and report it rather than writing a report.
