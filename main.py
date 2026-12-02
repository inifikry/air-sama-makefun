#!/usr/bin/env python3
"""Apakah semua air sama? -- entry satu baris untuk make.fun.

Menulis satu baris jawaban (Bahasa Indonesia) ke /output/entry.txt.
Stdlib saja, deterministik, tanpa input dari luar.
"""

import os

LINE = (
    "Tidak: air laut asin, air mata pahit, air mineral Rp5 ribu"
    "\u2014semuanya H\u2082O, cuma nasib dan harganya yang beda."
)


def main() -> None:
    # Gate make.fun: entry.txt harus 1-140 karakter UTF-8, satu baris.
    assert 1 <= len(LINE) <= 140, f"panjang baris {len(LINE)} di luar 1-140"
    assert "\n" not in LINE, "baris harus satu baris"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
