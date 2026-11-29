"""The own-display mask actually in force (S46).

The innate entry `own_display_mask` keeps the definition (BL, LT, LPR, NW, DIM held at zero; LS and CHR only with
the agent's own a_d) so the operator can turn it back on. Whether it applies is the operator's switch
`own_display_mask` (Q31, Q38). Answers of 2026-11-29 (D108): Q31 reversed and Q38 lifted on all five, so the mask
is empty and the agent may learn displays on these channels of its own like any other. Copying them from him
stays impossible: the zero copy ceilings (engine/config/channels.py ZERO_CEILING) and the safety net are untouched.
"""
from __future__ import annotations

from engine.config.innate import ENTRIES
from engine.config.operator import require

EMPTY = {"zero": [], "own_rise_only": []}


def own_display_mask() -> dict:
    """The mask in force: the innate definition when the switch is on, else no masked channel."""
    on = require("own_display_mask")["own_display_mask"]
    return ENTRIES["own_display_mask"].value if on else EMPTY
