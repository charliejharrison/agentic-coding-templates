# analysis/

Numbered scripts that run top to bottom from `data/raw/`:

- `00_holdout.py`: set aside a held-out subset (run once, first).
- `01_load_and_check.py`: load, check against `DATA_DICTIONARY.md` and the known results in `QUESTION.md`.
- `02_...`: one question per script. Outputs to `results/<date>/`.

Scripts, not notebook cells run out of order. Notebooks are fine for looking; anything
in `FINDINGS.md` must come from a script.
