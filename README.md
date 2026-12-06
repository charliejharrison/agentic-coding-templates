# Agentic coding templates for computational biology

Starter projects for the afternoon session of the UCL AI × BIO workshop
(7 December 2026): *Agentic coding for computational biology*.

Each folder is a self-contained template. Copy one, follow its `INSTRUCTIONS.md`,
and you leave with something you can keep using in your own group.

| Folder | Case study | Pick this if you… | You leave with |
|---|---|---|---|
| [`01-build-a-skill/`](01-build-a-skill/) | Build a skill for a repeatable task | do the same analysis, QC or write-up by hand every few weeks | A tested `SKILL.md` your group can reuse with any agent |
| [`02-distil-training-data/`](02-distil-training-data/) | Distil training data from a frontier model | want a small, cheap or local model to do one narrow job (e.g. annotate metadata) | A labelled, validated dataset with a data card, and a gold set to evaluate any model against |
| [`03-new-software-project/`](03-new-software-project/) | Start a new software project in a clean repo | are starting a tool or pipeline and want it set up well from day one | A repo with `AGENTS.md`, a spec, tests and a first feature built and checked |
| [`04-exploratory-analysis/`](04-exploratory-analysis/) | Exploratory analysis of a dataset | have a dataset and a broad question | A reproducible exploration with a findings log that separates *exploratory* from *confirmed* |

You are not expected to do all four. Pick one, and go as far as you get.

[`PRINCIPLES.md`](PRINCIPLES.md) is a one-page summary of the morning talk. Each step
in the instructions is tagged with the principle behind it, e.g. **[V3 · Protect the tests]**.

## Three ways in

Everything here works at three levels of access. Each `INSTRUCTIONS.md` says what to
do differently at each level.

| Your access | Your role this afternoon |
|---|---|
| **No AI access** | **Design the guardrails.** Fill in the templates by hand (`AGENTS.md`, the spec, the checks). Pair with someone who has an agent and act as the reviewer. This is the role a PI plays when group members use these tools. |
| **Free tier (chat)** | **Draft with chat.** Paste `AGENTS.md` as your first message, then the prompts one at a time. You run the code yourself, which makes every verification step explicit. |
| **Pro, Max or trial (agent)** | **Run an agent safely.** Use Claude Code (or Codex, Gemini CLI, Copilot) in the copied folder, with permission prompts left on. |

A Claude trial or Pro plan gives access to Claude Code. The templates are written to
be provider-neutral: `AGENTS.md` and skills work with most coding agents.

## Getting started

1. **Get the template.** Either click *Use this template* on GitHub, or:

   ```bash
   git clone https://github.com/charliejharrison/agentic-coding-templates.git
   ```

   Then copy the folder you want somewhere new, outside this repo:

   ```bash
   cp -r agentic-coding-templates/04-exploratory-analysis ~/projects/my-analysis
   ```

2. **Make it a git repo.** Git is your only reliable undo.

   ```bash
   cd ~/projects/my-analysis && git init && git add -A && git commit -m "Start from template"
   ```

3. **Open `INSTRUCTIONS.md`** and work through it top to bottom.

If you use Claude Code, start it from inside the copied folder (`cd ~/projects/my-analysis && claude`)
so it can only see that project.

## Rules for today

1. **Plan before code.** Read the agent's plan and correct it in plain language.
2. **Small before big.** Run on data whose answer you already know.
3. **Verify before trusting.** A test, a hand-checked sample, or an independent method
   agreeing. Never "it ran without errors".
4. **Never run an agent for the first time in a repo you can't afford to break.**
   Use a copy or a scratch branch.

## Do not paste sensitive data

No unpublished patient or participant data, nothing under a data-sharing agreement
that does not cover sending it to a model provider, no credentials. Use public data
or a synthetic subset. If in doubt, ask before you paste.

## What every template contains

| File | Purpose |
|---|---|
| `INSTRUCTIONS.md` | Step-by-step walkthrough with prompts. Delete it once you have finished |
| `AGENTS.md` | Context and rules for the agent: build and test commands, conventions, what it must never do |
| `CLAUDE.md` | One line, `@AGENTS.md`, so Claude Code reads the same file as other agents |
| `README.md` | For people: what the project is and how to run it |
| `PROMPT_LOG.md` | Which model, which prompt, what came out and what you changed (lab norm 4) |
| `plans/` | Saved plans, one file per task |

Text in `<angle brackets>` is a placeholder for you to replace.
