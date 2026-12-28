# Phase 0 Amendment Compliance and Protocol

These rules override any conflicting instructions in the original Phase 0 brief.

## 1. Khowar script representation

Every Khowar pilot sentence must contain **two separate, independently verified texts**:

- `khowar_native` — Khowar in its native script (Arabic script, as used for Khowar).
- `khowar_roman` — Roman Khowar.

Requirements:

- Both must be independently checked and verified by a native Khowar speaker.
- Do not auto-convert `khowar_native ↔ khowar_roman` and treat the result as verified.
- Track verification separately per representation:
  `khowar_native_verified`, `khowar_native_verifier_id`, `khowar_native_verified_at`
  and `khowar_roman_verified`, `khowar_roman_verifier_id`, `khowar_roman_verified_at`.
- `scripts/validate_pilot.py` rejects any row where either representation is empty,
  unverified, or missing verifier metadata.
- Verifier IDs are anonymous (`VER-###`); the identity mapping is kept in private storage.

## 2. ASR model experiments

Evaluate both models:

1. `Aizazayyubi/khowar-whisper-asr`
2. `qorica/khowar-asr-ctc-300m`

Pre-test checks (recorded in `docs/model_inventory.md`): availability, licence,
architecture, supported input format and preprocessing requirements.

Experiment rules:

- Use the same eligible audio samples for both models wherever technically possible.
  If a sample must be excluded for one model (e.g. the 20-second clip limit noted by
  `qorica/khowar-asr-ctc-300m`), record the exclusion reason and report it.
- Record each model's **actual output script** per sample (do not assume).
- Score against the matching verified reference:
  - native-script output → native-script reference;
  - Roman Khowar output → Roman Khowar reference.
- Never silently convert or normalise predictions in a way that hides recognition errors.
  `scripts/score_asr.py` compares raw strings, refuses script mismatches, and reports both
  raw and whitespace-stripped CER explicitly.

## 3. Machine translation experiments

Run only:

- English → Khowar
- Khowar → English

Khowar outputs: preserve the script the model actually generates and evaluate it against
the corresponding verified reference representation (native script vs native reference;
Roman vs Roman reference).

Urdu: documentation and resource investigation only. No Urdu translation experiments in
Phase 0.

## 4. Privacy and Git safety

- Audio recordings, identifiable speaker information and consent records remain outside Git.
- `.gitignore` covers audio, `private/`, `data/private/`, `consent/`, `speaker_mapping/`,
  identity mappings, `.env`, credentials and model weights.
- Do not upload private recordings to GitHub.
- Experiment metadata uses anonymous speaker IDs (e.g. `SPK-001`).
- Keep the identity-to-speaker-ID mapping in private storage (never tracked).
- Do not commit credentials, private datasets or sensitive metadata.
- Verify Git tracking status (`git status`, `git ls-files`) and run
  `python scripts/check_git_safety.py` before completing the phase.

## 5. Pilot dataset limitations

The 50-sentence pilot is for preliminary feasibility testing only. All results must be
labelled **indicative**, **exploratory** or **preliminary**.

Do not claim:

- statistical significance,
- general language-wide accuracy,
- definitive model superiority.

Document: sample limitations, speaker diversity, dialect coverage and potential data
leakage (e.g. train/test speaker or domain overlap; ASR training data provenance).

Recommend a larger, independent evaluation dataset for subsequent phases.

## 6. Required reporting

Report separately for:

- each ASR model,
- each translation direction (English → Khowar, Khowar → English),
- each output script,
- automatic evaluation metrics,
- native-speaker verification and ratings.

Clearly distinguish **measured results**, **unavailable results**, **estimates** and
**recommendations**. Do not invent any result or claim success without evidence.

## Status tracking

`configs/phase0_experiments.json` is the source of truth for run statuses. Current state:
all ASR and MT experiments are `not_run`; Urdu is `documentation_only`.
