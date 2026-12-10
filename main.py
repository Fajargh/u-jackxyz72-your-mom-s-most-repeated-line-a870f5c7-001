#!/usr/bin/env python3
"""Write the sentence Mom repeats most often to /output/entry.txt."""

import os

LINE = "Makan dulu sana, HP-nya taruh! Nasinya masih anget di rice cooker, ayam gorengnya di meja \u2014 Mama masak dari jam lima pagi, jangan sampai dingin!"

def main():
    line = LINE.strip()
    if not line or len(line) > 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
