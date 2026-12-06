"""Label inputs with a teacher model, recording provenance on every line.

Usage:
  python scripts/generate_labels.py data/inputs/example.jsonl data/labels/teacher_v1.jsonl \
      --prompt prompts/teacher_v1.md --limit 10

Inputs: JSONL with "id" and "text". Output: JSONL, one label per line plus "_meta".
Re-running skips ids already in the output file, so you can stop and resume.
Auth: `ant auth login`, or set ANTHROPIC_API_KEY. Keep keys out of this repo.
"""
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

import anthropic

MODEL = "claude-opus-5-5"  # record changes in DATA_CARD.md; a new model is a new dataset version
EFFORT = "medium"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("inputs")
    ap.add_argument("output")
    ap.add_argument("--prompt", required=True)
    ap.add_argument("--schema", default="schema.json")
    ap.add_argument("--limit", type=int, default=None, help="label at most N new inputs")
    args = ap.parse_args()

    template = Path(args.prompt).read_text()
    schema = json.loads(Path(args.schema).read_text())
    prompt_sha = hashlib.sha256(template.encode()).hexdigest()[:12]

    out = Path(args.output)
    done = {json.loads(l)["id"] for l in out.read_text().splitlines()} if out.exists() else set()
    todo = [r for r in map(json.loads, Path(args.inputs).read_text().splitlines()) if r["id"] not in done]
    todo = todo[: args.limit] if args.limit else todo
    print(f"{len(done)} already labelled, {len(todo)} to do")

    client = anthropic.Anthropic()
    with out.open("a") as fh:
        for rec in todo:
            resp = client.messages.create(
                model=MODEL,
                max_tokens=4000,
                output_config={"effort": EFFORT, "format": {"type": "json_schema", "schema": schema}},
                messages=[{"role": "user", "content": template.replace("{text}", rec["text"])}],
            )
            meta = {
                "model": resp.model, "effort": EFFORT, "prompt": args.prompt,
                "prompt_sha256": prompt_sha, "stop_reason": resp.stop_reason,
                "time": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            }
            if resp.stop_reason != "end_turn":
                # Refusal or truncation: keep a record, but no label.
                label = None
            else:
                label = json.loads(next(b.text for b in resp.content if b.type == "text"))
            fh.write(json.dumps({"id": rec["id"], "label": label, "_meta": meta}) + "\n")
            print(rec["id"], resp.stop_reason)


if __name__ == "__main__":
    main()
