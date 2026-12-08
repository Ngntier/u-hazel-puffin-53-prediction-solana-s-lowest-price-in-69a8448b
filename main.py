"""One-line call on Solana's lowest print over the next 24 hours.

Read of the tape on 8 Dec 2026: SOL hovered just under $60 after a
third failed reclaim, the session low sat at $58.62, and the week's
slide was already near 18%. Stops crowd beneath that low, so the
first real break should wick toward the 5 Dec capitulation print
near $53 before dip buyers defend it.
"""

import os
from pathlib import Path

CALL = (
    "$54.18 \u2014 SOL's 24h low: third failed reclaim of $60, stops "
    "stacked under $58.62, and a liquidation wick toward Dec 5's "
    "$53.02 capitulation print before buyers step in."
)


# The number sits above the old wick on purpose: cascades usually
# stall where the last forced sellers already printed, not below it.
def emit(text: str) -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    assert 1 <= len(CALL) <= 180, len(CALL)
    emit(CALL)
