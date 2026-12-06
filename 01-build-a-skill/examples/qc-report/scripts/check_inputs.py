"""Check a FASTQ directory for complete R1/R2 pairs before running QC.

Usage: python check_inputs.py <fastq_dir>
Exits non-zero, with a message, if any file is unpaired or empty.
"""
import re
import sys
from pathlib import Path

PATTERN = re.compile(r"^(?P<sample>.+?)_R(?P<read>[12])[^/]*\.f(ast)?q\.gz$")


def find_pairs(fastq_dir: Path) -> tuple[dict[str, dict[str, Path]], list[str]]:
    pairs: dict[str, dict[str, Path]] = {}
    problems: list[str] = []
    for path in sorted(fastq_dir.iterdir()):
        match = PATTERN.match(path.name)
        if not match:
            continue
        if path.stat().st_size == 0:
            problems.append(f"empty file: {path.name}")
        pairs.setdefault(match["sample"], {})[match["read"]] = path
    for sample, reads in pairs.items():
        if set(reads) != {"1", "2"}:
            problems.append(f"unpaired sample: {sample} has only R{''.join(reads)}")
    return pairs, problems


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    fastq_dir = Path(sys.argv[1])
    pairs, problems = find_pairs(fastq_dir)
    if not pairs:
        print(f"No FASTQ pairs found in {fastq_dir}")
        return 1
    for p in problems:
        print(f"PROBLEM: {p}")
    print(f"{len(pairs)} samples found: {', '.join(pairs)}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
