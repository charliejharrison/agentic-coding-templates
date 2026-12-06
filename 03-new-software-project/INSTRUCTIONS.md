# Case study 3: Start a new software project in a clean repo

**Goal:** set up a new tool or pipeline so that agents (and people) can work on it
safely from day one, then build and check one small feature.
**Time:** ~2 hours. **You leave with:** a repo with a spec, `AGENTS.md`, a pinned
environment, known-answer tests and one feature built through plan → build → check.

## Files

| File | Fill in |
|---|---|
| `SPEC.md` | Step 1, by hand |
| `docs/`, `data/test/` | Step 2 |
| `AGENTS.md`, `README.md` | Step 3 |
| `tests/test_known_answers.py` | Step 4 |
| `environment.yml`, `config.yaml`, `workflow/`, `src/` | Step 5, with the agent |
| `.github/workflows/tests.yml` | Runs tests on every push, once on GitHub |

## Steps

**0 · Set up [G1]**
Copy the folder, `git init`, commit. Start your agent from inside it.

**1 · Write the spec (20 min, no AI) [V1]**
Fill in `SPEC.md`. Keep the first version small: one input, one output, one
known answer. "Out of scope" is as important as "Must".

**2 · Gather [P1 · G2]**
Put protocols and key papers in `docs/`. Put a *tiny* slice of data with a known
answer in `data/test/`. Real data goes in `data/raw/`, then `chmod -R a-w data/raw`.

**3 · Write context [P2]**
Fill in `AGENTS.md` and `README.md`. Then ask the agent to review them:

```text
Read AGENTS.md, SPEC.md and README.md. Don't change anything. List anything
ambiguous, missing or contradictory that would make you guess while building this.
```

Answer its questions by editing the files, not in chat, so the next session knows too.

**4 · Write the tests first [V1 · V3]**
Replace the placeholder in `tests/test_known_answers.py` with your known answers from
`SPEC.md`. You can ask the agent to draft them, but check every expected value
yourself. Commit before any feature code exists.

**5 · Plan the first feature [P3]**

```text
Read AGENTS.md and SPEC.md. Plan the smallest piece that makes
tests/test_known_answers.py pass, in plans/001-<name>.md using the template in plans/.
Include which files you'll create, which packages you need (with versions), and what
you're unsure about. Don't write code yet.
```

Edit the plan: cut scope, reject unneeded dependencies, answer its questions. Mark it approved.

**6 · Build [P4]**

```text
Implement plans/001-<name>.md. Commit after each step with a clear message.
Don't change existing tests. Run pytest at the end and show me the output.
```

**7 · Check [P5 · V2 · V5]**
- Run `pytest tests/` yourself.
- Read the whole diff (`git diff <start-commit>`). Look for edited tests, hard-coded
  paths, unrequested features, unpinned packages.
- In a **fresh session**, ask: *"Review the changes since commit <hash> against SPEC.md
  and AGENTS.md. List problems; don't fix them."*

**8 · Update [P6]**
Add decisions to `AGENTS.md`, prompts and model to `PROMPT_LOG.md`, commit.
Repeat steps 5–8 for the next feature, one per session.

## Chat only, or no AI

- **Chat:** paste `AGENTS.md` and `SPEC.md` as your first message, then the prompts
  one at a time. Create files and run tests yourself.
- **No AI:** do steps 1–4. A good spec, context file and known-answer tests are the
  guardrails any agent (or student) will work within.

## Done when

- [ ] `SPEC.md` has at least one known answer, and a test checks it.
- [ ] `AGENTS.md` has build/test commands and rules; a fresh agent found no gaps.
- [ ] Environment pinned in `environment.yml`.
- [ ] First feature built from an approved plan; tests pass; diff read by you.
- [ ] Prompts and model in `PROMPT_LOG.md`; everything committed.
