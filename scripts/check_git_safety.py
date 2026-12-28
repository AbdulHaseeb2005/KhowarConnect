#!/usr/bin/env python3
"""Fail if Git tracks audio, private data, consent records, mappings or credentials."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

FORBIDDEN_EXTENSIONS = {
    ".wav", ".wave", ".flac", ".mp3", ".m4a", ".aac", ".ogg", ".opus", ".wma",
    ".webm", ".amr", ".3gp", ".safetensors", ".ckpt", ".pt", ".pth", ".pem",
    ".key", ".p12", ".pfx", ".consent",
}
FORBIDDEN_PARTS = {
    "private", "audio", "recordings", "consent", "consents", "speaker_mapping",
    "speaker_mappings", "identity_mapping", "secrets", ".env", "models",
}
FORBIDDEN_NAMES = {
    ".env", "token.json", "auth.json", "speaker_mapping.csv", "identity_mapping.csv",
}


def run_git_root() -> Path:
    result = subprocess.run(
        ["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True
    )
    if result.returncode != 0:
        print("ERROR: not inside a Git repository", file=sys.stderr)
        raise SystemExit(2)
    return Path(result.stdout.strip())


def tracked_files() -> list[str]:
    result = subprocess.run(
        ["git", "ls-files", "-z"], capture_output=True, text=False
    )
    if result.returncode != 0:
        print("ERROR: git ls-files failed", file=sys.stderr)
        raise SystemExit(2)
    return [p.decode("utf-8") for p in result.stdout.split(b"\0") if p]


def violations(files: list[str]) -> list[str]:
    found = []
    for raw in files:
        path = raw.replace("\\", "/")
        low = path.lower()
        parts = [p.lower() for p in path.split("/")]
        if Path(low).suffix in FORBIDDEN_EXTENSIONS:
            found.append(f"forbidden extension: {path}")
        if Path(low).name in FORBIDDEN_NAMES or low.endswith(".env") or ".env." in Path(low).name:
            found.append(f"credential/private filename: {path}")
        if any(part in FORBIDDEN_PARTS for part in parts[:-1]):
            found.append(f"forbidden directory: {path}")
        if "consent" in Path(low).name or "speaker_mapping" in low or "identity_mapping" in low:
            found.append(f"consent/identity material: {path}")
    return found


def main() -> int:
    root = run_git_root()
    gitignore = root / ".gitignore"
    if not gitignore.exists():
        print("ERROR: .gitignore missing", file=sys.stderr)
        return 2

    files = tracked_files()
    problems = violations(files)
    if problems:
        print("FAILED: sensitive or forbidden files are tracked by Git:", file=sys.stderr)
        for problem in problems:
            print(f"  - {problem}", file=sys.stderr)
        return 1

    print(
        f"OK: checked {len(files)} tracked file(s); no audio, private data, consent "
        "records, identity mappings or credentials tracked."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
