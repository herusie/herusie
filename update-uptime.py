#!/usr/bin/env python3
"""Rewrite the Uptime line in assets/neofetch.svg from the birthday."""

import re
import sys
from datetime import date
from pathlib import Path

SVG = Path(__file__).parent / "assets" / "neofetch.svg"
BIRTHDAY = date(2005, 5, 11)


def uptime(today: date) -> str:
    years = today.year - BIRTHDAY.year - ((today.month, today.day) < (BIRTHDAY.month, BIRTHDAY.day))
    months = (today.month - BIRTHDAY.month) % 12
    if today.day < BIRTHDAY.day:
        months -= 1
    months %= 12
    return f"{years} years, {months} months"


def main() -> int:
    today = date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else date.today()
    text = SVG.read_text(encoding="utf-8")
    pattern = re.compile(r'(<text x="390" y="200"[^>]*>)([^<]*)(</text>)')
    value = uptime(today)
    new_text, count = pattern.subn(lambda m: m.group(1) + value + m.group(3), text)
    if count != 1:
        print(f"ERROR: found {count} uptime lines, expected 1", file=sys.stderr)
        return 1
    if new_text == text:
        print(f"Uptime unchanged: {value}")
        return 0
    SVG.write_text(new_text, encoding="utf-8")
    print(f"Uptime updated to: {value}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
