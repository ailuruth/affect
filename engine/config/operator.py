"""Operator switches (spec §7.3). Each switch tied to an open question carries `answered`. A switch whose question
is unanswered is not used: code paths that depend on it refuse to run (`require`) and say which answer is missing.
Defaults are the recommendations the code is written for; they take effect only when the operator answers.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Switch:
    value: object
    question: str
    answered: bool
    before_answer: str
    usable_before_answer: bool = False   # the spec builds on the recommendation until answered (Q30-Q33, Q2, Q34.10)


SWITCHES = {
    # Q30 answered (D95): head pose, gaze and voice features (pitch, loudness, timing as numbers) added, on his Mac
    # only, no labels. Exact Seamless file names for head and gaze are verified on the M3 pilot; voice features are
    # computed from the audio on the Mac file by file and the audio is discarded (only the numbers are kept).
    "dyad_streams": Switch(frozenset({"FAUValue", "is_valid", "transcript", "head_pose", "gaze", "voice_features"}),
                           "Q30", True, "D70 as it stands (the current approval)", True),
    # Q31 reversed and Q38 answered 2026-11-29 (D108): no own-display mask; the agent may learn its own displays
    # on BL, LT, LPR, NW, DIM, LS and CHR like any other channel. (The copy ceilings and the safety net that kept
    # copying them impossible are no longer requirements: D171.) True turns the S46 mask back on.
    "own_display_mask": Switch(False, "Q31 reversed; Q38 (2026-11-29)", True, "built as recommended", True),
    "own_rise_brow": Switch(True, "Q33", True, "built as recommended", True),
    "restore_lost_behaviours": Switch((), "Q32", True, "none", True),
    # Q36 (answer of 2026-11-28): pin an exact model. The exact id is not known before the first call; the first id
    # the CLI reports is recorded and any other id silences the agent (D102, D103). At the week-0 test calls the
    # operator sets this to that exact id (research/build/handoff.md). Pinned 2026-11-29 from the first week-0 test
    # call on his Mac: the CLI (Claude Code 2.1.332) reported claude-haiku-5-5 for `--model haiku` (D109).
    "claude_model": Switch("claude-haiku-5-5", "D84; Q36 (pinned at week 0, D109)", True, "as listed"),
    "effort": Switch("low", "D84", True, "as listed"),
    "pool_size": Switch(3, "D84", True, "as listed"),
    "send_text_to_anthropic": Switch(True, "Q34 item 1", True, "Claude route off"),
    "send_snippets": Switch(True, "Q34 item 1", True, "Claude route off"),
    "claude_test_calls_m1": Switch(True, "Q34 item 1 (M1 test calls only)", True, "no Claude test call"),
    # Q34 item 2: "accept, with a daily cap"; set at the expected regular use, the operator can change the number.
    "claude_daily_cap": Switch(450, "Q34 item 2", True, "Claude route off (he sets the value)"),
    "nonessential_traffic_off": Switch(True, "Q34 item 3", True, "Claude route off"),
    "downloads_approved": Switch({"models": True, "seamless": True}, "Q34 item 4", True, "no download"),
    "dyad_fit_enabled": Switch(True, "Q34 item 4", True, "no fit"),
    "conversation_language": Switch("en", "Q34 item 5", True, "no live session"),
    "feature_retention_days": Switch(30, "Q34 item 6", True, "no live session"),
    "keep_slot_snippets": Switch(True, "Q34 item 6", True, "no live session"),
    "account_training_use_checked": Switch("the operator checks his account setting himself (answer of 2026-11-28)",
                                           "Q34 item 7", True, "Claude route off"),
    "overage_confirmed_off": Switch(True, "Q34 item 8", True, "Claude route off"),
    # M1 branch (D110): at the 4,000-token window the CLI counted 4,793 tokens per call (p90), over the 4,500 line;
    # at 3,200 it counted 3,769, under the branch's 4,000. The CLI adds about 800 tokens of its own to every call.
    "context_tokens_max": Switch(3200, "Q34 item 9; M1 tokens branch (D110)", True, "Claude route off"),
    # SHA-256 of engine/omega/instruction.txt and the three fork lines, as he read and approved them (spec §6 M6 Ask;
    # engine/omega/lines.py `text_digest`). Any change to that text needs his approval again.
    # Q36 answered A (2026-11-28): the text is kept as it is, with no situation-specific bans.
    "claude_text_approved": Switch("92d88de4df4f2042679e05576efc8a4e3cc585f0f99c158ee48d8cd349e1d1f2",
                                   "Q36 (constant instruction and fork lines)", True, "Claude route off"),
    # Q35 answered (2026-11-28): the scaled safety net, revision 2, with the ledger's one-minute evidence floor.
    # D171 (operator, 2026-12-01): preventing copying is not a goal; the net is off. The other modes stay selectable
    # for the history's tests until the net's code is removed.
    "safety_net": Switch("off", "D171 (was Q35)", True, "current ledger only"),
    # Q4 answered I0 (2026-11-28): no hand-written limits on speaking first; it comes from what the agent learns.
    "speak_first_limits": Switch(None, "Q4", True, "none"),
    # Q37 answered U0 (2026-11-28): a weekly usage report for the operator only; the engine never reads it.
    "usage_report": Switch("weekly_operator_only", "Q37", True, "none"),
    # M8 Ask: when nightly replay may run (local hours of the window, and how long the Mac must have been idle).
    "nightly_schedule": Switch({"start_hour": 2, "end_hour": 6, "idle_min_s": 1800.0}, "M8 Ask (nightly schedule)",
                               False, "no nightly replay"),
    "hub_offline_after_download": Switch(True, "Q34 item 10", True, "always on at runtime", True),
    # Q1 answered 2026-11-30 (D116): Kokoro, voice af_bella, through the WORLD re-rendering step.
    "tts_engine": Switch("kokoro", "Q1", True, "speech off"),
    "voice": Switch("af_bella", "Q1", True, "speech off"),
    "face_look": Switch("neutral_placeholder", "Q2", False, "placeholder", True),
}


class Unanswered(RuntimeError):
    pass


def require(*names: str, switches: dict | None = None) -> dict:
    """Values of the named switches, or Unanswered naming every missing answer. `switches` defaults to SWITCHES
    (tests pass an answered copy; the live engine always reads SWITCHES)."""
    sw = SWITCHES if switches is None else switches
    missing = [f"{n} ({sw[n].question}: {sw[n].before_answer})" for n in names
               if not (sw[n].answered or sw[n].usable_before_answer)]
    if missing:
        raise Unanswered("waiting for the operator: " + "; ".join(missing))
    return {n: sw[n].value for n in names}
