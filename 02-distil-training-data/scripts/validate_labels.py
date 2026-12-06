"""Check teacher labels before anyone trusts them.

Usage: python scripts/validate_labels.py data/inputs/example.jsonl data/labels/teacher_v1.jsonl

Reports labels that are missing, fail the schema, or whose "evidence" is not a
verbatim quote from the input (a cheap hallucination check). Writes the passing
labels to <labels>.clean.jsonl.
"""
import json
import sys
from collections import Counter
from pathlib import Path

from jsonschema import Draft202012Validator

inputs = {r["id"]: r for r in map(json.loads, Path(sys.argv[1]).read_text().splitlines())}
labels_path = Path(sys.argv[2])
validator = Draft202012Validator(json.loads(Path("schema.json").read_text()))

problems, kept = Counter(), []
for rec in map(json.loads, labels_path.read_text().splitlines()):
    label = rec["label"]
    if label is None:
        problems["no label (refusal or truncated)"] += 1
    elif list(validator.iter_errors(label)):
        problems["fails schema"] += 1
    elif not all(q.strip() in inputs[rec["id"]]["text"] for q in label["evidence"].split("...") if q.strip()):
        problems["evidence not found in input"] += 1
    else:
        kept.append(rec)

clean = labels_path.with_suffix(".clean.jsonl")
clean.write_text("".join(json.dumps(r) + "\n" for r in kept))
print(f"kept {len(kept)}; problems: {dict(problems) or 'none'} -> {clean}")
for field in ("assay", "confidence"):
    print(field, dict(Counter(r["label"][field] for r in kept)))
