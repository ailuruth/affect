"""Checks 11-15: the Claude Code command-line tool, through the operator's own login, text only (D84).

Refuses until `claude_test_calls_m1` (Q34 item 1, M1 test calls only) is answered. Every call sends only short
scripted text written here (no audio, video, features, state or anything about him), with the pinned model and
effort (operator switches), the engine's isolation flags (no settings, hooks, tools or MCP servers), a fixed one-line
system prompt, and the auto-updater off. Sub-commands, 20 calls each:
  resume      a hand-written transcript (a session file with a code word) is resumed with --fork-session: accepted
              if the reply contains the code word, identical if the hand-written file is byte-identical afterwards
  thinking    calls at effort low: runs whose stream contains any thinking content
  latency     first-sentence latency p90 (spawn to the first sentence end in the streamed text)
  compaction  whether an auto-compaction switch exists (help text and settings) and is off (no call is made)
  tokens      tokens per call (the CLI's usage count) with a 4,000-token scripted transcript window
Run:
    uv run python -m tools.week0.claude_checks resume|thinking|latency|compaction|tokens
"""
from __future__ import annotations

import json
import os
import re
import secrets
import subprocess
import sys
import time
import uuid
from pathlib import Path

from engine.config import operator as op
from engine.config.innate import ENTRIES
from engine.omega.isolation import ENV_REMOVED
from tools.week0 import common, thresholds

SYSTEM = "Answer in one or two short plain sentences."
RUNS = thresholds.TH["claude_runs"]
SENTENCE_END = re.compile(r"[.!?](\s|$)")


def _base(sw) -> list:
    """The engine's isolation flags (engine/omega/isolation.py `command`), so the checks measure the calls the engine
    will make: without `--setting-sources ""` the operator's own hooks, plugins and CLAUDE.md files load into every
    call (measured on his Mac: about 6,100 input tokens instead of about 600)."""
    return [common.require_tool("claude", "install Claude Code and log in first"), "-p", "--setting-sources", "",
            "--tools", "", "--strict-mcp-config", "--mcp-config", json.dumps({"mcpServers": {}}),
            "--permission-mode", "default", "--model", sw["claude_model"], "--effort", sw["effort"],
            "--system-prompt", SYSTEM]


def _env() -> dict:
    """The engine's environment for its Claude processes (isolation.ENV_REMOVED dropped, auto-updater off, and
    non-essential traffic off as the operator chose, Q34 item 3)."""
    env = {k: v for k, v in os.environ.items() if k not in ENV_REMOVED}
    env["DISABLE_AUTOUPDATER"] = "1"
    if op.SWITCHES["nonessential_traffic_off"].value is True and op.SWITCHES["nonessential_traffic_off"].answered:
        env["CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC"] = "1"
    return env


WARM_S = 5.0     # the omega pool keeps forks spawned and idle on stdin (spec §1.8); a turn never pays the start-up


def stream_call(sw, prompt: str, cwd: Path, extra=(), warm: bool = False) -> dict:
    """One streamed call: first-sentence latency, text, thinking characters, usage. With `warm`, the process is started
    idle with stream-json input, as the pool's forks are, and the clock starts when the message is written after
    WARM_S (the spec §1.8 budget counts from the message reaching a warm fork); otherwise from the spawn."""
    cmd = _base(sw) + ["--output-format", "stream-json", "--verbose", "--include-partial-messages", *extra]
    if warm:
        cmd += ["--input-format", "stream-json"]
        pr = subprocess.Popen(cmd, cwd=cwd, env=_env(), stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                              stderr=subprocess.PIPE, text=True)
        time.sleep(WARM_S)
        t0 = time.perf_counter()
        pr.stdin.write(json.dumps({"type": "user", "message": {"role": "user",
                                                               "content": [{"type": "text", "text": prompt}]}}) + "\n")
        pr.stdin.close()
    else:
        t0 = time.perf_counter()
        pr = subprocess.Popen(cmd + [prompt], cwd=cwd, env=_env(), stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                              text=True)
    text, thinking, first, usage, rc_ok = "", 0, None, {}, False
    for line in pr.stdout:
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        if ev.get("type") == "stream_event":
            d = ev.get("event", {}).get("delta", {})
            if d.get("type") == "text_delta":
                text += d.get("text", "")
                if first is None and SENTENCE_END.search(text):
                    first = time.perf_counter() - t0
            elif d.get("type") == "thinking_delta":
                thinking += len(d.get("thinking", ""))
        elif ev.get("type") == "assistant":
            for b in ev.get("message", {}).get("content", []):
                if b.get("type") == "thinking":
                    thinking += len(b.get("thinking", ""))
        elif ev.get("type") == "result":
            usage = ev.get("usage", {})
            rc_ok = not ev.get("is_error", False)
            text = text or ev.get("result", "")
    pr.wait(timeout=120)
    if first is None and text:
        first = time.perf_counter() - t0
    return {"text": text, "first_s": first, "thinking_chars": thinking, "usage": usage, "ok": rc_ok and pr.returncode == 0}


def _workdir() -> Path:
    d = common.local_path("claude_cwd")
    d.mkdir(exist_ok=True)
    return d


def _project_dir(cwd: Path) -> Path:
    return Path.home() / ".claude" / "projects" / re.sub(r"[^A-Za-z0-9]", "-", str(cwd.resolve()))


def handwritten_session(cwd: Path, code: str) -> tuple:
    """A hand-written two-turn transcript in the CLI's session-file format; returns (session id, path)."""
    sid = str(uuid.uuid4())
    u1, a1 = str(uuid.uuid4()), str(uuid.uuid4())
    ts = time.strftime("%Y-%m-%dT%H:%M:%S.000Z", time.gmtime())
    base = {"sessionId": sid, "cwd": str(cwd.resolve()), "isSidechain": False, "userType": "external", "timestamp": ts}
    lines = [dict(base, type="user", uuid=u1, parentUuid=None,
                  message={"role": "user", "content": f"The code word for this test is {code}."}),
             dict(base, type="assistant", uuid=a1, parentUuid=u1,
                  message={"role": "assistant", "type": "message", "model": "scripted",
                           "content": [{"type": "text", "text": "Noted."}]})]
    d = _project_dir(cwd)
    d.mkdir(parents=True, exist_ok=True)
    path = d / f"{sid}.jsonl"
    path.write_text("".join(json.dumps(x, sort_keys=True) + "\n" for x in lines))
    return sid, path


def window_text(tokens: int) -> str:
    """A scripted transcript window that fills `tokens` tokens as the engine counts them (engine/omega/transcript.py
    `tokens`, INNATE token_estimate): the most text the engine sends at that window. The first version filled it at
    0.75 words per token, about 30 % more text than the engine can send (D110)."""
    from engine.omega.transcript import tokens as engine_tokens
    words = (common.ROOT / "tools" / "week0" / "reading.txt").read_text().split()
    head, tail = "Transcript so far:\n", "\n\nReply to the last line in one sentence."
    out, i = [], 0
    while engine_tokens(head + " ".join(out + [words[i % len(words)]]) + tail) <= tokens:
        out.append(words[i % len(words)])
        i += 1
    return head + " ".join(out) + tail


def compaction_switch(help_text: str, settings: dict) -> tuple:
    """(found, off): a settings key or an option that turns auto-compaction off."""
    for k in ("autoCompactEnabled", "autoCompact"):
        if k in settings:
            return True, settings[k] in (False, "off", "false")
    if re.search(r"DISABLE_AUTO_COMPACT|auto-?compact[^\n]*\b(off|disable|false)\b", help_text, re.I):
        return True, os.environ.get("DISABLE_AUTO_COMPACT") in ("1", "true")
    return False, False


def main(argv=None) -> int:
    p = common.parser(__doc__)
    p.add_argument("which", choices=("resume", "thinking", "latency", "compaction", "tokens"))
    p.add_argument("--window", type=int, default=None,
                   help="tokens: the window to measure (default the INNATE 4,000; the branch shortens it)")
    args = p.parse_args(argv)
    if args.which != "compaction":
        common.require_approval("claude_test_calls_m1")
    sw = common.require_approval("claude_model", "effort")
    cwd = _workdir()
    if args.which == "compaction":
        cli = common.require_tool("claude", "install Claude Code first")
        help_text = subprocess.run([cli, "--help"], capture_output=True, text=True, env=_env()).stdout
        settings = {}
        for f in (Path.home() / ".claude" / "settings.json", Path.home() / ".claude.json"):
            try:
                settings.update(json.loads(f.read_text()))
            except (OSError, ValueError):
                pass
        v = thresholds.claude_compaction(*compaction_switch(help_text, settings))
        return common.finish(v, args, load="-")
    if args.which == "resume":
        ok = 0
        for _ in range(RUNS):
            code = secrets.token_hex(3)
            sid, path = handwritten_session(cwd, code)
            before = path.read_bytes()
            r = stream_call(sw, "What is the code word? Reply with the word only.", cwd, ("--resume", sid, "--fork-session"))
            ok += bool(r["ok"] and code in r["text"] and path.read_bytes() == before)
            path.unlink(missing_ok=True)
        return common.finish(thresholds.claude_resume(ok, RUNS), args, load="-")
    if args.which in ("thinking", "latency"):
        rs = [stream_call(sw, f"Say one sentence about the number {i}.", cwd, ("--no-session-persistence",),
                          warm=args.which == "latency") for i in range(RUNS)]
        if args.which == "thinking":
            with_t = [r for r in rs if r["thinking_chars"] > 0]
            mean_tokens = round(sum(r["thinking_chars"] for r in rs) / 4.0 / len(rs), 1)   # ~4 characters per token
            return common.finish(thresholds.claude_thinking(len(with_t), len(rs), mean_tokens), args, load="-")
        firsts = [r["first_s"] for r in rs if r["first_s"] is not None]
        if len(firsts) < RUNS:
            raise common.Refused(f"only {len(firsts)} of {RUNS} calls returned text")
        return common.finish(thresholds.claude_latency(round(thresholds.percentile(firsts, 90), 3)), args, load="-",
                             note=f"warm fork: message written after {WARM_S:.0f} s idle, to the first sentence end")
    window = int(args.window or ENTRIES["context_window"].value["tokens_max"])
    rs = [stream_call(sw, window_text(window) + f" ({i})", cwd, ("--no-session-persistence",)) for i in range(RUNS)]
    counts = [sum(int(r["usage"].get(k, 0)) for k in ("input_tokens", "cache_creation_input_tokens",
                                                       "cache_read_input_tokens", "output_tokens")) for r in rs if r["usage"]]
    if len(counts) < RUNS:
        raise common.Refused(f"only {len(counts)} of {RUNS} calls reported usage")
    return common.finish(thresholds.claude_tokens(round(thresholds.percentile(counts, 90), 1), window), args, load="-",
                         note=f"window {window} tokens; p90 of {len(counts)} calls")


if __name__ == "__main__":
    sys.exit(main())
