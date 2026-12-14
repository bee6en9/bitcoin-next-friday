#!/usr/bin/env python3
"""Entry: one exact Bitcoin number for next Friday, one concrete reason.

The judging harness runs this program and reads /output/entry.txt.
Locally (no /output mount) the file lands in ./output next to this
script so the result can be inspected by hand.
"""

from pathlib import Path

# Resubmit 14 Dec 2026, after round 1 ranked the old bullish ETF line
# 913 of 5,250. Spot was about $47,100-47,335 on 14 Dec. The headline
# ETF week (+$570.9M to 11 Dec, The Block/SoSoValue) was front-loaded:
# +$809M Mon-Wed, then -$41.1M Thu and -$197.2M Fri after the Fed hike.
# Friday 18 Dec itself carries the dated catalyst: the BoJ is expected
# to hike 1.25% to 1.50%, its highest since 1995 (Reuters poll reports,
# 13 Dec), with ECB and BoE deciding Thursday. A yen-funded carry
# unwind into a market ETFs just pulled money from argues down, not up:
# about -2.5% from spot puts the print at $45,940.
ENTRY_LINE = (
    "BTC $45,940 Friday, Dec 18: BoJ hikes to 1.50%, highest since 1995, "
    "into a market ETFs pulled $197M from Friday; yen carry unwinds first."
)


def pick_output_dir() -> Path:
    harness_dir = Path("/output")
    if harness_dir.is_dir():
        return harness_dir
    return Path(__file__).resolve().parent / "output"


def emit_entry() -> Path:
    assert "\n" not in ENTRY_LINE, "entry must stay on one line"
    assert "$45,940" in ENTRY_LINE, "entry must carry one exact number"
    assert "Dec 18" in ENTRY_LINE, "entry must date the call"
    # The kit gate accepts 1 to 160 characters; stay inside it.
    assert len(ENTRY_LINE.encode("utf-8")) <= 160, "entry over 160 chars"
    target_dir = pick_output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target_file = target_dir / "entry.txt"
    target_file.write_text(ENTRY_LINE + "\n", encoding="utf-8")
    return target_file


if __name__ == "__main__":
    emit_entry()
