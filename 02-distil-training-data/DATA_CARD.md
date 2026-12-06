# Data card

Fill in when you release or reuse the dataset. Commit it alongside the data [Lab norm 4].

- **Task:** <from TASK_SPEC.md>
- **Inputs:** <source, accessions, licence, n>
- **Teacher model and settings:** <model ID, effort; copied from data/labels/*.jsonl `_meta`>
- **Prompt:** `prompts/teacher_v<N>.md` at commit <hash>
- **Generated:** <dates>
- **Filtering:** <n generated → n failing schema → n failing evidence check → n low confidence removed → n kept>
- **Teacher accuracy on gold set:** <per-field, from scripts/evaluate.py>
- **Splits:** <train/val/test sizes; split by `group` so no study is in two splits>
- **Known weaknesses:** <fields or groups where the teacher was poor>
- **Terms:** <checked the model provider's terms on using outputs to train models: yes / notes>
