#!/usr/bin/env python3
"""Raw and explicitly normalised WER/CER scoring for Phase 0 ASR/translation outputs.

Rules enforced:
- The hypothesis script must match the reference script (native vs Roman). No conversion.
- No hidden normalisation: raw metrics (no normalisation) AND normalised metrics are both
  reported side by side, with the normalisation pipeline stated in the output.
- Raw WER uses whitespace tokenisation; raw CER reports both code-point CER (incl. spaces)
  and whitespace-stripped CER.
- Normalised metrics apply exactly: Unicode NFC, lowercase, remove Unicode punctuation
  (category P), collapse whitespace. Normalised WER uses whitespace tokenisation;
  normalised CER reports both code-point CER on normalised text and whitespace-stripped CER.
- Input JSONL/CSV rows: sentence_id, reference, hypothesis, reference_script,
  hypothesis_script. Scripts: native | roman | english (extend via --scripts if needed).
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
import unicodedata
from pathlib import Path

NORMALISATION_PIPELINE = [
    "Unicode NFC",
    "lowercase",
    "remove Unicode punctuation (category P)",
    "collapse/strip whitespace",
]


def normalize_text(text: str) -> str:
    text = unicodedata.normalize("NFC", text)
    text = text.lower()
    text = "".join(
        ch for ch in text if not unicodedata.category(ch).startswith("P")
    )
    return " ".join(text.split())


def edit_distance(a: list[str] | str, b: list[str] | str) -> int:
    if len(a) < len(b):
        a, b = b, a
    previous = list(range(len(b) + 1))
    for i, item_a in enumerate(a, start=1):
        current = [i]
        for j, item_b in enumerate(b, start=1):
            cost = 0 if item_a == item_b else 1
            current.append(
                min(
                    previous[j] + 1,  # deletion
                    current[j - 1] + 1,  # insertion
                    previous[j - 1] + cost,  # substitution
                )
            )
        previous = current
    return previous[-1]


def load_rows(path: Path) -> list[dict[str, str]]:
    if path.suffix.lower() == ".jsonl":
        rows = []
        with path.open(encoding="utf-8") as handle:
            for line in handle:
                line = line.strip()
                if line:
                    rows.append(json.loads(line))
        return rows
    with path.open(newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def score(rows: list[dict[str, str]], allowed_scripts: set[str]) -> dict:
    per_sample = []
    total_ref_words = total_word_edits = 0
    total_ref_chars = total_char_edits = 0
    total_ref_chars_ns = total_char_edits_ns = 0
    total_ref_words_norm = total_word_edits_norm = 0
    total_ref_chars_norm = total_char_edits_norm = 0
    total_ref_chars_norm_ns = total_char_edits_norm_ns = 0
    mismatches = []

    for index, row in enumerate(rows, start=2):
        sid = (row.get("sentence_id") or f"row-{index}").strip()
        ref = "" if row.get("reference") is None else str(row.get("reference"))
        hyp = "" if row.get("hypothesis") is None else str(row.get("hypothesis"))
        ref_script = (row.get("reference_script") or "").strip().lower()
        hyp_script = (row.get("hypothesis_script") or "").strip().lower()

        if ref_script not in allowed_scripts:
            mismatches.append(f"{sid}: invalid reference_script {ref_script!r}")
        if hyp_script not in allowed_scripts:
            mismatches.append(f"{sid}: invalid hypothesis_script {hyp_script!r}")
        if ref_script and hyp_script and ref_script != hyp_script:
            mismatches.append(
                f"{sid}: script mismatch reference={ref_script!r} hypothesis={hyp_script!r}; "
                "refusing to score against a non-matching representation"
            )

        if not ref.strip():
            mismatches.append(f"{sid}: empty reference")

        # Raw metrics (no normalisation).
        ref_words = ref.split()
        hyp_words = hyp.split()
        word_edits = edit_distance(ref_words, hyp_words)
        char_edits = edit_distance(ref, hyp)
        ref_ns = "".join(ref.split())
        hyp_ns = "".join(hyp.split())
        char_edits_ns = edit_distance(ref_ns, hyp_ns)

        total_ref_words += len(ref_words)
        total_word_edits += word_edits
        total_ref_chars += len(ref)
        total_char_edits += char_edits
        total_ref_chars_ns += len(ref_ns)
        total_char_edits_ns += char_edits_ns

        # Normalised metrics (explicit pipeline above).
        ref_norm = normalize_text(ref)
        hyp_norm = normalize_text(hyp)
        ref_norm_words = ref_norm.split()
        hyp_norm_words = hyp_norm.split()
        word_edits_norm = edit_distance(ref_norm_words, hyp_norm_words)
        char_edits_norm = edit_distance(ref_norm, hyp_norm)
        ref_norm_ns = "".join(ref_norm.split())
        hyp_norm_ns = "".join(hyp_norm.split())
        char_edits_norm_ns = edit_distance(ref_norm_ns, hyp_norm_ns)

        total_ref_words_norm += len(ref_norm_words)
        total_word_edits_norm += word_edits_norm
        total_ref_chars_norm += len(ref_norm)
        total_char_edits_norm += char_edits_norm
        total_ref_chars_norm_ns += len(ref_norm_ns)
        total_char_edits_norm_ns += char_edits_norm_ns

        per_sample.append(
            {
                "sentence_id": sid,
                "reference_script": ref_script,
                "hypothesis_script": hyp_script,
                "reference": ref,
                "hypothesis": hyp,
                "word_edits": word_edits,
                "ref_words": len(ref_words),
                "wer": (word_edits / len(ref_words)) if ref_words else None,
                "char_edits_raw": char_edits,
                "ref_chars_raw": len(ref),
                "cer_raw": (char_edits / len(ref)) if ref else None,
                "char_edits_no_whitespace": char_edits_ns,
                "ref_chars_no_whitespace": len(ref_ns),
                "cer_no_whitespace": (char_edits_ns / len(ref_ns)) if ref_ns else None,
                "exact_match": ref == hyp,
                "reference_normalised": ref_norm,
                "hypothesis_normalised": hyp_norm,
                "word_edits_normalised": word_edits_norm,
                "ref_words_normalised": len(ref_norm_words),
                "wer_normalised": (
                    word_edits_norm / len(ref_norm_words) if ref_norm_words else None
                ),
                "char_edits_normalised": char_edits_norm,
                "ref_chars_normalised": len(ref_norm),
                "cer_normalised": (char_edits_norm / len(ref_norm)) if ref_norm else None,
                "char_edits_normalised_no_whitespace": char_edits_norm_ns,
                "ref_chars_normalised_no_whitespace": len(ref_norm_ns),
                "cer_normalised_no_whitespace": (
                    char_edits_norm_ns / len(ref_norm_ns) if ref_norm_ns else None
                ),
                "exact_match_normalised": ref_norm == hyp_norm,
            }
        )

    if mismatches:
        raise ValueError("\n".join(mismatches))

    count = len(per_sample)
    return {
        "scoring_protocol": {
            "normalisation": "none (raw metrics reported)",
            "normalised_pipeline": NORMALISATION_PIPELINE,
            "conversion": "none",
            "wer_tokenisation": "whitespace split",
            "cer_variants": [
                "raw code points (incl. spaces)",
                "raw whitespace stripped",
                "normalised code points (incl. spaces)",
                "normalised whitespace stripped",
            ],
            "script_match_enforced": True,
        },
        "sample_count": count,
        "aggregate": {
            "wer": (total_word_edits / total_ref_words) if total_ref_words else None,
            "cer_raw": (total_char_edits / total_ref_chars) if total_ref_chars else None,
            "cer_no_whitespace": (
                total_char_edits_ns / total_ref_chars_ns if total_ref_chars_ns else None
            ),
            "wer_normalised": (
                total_word_edits_norm / total_ref_words_norm
                if total_ref_words_norm
                else None
            ),
            "cer_normalised": (
                total_char_edits_norm / total_ref_chars_norm
                if total_ref_chars_norm
                else None
            ),
            "cer_normalised_no_whitespace": (
                total_char_edits_norm_ns / total_ref_chars_norm_ns
                if total_ref_chars_norm_ns
                else None
            ),
            "total_word_edits": total_word_edits,
            "total_ref_words": total_ref_words,
            "total_char_edits_raw": total_char_edits,
            "total_ref_chars_raw": total_ref_chars,
            "total_char_edits_no_whitespace": total_char_edits_ns,
            "total_ref_chars_no_whitespace": total_ref_chars_ns,
            "total_word_edits_normalised": total_word_edits_norm,
            "total_ref_words_normalised": total_ref_words_norm,
            "total_char_edits_normalised": total_char_edits_norm,
            "total_ref_chars_normalised": total_ref_chars_norm,
            "total_char_edits_normalised_no_whitespace": total_char_edits_norm_ns,
            "total_ref_chars_normalised_no_whitespace": total_ref_chars_norm_ns,
            "exact_matches": sum(1 for item in per_sample if item["exact_match"]),
            "exact_matches_normalised": sum(
                1 for item in per_sample if item["exact_match_normalised"]
            ),
        },
        "per_sample": per_sample,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="CSV or JSONL with reference/hypothesis rows")
    parser.add_argument(
        "--scripts",
        default="native,roman,english",
        help="comma-separated allowed script labels (default: native,roman,english)",
    )
    parser.add_argument("--output", type=Path, default=None, help="write JSON results here")
    args = parser.parse_args()

    if not args.input.exists():
        print(f"ERROR: input not found: {args.input}", file=sys.stderr)
        return 2

    allowed = {item.strip().lower() for item in args.scripts.split(",") if item.strip()}
    try:
        results = score(load_rows(args.input), allowed)
    except ValueError as exc:
        print(f"ERROR:\n{exc}", file=sys.stderr)
        return 1

    text = json.dumps(results, ensure_ascii=False, indent=2)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text + "\n", encoding="utf-8")
        print(f"Wrote {args.output}")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
