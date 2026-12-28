#!/usr/bin/env python3
"""Validate the Phase 0 pilot dataset and audio manifest against the amendments.

Checks (preparation stage):
- missing English source sentences;
- missing native-script and Roman Khowar translations;
- missing or invalid verification status values;
- verifier metadata consistency for pending / verified / rejected states;
- duplicate sentence IDs;
- missing topic/category;
- anonymous speaker/verifier IDs;
- audio references pointing to missing files (only when a reference is supplied);
- audio manifest consistency and private/consent rules.

In `preparation` stage, missing translations, pending verification and unrecorded audio
are reported as pending (not errors). In `ready` stage they become errors, and the
original strict requirement applies: every row has both translations, both independently
verified, and an available audio recording.
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path

REQUIRED_COLUMNS = [
    "sentence_id",
    "topic",
    "speaker_id",
    "dialect_region",
    "audio_path",
    "khowar_native",
    "khowar_native_script",
    "khowar_native_verified",
    "khowar_native_verifier_id",
    "khowar_native_verified_at",
    "khowar_roman",
    "khowar_roman_verified",
    "khowar_roman_verifier_id",
    "khowar_roman_verified_at",
    "english_reference",
    "english_verified",
    "english_verifier_id",
    "english_verified_at",
    "urdu_reference",
    "urdu_verified",
    "urdu_verifier_id",
    "urdu_verified_at",
]

MANIFEST_COLUMNS = [
    "sentence_id",
    "speaker_id",
    "dialect_region",
    "audio_reference",
    "recording_status",
    "consent_status",
    "recorded_at",
    "duration_seconds",
    "sample_rate_hz",
    "channels",
    "notes",
]

ALLOWED_STATUSES = {"pending", "verified", "rejected"}
STATUS_ALIASES = {"true": "verified", "false": "rejected"}
RECORDING_STATUSES = {"not_recorded", "recorded", "excluded"}
CONSENT_STATUSES = {"pending", "recorded", "withdrawn"}


def normalize_status(value: str) -> str | None:
    cleaned = (value or "").strip().lower()
    cleaned = STATUS_ALIASES.get(cleaned, cleaned)
    return cleaned if cleaned in ALLOWED_STATUSES else None


def validate_verification(
    row: dict[str, str],
    field_prefix: str,
    label: str,
    errors: list[str],
    pending: list[str],
    require_present: bool,
) -> str | None:
    """Validate one representation's status + verifier metadata.

    Returns the normalized status when valid, otherwise None.
    """
    status_raw = (row.get(f"{field_prefix}_verified") or "").strip()
    status = normalize_status(status_raw)
    text = (row.get(f"{field_prefix}") or "").strip()
    verifier = (row.get(f"{field_prefix}_verifier_id") or "").strip()
    verified_at = (row.get(f"{field_prefix}_verified_at") or "").strip()

    if not status_raw:
        errors.append(f"{label}: missing verification status")
        return None
    if status is None:
        errors.append(
            f"{label}: invalid verification status {status_raw!r} "
            "(allowed: pending, verified, rejected)"
        )
        return None

    if status == "pending":
        if verifier or verified_at:
            errors.append(
                f"{label}: pending status must not have verifier identifier or timestamp"
            )
        if not text:
            pending.append(f"{label}: translation pending")
        else:
            pending.append(f"{label}: verification pending")
        if require_present and not text:
            errors.append(f"{label}: translation is empty")
        return status

    # verified or rejected
    if not text:
        errors.append(f"{label}: cannot be {status} without translation text")
    if not re.fullmatch(r"VER-[0-9]{3}", verifier):
        errors.append(
            f"{label}: {status} requires anonymous verifier ID matching VER-###"
        )
    if not verified_at:
        errors.append(f"{label}: {status} requires verification timestamp")
    return status


def validate_row(
    row: dict[str, str],
    row_number: int,
    errors: list[str],
    pending: list[str],
) -> dict[str, object]:
    sid = (row.get("sentence_id") or "").strip()
    prefix = f"row {row_number} ({sid or 'no sentence_id'})"

    if not re.fullmatch(r"S[0-9]{3}", sid):
        errors.append(f"{prefix}: sentence_id must match S###")

    topic = (row.get("topic") or "").strip()
    if not topic:
        errors.append(f"{prefix}: missing topic/category")

    english = (row.get("english_reference") or "").strip()
    if not english:
        errors.append(f"{prefix}: missing English source sentence")

    speaker_id = (row.get("speaker_id") or "").strip()
    if speaker_id and not re.fullmatch(r"SPK-[0-9]{3}", speaker_id):
        errors.append(f"{prefix}: speaker_id must be anonymous and match SPK-###")
    if not speaker_id:
        pending.append(f"{prefix}: speaker not assigned (awaiting recording)")

    audio_path = (row.get("audio_path") or "").strip()
    if audio_path:
        normalized = audio_path.replace("\\", "/")
        if not normalized.startswith("private/"):
            errors.append(
                f"{prefix}: audio_path must be under private/ "
                "(private storage, outside Git)"
            )
        else:
            if not Path(audio_path).exists():
                errors.append(
                    f"{prefix}: audio reference points to missing file: {audio_path}"
                )
    else:
        pending.append(f"{prefix}: audio not recorded")

    script = (row.get("khowar_native_script") or "").strip()
    if script and script.lower() != "arabic":
        errors.append(f"{prefix}: khowar_native_script must be 'arabic' when present")

    native_status = validate_verification(
        row, "khowar_native", f"{prefix} khowar_native (native script)", errors, pending,
        require_present=False,
    )
    roman_status = validate_verification(
        row, "khowar_roman", f"{prefix} khowar_roman (Roman Khowar)", errors, pending,
        require_present=False,
    )

    english_status_raw = (row.get("english_verified") or "").strip()
    if english_status_raw:
        english_status = normalize_status(english_status_raw)
        if english_status is None:
            errors.append(
                f"{prefix}: invalid English verification status {english_status_raw!r}"
            )
        elif english_status == "pending":
            if (row.get("english_verifier_id") or "").strip() or (
                row.get("english_verified_at") or ""
            ).strip():
                errors.append(
                    f"{prefix}: English pending status must not have verifier metadata"
                )
        else:
            if not re.fullmatch(
                r"VER-[0-9]{3}", (row.get("english_verifier_id") or "").strip()
            ):
                errors.append(
                    f"{prefix}: English {english_status} requires VER-### verifier ID"
                )
            if not (row.get("english_verified_at") or "").strip():
                errors.append(
                    f"{prefix}: English {english_status} requires verification timestamp"
                )

    urdu = (row.get("urdu_reference") or "").strip()
    urdu_status = None
    urdu_status_raw = (row.get("urdu_verified") or "").strip()
    if urdu_status_raw:
        urdu_status = normalize_status(urdu_status_raw)
        if urdu_status is None:
            errors.append(
                f"{prefix}: invalid Urdu verification status {urdu_status_raw!r} "
                "(allowed: pending, verified, rejected)"
            )
        elif urdu_status == "pending":
            if (row.get("urdu_verifier_id") or "").strip() or (
                row.get("urdu_verified_at") or ""
            ).strip():
                errors.append(
                    f"{prefix}: Urdu pending status must not have verifier metadata"
                )
            if urdu:
                pending.append(f"{prefix}: Urdu verification pending")
        else:
            if not urdu:
                errors.append(
                    f"{prefix}: Urdu cannot be {urdu_status} without translation text"
                )
            if not re.fullmatch(
                r"VER-[0-9]{3}", (row.get("urdu_verifier_id") or "").strip()
            ):
                errors.append(
                    f"{prefix}: Urdu {urdu_status} requires VER-### verifier ID"
                )
            if not (row.get("urdu_verified_at") or "").strip():
                errors.append(
                    f"{prefix}: Urdu {urdu_status} requires verification timestamp"
                )

    native_text = (row.get("khowar_native") or "").strip()
    roman_text = (row.get("khowar_roman") or "").strip()

    return {
        "english_present": bool(english),
        "urdu_present": bool(urdu),
        "urdu_verified": urdu_status == "verified" and bool(urdu),
        "native_present": bool(native_text),
        "roman_present": bool(roman_text),
        "both_translations_present": bool(native_text and roman_text),
        "native_verified": native_status == "verified" and bool(native_text),
        "roman_verified": roman_status == "verified" and bool(roman_text),
        "both_verified": (
            native_status == "verified"
            and roman_status == "verified"
            and bool(native_text)
            and bool(roman_text)
        ),
        "audio_available": bool(audio_path) and Path(audio_path).exists(),
    }


def validate_manifest(
    manifest_path: Path,
    dataset_ids: set[str],
    errors: list[str],
    pending: list[str],
) -> dict[str, int]:
    stats = {"rows": 0, "recorded": 0, "speakers": 0}
    if not manifest_path.exists():
        errors.append(f"audio manifest not found: {manifest_path}")
        return stats

    with manifest_path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        missing = [c for c in MANIFEST_COLUMNS if c not in (reader.fieldnames or [])]
        if missing:
            errors.append(
                f"audio manifest missing columns: {', '.join(missing)}"
            )
            return stats
        rows = list(reader)

    stats["rows"] = len(rows)
    seen: set[str] = set()
    speakers: set[str] = set()
    manifest_ids: set[str] = set()

    for index, row in enumerate(rows, start=2):
        sid = (row.get("sentence_id") or "").strip()
        prefix = f"manifest row {index} ({sid or 'no sentence_id'})"
        if not re.fullmatch(r"S[0-9]{3}", sid):
            errors.append(f"{prefix}: sentence_id must match S###")
        if sid in seen:
            errors.append(f"{prefix}: duplicate sentence_id")
        seen.add(sid)
        manifest_ids.add(sid)
        if dataset_ids and sid not in dataset_ids:
            errors.append(f"{prefix}: sentence_id not present in pilot dataset")

        speaker_id = (row.get("speaker_id") or "").strip()
        if speaker_id:
            if not re.fullmatch(r"SPK-[0-9]{3}", speaker_id):
                errors.append(
                    f"{prefix}: speaker_id must be anonymous and match SPK-###"
                )
            speakers.add(speaker_id)

        recording_status = (row.get("recording_status") or "").strip().lower()
        consent_status = (row.get("consent_status") or "").strip().lower()
        if recording_status not in RECORDING_STATUSES:
            errors.append(
                f"{prefix}: invalid recording_status {recording_status!r} "
                "(allowed: not_recorded, recorded, excluded)"
            )
        if consent_status not in CONSENT_STATUSES:
            errors.append(
                f"{prefix}: invalid consent_status {consent_status!r} "
                "(allowed: pending, recorded, withdrawn)"
            )

        audio_ref = (row.get("audio_reference") or "").strip()
        if recording_status == "recorded":
            stats["recorded"] += 1
            if not speaker_id:
                errors.append(f"{prefix}: recorded audio requires anonymous speaker_id")
            if consent_status != "recorded":
                errors.append(
                    f"{prefix}: recorded audio requires consent_status=recorded "
                    "(consent record kept privately)"
                )
            if not audio_ref:
                errors.append(f"{prefix}: recorded audio requires audio_reference")
            elif not audio_ref.replace("\\", "/").startswith("private/"):
                errors.append(
                    f"{prefix}: audio_reference must be under private/ "
                    "(private storage, outside Git)"
                )
            elif not Path(audio_ref).exists():
                errors.append(
                    f"{prefix}: audio reference points to missing file: {audio_ref}"
                )
        else:
            if audio_ref and not Path(audio_ref).exists():
                errors.append(
                    f"{prefix}: audio reference points to missing file: {audio_ref}"
                )
            if consent_status == "pending":
                pending.append(f"{prefix}: consent pending")
            if recording_status == "not_recorded":
                pending.append(f"{prefix}: recording pending")

    if dataset_ids:
        missing_from_manifest = sorted(dataset_ids - manifest_ids)
        if missing_from_manifest:
            errors.append(
                "audio manifest is missing dataset sentence IDs: "
                + ", ".join(missing_from_manifest)
            )
    stats["speakers"] = len(speakers)
    return stats


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset", type=Path, help="CSV file with pilot sentence records")
    parser.add_argument(
        "--expected",
        type=int,
        default=None,
        help="expected sentence count (Phase 0 pilot target: 50)",
    )
    parser.add_argument(
        "--allow-empty",
        action="store_true",
        help="accept a header-only template without failing on row count",
    )
    parser.add_argument(
        "--manifest",
        type=Path,
        default=None,
        help="audio manifest CSV (defaults to audio_manifest.csv beside the dataset)",
    )
    parser.add_argument(
        "--stage",
        choices=("preparation", "ready"),
        default="preparation",
        help="preparation allows pending translations/verification/audio; "
        "ready enforces the strict experiment gate",
    )
    args = parser.parse_args()

    if not args.dataset.exists():
        print(f"ERROR: dataset not found: {args.dataset}", file=sys.stderr)
        return 2

    with args.dataset.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        missing_cols = [c for c in REQUIRED_COLUMNS if c not in (reader.fieldnames or [])]
        if missing_cols:
            print(
                f"ERROR: missing required columns: {', '.join(missing_cols)}",
                file=sys.stderr,
            )
            return 2
        rows = list(reader)

    if not rows and not args.allow_empty:
        print("ERROR: dataset has no rows", file=sys.stderr)
        return 1
    if args.expected is not None and len(rows) != args.expected:
        print(
            f"ERROR: expected {args.expected} rows, found {len(rows)}", file=sys.stderr
        )
        return 1

    errors: list[str] = []
    pending: list[str] = []
    seen_ids: set[str] = set()
    stats = {
        "english_present": 0,
        "urdu_present": 0,
        "urdu_verified": 0,
        "native_present": 0,
        "roman_present": 0,
        "both_translations_present": 0,
        "native_verified": 0,
        "roman_verified": 0,
        "both_verified": 0,
        "audio_available": 0,
    }

    for index, row in enumerate(rows, start=2):
        sid = (row.get("sentence_id") or "").strip()
        if sid and sid in seen_ids:
            errors.append(f"row {index}: duplicate sentence_id {sid}")
        seen_ids.add(sid)
        row_stats = validate_row(row, index, errors, pending)
        for key, value in row_stats.items():
            if value:
                stats[key] += 1

    manifest_path = args.manifest
    if manifest_path is None and not args.allow_empty:
        sibling = args.dataset.parent / "audio_manifest.csv"
        if sibling.exists():
            manifest_path = sibling
    manifest_stats = {"rows": 0, "recorded": 0, "speakers": 0}
    if manifest_path is not None:
        manifest_stats = validate_manifest(manifest_path, seen_ids, errors, pending)

    if args.stage == "ready":
        if stats["both_translations_present"] != len(rows):
            errors.append(
                "ready stage requires native-script and Roman Khowar translations "
                f"for every row ({stats['both_translations_present']}/{len(rows)})"
            )
        if stats["both_verified"] != len(rows):
            errors.append(
                "ready stage requires independent verification in both representations "
                f"for every row ({stats['both_verified']}/{len(rows)})"
            )
        if stats["audio_available"] != len(rows):
            errors.append(
                "ready stage requires available audio recordings for every row "
                f"({stats['audio_available']}/{len(rows)})"
            )

    print(
        f"Dataset: {len(rows)} row(s) | English source: {stats['english_present']} | "
        f"Urdu drafts: {stats['urdu_present']} | native-script translation: "
        f"{stats['native_present']} | "
        f"Roman translation: {stats['roman_present']} | "
        f"both translations: {stats['both_translations_present']}"
    )
    print(
        f"Verification: native {stats['native_verified']} | "
        f"Roman {stats['roman_verified']} | "
        f"both representations independently verified: {stats['both_verified']}"
    )
    print(
        f"Audio: dataset references available {stats['audio_available']} | "
        f"manifest rows {manifest_stats['rows']} | "
        f"recorded {manifest_stats['recorded']} | "
        f"speakers represented {manifest_stats['speakers']}"
    )

    if errors:
        print(f"FAILED: {len(errors)} validation error(s):", file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        return 1

    if args.stage == "preparation" and pending:
        print(f"Pending ({len(pending)} item(s), allowed in preparation stage):")
        # Keep output concise: show category counts rather than every row.
        categories: dict[str, int] = {}
        for item in pending:
            label = item.split(": ", 1)[-1]
            categories[label] = categories.get(label, 0) + 1
        for label, count in sorted(categories.items()):
            print(f"  - {label}: {count}")
        print(
            "Note: missing translations/verifications/audio are allowed before data "
            "collection; run with --stage ready to enforce the strict gate."
        )

    print(f"OK: validation passed ({args.stage} stage).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
