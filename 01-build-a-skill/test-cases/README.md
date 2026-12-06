# Test cases

Real examples where **you already know the right answer** [V4 · Check known results].
They are how you find out whether the skill works, and whether it still works after
you (or a new model version) change something.

One folder per case:

```
test-cases/
└── case-01/
    ├── input/       # small real input (a few MB at most; subsample if needed)
    ├── expected/    # the output you were happy with, or the key numbers from it
    └── NOTES.md     # what this case tests, and what a correct run must get right
```

Aim for three cases by the end of the afternoon:

1. **A typical case.** The run you described in `TASK_NOTES.md` section 8.
2. **A case that should be flagged.** e.g. one sample with low quality, a truncated file.
3. **A near-miss that should not trigger the skill.** Write it as a prompt in
   `trigger_prompts.md`, not as data.

Do not put sensitive or unpublished data here if the folder will be shared.
Subsample public data instead (e.g. `seqtk sample -s 42 in.fastq.gz 1000`).
