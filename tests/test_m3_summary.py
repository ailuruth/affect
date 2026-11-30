from tools import m3_summary as S


def test_parse_steps_summaries_and_failures():
    log = ("== pipeline 2026-11-30T11:16:56Z: transfer complete True\n== engine.dyads.fit_text 2026-11-30T11:16:56Z\n"
           '{"utterances": 3}\n== resumed at x\n== engine.dyads.fit_lambda 2026-11-30T11:26:40Z\n'
           "FAILED engine.dyads.fit_lambda with exit 1\n")
    rows = S.parse(log)
    assert [r[0] for r in rows] == ["engine.dyads.fit_text", "engine.dyads.fit_lambda"]
    assert rows[0][2] == {"utterances": 3} and rows[1][2] is None and rows[1][3].startswith("FAILED")
