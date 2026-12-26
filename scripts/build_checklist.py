"""Builds checklist.md from checklist.csv. Run it after each change of the CSV.

    python3 scripts/build_checklist.py          # write checklist.md
    python3 scripts/build_checklist.py --check  # fail if checklist.md is out of date
"""

import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "checklist.csv"
TARGET = ROOT / "checklist.md"

INTRO = """# Checklist: iOS and Android apps

<!-- Generated from checklist.csv by scripts/build_checklist.py. Edit the CSV, not this file. -->

Go through one user journey at a time, screen by screen. [How to test](how-to-test.md) explains the setup and the order.

- **WCAG** is the success criterion in WCAG 2.2 and its level. A dash means that the requirement comes from EN 301 549 only.
- **EN V3** is the clause in EN 301 549 V3.2.1 (2021). **EN V4** is the clause in V4.1.1 (2026). A dash means that this version does not ask for it.
- The checks are written in our own words and are shorter than the standard. Read the clause before you call something a failure.
"""


def cell(text: str) -> str:
    return text.replace("|", "\\|") or "—"


def build() -> str:
    with SOURCE.open(newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    parts = [INTRO]
    area = None
    for row in rows:
        if row["area"] != area:
            area = row["area"]
            parts.append(f"\n## {area}\n")
        wcag = f"{row['wcag']} ({row['wcag_level']})" if row["wcag"] else ""
        parts.append(
            f"\n### {row['id']} · {row['check']}\n\n"
            f"- [ ] **iOS:** {row['how_ios']}\n"
            f"- [ ] **Android:** {row['how_android']}\n\n"
            f"WCAG {cell(wcag)} · EN V3 {cell(row['en_v321'])} · EN V4 {cell(row['en_v411'])}\n"
        )
    return "".join(parts)


if __name__ == "__main__":
    text = build()
    if "--check" in sys.argv:
        if not TARGET.exists() or TARGET.read_text(encoding="utf-8") != text:
            sys.exit("checklist.md is out of date. Run: python3 scripts/build_checklist.py")
    else:
        TARGET.write_text(text, encoding="utf-8")
