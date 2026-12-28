# Phase 0 Urdu Resource Investigation

Date: 2026-12-28. Scope: **documentation/resource investigation only**. Per the Phase 0
amendments, no Urdu translation experiments were executed.

## Verified resources and access status

| Resource | Link | Licence | Access / status |
|---|---|---|---|
| Common Voice Scripted Speech 28.0 - Urdu | <https://mozilladatacollective.com/datasets/cmxnw61t500ct07o06hxm91cr> | CC0-1.0 | Metadata public (HTTP 200); download POST **HTTP 401** `Authentication required`. MP3, 6,224,182,581 bytes, ASR, locale `ur`. Requires MDC account/API key |
| Common Voice 22 unofficial HF mirror (`fsicoli/common_voice_22_0`) | <https://huggingface.co/datasets/fsicoli/common_voice_22_0> | CC0-1.0 | Public / not gated; includes Urdu data under `audio/ur/...` and `transcript/ur/...`; `audio/ur/dev/ur_dev_0.tar` HEAD **HTTP 200**. Older v22 snapshot, unofficial; verify files after download |
| MMS-TTS Urdu Arabic script (`facebook/mms-tts-urd-script_arabic`) | <https://huggingface.co/facebook/mms-tts-urd-script_arabic> | CC-BY-NC-4.0 | Public / not gated; VITS (`VitsModel`); config HTTP 200. Non-commercial licence |
| OPUS-MT English→Urdu (`Helsinki-NLP/opus-mt-en-ur`) | <https://huggingface.co/Helsinki-NLP/opus-mt-en-ur> | Apache-2.0 (per model card) | Public / not gated; MarianMT; config HTTP 200 |
| OPUS-MT Urdu→English (`Helsinki-NLP/opus-mt-ur-en`) | <https://huggingface.co/Helsinki-NLP/opus-mt-ur-en> | Apache-2.0 (per model card) | Public / not gated; MarianMT; config HTTP 200 |
| NLLB-200 distilled 600M (`facebook/nllb-200-distilled-600M`) | <https://huggingface.co/facebook/nllb-200-distilled-600M> | CC-BY-NC-4.0 | Public / not gated; multilingual MT; supports Urdu (`ur` tag); config HTTP 200. Non-commercial |
| FLORES+ (`openlanguagedata/flores_plus`) | <https://huggingface.co/datasets/openlanguagedata/flores_plus> | CC-BY-SA-4.0 | **Gated auto**; unauthenticated `dev/urd_Arab.jsonl` GET **HTTP 401**. Contains `dev/urd_Arab.jsonl`, `devtest/urd_Arab.jsonl` |
| BOUQuET (`facebook/bouquet`) | <https://huggingface.co/datasets/facebook/bouquet> | CC-BY-4.0 | **Gated auto**; unauthenticated file GET **HTTP 401**. Contains `urd_Arab` paired with `eng_Latn` and `khw_Arab` at sentence/paragraph levels |
| OPUS-100 (`Helsinki-NLP/opus-100`) | <https://huggingface.co/datasets/Helsinki-NLP/opus-100> | **Unknown** (`license: unknown`) | Public / not gated; `en-ur` parquet HTTP 200; use with licence caution |
| Pakistan Languages Dataset (`themohal/pakistan-languages-dataset`) | <https://huggingface.co/datasets/themohal/pakistan-languages-dataset> | No licence stated | **Gated manual**; only 2 rows; has `urd` column; not usable as a benchmark |

## Related Khowar MT note

`ToobiBabe/nllb-200-khowar` (<https://huggingface.co/ToobiBabe/nllb-200-khowar>) was also
observed: public / not gated, CC-BY-NC-4.0, NLLB-200 fine-tune for Khowar. No MT experiment
was run in Phase 0.

## Recommendations for later phases

1. For official Urdu speech data, request MDC API access/terms and download Common Voice
   28.0 Urdu (CC0-1.0). The `fsicoli/common_voice_22_0` mirror is a public fallback for
   preliminary checks only (verify its version/licence provenance).
2. For Urdu parallel evaluation resources, request access to FLORES+ (CC-BY-SA-4.0) and/or
   BOUQuET (CC-BY-4.0) rather than relying on unlicensed/unknown-licence data.
3. For Urdu MT baselines, OPUS-MT (Apache-2.0) and NLLB-200 (CC-BY-NC-4.0) are publicly
   accessible; record licence and commercial-use limits if reused.
4. Keep all Urdu work as documentation only during Phase 0; do not execute Urdu translation
   experiments here.
