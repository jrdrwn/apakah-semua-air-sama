#!/usr/bin/env python3
"""Apakah semua air sama? One-line answer entry for make.fun.

Writes the entry line to /output/entry.txt.
"""
import sys
from pathlib import Path

ENTRY = "Tidak \u2014 air keran gratis, air mineral Rp5.000, dan air mata harganya satu patah hati."


def verify() -> int:
    text = ENTRY
    data = text.encode("utf-8")
    ok = 1 <= len(text) <= 140 and text.strip() != ""
    print(f"verify {'ok' if ok else 'FAIL'}: {len(text)} chars, {len(data)} bytes, UTF-8, within gate 1-140")
    return 0 if ok else 1


def main() -> None:
    if len(sys.argv) > 1 and sys.argv[1] == "--verify":
        raise SystemExit(verify())
    out_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
