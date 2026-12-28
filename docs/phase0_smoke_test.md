# Phase 0 ASR Smoke Test (Common Voice block + substitute run)

> Detailed record: see `docs/phase0_asr_smoke_test.md` for exact revisions, source links,
> environment, runtimes and raw-output table. This file is the earlier summary.

Date: 2026-12-28. Status: **technical smoke test only** — no reference transcripts were
available, so no WER/CER is computed. Nothing here is a pilot result.

## 1. Common Voice Khowar test split — access attempted

Official dataset found on Mozilla Data Collective:

- Name: Common Voice Scripted Speech 28.0 - Khowar
- Dataset ID: `cmxnw12z800d906mny9b56q42`
- URL: <https://mozilladatacollective.com/datasets/cmxnw12z800d906mny9b56q42>
- Licence: CC0-1.0, format: MP3, size: 394,288,069 bytes, locale: `khw`
- Public metadata endpoint `GET /api/datasets/cmxnw12z800d906mny9b56q42` → **HTTP 200**
- Download endpoint `POST /api/datasets/cmxnw12z800d906mny9b56q42/download` → **HTTP 401
  `{"error":"Authentication required"}`**
- MDC API requires `MDC_API_KEY` plus an account with completed profile/terms agreement;
  no `MDC_API_KEY` credential is present in this environment.
- The web download button is disabled without sign-in.

Checked HF mirrors/metadata for older Common Voice releases (`legacy-datasets/common_voice`,
`fixie-ai/common_voice_17_0`, `fsicoli/common_voice_22_0`): none of the cached metadata
contained a `khw` config or language tag. No public mirror of the Khowar 28.0 test clips was
found.

**Outcome: the requested Common Voice Khowar test-split smoke test could NOT be run.**
No Common Voice Khowar clip was obtained and no Common Voice result is claimed.

## 2. Substitute technical smoke test (NOT Common Voice)

To verify both models load and run end-to-end, three 12-second excerpts (offset 20 s) were
taken from public archive.org files in the item
<https://archive.org/details/behchur-dar-o-deewara-ma-snap-yt.-app_202611> ("Best Khowar
Songs"). The item metadata does **not** state a licence URL; audio is music/singing, not
read speech. It is used only for local technical diagnostics and must not be redistributed
or treated as evaluation data.

Environment: Python 3.14, torch 2.16.0 CPU, transformers 5.27.1, librosa 1.1.0 (loaded
16 kHz mono), model snapshots from Hugging Face.

### Raw observed outputs

| Clip | `Aizazayyubi/khowar-whisper-asr` raw output | Script | `qorica/khowar-asr-ctc-300m` raw output | Script |
|---|---|---|---|---|
| clip1 | `چشمیسہ یا مہ پازن ایشونی` | Arabic script | `چشمین سیرت مہ پعزم لیݰ` | Arabic script (incl. Khowar letter `ݰ`) |
| clip2 | ` [Music]` | Latin script (special tag) | *(empty)* | empty / no letters |
| clip3 | ` 1 ڈیڈ ڈیڈ ڈی ڈی ڈی ڈی ڈی ڈی ڈی ڈی ڈی ڈی ڈی ڈی ڈی ڈی ڈی ڈی ڈی ڈ ی ڈ ی ڈ ی` | Arabic script + digits | *(empty)* | empty / no letters |

### Output-script record

- `Aizazayyubi/khowar-whisper-asr`: **Arabic script** on 2/3 excerpts; emitted the Latin
  `[Music]` tag alone on 1/3. Conclusion: actual outputs are Arabic script (with occasional
  Latin special/music tokens). The model card itself did not document a script.
- `qorica/khowar-asr-ctc-300m`: **Arabic script** when non-empty (1/3); empty output on 2/3.
  Consistent with its Arabic-script model card; still must be confirmed on real speech.

### Explicit limitations

- This is **not** the Common Voice test split, **not** clear read speech, **not** a scored
  evaluation, and **not** evidence of language-wide accuracy or model superiority.
- No reference transcription exists for these music excerpts, so no WER/CER or
  native-speaker rating is reported.
- Next step: obtain MDC API access (accept terms, set `MDC_API_KEY`), download Common Voice
  28 Khowar, and rerun this smoke test on its official test split before any scoring.
