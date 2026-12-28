# Pilot dataset

The Phase 0 pilot targets **50 sentences** for **preliminary feasibility testing only**.

## Files

- `pilot_dataset.csv` — 50 English source sentences with Urdu draft versions (unverified)
  and pending Khowar fields.
- `pilot_dataset.template.csv` — header-only template.
- `audio_manifest.csv` — 50-row non-identifying recording manifest (no recordings yet).
- `../../schemas/pilot_sentence.schema.json` — field schema.

## Dataset columns

`sentence_id,topic,speaker_id,dialect_region,audio_path,khowar_native,
khowar_native_script,khowar_native_verified,khowar_native_verifier_id,
khowar_native_verified_at,khowar_roman,khowar_roman_verified,
khowar_roman_verifier_id,khowar_roman_verified_at,english_reference,
english_verified,english_verifier_id,english_verified_at,urdu_reference,
urdu_verified,urdu_verifier_id,urdu_verified_at`

- `english_reference` is the English source sentence.
- `urdu_reference` is an assistant-drafted Urdu version for documentation/preparation
  only; status is `pending` (not verified) and it must not be used for Phase 0 Urdu
  experiments.
- Every Khowar sentence requires two representations: `khowar_native` (native script)
  and `khowar_roman` (Roman Khowar).
- Each representation has its own verification status
  (`pending` | `verified` | `rejected`), anonymous verifier ID (`VER-###`) and timestamp.
- `pending` requires empty verifier ID/timestamp. `verified`/`rejected` require verifier
  metadata. A translation may not be marked verified unless supplied and checked by a
  native speaker.
- Never auto-transliterate one representation into the other and treat it as verified.
- Empty Khowar fields with status `pending` mean the translation has not yet been
  supplied.
- `speaker_id` is anonymous (`SPK-###`) when assigned, otherwise empty until recording.
- `audio_path` is empty until recorded; when supplied it must be under `private/` and the
  local file must exist.
- `topic` is a short category label.

## Current state (Phase 0.2/0.3)

- 50 English source sentences prepared, 50 unique IDs (`S001`–`S050`).
- Urdu drafts: **50/50** present, verification status `pending` (not verified; drafting
  only, no Urdu translation experiments in Phase 0).
- Native-script Khowar translations: **0/50** (pending native-speaker input).
- Roman Khowar translations: **0/50** (pending native-speaker input).
- Independently verified in both representations: **0/50**.
- Available audio recordings: **0/50**; speakers represented: **0**.
- Audio manifest prepared with all 50 sentences as `not_recorded` / `pending`.

No Khowar translations, verification results, recordings or speaker identities have been
invented.

## Workflow

1. Native Khowar speakers supply native-script and Roman Khowar translations; keep both
   independently verified with separate verifier IDs and timestamps.
2. Record consenting speakers per `docs/audio_recording_requirements.md`; keep originals,
   consent records and identity mappings in private storage outside Git.
3. Update `pilot_dataset.csv` statuses/fields and `audio_manifest.csv` metadata/private
   audio references.
4. Validate preparation state:
   `python scripts/validate_pilot.py data/pilot/pilot_dataset.csv --expected 50`
5. Validate strict experiment readiness (after data collection):
   `python scripts/validate_pilot.py data/pilot/pilot_dataset.csv --expected 50 --stage ready`
6. Confirm Git safety: `python scripts/check_git_safety.py`
7. Only then run ASR/MT experiments and score with `scripts/score_asr.py`.
