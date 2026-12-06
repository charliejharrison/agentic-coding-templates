# Case study 2: Distil training data from a frontier model

**Goal:** use a large model to label data for one narrow task, check the labels
properly, and end up with a dataset a smaller, cheaper or local model can learn from.
**Time:** ~2 hours. **You leave with:** a gold set, a validated labelled dataset, and a
data card saying exactly how it was made.

The worked example turns free-text sample descriptions into structured metadata.
Swap in your own task: annotating papers for a data catalogue, classifying protein
descriptions, tagging trait records.

**The key idea:** the teacher is not ground truth. Your hand-labelled gold set is.

## Files

| File | Fill in |
|---|---|
| `TASK_SPEC.md` | Step 1, by hand |
| `schema.json` | Step 1: the fields you want |
| `data/gold/gold.jsonl` | Step 2, by hand |
| `AGENTS.md` | Step 3 |
| `prompts/teacher_v1.md` | Step 4 |
| `scripts/` | Ready to use; extend in step 6 |
| `DATA_CARD.md`, `PROMPT_LOG.md` | Step 7 |

## Steps

**0 · Set up [G1 · G3]**
Copy the folder, `git init`, commit. `pip install -r requirements.txt`.
For API access: `ant auth login` or set `ANTHROPIC_API_KEY` in your shell, never in a
file in the repo. API calls are billed separately from a Claude chat subscription.

**1 · Specify the task (15 min, no AI) [V1]**
Fill in `TASK_SPEC.md`. Edit `schema.json` to your fields. Keep `evidence` and `confidence`:
they make checking possible. Check your inputs can legally be sent to a model provider.

**2 · Make a gold set (30 min, no AI) [V4]**
Label 50+ inputs by hand into `data/gold/gold.jsonl`. Tedious, and the most valuable
part of the afternoon. Then `chmod a-w data/gold/gold.jsonl`.

**3 · Write context [P2]**
Fill in `AGENTS.md`. Put your inputs in `data/inputs/` (JSONL: `id`, `group`, `text`).

**4 · Pilot the teacher on 10 items [P3 · P5]**
Edit `prompts/teacher_v1.md` with your rules for hard cases, then:

```bash
python scripts/generate_labels.py data/inputs/<file>.jsonl data/labels/teacher_v1.jsonl --prompt prompts/teacher_v1.md --limit 10
python scripts/validate_labels.py data/inputs/<file>.jsonl data/labels/teacher_v1.jsonl
```

Read all ten labels yourself. Where it's wrong, fix the *prompt* (save as `teacher_v2.md`),
not the labels. Ask your agent for help:

```text
Read AGENTS.md, TASK_SPEC.md and data/labels/teacher_v1.jsonl. List the labels that
break the rules in TASK_SPEC.md and suggest changes to the prompt as
prompts/teacher_v2.md. Do not run any API calls.
```

**5 · Measure the teacher against gold [V5]**
Label the gold inputs, then:

```bash
python scripts/evaluate.py data/gold/gold.jsonl data/labels/teacher_v2.jsonl
```

If the teacher misses your "good enough" bar from `TASK_SPEC.md`, a student trained on
its labels will too. Iterate on the prompt or narrow the task before scaling up.

**6 · Scale up and split [P3 · P4]**
Ask before you spend: estimate cost on 10 items first. Then:

```text
Read AGENTS.md. Plan, in plans/001-splits.md, a script scripts/make_splits.py that
takes the .clean.jsonl labels and writes train/val/test JSONL, split by `group` with a
fixed seed, excluding every id in data/gold/. Include a test. Wait for my approval.
```

Read the diff. Check no gold id and no group appears in two splits.

**7 · Record it [Lab norm 4 · P6]**
Fill in `DATA_CARD.md` (model ID and prompt hash are in each label's `_meta`) and
`PROMPT_LOG.md`. Commit the prompts, scripts and data card. Commit the data too if
it's small and shareable.

## Notes

- **Reproducibility:** you can't rerun the teacher and get identical labels, so the
  labelled file *is* the artefact. Keep it, version it, and record the model ID.
  A new model or prompt means a new dataset version.
- **Terms of use:** check your provider's terms on using outputs to train models
  before you train anything.
- **Training the student** is beyond this afternoon. Options to discuss: a classifier
  on embeddings, a small open model fine-tuned with LoRA, or a local model prompted
  with examples. Whatever you pick, judge it with `scripts/evaluate.py` on the same gold set.

## Chat only, or no AI

- **Chat:** do steps 1–3 as written. Paste the prompt and 10 inputs into the chat,
  paste the replies into `data/labels/teacher_v1.jsonl`, then run the validate and
  evaluate scripts yourself.
- **No AI:** do steps 1–2 (spec and gold set) and fill in the data-card plan.
  These are the parts that decide whether the dataset can be trusted.

## Done when

- [ ] Gold set of 50+ hand labels, read-only, never used for training.
- [ ] Teacher accuracy on gold is measured and recorded.
- [ ] Every kept label passed schema and evidence checks.
- [ ] Splits by group, with no gold leakage.
- [ ] Data card records model ID, prompt version and filtering counts.
