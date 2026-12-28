# Phase 0 TTS Resource Investigation (Khowar)

Date: 2026-12-28. Scope: documentation/resource investigation only. No TTS experiments were
run. All access statuses below were checked live; unavailable resources are marked.

## Summary

No verified, publicly accessible Khowar TTS model was found. The only lead found in web
search was a news article that mislabels a non-Khowar model.

## Findings

| Resource | Link | Licence | Access / status |
|---|---|---|---|
| `facebook/mms-tts-khw` (expected MMS-TTS Khowar) | <https://huggingface.co/facebook/mms-tts-khw> | n/a | **Not found / unavailable** — HF page HTTP 401; model search for `mms-tts-khw`, `khowar tts`, `chitrali` returned no Khowar TTS model |
| `facebook/mms-tts-kml` (claim check) | <https://huggingface.co/facebook/mms-tts-kml> | CC-BY-NC-4.0 | **Public but NOT Khowar** — model card states Kalinga, Tanudan (`kml`), VITS, 36.3M params. `kml != khw` (Khowar is `khw`). Do not use as Khowar |
| Modelers.cn linked model | <https://modelers.cn/models/facebook/mms-tts-kml> | CC-BY-NC-4.0 (per linked HF model) | HTTP 200 page; links the same `mms-tts-kml` model, not verified Khowar |
| Common Voice Scripted Speech 28.0 - Khowar | <https://mozilladatacollective.com/datasets/cmxnw12z800d906mny9b56q42> | CC0-1.0 | Metadata public (HTTP 200); download requires MDC auth (POST HTTP 401 `Authentication required`). MP3, 394,288,069 bytes. Potential TTS training data: read speech; 18 validated hours / 51 speakers per Norynta fetched 2026-12-09 |
| Khowar Word List | <https://mozilladatacollective.com/datasets/cmlgxqdl80019mg07p0197u76> | CC-BY-NC-4.0 | Metadata public; text (TXT, 65,761 bytes). Lexicon/alphabet resource for text normalization; MDC download requires auth |
| Khowar Literature Corpus by FLI | <https://mozilladatacollective.com/datasets/cmlgys7fj001knx077yktc0pd> | CC-BY-NC-4.0 | Metadata public; text (TXT, 250,725 bytes). Text corpus for normalization/language modelling; MDC download requires auth |

## Claim verification note

An AICHINA.news article ("Meta's TTS Model for Khowar on Modelers.cn", 2026-07-03) links
`facebook/mms-tts-kml` as a Khowar TTS model. The official Hugging Face model card for
`facebook/mms-tts-kml` explicitly names **Kalinga, Tanudan (kml)**, not Khowar (`khw`). The
article's claim is therefore rejected pending a genuine Modelers/HF Khowar checkpoint.

## Recommendations

1. Do not use `facebook/mms-tts-kml` as a Khowar TTS model.
2. Obtain MDC API access/terms agreement and download Common Voice 28 Khowar (CC0-1.0) as
   the practical open speech corpus for future TTS training/validation.
3. If fine-tuning is planned in a later phase, evaluate MMS/VITS-style fine-tuning on the
   obtained read speech and require native-speaker listening verification; record output
   script and licence of any downstream checkpoint.
