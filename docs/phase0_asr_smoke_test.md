# Phase 0 ASR Smoke Test

Date: 2026-12-28. Status: **technical smoke test only** — not a pilot accuracy experiment,
not Common Voice data, and no WER/CER or benchmark conclusions are reported.

## 1. Models and exact revisions

| Model | Revision (HF snapshot) | Architecture | Licence |
|---|---|---|---|
| `Aizazayyubi/khowar-whisper-asr` | `dbfdefa38a0c035da4d80344f31a14e2183b317e` | `WhisperForConditionalGeneration` (Whisper base; 72,593,920 params from HF metadata) | MIT |
| `qorica/khowar-asr-ctc-300m` | `3ad0af8131f72f24475b0852925c6a4290aef41d` | `Wav2Vec2ForCTC` (325,983,920 params F32 from HF metadata; base `aadel4/omniASR-CTC-300M-v2`) | Apache-2.0 |

Model revisions were read from the local Hugging Face snapshot `refs/main` and match the
revision hashes retrieved from the Hugging Face API on 2026-12-28. Models were loaded from
local cache; no fine-tuning or weight modification was performed.

## 2. Hardware and software environment

- OS: Windows 11 (`Windows-11-10.0.26300-SP0`), AMD64.
- CPU: Intel Core i7-1065G7 @ 1.30 GHz (Intel64 Family 6 Model 126 Stepping 5); 8 logical
  CPUs; PyTorch reported `torch.get_num_threads() = 4`.
- Memory: 12,557,438,976 bytes (~11.7 GiB) total physical memory.
- GPU: none (`torch.cuda.is_available() == False`); all inference on CPU.
- Python 3.14.0; PyTorch `2.16.0+cpu`; Transformers `5.27.1`; librosa `1.1.0`;
  soundfile `0.14.0`; NumPy `2.5.3`.

## 3. Audio sources (archive.org; NOT Common Voice)

Source item: <https://archive.org/details/behchur-dar-o-deewara-ma-snap-yt.-app_202611>
("Behchur Dar O Deewara Ma Snap YT. App", item metadata description "Best Khowar Songs",
collection `opensource_audio`). The item metadata has **no `licenseurl`/licence field**;
these are public uploads/song excerpts used only for local technical diagnostics. Audio
files were saved only to the temporary scratchpad, not committed to Git.

Three source files (all MP3, VBR) were used:

1. `vidssave.com Chashm-e-Sayyaad _ Mansoor Shabab New Khowar Song _ Mir Afzal _ Zulfiqar Safi 128KBPS.mp3`
   — source length 528.12 s — direct URL:
   <https://archive.org/download/behchur-dar-o-deewara-ma-snap-yt.-app_202611/vidssave.com%20Chashm-e-Sayyaad%20_%20Mansoor%20Shabab%20New%20Khowar%20Song%20_%20Mir%20Afzal%20_%20Zulfiqar%20Safi%20128KBPS.mp3>
   → **clip1**
2. `Ma-Gilasa-Oogh-SnapYT.App.mp3` — source length 451.20 s — direct URL:
   <https://archive.org/download/behchur-dar-o-deewara-ma-snap-yt.-app_202611/Ma-Gilasa-Oogh-SnapYT.App.mp3>
   → **clip2**
3. `Hatam-ta-darbaro-SnapYT.App.mp3` — source length 491.81 s — direct URL:
   <https://archive.org/download/behchur-dar-o-deewara-ma-snap-yt.-app_202611/Hatam-ta-darbaro-SnapYT.App.mp3>
   → **clip3**

## 4. Audio preparation / inference settings

- Only the first 2,097,152 bytes of each MP3 were downloaded via an HTTP Range request.
- Each was loaded with `librosa.load(path, sr=16000, mono=True, offset=20.0, duration=12.0)`:
  each resulting excerpt had `n=192000` samples at **16,000 Hz**, mono, **12.00 s**
  (start offset 20.0 s). No noise reduction, normalization, VAD, padding or trimming was
  applied after loading.
- `librosa`/libmpg123 emitted `Xing stream size off by more than 1%` warnings because the
  MP3s were range-truncated; seeking is therefore fuzzy. Audio loading times: clip1
  1.614 s (first-call codec initialization), clip2 0.031 s, clip3 0.035 s.
- Inputs were processed in `eval()` mode with `torch.inference_mode()`.

### Aizazayyubi/khowar-whisper-asr

- `WhisperProcessor.from_pretrained(...)` + `WhisperForConditionalGeneration.from_pretrained(...)`.
- Per clip: `processor(audio, sampling_rate=16000, return_tensors="pt")`, then
  `model.generate(inputs["input_features"])` using the model's default generation
  configuration; then `batch_decode(ids, skip_special_tokens=True)[0]`.
- No explicit `language` or `task` override; no custom sampling/beam parameters.
  Transformers logged that the model's custom `forced_decoder_ids` from generation config
  were used; multilingual Whisper defaults to language detection + transcription.

### qorica/khowar-asr-ctc-300m

- `AutoProcessor.from_pretrained(...)` + `Wav2Vec2ForCTC.from_pretrained(...).eval()`.
- Per clip: `processor(audio, sampling_rate=16000, return_tensors="pt")`, then
  `cmodel(inputs.input_values).logits`, `argmax(-1)[0]`, and `processor.decode(ids)`.
- No attention mask, no beam search, no language/task flags.

## 5. Raw outputs, observed script and runtimes

Timings are from a timed rerun of this smoke test on the same machine/cache; load times are
model loading from local cache and per-clip times include processor/input prep + inference.

| Model | Clip | Audio segment | Raw output (exact, including leading spaces) | Observed script | Model load (s) | Inference (s) |
|---|---|---|---|---:|---:|---:|
| Aizazayyubi/khowar-whisper-asr | clip1 | 12.0 s, 16 kHz mono | `چشمیسہ یا مہ پازن ایشونی` | Arabic script (20 Arabic chars) | 2.591 | 2.797 |
| Aizazayyubi/khowar-whisper-asr | clip2 | 12.0 s, 16 kHz mono | ` [Music]` | Latin script / special tag (5 Latin chars) | — | 3.559 |
| Aizazayyubi/khowar-whisper-asr | clip3 | 12.0 s, 16 kHz mono | ` 1 ڈیڈ ڈیڈ ڈی ڈی ڈی ڈی ڈی ڈی ڈی ڈی ڈی ڈی ڈی ڈی ڈی ڈی ڈی ڈی ڈی ڈ ی ڈ ی ڈ ی` | Arabic script + digits (46 Arabic chars) | — | 5.660 |
| qorica/khowar-asr-ctc-300m | clip1 | 12.0 s, 16 kHz mono | `چشمین سیرت مہ پعزم لیݰ` | Arabic script (18 Arabic chars + 1 other Khowar letter `ݰ`) | 4.801 | 5.185 |
| qorica/khowar-asr-ctc-300m | clip2 | 12.0 s, 16 kHz mono | `` *(empty string)* | empty / no letters | — | 4.821 |
| qorica/khowar-asr-ctc-300m | clip3 | 12.0 s, 16 kHz mono | `` *(empty string)* | empty / no letters | — | 4.819 |

### Observed output script summary

- **Whisper (`Aizazayyubi/khowar-whisper-asr`):** Arabic script on 2/3 excerpts; emitted the
  Latin `[Music]` special tag alone on clip2 (so output is primarily Arabic script with an
  observed Latin music token).
- **Qorica (`qorica/khowar-asr-ctc-300m`):** Arabic script on the 1/3 non-empty output;
  empty strings on clip2 and clip3.

## 6. Runtime and errors

- First attempt: both models loaded and Whisper generated clip1, then the Python script
  raised `UnicodeEncodeError` while printing Arabic characters to the Windows `cp1252`
  console. This was a console print error after inference, not a model error; rerunning
  with UTF-8/backslash-replace stdout completed successfully.
- No other inference errors occurred.
- Non-fatal warnings observed: librosa `Xing stream size off by more than 1%` (range-cut
  MP3s, all three clips), Transformers deprecation warnings about custom `forced_decoder_ids`
  and passing generation config with generation kwargs, a warning that multilingual Whisper
  defaults to language detection + transcription, a Whisper BPE `clean_up_tokenization_spaces`
  warning, and Hugging Face unauthenticated-request warnings (models already cached on rerun).
- Runtimes above are single runs on CPU and are not benchmark claims.

## 7. Explicit limitations and Common Voice blocker

- These were **archive.org song excerpts, not Common Voice clips**. They are music/singing,
  not representative of ordinary read/conversational speech, and the item metadata states no
  licence.
- This was a **technical smoke test only**. No reference transcriptions exist for these
  excerpts; no WER/CER was computed; **no pilot accuracy or benchmark conclusions can be
  drawn**, and no WER/CER result is claimed.
- The planned **Common Voice Khowar test-split experiment remains blocked by MDC
  authentication**: the official dataset (`cmxnw12z800d906mny9b56q42`) metadata is public
  (HTTP 200) but download POST returns `HTTP 401 Authentication required`; no
  `MDC_API_KEY`/account credentials are available in this environment.
- No native-speaker listening/verification of these outputs was performed.
