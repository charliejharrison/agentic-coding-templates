# <skill-name>

<!-- For people. Replace the <...> parts once the skill works. -->

<One paragraph: what the skill does, for whom, and what it produces.>

## Install

Copy the skill folder to where your agent looks for skills:

| Agent | Project-level | All projects |
|---|---|---|
| Claude Code | `.claude/skills/<skill-name>/` | `~/.claude/skills/<skill-name>/` |
| Agents that follow the shared convention | `.agents/skills/<skill-name>/` | `~/.agents/skills/<skill-name>/` |

Check your agent's documentation: locations differ between tools and versions.
Start a new session and check the skill is listed (in Claude Code, `/skills`).

## Requirements

<Software and versions the scripts need, e.g. fastp >= 0.23, multiqc >= 1.20, Python 3.10+.>

## Use

Ask for the task in plain words (e.g. "<QC the run in data/raw/run_01>"), or call the
skill by name: `/<skill-name>`.

## Tested on

| Case | What it covers | Last passed (date, agent, model) |
|---|---|---|
| `test-cases/case-01` | <typical run> | <2026-12-07, Claude Code, claude-opus-5-5> |

## Changelog

- 0.1.0 (<date>): first version.
