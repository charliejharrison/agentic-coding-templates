# Task spec

Fill in by hand before using any model [V1 · Specify first].

- **Task the small model will do:** <e.g. "Turn free-text GEO sample descriptions into
  structured fields: organism, tissue, cell type, condition, assay.">
- **Why a small model?** <cost at scale / runs offline / data can't leave the institution / speed / energy>
- **Student model:** <e.g. a fine-tuned small open model, or a classifier on embeddings>
- **Inputs:** <source, format, how many available, licence>
- **Output:** defined in `schema.json`.
- **Rules for hard cases:** <e.g. "If tissue isn't stated, use 'unknown'. Never infer
  from the study title alone.">
- **Good enough means:** <e.g. "≥ 90% exact match per field on the gold set">
- **Data I must not send to a model provider:** <e.g. anything from controlled-access studies>
