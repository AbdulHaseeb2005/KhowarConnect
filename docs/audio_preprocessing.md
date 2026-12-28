# Audio Preprocessing

Preprocessing is documented separately from the raw recording requirements so original
audio is always preserved. **No preprocessing has been run yet because no recordings
exist.**

## Principles

1. **Keep the original recording untouched** in private storage.
2. Write all derived files into private storage as well; never commit audio.
3. Document every applied step so ASR evaluation is reproducible and no evaluation
   shortcut hides errors.
4. Apply the **same preprocessing** to recordings used for both ASR models wherever
   technically possible.

## Required preprocessing for ASR evaluation

- Convert to **16 kHz mono** PCM WAV for model input (both models use 16 kHz mono input).
- If source audio has a different sample rate or channel count, resample/downmix into a
  derived copy; log the original format and conversion parameters.
- Trim only leading/trailing silence if needed; do not remove internal pauses.
- Do not apply noise reduction, spectral enhancement, speed change or denoising that could
  mask recognition errors unless explicitly documented and reported as a separate
  condition.
- For `qorica/khowar-asr-ctc-300m`, clips must be **under 20 seconds** per the model card.
  If a clip exceeds this, log it as excluded for `qorica` (or also exclude it from the
  shared comparison) rather than silently truncating it.

## Naming and storage

- Store private originals under `private/recordings/...` (ignored by Git).
- Store derived preprocessed copies under `private/preprocessed/...` (ignored by Git).
- Reference only the private path in `data/pilot/audio_manifest.csv` and in the dataset
  `audio_path` column; do not include identifiable information in file names.
- Suggested anonymous pattern: `private/recordings/SPK-001/S001.wav`.

## Preprocessing log (to fill when recordings are collected)

Record per file:

- source path and original sample rate / channels / duration
- target path and preprocessing steps applied
- tool/command used and parameters
- exclusions or failures

No preprocessing results are available yet.
