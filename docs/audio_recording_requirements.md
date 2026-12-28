# Audio Recording Requirements

These requirements apply to any pilot audio collected from consenting speakers.

## Recording conditions

- Use **consistent recording conditions** across speakers and sessions.
- Record in a quiet room with **clear speech** and without unnecessary background noise
  (no music, television, traffic, fans, wind or other people talking).
- Use a single consistent microphone/device setup where practical; document any change.
- Keep a consistent microphone-to-speaker distance and speak at a natural, steady pace.
- Record each sentence as a separate clip; avoid reading noise, false starts or long pauses.
- Prefer 16 kHz mono PCM WAV for downstream compatibility (see
  `docs/audio_preprocessing.md`).
- Keep clips short (under 20 seconds where possible, matching the `qorica` model limit).

## Privacy and consent

- **Obtain informed consent before recording** and record it privately.
- Consent records and identity-to-speaker-ID mappings must stay **outside Git** in private
  storage (for example `private/consent/` and `private/speaker_mapping.csv`).
- Use **anonymous speaker identifiers** only (`SPK-001`, `SPK-002`, ...) in any tracked
  file. Never include names, phone numbers, addresses, ages with identifiers or other
  identifiable information in the dataset or manifest.
- Do not commit raw recordings. Keep original audio in private storage
  (`private/recordings/...`).

## Data handling

- **Retain the original audio file privately** without overwriting or altering it.
- Create derived/preprocessed copies separately when needed; document preprocessing in
  `docs/audio_preprocessing.md`.
- Record only non-identifying metadata and private audio references in
  `data/pilot/audio_manifest.csv`.
- A recorded entry requires `recording_status=recorded`, `consent_status=recorded`, an
  anonymous `speaker_id`, and a private `audio_reference` path that exists locally.
- Unrecorded sentences stay `recording_status=not_recorded`, `consent_status=pending`
  with empty `audio_reference`; validation does not require audio files for them.

## Manifest columns

`sentence_id, speaker_id, dialect_region, audio_reference, recording_status,
consent_status, recorded_at, duration_seconds, sample_rate_hz, channels, notes`

Allowed values:

- `recording_status`: `not_recorded`, `recorded`, `excluded`
- `consent_status`: `pending`, `recorded`, `withdrawn`

The identity mapping from `SPK-###` to a person is kept only in private storage.
