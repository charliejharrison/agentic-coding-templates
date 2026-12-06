#!/usr/bin/env bash
# Run fastp on each FASTQ pair, then MultiQC over the results.
# Usage: bash run_qc.sh <fastq_dir> [outdir]
# Never writes into <fastq_dir>.
set -euo pipefail

fastq_dir=${1:?usage: run_qc.sh <fastq_dir> [outdir]}
outdir=${2:-results/qc/$(date +%F)}
mkdir -p "$outdir/fastp"

for r1 in "$fastq_dir"/*_R1*.f*q.gz; do
  sample=$(basename "$r1" | sed -E 's/_R1.*//')
  r2=${r1/_R1/_R2}
  fastp --in1 "$r1" --in2 "$r2" \
        --out1 "$outdir/fastp/${sample}_R1.trimmed.fastq.gz" \
        --out2 "$outdir/fastp/${sample}_R2.trimmed.fastq.gz" \
        --json "$outdir/fastp/${sample}.fastp.json" \
        --html "$outdir/fastp/${sample}.fastp.html" \
        --detect_adapter_for_pe --thread 4 2> "$outdir/fastp/${sample}.log"
done

multiqc "$outdir/fastp" --outdir "$outdir" --force --quiet
{ fastp --version 2>&1; multiqc --version; } > "$outdir/tool_versions.txt"
echo "QC finished: $outdir"
