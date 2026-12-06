# scripts/

Code for the **deterministic** steps of the skill (the steps marked **D** in
`TASK_NOTES.md`). A script gives the same result every time; asking the agent to redo
the step from scratch does not.

Guidelines:

- One script per step, runnable on its own from the command line.
- Take paths as arguments; never hard-code a user's directory.
- Print a short summary to stdout and exit non-zero on failure, so the agent (and you)
  can tell it failed.
- Never write into the input folder.
- Each script gets a test in `tests/` that runs on `test-cases/case-01/input/`.
