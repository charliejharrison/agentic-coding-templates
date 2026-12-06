# Task notes: the repeated process you want to turn into a skill

Fill this in **by hand, before you open an agent** [P1 · Gather · V1 · Specify first].
It is the raw material for `SKILL.md`. Fifteen minutes here saves an hour of the agent
guessing. Bullet points are fine.

## 1. What is the task?

- **Name (lowercase, hyphens, ≤ 64 characters):** <e.g. `qc-report`, `geo-metadata-tidy`, `amr-gene-summary`>
- **One sentence:** <e.g. "Run read QC on a folder of paired FASTQ files and write a one-page report.">
- **How often do you (or your group) do it?** <e.g. every sequencing run, ~monthly>
- **Who does it now, and how long does it take?** <...>
- **Words people use when they ask for it:** <e.g. "QC", "fastp", "MultiQC", "check the run">
  (These go in the skill's `description`, which is how the agent decides to open it.)

## 2. Inputs

| Input | Format | Where it usually lives | Example in `test-cases/`? |
|---|---|---|---|
| <paired FASTQ files> | <.fastq.gz, *_R1/*_R2> | <data/raw/run_YYYYMMDD/> | <yes: case-01> |
| <sample sheet> | <CSV: sample_id, condition> | <...> | <...> |

## 3. Steps, as you do them now

Number them. Mark each step **D** (deterministic: always the same, could be a script)
or **J** (judgement: needs reading, deciding, writing).

1. <D: run fastp on each pair with these settings: ...>
2. <D: run MultiQC over the fastp output>
3. <J: look at the duplication and adapter plots; decide which samples fail>
4. <J: write a short summary for the group channel>

## 4. Outputs

| Output | Format | Who reads it |
|---|---|---|
| <qc_report.md> | <Markdown, one table + 5 bullet points> | <PI, the person who ran the sequencing> |

## 5. What "good" looks like

<The checks you do in your head. Thresholds, sanity checks, things that are always true.
e.g. "Q30 ≥ 85% of bases; read count within 20% of the facility's report; R1 and R2
counts identical; no sample lost between input and report.">

## 6. What goes wrong

<Failure modes you have seen. e.g. "Truncated file from a failed transfer", "sample sheet
names do not match file names", "someone runs it on the wrong genome build".>

## 7. What the agent must never do

<e.g. delete or overwrite raw files; change thresholds without asking; email anyone.>

## 8. A past run you know the answer to

<Point to one (small) past input and the output you were happy with. This becomes
`test-cases/case-01/`. Without a known answer you cannot tell whether the skill works.>
