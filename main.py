#!/usr/bin/env python3
"""Entry for make.fun "The Dinner Table Argument Line".

One plain-text sentence, a single line, arguing an unpopular food
opinion the way a guest would actually blurt it out mid-meal. The
program writes exactly that sentence to entry.txt inside the output
directory the harness provides ($MAKEFUN_OUTPUT_DIR, or /output).

No network, no clock, no randomness: two runs write byte-identical
output, so the entry is deterministic by construction.
"""

from pathlib import Path
import os

# The entry: one sentence, 110 characters. Thanksgiving turkey is the
# dish every table argues about — the cook swears it is moist, the
# guests reach for the gravy boat — so the opinion lands on a scene
# everyone has sat through. The em dash is the comic's pause: the
# claim lands, the beat hits, then the triple at the end (tradition,
# guilt, and a gallon of gravy) names why the dry bird still gets
# eaten, and the punch lands in the last clause.
ENTRY = (
    "Thanksgiving turkey is always dry — the only reason anyone "
    "eats it is tradition, guilt, and a gallon of gravy."
)

MAX_CHARS = 180


def main() -> None:
    line = ENTRY.strip()
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit(
            f"entry must be 1-{MAX_CHARS} characters, got {len(line)}"
        )
    if line != ENTRY:
        raise SystemExit("entry has leading or trailing whitespace")
    if "\n" in line:
        raise SystemExit("entry must be a single line")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line, encoding="utf-8")

    # Read it back: the graded file must be exactly the line, with no
    # trailing newline or extra whitespace, or the gate counts
    # different characters than the ones judged.
    if target.read_text(encoding="utf-8") != line:
        raise SystemExit("entry.txt does not match the entry line")
    print(f"wrote {len(line)} characters to {target}")


if __name__ == "__main__":
    main()
