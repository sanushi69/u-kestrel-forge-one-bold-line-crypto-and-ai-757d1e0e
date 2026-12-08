#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold prediction for crypto and AI in 2027 to
/output/entry.txt — one line, 1-200 characters, UTF-8, no trailing
whitespace beyond the line itself.
"""

import os

PREDICTION = (
    "2027 is the year an AI underwriter prices a smart contract's risk, "
    "sells the cover on-chain, and pays the first hack claim in "
    "stablecoins within the hour \u2014 no human adjuster involved."
)


def main() -> None:
    line = PREDICTION.strip()
    assert 1 <= len(line) <= 200, f"line is {len(line)} chars, must be 1-200"
    assert "\n" not in line, "prediction must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)
    # Read back and verify the file holds exactly the prediction, so a
    # partial write or encoding slip can never reach the gate silently.
    with open(out_path, encoding="utf-8") as f:
        written = f.read()
    assert written == line, "entry.txt does not match the prediction"
    print(f"wrote {len(written)} chars to {out_path}")
    print(line)


if __name__ == "__main__":
    main()
