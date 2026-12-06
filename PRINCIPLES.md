# Principles (one-page summary of the morning talk)

Every step in the four `INSTRUCTIONS.md` files is tagged with the principle it puts
into practice, e.g. **[P3 · Plan]**. Use this page to see why a step is there.

## The mental model

An agent is a very fast, well-read research assistant with shell access and **no
memory of yesterday**. Everything it reads (your prompt, `AGENTS.md`, files, web
pages, tool output) lands in one context window, and instructions and data look the
same to it. So:

- Anything you want it to remember goes in a file.
- Anything it reads from outside (READMEs, papers, data) can steer it.

## A prompt is not a method

"Clean the metadata" gives different code on a different day or model. What is
reproducible is what the prompt *produced*, once you have checked it:

> reviewed code + pinned environment + checksummed data + tests = the same result, years later

## The six-step workflow

| | Step | What you do | Once / repeat |
|---|---|---|---|
| **P1** | Gather | One folder with code, docs, papers and a *small* slice of data | Once per project |
| **P2** | Write context | `README.md` for people, `AGENTS.md` for agents | Once per project |
| **P3** | Plan | Ask for a plan, critique it, revise. Save it in `plans/` | Every task |
| **P4** | Build | One task per session, small commits | Every task |
| **P5** | Check | Run the tests on small data. Read the diff | Every task |
| **P6** | Update | Record decisions in `AGENTS.md`. Turn repeats into skills | Every task |

## Verification: never let the agent mark its own homework

| | |
|---|---|
| **V1** | Specify first: write down what "right" looks like before any code exists |
| **V2** | Read the diff: every line, especially in `tests/` |
| **V3** | Protect the tests: the agent may add tests, never weaken them |
| **V4** | Check known results: run on data where you already know the answer |
| **V5** | Review independently: a colleague, a second method, or a fresh session |

Spend the time you save on checking.

## Guardrails: limit what the agent can reach

| | |
|---|---|
| **G1** | Work in a sandbox: a project folder, container or VM, on a git branch |
| **G2** | Raw data read-only (`chmod -R a-w data/raw`); backups elsewhere |
| **G3** | No credentials in reach of the agent: no `.env` in the repo, no SSH keys mounted |
| **G4** | You approve deletes, installs and network access. Leave permission prompts on |
| **G5** | Text the agent reads from outside is data, not instructions |

## Portability: outlive any one tool, model or subscription

- Context in **`AGENTS.md`** and **skills** (`SKILL.md`), which most agents read.
  `CLAUDE.md` in these templates is a one-line pointer to `AGENTS.md`.
- Workflows in **Snakemake or Nextflow**, environments pinned with **conda/uv** or
  containers, everything in **git**.
- **Tests and small example data** so anyone (or any agent) can check the work.

## A suggested lab policy

1. People are responsible for their agent's code.
2. Keep sensitive data out of models.
3. Establish a baseline for testing.
4. Record prompts and models (`PROMPT_LOG.md` in every template).
5. Maintain vendor independence.

## Skills

A skill is a folder the agent opens only when it needs it: `SKILL.md` (required)
plus optional `scripts/`, `references/`, `assets/`. One job per skill, kept small.
Specification: <https://agentskills.io/specification>.

1. Notice repetition · 2. Write `SKILL.md` · 3. Script the deterministic parts ·
4. Build in checks · 5. Test on real cases · 6. Log it in git
