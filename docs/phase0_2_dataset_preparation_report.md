# Phase 0.2 — Pilot Dataset Preparation Report

> **Status: dataset preparation only.** No ASR or MT experiments were run and Phase 1
> was not started. No Khowar translations, verification results, recordings or speaker
> identities were fabricated.

## Summary counts

| Item | Count |
|---|---|
| Dataset rows prepared | **50** (`S001`–`S050` in `data/pilot/pilot_dataset.csv`) |
| Sentences with English source | **50 / 50** |
| Sentences with both translations (native + Roman) | **0 / 50** — Khowar translations pending native speakers |
| Sentences with native-script translation only | **0 / 50** |
| Sentences with Roman Khowar translation only | **0 / 50** |
| Independently verified in both representations | **0 / 50** |
| Available audio recordings | **0 / 50** |
| Speakers represented | **0** |
| Audio manifest rows prepared | **50** (`data/pilot/audio_manifest.csv`) |

## Dataset description

- 50 unique English source sentences across 15 topic/category labels: greeting, family,
  daily_routine, food, market, weather, travel, health, education, work, time, numbers,
  directions, community, technology.
- Each row includes: `sentence_id`, `topic`, `english_reference`, separate
  `khowar_native` and `khowar_roman` fields, separate verification status fields
  (`khowar_native_verified`, `khowar_roman_verified`), separate anonymous verifier IDs and
  timestamps, anonymous `speaker_id`, `dialect_region`, and `audio_path`.
- All Khowar translation fields are empty with verification status `pending`, verifier
  IDs/timestamps empty, and audio/speaker fields empty pending collection.
- No automatic transliteration was performed and no pending field is marked verified.

## Audio manifest and privacy

- `data/pilot/audio_manifest.csv` has 50 rows, one per sentence, all with
  `recording_status=not_recorded` and `consent_status=pending`; no audio references exist
  yet.
- Recording requirements are documented in `docs/audio_recording_requirements.md`
  (consistent conditions, clear speech, minimal background noise, private original audio,
  anonymous speaker IDs, private consent records).
- Preprocessing requirements are documented separately in `docs/audio_preprocessing.md`
  (16 kHz mono PCM WAV derived copies, originals retained privately, no hidden
  enhancement, <20 s clip limit for `qorica`).
- `.gitignore` excludes audio, private data, consent records, speaker mappings,
  credentials and model weights.

## Validation results

### `scripts/validate_pilot.py` (preparation stage) — **PASS**

Command:

```text
python scripts/validate_pilot.py data/pilot/pilot_dataset.csv --expected 50
```

Output summary:

- 50 rows, 50 English sources, 0 native translations, 0 Roman translations, 0 both
- 0 native verified, 0 Roman verified, 0 both independently verified
- 0 dataset audio references available; 50 manifest rows; 0 recorded; 0 speakers
- 300 pending items reported as allowed in preparation stage:
  - translation pending: 100 (50 native + 50 Roman)
  - audio not recorded: 50
  - recording pending: 50
  - consent pending: 50
  - speaker not assigned: 50
- Errors: 0

### `scripts/validate_pilot.py --stage ready` — **FAILS AS EXPECTED**

Strict experiment-readiness gate reports the three expected gaps: 0/50 translations,
0/50 independently verified in both representations, and 0/50 available audio recordings.
This gate will pass only after real data collection and verification.

### Additional checks verified

- Header-only template passes with `--allow-empty`.
- Invalid fixture test confirmed detection of: duplicate sentence IDs, missing English
  source, invalid verification status, missing verification status, and audio reference
  pointing to a missing file.
- Audio paths are only required to exist when an audio reference is supplied; unrecorded
  sentences are not required to have audio files.

### Git privacy checks — **PASS**

```text
python scripts/check_git_safety.py
OK: checked 0 tracked file(s); no audio, private data, consent records, identity mappings or credentials tracked.
```

- `git check-ignore -v` confirmed `private/recordings/...`, `private/consent/...`,
  `private/speaker_mapping.csv`, `.env` and model weights are ignored.
- No files have been committed; no private data is tracked by Git.

## Remaining data collection requirements

1. Native Khowar speakers must supply `khowar_native` and `khowar_roman` translations
   for all 50 sentences; both representations must be checked independently and entered
   with separate anonymous verifier IDs/timestamps.
2. Obtain informed consent from consenting speakers; store consent records and
   identity-to-speaker-ID mappings privately outside Git.
3. Record audio under the documented consistent conditions, retaining originals privately
   and using anonymous speaker IDs.
4. Populate `speaker_id` / `dialect_region` / `audio_path` in the dataset and
   `audio_reference` / `recording_status=recorded` / `consent_status=recorded` / duration
   and format metadata in the audio manifest, with references under `private/`.
5. Document speaker diversity, dialect coverage and potential data leakage.
6. Re-run preparation validation, then strict ready validation, and Git safety checks
   before any Phase 0 model experiments.
