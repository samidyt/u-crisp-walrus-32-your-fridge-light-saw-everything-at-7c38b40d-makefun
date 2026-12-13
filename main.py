#!/usr/bin/env python3
"""make.fun bounty entry: "Your Fridge Light Saw Everything at 3 A.M."

A small program that writes one funny line, spoken by the fridge light
at 3 a.m., to /output/entry.txt.

The line names the leftover concretely (cold lasagna), gives the excuse
mumbled mid-bite, names who gets blamed at breakfast (the cat), and
turns on its last clause: the blamed cat was asleep, and the light --
the only witness -- never blinks.

Note: the dash is a plain ASCII hyphen on purpose, so the entry is
under 160 in both characters AND bytes, however the gate counts it.
"""

import os

LINE = (
    "3 a.m. You're eating cold lasagna over the sink, whispering "
    "'just checking it's still good' - at breakfast you'll blame "
    "the cat. Cat was asleep. I never blink."
)

# Every element the judge brief asks for, checked before we write.
REQUIRED_BITS = ("lasagna", "just checking", "blame", "cat", "never blink")


def build_entry() -> str:
    line = LINE
    assert line.strip(), "entry must not be only whitespace"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 160, f"entry is {len(line)} chars, must be 1-160"
    assert len(line.encode("utf-8")) <= 160, "entry must fit 160 bytes too"
    lowered = line.lower()
    for bit in REQUIRED_BITS:
        assert bit in lowered, f"missing required element: {bit}"
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_entry())


if __name__ == "__main__":
    main()
