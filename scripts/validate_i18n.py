#!/usr/bin/env python3
"""Validate the five-language reading surface of this catalogue (no network)."""
from __future__ import annotations
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MIRRORS = ["en", "es", "fr", "hi"]
CJK = re.compile(r"[\u3000-\u303f\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff\uff00-\uffef]")
URL = re.compile(r"https?://[^)\s]+")
ENTRY = re.compile(r"^- \[", re.M)
TOCLINK = re.compile(r"^- \[[^\]]+\]\(#([^)]+)\)")


def heading_anchors(text: str) -> set[str]:
    """GitHub heading anchor slugs (lowercase, spaces->hyphens, keep alnum/_/- and combining marks)."""
    out = set()
    for line in text.splitlines():
        m = re.match(r"^#{1,6} (.+)", line)
        if not m:
            continue
        slug = []
        for ch in m.group(1).strip().lower():
            if ch == " ":
                slug.append("-")
            elif ch.isalnum() or ch in "_-" or unicodedata.category(ch) in ("Mn", "Mc", "Me"):
                slug.append(ch)
        out.add("".join(slug))
    return out


def check_file(path: Path, is_root: bool, errors: list[str]) -> None:
    text = path.read_text(encoding="utf-8")
    # 1. switcher line exists and points where expected
    lines = text.splitlines()
    switch = next((ln for ln in lines[:15] if ln.startswith("🌐")), None)
    if switch is None:
        errors.append(f"{path}: language switcher line (🌐 ...) missing near top")
        return
    hrefs = re.findall(r"\]\(([^)]+)\)", switch)
    if is_root:
        want = {f"locales/{l}/README.md" for l in MIRRORS}
        if not want <= set(hrefs):
            errors.append(f"{path}: root switcher must link all locales {sorted(want)}, got {hrefs}")
    else:
        want = ["../../README.md"] + [f"../{l}/README.md" for l in MIRRORS if f"../{l}/README.md" != str(path.parent.name)]
        for h in hrefs:
            target = (path.parent / h).resolve()
            if not target.exists():
                errors.append(f"{path}: switcher link target missing: {h}")
    # 2. TOC anchors resolve within the file
    anchors = heading_anchors(text)
    for m in TOCLINK.finditer(text):
        if m.group(1) not in anchors:
            errors.append(f"{path}: TOC anchor #{m.group(1)} does not match any heading slug")
    # 3. CJK policy: non-root mirrors may contain CJK only on the switcher line
    if not is_root:
        for i, ln in enumerate(lines, 1):
            if ln.startswith("🌐"):
                continue
            if CJK.search(ln):
                errors.append(f"{path}: unexpected CJK at line {i}: {ln[:60]}")


def main() -> int:
    errors: list[str] = []
    root = ROOT / "README.md"
    root_text = root.read_text(encoding="utf-8")
    check_file(root, is_root=True, errors=errors)
    root_urls = sorted(URL.findall(root_text))
    root_entries = len(ENTRY.findall(root_text))
    for lang in MIRRORS:
        p = ROOT / "locales" / lang / "README.md"
        if not p.exists():
            errors.append(f"locales/{lang}/README.md missing")
            continue
        check_file(p, is_root=False, errors=errors)
        text = p.read_text(encoding="utf-8")
        if sorted(URL.findall(text)) != root_urls:
            errors.append(f"locales/{lang}/README.md URL set differs from README.md")
        n = len(ENTRY.findall(text))
        if n != root_entries:
            errors.append(f"locales/{lang}/README.md entry lines {n} != root {root_entries}")
    if errors:
        print("i18n validation FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"i18n validation OK: 5 locales, {len(root_urls)} URLs, {root_entries} '- [' lines consistent")
    return 0


if __name__ == "__main__":
    sys.exit(main())
