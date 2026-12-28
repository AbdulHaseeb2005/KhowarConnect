# Phase 0.3 Report

Date: 2026-12-28. **Overall Phase 0 status: PARTIALLY COMPLETED / BLOCKED** — preparation and
investigation work is done, but essential pilot experiments remain blocked or pending.
Phase 0 is **not** fully complete and Phase 1 was not started.

Status labels used: `COMPLETED`, `PARTIALLY COMPLETED`, `BLOCKED`, `PENDING`.

## Status summary

| Work item | Status |
|---|---|
| Git scaffold commit + attribution check/amend | `COMPLETED` |
| Dataset preparation: 50 English sentences + 50 draft Urdu versions | `PARTIALLY COMPLETED` (Khowar/audio/verification pending) |
| Khowar native-script + Roman translations and independent verification | `PENDING` (human input required) |
| Audio recording, consent, manifest population | `PENDING` (human input required) |
| Raw + normalised WER/CER implementation and tests | `COMPLETED` |
| ASR smoke test on official Common Voice Khowar test split | `BLOCKED` (MDC authentication) |
| Substitute archive.org ASR technical smoke test | `COMPLETED` (non-Common-Voice technical check only) |
| Khowar TTS resource investigation (OmniVoice, MMS, KML correction) | `COMPLETED` (documentation; OmniVoice inference not run) |
| Actual OmniVoice Khowar inference / script verification | `PENDING` (not run; no success claim) |
| Khowar–English parallel dataset investigation (BOUQuET, MDC, FLI, etc.) | `COMPLETED` (access checks done; gated/unavailable as recorded) |
| Urdu resource inventory (documentation-only) | `COMPLETED` |
| Common Voice Khowar/Urdu download access | `BLOCKED` (HTTP 401 MDC auth) |
| Phase 0 experiments overall | `BLOCKED` / `PENDING` — not complete |

## 1. Completed work

- Inspected commit `1a1c31e`: it contained `Co-authored-by: CommandCodeBot
  <noreply@commandcode.ai>`. No Git remote/upstream existed (`git remote -v` empty;
  `git branch -vv` showed no tracking), so the commit was unpushed. Amended it to remove the
  attribution; new commit is **`3099e20`** ("Commit Phase 0 scaffold and pilot dataset
  preparation"). No push was performed.
- Executed the full validation, scoring, Unicode, script-mismatch and dataset-invariant
  tests listed in section 7.
- Created consolidated documentation:
  - `docs/phase0_resource_investigation.md` — all required resource records with live
    access/licence checks.
  - `docs/phase0_asr_smoke_test.md` — exact revisions, environment, audio source links,
    outputs, scripts, runtimes, errors and limitations.
  - `docs/phase0_3_report.md` (this file).
- No Phase 1 work, application features, model training, or Urdu translation experiments
  were performed.

## 2. Dataset preparation status

- `data/pilot/pilot_dataset.csv` has **50 rows** (`S001`–`S050`), 15 topic/category labels,
  unique sentence IDs.
- **50/50 English sentences** present.
- **50/50 draft Urdu translations** present in `urdu_reference`; all have
  `urdu_verified=pending`, verifier ID and timestamp empty. These are drafts only
  (unverified, documentation/dataset preparation; no Urdu experiments).
- **All Khowar fields remain empty**: `khowar_native` empty 50/50, `khowar_roman` empty
  50/50, both status fields `pending` 50/50, all native/roman verifier IDs and timestamps
  empty 50/50.
- Speaker IDs, audio paths, dialect fields and all audio manifest rows remain pending
  (`speaker_empty=50`, `audio_path_empty=50`; manifest 50 rows all
  `recording_status=not_recorded`, `consent_status=pending`, 0 speakers represented).
- No fabricated translations, verification identities/timestamps, speaker IDs, consent
  recordings or audio records exist.

## 3. Raw and normalised WER/CER

`scripts/score_asr.py` preserves raw metrics and explicitly adds normalised metrics side by
side, with the pipeline recorded in `scoring_protocol`:

- Raw: WER (whitespace tokens), CER (raw code points incl. spaces), CER (raw whitespace
  stripped), raw exact match.
- Normalised pipeline: **Unicode NFC → lowercase → remove Unicode punctuation (category P)
  → collapse/strip whitespace**; normalised WER, normalised CER (incl. spaces), normalised
  CER (whitespace stripped), normalised exact match.
- Script mismatch is a hard error; no conversion/transliteration is performed.
- Raw and normalised results remain separately available in `scoring_protocol`,
  `aggregate` and `per_sample`.

Test results (fixtures; not pilot results):

| Test | Raw | Normalised | Result |
|---|---|---|---|
| `"Hello, World!"` vs `"hello world"` (punctuation + case) | WER 1.0; CER 0.3077; CER no-ws 0.3333 | WER 0.0; CER 0.0; CER no-ws 0.0 | Pass — both metric sets separately reported |
| Unicode NFC: `"Café, World!"` (NFC) vs `"cafe\u0301 world"` (NFD + case/punctuation) | WER 1.0; CER 0.4167; exact match false | WER 0.0; CER 0.0; exact match true | Pass — NFC normalization applied; raw still shows difference |
| Script mismatch: reference `roman`, hypothesis `native` | n/a | n/a | Pass — exit 1, message `script mismatch ... refusing to score against a non-matching representation` |

## 4. ASR smoke-test findings and limitations

- **Official Common Voice Khowar test-split smoke test: `BLOCKED`**. MDC dataset
  `cmxnw12z800d906mny9b56q42` metadata is public (HTTP 200), but download POST returns
  **HTTP 401 `Authentication required`**; no MDC `MDC_API_KEY`/account exists here. No
  Common Voice Khowar clip was obtained.
- **Substitute technical test: `COMPLETED` (NOT Common Voice, NOT pilot results)**. Three
  12.0 s excerpts (offset 20 s, 16 kHz mono) from public archive.org Khowar song files were
  used (item has no licence field; music/singing, not ordinary speech). Exact revisions:
  `Aizazayyubi/khowar-whisper-asr` at `dbfdefa38a0c035da4d80344f31a14e2183b317e` and
  `qorica/khowar-asr-ctc-300m` at `3ad0af8131f72f24475b0852925c6a4290aef41d`.
- Observed raw outputs/scripts:
  - Whisper: Arabic script on clip1 (`چشمیسہ یا مہ پازن ایشونی`) and clip3 (`1 ڈیڈ ڈیڈ ...`);
    **` [Music]`** Latin tag on clip2.
  - Qorica: Arabic script on clip1 (`چشمین سیرت مہ پعزم لیݰ`, includes `ݰ`); **empty output**
    on clip2 and clip3.
- Runtimes on CPU (i7-1065G7, no CUDA, PyTorch 2.16.0+cpu, Transformers 5.27.1): Whisper
  model load 2.591 s, per-clip 2.797/3.559/5.660 s; Qorica load 4.801 s, per-clip
  5.185/4.821/4.819 s. First run had a Windows cp1252 console `UnicodeEncodeError` while
  printing Arabic after successful generation; rerun with UTF-8 stdout succeeded. MP3
  Xing-size warnings occurred due truncated range downloads.
- Limitations: archive.org songs are not Common Voice; music is not representative of
  conversational speech; no reference transcripts exist so no WER/CER/accuracy or benchmark
  conclusion can be drawn; final Common Voice test-split experiment remains blocked. Full
  details: `docs/phase0_asr_smoke_test.md`.

## 5. TTS and parallel-dataset investigation findings

### TTS (`docs/phase0_resource_investigation.md`)

- **OmniVoice**: official docs list **Khowar** (row 296, OmniVoice ID `khw`, ISO `khw`,
  15.55 h training data) and Urdu (row 603, 211.27 h). Code Apache-2.0; pretrained weights
  **CC-BY-NC** per HF model card; GitHub/HF/Space public and model file HTTP 200. **Actual
  Khowar inference was NOT RUN**, script handling is not documented/verified, voice design
  is mainly Chinese/English, and no native-speaker quality check exists.
- `facebook/mms-tts-khw` was not found (HF page HTTP 401; searches empty).
- **`facebook/mms-tts-kml` correction:** `kml` is **Kalinga, Tanudan**, not Khowar
  (`khw`). The AICHINA.news/Modelers.cn claim that it is Khowar is incorrect; its official
  HF card is Kalinga, Tanudan (CC-BY-NC-4.0, VITS, public). Do not use for Khowar.
- Common Voice 28 Khowar (CC0-1.0, MDC-gated) is the practical open speech source once
  MDC access is obtained.

### Parallel datasets (`docs/phase0_resource_investigation.md`)

- **BOUQuET** (`facebook/bouquet`): CC-BY-4.0, **gated auto** (unauth file GET HTTP 401);
  contains `khw_Arab` parallel with `eng_Latn` and `urd_Arab` at sentence/paragraph levels;
  Arabic script only, no Roman Khowar.
- **MDC Khowar–English Parallel Corpus** (`cmtk9u5dn0096nv076kom1a7z`): **unavailable /
  removed** (web page title `Dataset removed`; API GET 403). The search-index description
  could not be verified; licence/contents unavailable. Related MDC entries (Khowar
  Multimodal Dataset, Khowar Speech Translation Corpus, Khowar Corpus for Speech
  Recognition) are also removed/API 403.
- FLORES+ (gated auto, CC-BY-SA-4.0) has Urdu but no Khowar; OPUS-100 (unknown licence) and
  WMT24++ (Apache-2.0) have no Khowar; `themohal/pakistan-languages-dataset` has only 2 rows
  (manual gate, no licence). No public English–Roman Khowar parallel dataset was found.
- **FLI Khowar Literature Corpus** (250,725 bytes, CC-BY-NC-4.0) and **Khowar Word List**
  (65,761 bytes, CC-BY-NC-4.0) are metadata-only on MDC (download POST HTTP 401 auth
  required); suitable later for non-commercial text/lexicon work, not parallel data.
- **Glosbe** English–Khowar dictionary: public web view HTTP 200, but checked dictionary
  page showed 0 phrases / 0 examples and no translation for `hello`; mixed per-source
  licences (CC-BY-SA/FDL/custom per About page), terms apply, no bulk downloadable dataset.
  Not suitable as a corpus; do not scrape.
- **Verto** (CDGAI/CECOS University): public web/app platform (site, Play Store and App Store
  HTTP 200) crowdsourcing Khowar → Urdu / Roman Chitrali; no open licence, no public
  dataset/export/API found; requires app/account to contribute. Not directly suitable; only
  possible future collaboration with consent/ethics.

## 6. Urdu resource inventory (documentation-only)

`docs/phase0_resource_investigation.md` records Urdu resources; **no Urdu experiments were
run**. Key statuses:

- Common Voice 28 Urdu (`cmxnw61t500ct07o06hxm91cr`): CC0-1.0, metadata HTTP 200, download
  POST HTTP 401 (MDC auth required).
- Unofficial CV22 HF mirror `fsicoli/common_voice_22_0`: public/non-gated, CC0-1.0, Urdu
  audio/transcript paths present, header check HTTP 200; older snapshot.
- `facebook/mms-tts-urd-script_arabic`: public, CC-BY-NC-4.0, VITS.
- `Helsinki-NLP/opus-mt-en-ur` and `opus-mt-ur-en`: public, Apache-2.0.
- `facebook/nllb-200-distilled-600M`: public, CC-BY-NC-4.0, includes Urdu.
- FLORES+ and BOUQuET: gated auto (HTTP 401) with Urdu data; OPUS-100 en-ur public but
  licence unknown; `themohal` 2 rows, manual gate, no licence.
- `ToobiBabe/nllb-200-khowar`: public, CC-BY-NC-4.0 (Khowar MT note; not Urdu).

## 7. Checks executed (actual results)

- Pilot preparation validation:
  `python scripts/validate_pilot.py data/pilot/pilot_dataset.csv --expected 50` →
  **passed** (0 errors): 50 rows, English 50, Urdu drafts 50, native/Roman translations 0,
  both verified 0, audio available 0, manifest 50 rows, recorded 0, speakers 0; 350 pending
  items allowed in preparation.
- Strict ready-stage validation:
  `python scripts/validate_pilot.py data/pilot/pilot_dataset.csv --expected 50 --stage ready`
  → **failed with expected 3 errors**: 0/50 translations, 0/50 independently verified in
  both representations, 0/50 available audio recordings.
- ASR scoring tests: raw vs normalised fixture (`"Hello, World!"` vs `"hello world"`) gave
  raw WER 1.0 / raw CER 0.3077 vs normalised WER 0.0 / CER 0.0; Unicode NFC fixture
  (`"Café, World!"` vs decomposed `"cafe\u0301 world"`) gave raw WER 1.0 / CER 0.4167 vs
  normalised 0.0 / 0.0; script-mismatch fixture exited 1 with
  `script mismatch reference='roman' hypothesis='native'; refusing to score against a
  non-matching representation`.
- Dataset invariants check: 50 rows; Urdu non-empty 50; Urdu pending 50; Urdu verified true
  0; Khowar native empty 50; Khowar Roman empty 50; native/roman status pending 50;
  verifier fields empty 50; speaker empty 50; audio path empty 50; unique IDs 50.
- Git safety check on staged files: after staging the 15 Phase 0 files (25 tracked/staged
  files total), `python scripts/check_git_safety.py` returned
  `OK: checked 25 tracked file(s); no audio, private data, consent records, identity
  mappings or credentials tracked.` Sensitive sample paths (`private/recordings/...`,
  `private/consent/...`, `private/speaker_mapping.csv`, `.env`, model weights) were still
  ignored by `.gitignore`. Changes remain staged and uncommitted; nothing was pushed.

## 8. Common Voice access blocker

- Khowar: MDC dataset `cmxnw12z800d906mny9b56q42` metadata HTTP 200; download POST HTTP
  401 `{"error":"Authentication required"}`; requires MDC account, completed profile/terms
  agreement and `MDC_API_KEY`. No credential exists in this environment.
- Urdu: MDC dataset `cmxnw61t500ct07o06hxm91cr` metadata HTTP 200; download POST HTTP 401.
- Consequently the planned Common Voice Khowar test-split experiment (and any official
  Common Voice pilot audio) remains blocked; the archive.org substitute is not a
  replacement for it and is not scored.

## 9. Remaining requirements before Phase 0 can be considered complete

1. **Human/credential dependency:** obtain MDC account/API key + terms acceptance; download
   Common Voice 28 Khowar/Urdu and rerun the ASR smoke test on the official Khowar test
   split with verified references.
2. **Human native-speaker input:** supply and independently verify `khowar_native` and
   `khowar_roman` for all 50 sentences with separate anonymous verifier IDs/timestamps;
   verify or replace Urdu drafts if retained.
3. **Human recording/consent:** record consenting speakers, populate the audio manifest and
   private audio references, keep consent records and identity mappings in private storage
   outside Git, and remove the remaining pending checks.
4. **Technical/access dependencies for later phases:** request HF access to BOUQuET/FLORES+
   if used (CC-BY terms), monitor MDC removed Khowar corpora, and (if TTS is pursued) run an
   actual OmniVoice Khowar inference/script check with native-speaker listening evaluation
   subject to its CC-BY-NC weights.
5. Run strict `--stage ready` validation, scoring, and Git safety checks successfully
   before any Phase 0 model evaluation; Phase 1 must not start until these are resolved.
