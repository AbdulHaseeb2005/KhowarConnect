# Phase 0 Reporting Template

Use this structure for final results. Every number must be traceable to an experiment run
artifact. If data is missing, write `unavailable` — never estimate silently.

## Mandatory disclaimer

> Results below come from a 50-sentence pilot intended for preliminary feasibility testing
> only. They are indicative and exploratory, not statistically significant, not a
> language-wide accuracy claim, and not evidence of definitive model superiority.

## Pilot dataset summary (measured)

- Number of sentences:
- Number of unique speakers (anonymous IDs):
- Speaker diversity notes:
- Dialect/regional coverage:
- Recording conditions:
- Khowar native-script verified: `x/y` (verifier IDs)
- Roman Khowar verified: `x/y` (verifier IDs)
- English reference verified: `x/y`
- Exclusions and reasons:
- Potential data leakage / overlap analysis:

## ASR results — one subsection per model

### Model: `<model_id>`

- Availability, licence, architecture, input format, preprocessing (see inventory):
- Actual output script(s) observed (per sample if mixed):
- Eligible sample count / exclusion reasons:

| Output script | Metric | Value | N samples | Notes |
|---|---|---|---|---|
| Native script | WER (raw) | | | |
| Native script | CER (raw) | | | |
| Native script | CER (no whitespace) | | | |
| Roman Khowar | WER (raw) | | | |
| Roman Khowar | CER (raw) | | | |
| Roman Khowar | CER (no whitespace) | | | |

- Scoring method: raw strings, whitespace tokenisation for WER, script-match enforced, no
  silent normalisation/conversion. Any explicitly applied option must be listed here.
- Native-speaker verification (per sample + aggregate): accept / minor errors / reject;
  rating scale used; verifier IDs; script checked.
- Measured vs unavailable vs estimates vs recommendations: (classify each item)

## Machine translation results — one subsection per direction

### Direction: English → Khowar

- Model / system:
- Actual output script observed:
- Reference representation used (must match output script):
- Automatic metrics (metric name, value, N, normalisation settings):
- Native-speaker verification and ratings:
- Error analysis examples (anonymous sentence IDs only):
- Classification: measured / unavailable / estimate / recommendation

### Direction: Khowar → English

- Model / system:
- Actual output script observed:
- Automatic metrics:
- Native-speaker verification and ratings:
- Error analysis:
- Classification: measured / unavailable / estimate / recommendation

### Urdu

- Documentation / resource investigation only. No Phase 0 translation experiments.

## Limitations

- Sample size, speaker diversity, dialect coverage, recording conditions.
- Potential data leakage and provenance.
- Script handling (native vs Roman; independent verification only).
- Recommendation for a larger independent evaluation dataset.
