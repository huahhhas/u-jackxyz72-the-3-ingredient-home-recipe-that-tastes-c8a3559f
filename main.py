#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive.

Writes one line (at most 160 characters) to /output/entry.txt:
three cheap ingredients and the small trick that elevates them.
"""
import os

ENTRY = (
    "4 chicken thighs, 1 lemon, 4 garlic cloves: sear skin-down "
    "untouched 12 min till shatter-crisp, flip into sizzling "
    "lemon-garlic pan sauce — $32 bistro plate."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
