"""Split the data once into an exploration set and a held-out set.

Explore freely on data/processed/explore.csv. Touch data/processed/holdout.csv only
to check a finding you have already written down in FINDINGS.md.

Usage: python analysis/00_holdout.py data/raw/<file>.csv [--group <column>] [--frac 0.3]
"""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd

ap = argparse.ArgumentParser()
ap.add_argument("input")
ap.add_argument("--group", help="split by this column (e.g. study, site, clade) to avoid leakage")
ap.add_argument("--frac", type=float, default=0.3)
ap.add_argument("--seed", type=int, default=42)
args = ap.parse_args()

df = pd.read_csv(args.input)
rng = np.random.default_rng(args.seed)
if args.group:
    groups = df[args.group].unique()
    held = set(rng.choice(groups, size=max(1, int(len(groups) * args.frac)), replace=False))
    mask = df[args.group].isin(held)
else:
    mask = pd.Series(rng.random(len(df)) < args.frac, index=df.index)

out = Path("data/processed")
out.mkdir(parents=True, exist_ok=True)
df[~mask].to_csv(out / "explore.csv", index=False)
df[mask].to_csv(out / "holdout.csv", index=False)
print(f"explore: {(~mask).sum()} rows, holdout: {mask.sum()} rows (seed {args.seed})")
