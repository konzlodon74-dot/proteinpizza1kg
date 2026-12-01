#!/usr/bin/env python3
"""Pitch for the 1 kg high-protein pizza — a full day of protein in one pie."""

PITCH = (
    "One kilo of pizza sounds like a cheat day, but this one is built for lifters. "
    "The dough is 400g flour, 250g Greek yogurt, and 100g whey isolate, kneaded into a fluffy, high-protein crust. "
    "On top goes 150g low-fat mozzarella, 150g grilled chicken breast, and sugar-free tomato sauce. "
    "Baked hot, the whole pie hits 1,000g and delivers about 185g protein for roughly 1,450 kcal. "
    "That is a full day of protein in one shareable pizza that still tastes like pizza. "
    "Slice it, hit your macros, and skip the bland meal prep."
)


def main() -> None:
    text = PITCH
    n = len(text)
    assert 1 <= n <= 600, f"pitch must be 1..600 chars, got {n}"
    assert text.strip(), "pitch must not be only whitespace"
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(n)


if __name__ == "__main__":
    main()
