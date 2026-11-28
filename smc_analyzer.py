"""Python SMC structure companion for verifying Swing, BoS, CHoCH, and DZ/SZ logic."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence


@dataclass(frozen=True)
class StructureEvent:
    index: int
    kind: str  # "BoS" or "CHoCH"
    direction: str  # "BULL" or "BEAR"
    level: float


def detect_structure_breaks(
    highs: Sequence[float],
    lows: Sequence[float],
    closes: Sequence[float],
    swing_len: int = 3,
) -> list[StructureEvent]:
    """Detect Swing High/Low breaks as BoS or CHoCH."""
    n = len(closes)
    events: list[StructureEvent] = []
    last_sh: float | None = None
    last_sl: float | None = None
    sh_broken = False
    sl_broken = False
    trend = 0

    for i in range(swing_len * 2, n):
        pivot_idx = i - swing_len
        win_h = highs[pivot_idx - swing_len : pivot_idx + swing_len + 1]
        win_l = lows[pivot_idx - swing_len : pivot_idx + swing_len + 1]
        if highs[pivot_idx] == max(win_h):
            last_sh = highs[pivot_idx]
            sh_broken = False
        if lows[pivot_idx] == min(win_l):
            last_sl = lows[pivot_idx]
            sl_broken = False

        if last_sh is not None and not sh_broken and closes[i] > last_sh:
            sh_broken = True
            kind = "CHoCH" if trend == -1 else "BoS"
            events.append(StructureEvent(index=i, kind=kind, direction="BULL", level=last_sh))
            trend = 1
        elif last_sl is not None and not sl_broken and closes[i] < last_sl:
            sl_broken = True
            kind = "CHoCH" if trend == 1 else "BoS"
            events.append(StructureEvent(index=i, kind=kind, direction="BEAR", level=last_sl))
            trend = -1

    return events
