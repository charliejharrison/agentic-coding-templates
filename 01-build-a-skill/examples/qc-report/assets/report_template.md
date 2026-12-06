# Read QC: <run id>

- **Date:** <YYYY-MM-DD>
- **Skill:** qc-report v<version>
- **Input:** `<fastq_dir>` (<n> samples)
- **Tools:** fastp <version>, MultiQC <version>

## Summary

<n_pass> PASS, <n_warn> WARN, <n_fail> FAIL.

## Results

| Sample | Reads before | Reads after | Q30 after | Duplication | Adapter-trimmed | Status |
|---|---|---|---|---|---|---|

## Flags

- <sample>: <metric> = <value> (threshold <...>). <Suggested next step.>

## Caveats

<e.g. "No sample sheet given, so sample names come from file names.">

Full MultiQC report: `<outdir>/multiqc_report.html`
