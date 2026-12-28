# Khowar AI Voice — Phase 0 (Pilot Feasibility)

Status: **Phase 0 is in preparation. No ASR or MT experiment has been executed yet.**
All experiment results in this repository are marked `not_run` / `unavailable` until real
outputs are produced, verified and scored.

This repository implements the mandatory Phase 0 amendments. They override any
conflicting instructions from the original Phase 0 brief.

## Non-negotiable rules

1. **Khowar dual representation** — every pilot Khowar sentence has both a native-script
   text and a Roman Khowar text. Each representation is verified independently by a
   native Khowar speaker. Automatic transliteration is never treated as verification.
2. **Two ASR models** — evaluate both `Aizazayyubi/khowar-whisper-asr` and
   `qorica/khowar-asr-ctc-300m` on the same eligible pilot audio wherever technically
   possible. Record each model's actual output script and score it against the matching
   verified reference representation (native script vs native reference; Roman Khowar vs
   Roman reference). No silent conversion or normalisation.
3. **Machine translation** — run only English → Khowar and Khowar → English. Evaluate
   Khowar output in the script the model actually produced against the corresponding
   verified reference. Urdu is documentation / resource investigation only; no Urdu
   translation experiments in Phase 0.
4. **Privacy and Git safety** — audio, identifiable speaker information, consent records
   and identity mappings stay outside Git. Experiment metadata uses anonymous speaker IDs.
5. **Pilot limitations** — the 50-sentence pilot is preliminary / exploratory /
   indicative only. No statistical-significance or general-accuracy claims. A larger
   independent evaluation set is recommended for later phases.
6. **Reporting** — separate results per ASR model, translation direction, output script,
   automatic metric and native-speaker verification/rating. Clearly distinguish measured
   results, unavailable results, estimates and recommendations. Never invent results.

## Repository layout

| Path | Purpose |
|---|---|
| `docs/phase0_amendments.md` | Amendment compliance checklist and experiment protocol |
| `docs/model_inventory.md` | Verified Hugging Face metadata for both ASR models (retrieved 2026-12-28) |
| `docs/phase0_report.md` | Current report — explicitly marked preliminary, with what is still unavailable |
| `docs/phase0_2_dataset_preparation_report.md` | Phase 0.2 pilot dataset preparation report |
| `docs/phase0_3_report.md` | Phase 0.3 report: commit, smoke test, investigations, scoring, Urdu drafts |
| `docs/phase0_resource_investigation.md` | Consolidated TTS/parallel/Urdu/lexical resource investigation with access/licence checks |
| `docs/phase0_asr_smoke_test.md` | Detailed ASR smoke-test record: revisions, audio links, settings, outputs, runtimes |
| `docs/phase0_smoke_test.md` | Earlier non-Common-Voice smoke-test summary (see detailed doc above) |
| `docs/tts_investigation.md` | Khowar TTS resource investigation (links, licences, access) |
| `docs/parallel_dataset_investigation.md` | English–Khowar parallel dataset investigation |
| `docs/urdu_resource_investigation.md` | Urdu resource investigation (documentation only) |
| `docs/reporting_template.md` | Required report structure for final results |
| `docs/audio_recording_requirements.md` | Recording conditions, consent and privacy rules |
| `docs/audio_preprocessing.md` | Separate preprocessing specification (original audio retained) |
| `configs/phase0_experiments.json` | Experiment matrix, model declarations, run statuses |
| `schemas/pilot_sentence.schema.json` | Pilot sentence record with separate verification status per script |
| `data/pilot/README.md` | Dataset rules and private/audio separation |
| `data/pilot/pilot_dataset.csv` | 50 English source sentences + unverified Urdu drafts; Khowar fields pending |
| `data/pilot/audio_manifest.csv` | 50-row non-identifying recording manifest (no recordings yet) |
| `data/pilot/pilot_dataset.template.csv` | Header-only template |
| `scripts/validate_pilot.py` | Dataset + manifest validation (preparation and strict ready stages) |
| `scripts/score_asr.py` | Raw WER/CER scoring with script-match enforcement and no hidden normalisation |
| `scripts/check_git_safety.py` | Fails if audio, consent, private or credential material is tracked |
| `.gitignore` | Keeps recordings, mappings, consent records and credentials out of Git |

## Current experiment status

| Experiment | Output script | Status | Results |
|---|---|---|---|
| `Aizazayyubi/khowar-whisper-asr` | **To be recorded from actual output** (not documented on model card) | `not_run` | Unavailable |
| `qorica/khowar-asr-ctc-300m` | Arabic script (per model card; confirm from output) | `not_run` | Unavailable |
| English → Khowar MT | To be recorded from actual output | `not_run` | Unavailable |
| Khowar → English MT | N/A (English output) | `not_run` | Unavailable |
| Urdu resources | N/A | `documentation_only` | No experiments allowed in Phase 0 |

No WER, CER, BLEU or native-speaker rating is reported as measured yet. Vendor-reported
numbers on the model cards are external claims, not Phase 0 measurements; they are
recorded separately in `docs/model_inventory.md`.

## Before any evaluation run

- Populate the 50-sentence pilot with both Khowar representations, each independently
  verified by a native speaker; run `python scripts/validate_pilot.py`.
- Confirm local audio paths and consent records exist only in private storage.
- Run `python scripts/check_git_safety.py` and confirm Git tracking status.
- Record each model's actual output script per sample before choosing the reference.
