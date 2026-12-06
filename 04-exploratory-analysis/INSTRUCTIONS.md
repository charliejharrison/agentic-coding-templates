# Case study 4: Exploratory analysis of a dataset

**Goal:** explore a dataset with an agent's speed without fooling yourself: every
result traceable to a script, sanity-checked against things you already know, and
clearly marked exploratory until checked on held-out data.
**Time:** ~2 hours. **You leave with:** reproducible scripts, a findings log that separates
*exploratory* from *confirmed*, and a held-out set for checking.

No data of your own? Use a public dataset you know well, so you can tell when results
look wrong. Check its licence first.

## Files

| File | Fill in |
|---|---|
| `QUESTION.md` | Step 1, by hand |
| `DATA_DICTIONARY.md` | Step 2 |
| `AGENTS.md`, `README.md` | Step 3 |
| `analysis/00_holdout.py` | Step 2: run once |
| `analysis/01_...`, `02_...` | Steps 4–5, with the agent |
| `FINDINGS.md` | Steps 5–6, as you go |

## Steps

**0 · Set up [G1]**
Copy the folder, `git init`, commit. Start your agent from inside it.

**1 · Write down the question (15 min, no AI) [V1]**
Fill in `QUESTION.md`. The *known results* are your sanity checks; the *hypotheses for
later* are what you promise not to test on the exploration set.

**2 · Gather the data and hold some back [P1 · G2]**

```bash
cp <your data> data/raw/ && chmod -R a-w data/raw
shasum -a 256 data/raw/*        # record in DATA_DICTIONARY.md
python analysis/00_holdout.py data/raw/<file>.csv --group <study/site/clade column>
```

Fill in `DATA_DICTIONARY.md` (the agent can draft the column table; you check units
and missing-value codes).

**3 · Write context [P2]**
Fill in `AGENTS.md` and commit.

**4 · Load and check against what you know [P3 · V4]**

```text
Read AGENTS.md, QUESTION.md and DATA_DICTIONARY.md. Plan, in plans/001-load-check.md,
a script analysis/01_load_and_check.py that loads data/processed/explore.csv, checks
types, ranges and missing values against DATA_DICTIONARY.md, and tests each "known
result" in QUESTION.md. Don't write code yet.
```

Approve the plan, let it build, run the script yourself. If a known result fails, stop:
the problem is in the data or the code, not a discovery.

**5 · Explore, one question per script [P4 · P5]**

```text
Propose 3–5 exploratory analyses for the question in QUESTION.md, in
plans/002-explore.md. For each: what it shows, the plot or test, the confounders
it can't rule out, and how many comparisons it adds. Don't run anything yet.
```

Pick one or two. For each, ask for a numbered script, run it, look at the figure
yourself, and log what you see in `FINDINGS.md` as *exploratory*, including dead ends.
Read the diff: watch for silently dropped rows, changed filters, and tests chosen
after seeing the data.

**6 · Check one finding [V5]**
Pick your most interesting finding. In a **fresh session**:

```text
Read FINDINGS.md finding #<n> and the script that produced it. Without changing that
script, check the finding on data/processed/holdout.csv and, if possible, with a
different method. Report the result whether or not it holds.
```

Update its status in `FINDINGS.md`: *checked* or *dropped*.

**7 · Update [P6]**
Record decisions in `AGENTS.md`, prompts and model in `PROMPT_LOG.md`, fill in
`README.md`, commit. Check `README.md`'s reproduce steps run from a clean clone.

## Chat only, or no AI

- **Chat:** paste `AGENTS.md`, `QUESTION.md`, `DATA_DICTIONARY.md` and the first
  ~20 rows (never sensitive data) into the chat. Ask for scripts, run them yourself,
  and keep `FINDINGS.md` yourself.
- **No AI:** do steps 1–2 and write the known-result checks and the `AGENTS.md` rules.
  Then review a partner's `FINDINGS.md`: is anything called confirmed that isn't?

## Done when

- [ ] Raw data read-only and checksummed; held-out set made before exploring.
- [ ] Known results reproduced before anything new was believed.
- [ ] Every finding traces to a committed script and figure.
- [ ] Nothing marked confirmed without a held-out or independent check.
- [ ] Dead ends recorded; prompts and model in `PROMPT_LOG.md`.
