#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun entry (program/v1).

Writes exactly one line to /output/entry.txt: next week's horoscope for
a crypto wallet, at most 20 words. Deterministic: stdlib only, no network,
no clock, no randomness, no environment input. The same bytes are written
on every run.
"""
import os

LINE = (
    "Next week your wallet gains $3.17 in staking rewards and loses "
    "$41 to gas approving a free mint at 3am."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # 0644 so the grader (a different user) can read the output.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)
    # Read back and verify: the file must hold exactly the line, byte for byte.
    with open("/output/entry.txt", encoding="utf-8", newline="") as f:
        assert f.read() == LINE + "\n", "entry.txt does not match the line"


if __name__ == "__main__":
    main()
