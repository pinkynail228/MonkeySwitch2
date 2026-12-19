#!/usr/bin/env python3
"""Validate documentation links, language parity, and obvious secret leaks."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
KEY_ASSIGNMENT = re.compile(
    r"(?im)^\s*(?:aes_(?:kek|key)_generation_source|master_key_[0-9a-f]+|[a-z0-9_]*key[a-z0-9_]*)\s*=\s*[0-9a-f]{16,}\s*$"
)
FORBIDDEN_TEXT = ("/Users/", "/Volumes/")
EXPECTED_DOCS = {
    "installation.md",
    "storage-and-usb.md",
    "games.md",
    "saves-and-mods.md",
    "troubleshooting.md",
    "compatibility.md",
    "reference.md",
    "firmware-update.md",
}


def markdown_files() -> list[Path]:
    return sorted(
        path
        for path in ROOT.rglob("*.md")
        if ".git" not in path.relative_to(ROOT).parts
    )


def main() -> int:
    errors: list[str] = []
    files = markdown_files()

    ru = {path.name for path in (ROOT / "docs/ru").glob("*.md")}
    en = {path.name for path in (ROOT / "docs/en").glob("*.md")}
    if ru != EXPECTED_DOCS or en != EXPECTED_DOCS:
        errors.append(f"Documentation set mismatch: ru={sorted(ru)}, en={sorted(en)}")

    for path in files:
        relative = path.relative_to(ROOT)
        text = path.read_text(encoding="utf-8")
        lowered = text.lower()
        for forbidden in FORBIDDEN_TEXT:
            if forbidden.lower() in lowered:
                errors.append(f"{relative}: forbidden private/local text: {forbidden}")
        if KEY_ASSIGNMENT.search(text):
            errors.append(f"{relative}: possible console key assignment")

        for target in LINK.findall(text):
            target = target.strip()
            if not target or target.startswith(("https://", "http://", "mailto:", "#")):
                continue
            file_target = target.split("#", 1)[0]
            if not file_target:
                continue
            resolved = (path.parent / file_target).resolve()
            try:
                resolved.relative_to(ROOT)
            except ValueError:
                errors.append(f"{relative}: link leaves repository: {target}")
                continue
            if not resolved.exists():
                errors.append(f"{relative}: missing link target: {target}")

    ignored = (ROOT / ".gitignore").read_text(encoding="utf-8")
    for required in ("prod.keys", "*.keys", "keys.bin", "*.nup", ".DS_Store"):
        if required not in ignored:
            errors.append(f".gitignore: missing rule {required}")

    if errors:
        print("Documentation validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print(f"OK: {len(files)} Markdown files, {len(EXPECTED_DOCS)} Russian + {len(EXPECTED_DOCS)} English guides")
    print("OK: local links, language parity, private paths, key assignments, ignore rules")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
