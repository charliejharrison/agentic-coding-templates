# Case study 1: Build a skill for a repeatable task

**Goal:** turn something you do by hand every few weeks into a *skill*: a folder of
instructions, scripts and checks that any capable agent can run the same way each time.
**Time:** ~2 hours. **You leave with:** a tested `SKILL.md`, scripts for the
deterministic steps, and test cases with known answers.

Good candidates: read QC, tidying public metadata, adding a paper to a data catalogue,
sanity-checking a SNP call set. See `examples/README.md`. A poor candidate is something
you do once, or something with no answer you could check.

## Files

| File | Fill in |
|---|---|
| `TASK_NOTES.md` | Step 1, by hand |
| `test-cases/` | Step 2 |
| `AGENTS.md` | Step 3 |
| `.agents/skills/my-skill/` (`SKILL.md`, `scripts/`, `references/`, `assets/`) | Steps 4–6, with the agent |
| `examples/qc-report/` | A finished example to copy the shape of |
| `README.md`, `PROMPT_LOG.md` | Step 7 |

`.agents/` is a hidden folder; `ls -a` shows it.

## Steps

**0 · Set up [G1]**

```bash
cp -r 01-build-a-skill ~/projects/my-skill && cd ~/projects/my-skill
git init && git add -A && git commit -m "Start from template"
git mv .agents/skills/my-skill .agents/skills/<skill-name>   # and change name: in SKILL.md
```

Claude Code looks for skills in `.claude/skills/`, so link it (or copy, on Windows):

```bash
mkdir -p .claude/skills && ln -s ../../.agents/skills/<skill-name> .claude/skills/<skill-name>
```

**1 · Describe the task (20 min, no AI) [P1 · V1]**
Fill in `TASK_NOTES.md` yourself. Mark each step **D** (deterministic → script) or
**J** (judgement → instruction). Then read `examples/qc-report/SKILL.md`.

**2 · Collect test cases [V4 · V3]**
Put a small past input and the output you were happy with in `test-cases/case-01/`
(see `test-cases/README.md`). Fill in `test-cases/trigger_prompts.md`, including
near-misses that should *not* trigger the skill. Then protect the answers:
`chmod -R a-w test-cases/case-*/expected`.

**3 · Write context [P2]**
Fill in `AGENTS.md`. Commit.

**4 · Plan the skill [P3]**

```text
Read AGENTS.md, TASK_NOTES.md, test-cases/ and examples/qc-report/. Don't write code.
Write a plan to plans/001-skill-design.md with: a draft description (what it does and
when to use it, using the trigger words in TASK_NOTES.md); which steps become scripts
and which instructions; the checks the skill runs before finishing; how we'll test it
against test-cases/; and anything in TASK_NOTES.md you'd have to guess.
```

Correct it: push **D** steps into scripts, cut scope creep, sharpen a vague description,
answer its questions yourself. Mark it approved and commit.

**5 · Write SKILL.md [Skills 2]**

```text
Following plans/001-skill-design.md, fill in SKILL.md, references/checks.md and
assets/report_template.md in .agents/skills/<skill-name>/. Keep SKILL.md short;
move detail to references/. No scripts yet.
```

Read it as a new student would. Could you follow it without asking anyone?

**6 · Script the deterministic steps [Skills 3 · P4 · V2]**

```text
Write scripts/<name> for step <N> of SKILL.md. First write a test in tests/ that runs
it on test-cases/case-01/input/ and compares with test-cases/case-01/expected/.
Show me the test, then write the script and run it.
```

Read the diff. The test must compare with `expected/`, not with the script's own output.
`git status test-cases/` must be clean. Commit each script with its test.

**7 · Test it as a user would [Skills 5 · V5 · P6]**
In a **new session** (the author shouldn't grade its own work), check the skill is
listed (`/skills` in Claude Code). Try every prompt in `trigger_prompts.md`; if it
misfires, fix the `description`. Ask for the task on `case-01` in plain words and
compare with `expected/` yourself. Then bump `metadata.version`, fill in `README.md`
and `PROMPT_LOG.md`, and commit. To use it everywhere, copy it to `~/.claude/skills/`
(or `~/.agents/skills/`); to share it, put it in a lab skills repo.

## Chat only, or no AI

- **Chat:** paste `TASK_NOTES.md` and the example `SKILL.md` with the step 4 prompt.
  Ask for one file at a time, save it yourself, run tests yourself. For step 7, paste
  `SKILL.md` into a new chat and ask it to follow it on a small input.
- **No AI:** do steps 1–3 and write the `description`, checks and **Never** list
  yourself. Pair with someone who has an agent and review their run.

## Done when

- [ ] `name` matches the folder; `description` says what and when.
- [ ] Every **D** step is a script with a test against `expected/`.
- [ ] Triggers on the "yes" prompts, not the "no" ones.
- [ ] A fresh session reproduced the known answer.
- [ ] Prompts and model in `PROMPT_LOG.md`; everything committed.
