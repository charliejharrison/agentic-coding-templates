# Trigger prompts

Does the agent open the skill when it should, and leave it alone when it should not?
Try each prompt in a **fresh session** and note whether the skill was used.

| Prompt | Should trigger? | Did it? (date, model) |
|---|---|---|
| <"Can you QC the reads in data/raw/run_01?"> | yes | |
| <"Check the quality of this sequencing run"> | yes | |
| <"Run fastp on these files"> | yes | |
| <"Align these reads to the reference"> | no | |
| <"Summarise the methods section of this paper"> | no | |

If it fails to trigger, the fix is almost always the `description` in `SKILL.md`.
