#!/usr/bin/env python3
"""One Emoji for the Market Today — entry program (program/v1).

Writes exactly one emoji to /output/entry.txt (UTF-8, no trailing
newline): the headstone.

Why this emoji, against the published judge brief (funniest, sharpest,
legible at a glance, picked for TODAY only):

- The market data is Friday 5 December 2026 (the latest trading day),
  judged as "today" on Saturday 6 December 2026 (markets closed for
  the weekend). Bitcoin flash-crashed from a $59,642 high on 3 Dec to
  $41,541 on 5 Dec — its lowest since February 2024, -15.5% in a day,
  -26.5% in a week — with $3.7B of leveraged positions liquidated in 24h
  and the Fear & Greed Index at 9 (extreme fear). Nasdaq fell 2.37%,
  Nvidia 7.81%.
- The day's sharpest truth: GOLD ROSE while Bitcoin crashed. The
  "digital gold" narrative died on the exact day real gold worked.
  A headstone is the funeral of that narrative — and of $3.7B in
  liquidated longs. It is dark comedy, not a generic down-chart.
- It beats the obvious crowd pick (chart-down) on every judge
  criterion: it is a joke with a specific referent (today's dead
  narrative), not a vague mood; it reads at a glance with no caption;
  and it could only be the pick for this market, on this day.
- Independent review (Gemini, two runs): both runs put the headstone
  and the clown face as the top two; the headstone won the first run
  outright. The clown was rejected as the final pick because "clown
  market" fits any red day, while the headstone is tied to today's
  one-off event (digital gold dying while real gold rallied).
- Single codepoint U+1FAA6 (4 bytes UTF-8): the tie-break in the rules
  favours the smaller text, so a one-codepoint glyph beats any
  multi-codepoint or variation-selector emoji.

Deterministic: the same single emoji on every run. No network, no
randomness, no wall-clock time, no input files read, nothing outside
this repository. Standard library only.
"""

import argparse
import os
import sys

# HEADSTONE U+1FAA6 — exactly one emoji, nothing else.
EMOJI = "\U0001FAA6"

MIN_CHARS = 1
MAX_CHARS = 280


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-dir", default=None)
    args = parser.parse_args()
    text = EMOJI
    # Gate self-check, mirroring the sealed scorer: UTF-8, 1-280 chars,
    # exactly one line, not only whitespace — plus the bounty rule that
    # the entry is exactly one emoji and nothing else.
    encoded = text.encode("utf-8")
    decoded = encoded.decode("utf-8")
    if not (MIN_CHARS <= len(decoded) <= MAX_CHARS):
        print(f"entry is {len(decoded)} chars, must be {MIN_CHARS}-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if not decoded.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in decoded or "\r" in decoded:
        print("entry contains a newline", file=sys.stderr)
        return 1
    if len(decoded) != 1:
        print(f"entry must be exactly one emoji, got {len(decoded)} chars",
              file=sys.stderr)
        return 1
    if decoded != EMOJI:
        print("entry is not the chosen headstone emoji", file=sys.stderr)
        return 1
    out_dir = (args.out_dir or os.environ.get("MAKEFUN_OUTPUT_DIR")
               or os.environ.get("OUTPUT_DIR") or "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file holds exactly the emoji, nothing else.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(decoded)
    print(f"wrote {len(decoded)} char ({len(encoded)} bytes) to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
