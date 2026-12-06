"""Per-field exact-match accuracy of any model's labels against the gold set.

Usage: python scripts/evaluate.py data/gold/gold.jsonl <predictions.jsonl>

Predictions can be teacher output ({"id", "label": {...}}) or flat ({"id", field: ...}).
Use the same script for teacher and student, so the comparison is fair.
"""
import json
import sys
from pathlib import Path

FIELDS = ["organism", "tissue", "cell_type", "condition", "assay"]


def load(path):
    rows = {}
    for r in map(json.loads, Path(path).read_text().splitlines()):
        rows[r["id"]] = r.get("label", r) or {}
    return rows


gold, pred = load(sys.argv[1]), load(sys.argv[2])
shared = gold.keys() & pred.keys()
print(f"{len(shared)} of {len(gold)} gold items have predictions")
for f in FIELDS:
    hits = sum(str(gold[i].get(f, "")).strip().lower() == str(pred[i].get(f, "")).strip().lower() for i in shared)
    print(f"{f:10s} {hits / max(len(shared), 1):.2%}")
