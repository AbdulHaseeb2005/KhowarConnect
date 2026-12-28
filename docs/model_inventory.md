# ASR Model Inventory (pre-test checks)

Metadata retrieved directly from the Hugging Face API and raw model files on **2026-12-28**.
These are model-card facts, not Phase 0 evaluation results.

## 1. `Aizazayyubi/khowar-whisper-asr`

Source: <https://huggingface.co/Aizazayyubi/khowar-whisper-asr>

| Field | Value |
|---|---|
| Availability | Public, not gated (`gated: false`, `private: false`) |
| Revision tested-for-inventory | `dbfdefa38a0c035da4d80344f31a14e2183b317e` |
| Last modified | 2025-12-05 |
| Licence | MIT |
| Architecture | Whisper (`WhisperForConditionalGeneration`), base model `openai/whisper-base` |
| Parameters (safetensors) | 72,593,920 F32 (~290 MB) |
| Pipeline | `automatic-speech-recognition` |
| Declared language tag | `ur` (model card says Khowar ASR) |
| Input format | Audio path accepted by `inference.py`; loaded with `torchaudio.load`, resampled to 16 kHz if needed, passed as mono waveform (`waveform.squeeze()`) to `WhisperProcessor`. Model config: 80 mel bins, `sampling_rate` handled by Whisper processor. Recommend 16 kHz mono WAV/PCM for consistency. |
| Preprocessing | `inference.py` resamples to 16 kHz; README says training audio was normalised and resampled to 16 kHz. |
| Output script | **Not stated on the model card.** Multilingual Whisper tokenizer (includes `<|ur|>` and Urdu text tokens). Actual output script must be recorded empirically from generated text before scoring. Do not assume it matches either reference. |
| Documented usage | `WhisperProcessor` + `WhisperForConditionalGeneration`, `model.generate(input_features)`, `batch_decode(..., skip_special_tokens=True)`. |
| Documented limitations/metrics | No numeric WER/CER or per-script evaluation published on the card. |

## 2. `qorica/khowar-asr-ctc-300m`

Source: <https://huggingface.co/qorica/khowar-asr-ctc-300m>

| Field | Value |
|---|---|
| Availability | Public, not gated (`gated: false`, `private: false`) |
| Revision tested-for-inventory | `3ad0af8131f72f24475b0852925c6a4290aef41d` |
| Last modified | 2026-12-26 |
| Licence | Apache-2.0 (base: `aadel4/omniASR-CTC-300M-v2`, Meta Omnilingual ASR, Apache-2.0) |
| Architecture | Wav2Vec2 CTC (`Wav2Vec2ForCTC`), base `aadel4/omniASR-CTC-300M-v2` |
| Parameters (safetensors) | 325,983,920 F32 (~1.30 GB) |
| Pipeline | `automatic-speech-recognition` (`transformers`, `AutoProcessor`, `AutoModelForCTC`) |
| Declared language | `khw` (Khowar) |
| Input format | 16 kHz mono waveform loaded with `librosa.load(..., sr=16000)`; `Wav2Vec2FeatureExtractor` (`sampling_rate: 16000`, `do_normalize: true`, mono). Model card says use clips under 20 seconds (training clips were all shorter). |
| Preprocessing | Resample to 16 kHz; processor feature extraction (`do_normalize: true`); model card says punctuation was removed and Unicode NFC applied for its own Common Voice scoring — this is **not** a licence to normalise predictions during our scoring. |
| Output script | **Arabic script** for Khowar (stated explicitly in model card). Still confirm actually generated characters per sample. |
| Training data | Mozilla Common Voice 28.0 Khowar: 2,755 train / 1,607 dev / 1,535 test clips; 5.43 h speech; read speech only. |
| Vendor-reported metrics (external, not ours) | Common Voice 28.0 `khw` test: WER 30.66%, CER 7.63% (base before fine-tuning: 63.63% / 18.05%). Marked unverified in model-index. |
| Documented limitations | Letter `ݮ` rare in training (8 vs 748 occurrences of `ݰ`); model did not write `ݮ` in author's tests. Read speech only. No punctuation. No speaker-overlap check: validated clips outside official splits were added to training, so test speakers may appear in training. Native speaker must check outputs. |

## Cross-model notes for experiment design

- **Same eligible audio**: both models consume 16 kHz mono audio. `qorica` explicitly
  restricts clips to under 20 s; clips meeting that limit can be used for both. Any longer
  clip must be logged as excluded for `qorica` (and ideally also excluded from comparison
  or reported transparently).
- **Output scripts differ in documentation status**: `qorica` documents Arabic script;
  `Aizazayyubi` does not document its output script. Record raw model output verbatim and
  tag its script before matching to the reference.
- **Leakage risk**: `qorica` trained on Common Voice Khowar; if pilot speakers/sentences
  come from Common Voice, results would be inflated. Document pilot provenance and avoid
  or flag any overlap. `Aizazayyubi` training data is not fully documented (local speakers
  of Khowar); treat provenance as unknown/limited.
