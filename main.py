#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — make.fun entry.

The contest asks for a single line of at most 140 characters forecasting
how chaotic the 2027 economic crisis will be: a concrete scene, a number,
a thing a person would say out loud when it happens. The judge compares
lines two at a time on vividness, specificity, plausibility and
memorability, so the forecast needs a picture in it, not abstractions.

The forecast is a price shock you can photograph: by March 2027 eggs hit
$19 a dozen, the checkout queue spills past the dairy aisle, and a father
tells his son, "We used to eat breakfast." One line, no trailing newline.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output).
"""

import os

# Entry: eggs at $19 a dozen, a queue past the dairy aisle, and a father
# who says, "We used to eat breakfast." 130 characters: a concrete scene,
# a number, and a spoken line, so it reads as one photograph of the crisis.
ENTRY = "By March 2027, eggs hit $19 a dozen and the queue spills past the dairy aisle; a father tells his son, 'We used to eat breakfast.'"


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert 0 < len(ENTRY) <= 140
    assert "\n" not in ENTRY
    assert ENTRY.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)
    # Read back and confirm the written bytes are exactly the entry:
    # one line, no trailing newline, inside the 140-character gate.
    with open(out_path, encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY
    assert written == written.strip() and "\n" not in written


if __name__ == "__main__":
    write_entry()
