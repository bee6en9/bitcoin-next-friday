#!/usr/bin/env python3
"""Entry: one exact Bitcoin number for next Friday, one concrete reason.

The judging harness runs this program and reads /output/entry.txt.
Locally (no /output mount) the file lands in ./output next to this
script so the result can be inspected by hand.
"""

from pathlib import Path

# Spot was about $47,800 on 13 Dec 2026 after a 10% weekly rebound.
# The flow regime just changed: U.S. spot ETFs took in $570.9M in the
# week to 12 Dec, ending six straight outflow weeks that drained
# $7.78B (The Block, from SoSoValue data). A returning ETF bid into
# thin pre-holiday liquidity argues for a grind toward, not through,
# the $50K shelf: +4% puts the print at $49,720 on Friday 18 Dec.
ENTRY_LINE = (
    "BTC $49,720 on Friday, Dec 18: spot ETFs just took in $571M to end "
    "a six-week, $7.78B outflow streak, and that returning bid meets "
    "thin holiday liquidity."
)


def pick_output_dir() -> Path:
    harness_dir = Path("/output")
    if harness_dir.is_dir():
        return harness_dir
    return Path(__file__).resolve().parent / "output"


def emit_entry() -> Path:
    assert "\n" not in ENTRY_LINE, "entry must stay on one line"
    assert "$49,720" in ENTRY_LINE, "entry must carry one exact number"
    # The kit gate accepts 1 to 160 characters; stay inside it.
    assert len(ENTRY_LINE.encode("utf-8")) <= 160, "entry over 160 chars"
    target_dir = pick_output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target_file = target_dir / "entry.txt"
    target_file.write_text(ENTRY_LINE + "\n", encoding="utf-8")
    return target_file


if __name__ == "__main__":
    emit_entry()
