# <analysis name>

<The question, the data, and the main findings, in a paragraph. For people.>

## Reproduce

```bash
conda env create -f environment.yml && conda activate <analysis-name>
python analysis/00_holdout.py data/raw/<file>.csv --group <column>
python analysis/01_load_and_check.py
# ... each numbered script in order
```

See `FINDINGS.md` for what is exploratory and what is confirmed.
