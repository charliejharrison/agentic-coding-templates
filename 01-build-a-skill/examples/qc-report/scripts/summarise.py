"""Collect per-sample metrics from fastp JSON files into summary.csv.

Usage: python summarise.py <outdir>
"""
import csv
import json
import sys
from pathlib import Path

FIELDS = [
    "sample", "reads_before", "reads_after", "q30_rate_after",
    "duplication_rate", "adapter_trimmed_fraction", "r1_r2_count_match",
]


def metrics(json_path: Path) -> dict:
    d = json.loads(json_path.read_text())
    before = d["summary"]["before_filtering"]
    after = d["summary"]["after_filtering"]
    adapter_reads = d.get("adapter_cutting", {}).get("adapter_trimmed_reads", 0)
    read1 = d.get("read1_after_filtering", {}).get("total_reads")
    read2 = d.get("read2_after_filtering", {}).get("total_reads")
    return {
        "sample": json_path.name.removesuffix(".fastp.json"),
        "reads_before": before["total_reads"],
        "reads_after": after["total_reads"],
        "q30_rate_after": round(after["q30_rate"], 4),
        "duplication_rate": round(d["duplication"]["rate"], 4),
        "adapter_trimmed_fraction": round(adapter_reads / before["total_reads"], 4),
        "r1_r2_count_match": read1 == read2 if read1 is not None else "unknown",
    }


def main() -> int:
    outdir = Path(sys.argv[1])
    rows = [metrics(p) for p in sorted((outdir / "fastp").glob("*.fastp.json"))]
    with open(outdir / "summary.csv", "w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} samples to {outdir / 'summary.csv'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
