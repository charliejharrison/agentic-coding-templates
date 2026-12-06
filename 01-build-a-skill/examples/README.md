# Worked example

`qc-report/` is a complete, small skill matching the example in the talk. Read it
before writing your own: it shows the shape to aim for, not a tool to use as-is.

Notice:

- The `description` says **what** and **when**, using the words people actually type.
- Deterministic work (running fastp and MultiQC, parsing their JSON) is in `scripts/`.
- Judgement (which samples to flag) is guided by `references/thresholds.md`, which the
  agent reads only when it reaches that step.
- The output has a fixed shape (`assets/report_template.md`), so reports are comparable
  across runs.
- There is a short **Never** list.

## Other skill ideas from workshop participants' areas

| Skill | Deterministic part (script) | Judgement part (agent) |
|---|---|---|
| `geo-metadata-tidy` | Download series matrix, extract sample characteristics | Map free-text fields to a controlled vocabulary, flag ambiguous samples |
| `kraken-abundance-summary` | Run Bracken, merge per-sample tables | Summarise shifts over time; flag low-read samples |
| `amr-gene-context` | BLAST/AMRFinder for a gene, extract flanking regions | Classify the mobile element context, list uncertain calls |
| `methylation-paper-entry` | Fetch paper metadata from DOI | Extract species, tissue, method into the catalogue's schema; cite the sentence |
| `snp-callset-sanity` | bcftools stats, Ti/Tv, per-line counts | Compare with expected mutation rate; flag outlier lines |
| `lab-figure-style` | Apply the group's matplotlib/ggplot theme | Check labels, units, colour-blind palette |
