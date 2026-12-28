# Khowar AI Voice — Phase 0 Report (Preliminary)

> **Status: IN PROGRESS — preliminary / exploratory feasibility work.**
> No ASR or MT experiment has been executed yet. This document contains **no measured
> results**. Every result field is explicitly `unavailable` until real outputs are
> produced and verified.

## 1. Scope and amendments applied

- Khowar sentences carry two independently verified representations: native script and
  Roman Khowar (`schemas/pilot_sentence.schema.json`).
- ASR models under evaluation: `Aizazayyubi/khowar-whisper-asr` and
  `qorica/khowar-asr-ctc-300m`.
- MT directions under evaluation: English → Khowar, Khowar → English only.
- Urdu: documentation / resource investigation only; no Phase 0 experiments.
- Privacy: audio, consent records and identity mappings excluded from Git.

## 2. ASR results

### 2.1 `Aizazayyubi/khowar-whisper-asr`

| Item | Value |
|---|---|
| Output script (actual, observed) | **Unavailable** — not yet run; model card does not state it |
| Automatic metrics vs matching verified reference | **Unavailable** |
| Native-speaker verification / ratings | **Unavailable** |
| Status | `not_run` |

### 2.2 `qorica/khowar-asr-ctc-300m`

| Item | Value |
|---|---|
| Output script (documented) | Arabic script (model card); confirm from actual outputs |
| Output script (actual, observed) | **Unavailable** — not yet run |
| Automatic metrics vs matching verified reference | **Unavailable** |
| Native-speaker verification / ratings | **Unavailable** |
| Status | `not_run` |

Vendor-reported Common Voice 28.0 metrics (WER 30.66%, CER 7.63%) are external model-card
claims, not measurements from this pilot and not comparable to this pilot's data. See
`docs/model_inventory.md`.

## 3. Machine translation results

### 3.1 English → Khowar

| Item | Value |
|---|---|
| Output script (actual, observed) | **Unavailable** — not yet run |
| Automatic metrics vs matching verified reference | **Unavailable** |
| Native-speaker verification / ratings | **Unavailable** |
| Status | `not_run` |

### 3.2 Khowar → English

| Item | Value |
|---|---|
| Output script (actual, observed) | English (expected; confirm from output) |
| Automatic metrics vs matching verified reference | **Unavailable** |
| Native-speaker verification / ratings | **Unavailable** |
| Status | `not_run` |

### 3.3 Urdu

Documentation / resource investigation only. Translation experiments are not permitted in
Phase 0. Status: `documentation_only`.

## 4. Pilot dataset status

| Item | Value |
|---|---|
| Intended size | 50 sentences |
| English source sentences prepared | 50/50 (`data/pilot/pilot_dataset.csv`) |
| Urdu drafts prepared (unverified, documentation only) | 50/50 (`urdu_verified=pending`) |
| Collected / verified | **Unavailable** — Khowar translations not yet supplied |
| Khowar native-script verification | Pending (per-sentence independent verification required) |
| Roman Khowar verification | Pending (per-sentence independent verification required) |
| Audio recordings | **0/50** available; manifest prepared (`data/pilot/audio_manifest.csv`) |
| Speakers represented | **0** |
| Speaker diversity | To be documented; anonymous speaker IDs only |
| Dialect coverage | To be documented |
| Audio / consent / identity mapping | Private storage only; not tracked in Git |

## 5. Limitations (mandatory statements)

All future pilot results must be labelled **indicative / exploratory / preliminary**. From
this 50-sentence pilot we must not claim statistical significance, language-wide accuracy,
or definitive model superiority.

Known risks to document once data is collected:

- **Sample size**: 50 sentences is small; per-script and per-model metrics will have high
  uncertainty.
- **Speaker diversity**: number, gender, age, region and recording conditions must be
  reported; limited diversity restricts generalisation.
- **Dialect coverage**: Khowar dialect/regional variation may be under-represented.
- **Data leakage**: `qorica/khowar-asr-ctc-300m` was trained on Common Voice Khowar and
  its card states speaker overlap was not checked. Avoid or flag any pilot overlap with
  Common Voice/training data. Training provenance for `Aizazayyubi/khowar-whisper-asr`
  is only partially documented.
- **Script/transliteration risk**: automatically converting between native and Roman
  scripts would hide errors; only independently verified references may be used.
- **ASR smoke-test access**: Common Voice 28 Khowar is gated behind MDC authentication
  (HTTP 401); only a non-Common-Voice technical smoke test was possible so far
  (`docs/phase0_smoke_test.md`).
- **Model suitability**: `qorica` documents read-speech-only training and a 20 s clip
  limit; `Aizazayyubi` output script is undocumented.

## 6. Recommendations

1. Populate the 50-sentence pilot with both Khowar representations, each verified
   independently by a native speaker.
2. Record actual output script per sample for each model before choosing the reference.
3. Run both ASR models on the same eligible samples (log any exclusion, e.g. >20 s).
4. Run only English → Khowar and Khowar → English MT experiments.
5. Build a larger, independent evaluation dataset (new speakers, broader dialect coverage,
   documented consent, no training-data overlap) for subsequent phases.

## 7. Classification of information in this report

| Category | Present in this report |
|---|---|
| Measured results | None yet |
| Unavailable results | All ASR/MT metrics, native-speaker ratings (marked above) |
| Estimates | None |
| Recommendations | Section 6 |
