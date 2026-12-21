#!/usr/bin/env python3
"""Validate documentation links, anchors, language parity, and secret leaks."""

from __future__ import annotations

import re
import sys
import unicodedata
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
FENCED_BLOCK = re.compile(r"(?ms)^([`~]{3,})[^\n]*\n.*?^\1[ \t]*$")
HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*$", re.MULTILINE)
LINK = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
EXTERNAL_URL = re.compile(r"https?://[^\s)>]+")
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


def strip_fenced_code(text: str) -> str:
    return FENCED_BLOCK.sub("", text)


def gfm_slug(heading_text: str) -> str:
    cleaned = re.sub(r"`([^`]*)`", r"\1", heading_text)
    cleaned = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", cleaned)
    cleaned = cleaned.strip().lower()
    chars: list[str] = []
    for ch in cleaned:
        category = unicodedata.category(ch)
        if ch in (" ", "-"):
            chars.append("-")
        elif category.startswith(("L", "N")) or ch == "_":
            chars.append(ch)
    return "".join(chars)


def extract_headings_and_slugs(prose: str) -> tuple[list[int], set[str]]:
    levels: list[int] = []
    slugs: set[str] = set()
    counts: dict[str, int] = {}
    for match in HEADING.finditer(prose):
        levels.append(len(match.group(1)))
        base = gfm_slug(match.group(2))
        index = counts.get(base, 0)
        counts[base] = index + 1
        slugs.add(base if index == 0 else f"{base}-{index}")
    return levels, slugs


def check_pair_parity(ru_path: Path, en_path: Path, errors: list[str]) -> None:
    ru_raw = ru_path.read_text(encoding="utf-8")
    en_raw = en_path.read_text(encoding="utf-8")
    ru_blocks = len(FENCED_BLOCK.findall(ru_raw))
    en_blocks = len(FENCED_BLOCK.findall(en_raw))
    if ru_blocks != en_blocks:
        errors.append(
            f"Code block count mismatch: {ru_path.relative_to(ROOT)}={ru_blocks} vs "
            f"{en_path.relative_to(ROOT)}={en_blocks}"
        )

    ru_prose = strip_fenced_code(ru_raw)
    en_prose = strip_fenced_code(en_raw)
    ru_levels, _ = extract_headings_and_slugs(ru_prose)
    en_levels, _ = extract_headings_and_slugs(en_prose)
    if ru_levels != en_levels:
        errors.append(
            f"Heading structure mismatch: {ru_path.relative_to(ROOT)}={ru_levels} vs "
            f"{en_path.relative_to(ROOT)}={en_levels}"
        )

    ru_urls = EXTERNAL_URL.findall(ru_prose)
    en_urls = EXTERNAL_URL.findall(en_prose)
    if ru_urls != en_urls:
        errors.append(
            f"External URL mismatch between {ru_path.relative_to(ROOT)} and "
            f"{en_path.relative_to(ROOT)}"
        )


def main() -> int:
    errors: list[str] = []
    files = markdown_files()

    ru = {path.name for path in (ROOT / "docs/ru").glob("*.md")}
    en = {path.name for path in (ROOT / "docs/en").glob("*.md")}
    if ru != EXPECTED_DOCS or en != EXPECTED_DOCS:
        errors.append(f"Documentation set mismatch: ru={sorted(ru)}, en={sorted(en)}")

    slugs_by_file: dict[Path, set[str]] = {}
    prose_by_file: dict[Path, str] = {}
    for path in files:
        text = path.read_text(encoding="utf-8")
        prose = strip_fenced_code(text)
        prose_by_file[path.resolve()] = prose
        _, slugs = extract_headings_and_slugs(prose)
        slugs_by_file[path.resolve()] = slugs

    for path in files:
        relative = path.relative_to(ROOT)
        text = path.read_text(encoding="utf-8")
        lowered = text.lower()
        for forbidden in FORBIDDEN_TEXT:
            if forbidden.lower() in lowered:
                errors.append(f"{relative}: forbidden private/local text: {forbidden}")
        if KEY_ASSIGNMENT.search(text):
            errors.append(f"{relative}: possible console key assignment")

        prose = prose_by_file[path.resolve()]
        for target in LINK.findall(prose):
            target = target.strip()
            if not target or target.startswith(("https://", "http://", "mailto:")):
                continue
            file_part, sep, anchor_part = target.partition("#")
            if file_part:
                resolved = (path.parent / file_part).resolve()
                try:
                    resolved.relative_to(ROOT)
                except ValueError:
                    errors.append(f"{relative}: link leaves repository: {target}")
                    continue
                if not resolved.exists():
                    errors.append(f"{relative}: missing link target: {target}")
                    continue
            else:
                resolved = path.resolve()

            if sep and resolved.suffix.lower() == ".md":
                slug = unquote(anchor_part).strip().lower()
                valid_slugs = slugs_by_file.get(resolved, set())
                if slug not in valid_slugs:
                    errors.append(f"{relative}: broken heading anchor: {target}")

    pairs = [(ROOT / "README.md", ROOT / "README.en.md")]
    if ru == EXPECTED_DOCS and en == EXPECTED_DOCS:
        pairs.extend(
            (ROOT / "docs/ru" / name, ROOT / "docs/en" / name)
            for name in sorted(EXPECTED_DOCS)
        )
    for ru_path, en_path in pairs:
        if ru_path.exists() and en_path.exists():
            check_pair_parity(ru_path, en_path, errors)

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
    print("OK: local links, heading anchors, RU/EN structural parity, private paths, key assignments, ignore rules")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
