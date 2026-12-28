# Phase 0 Parallel Dataset Investigation (English–Khowar focus)

Date: 2026-12-28. Scope: documentation/resource investigation only. No MT experiments were
run in Phase 0.

## Summary

No public **English–Roman Khowar** parallel dataset was found. One verified **English–Khowar
(Arabic script)** parallel resource exists on Hugging Face: `facebook/bouquet`, but it is
gated (`auto`) and requires an HF account accepting terms. Other checked resources are
either non-parallel, tiny/unlicensed, or omit Khowar.

## Checked resources

| Resource | Link | Licence | Access / contents |
|---|---|---|---|
| BOUQuET (`facebook/bouquet`) | <https://huggingface.co/datasets/facebook/bouquet> | CC-BY-4.0 | **Gated auto** (HF login + accept terms); unauthenticated file GET **HTTP 401**. Contains Khowar Arabic-script (`khw_Arab`) parallel files with `eng_Latn` and `urd_Arab`: `benchmark_data/sentence_level/{dev,test}/eng_Latn-khw_Arab.parquet`, `khw_Arab-eng_Latn.parquet`, `khw_Arab-urd_Arab.parquet`, `urd_Arab-khw_Arab.parquet`, plus paragraph-level equivalents and `data/sentence_level/{dev,test}/khw_Arab.parquet`. Script is Arabic-script Khowar, not Roman Khowar |
| Pakistan Languages Dataset (`themohal/pakistan-languages-dataset`) | <https://huggingface.co/datasets/themohal/pakistan-languages-dataset> | No licence stated | **Gated manual** (approval required). Only **2** training rows; has a `khw` column; card warns low-resource columns are force-filled and low-confidence. Not usable as a parallel benchmark |
| FLORES+ (`openlanguagedata/flores_plus`) | <https://huggingface.co/datasets/openlanguagedata/flores_plus> | CC-BY-SA-4.0 | **Gated auto**; unauthenticated Urdu file GET **HTTP 401**. Has `urd_Arab` (`dev/urd_Arab.jsonl`, `devtest/urd_Arab.jsonl`) but **no `khw`** |
| OPUS-100 (`Helsinki-NLP/opus-100`) | <https://huggingface.co/datasets/Helsinki-NLP/opus-100> | **Unknown** (`license: unknown`) | Public / non-gated; has `en-ur` parquet (HTTP 200); **no `khw`**. Licence unclear — do not redistribute until clarified |
| WMT24++ (`google/wmt24pp`) | <https://huggingface.co/datasets/google/wmt24pp> | Apache-2.0 | Public / non-gated; metadata check found **no `khw`** |
| `Ash357/khowar-dataset` | <https://huggingface.co/datasets/Ash357/khowar-dataset> | No licence stated | Public; 1,645 train / 87 validation text rows (`instruction`, `output`, `source`); not an English–Khowar sentence parallel corpus; licence missing |
| `sajjadeditor123/khowar-dataset` | <https://huggingface.co/datasets/sajjadeditor123/khowar-dataset> | No licence stated | Public; JSONL text (size 10K–100K); not an English–Khowar parallel corpus; licence missing |
| `ImJaveediqbal/khowardataset` | <https://huggingface.co/datasets/ImJaveediqbal/khowardataset> | n/a | Public but empty (`usedStorage: 0`, only `.gitattributes`) |
| `aizazayubi/Khowar-ASR` repo metadata | <https://github.com/aizazayubi/Khowar-ASR/blob/main/data/metadata/data.csv> | No licence stated | Public GitHub; contains Khowar sentence rows and `voice_*.wav` filenames, but **no audio files** in the repo and no English parallel column; licence missing |
| Khowar–English dictionary (`adiled/khowarpedia`) | <https://github.com/adiled/khowarpedia> | No licence stated (`license: null`) | Public GitHub; lexical dictionary, not sentence-aligned parallel data; reuse rights unclear |

## Recommendations

1. Request access to `facebook/bouquet` for later phases if its CC-BY-4.0 terms are
   accepted; note it contains Arabic-script Khowar (`khw_Arab`) and covers both
   English↔Khowar and Urdu↔Khowar benchmark directions.
2. Do not use `themohal/pakistan-languages-dataset` as a benchmark (2 rows, manual gating,
   no licence, force-filled translations).
3. No Roman Khowar parallel corpus was found; the pilot's English + independently verified
   Roman Khowar references remain the intended source for Roman-script evaluation.
4. Do not run MT experiments in Phase 0; keep this investigation as documentation only.
