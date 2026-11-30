from tools import omni_measure as M


def test_parse_sse_and_kinds():
    lines = ['data: {"type": "response.output.delta", "kind": "listen"}', ": keep-alive", "",
             'data: {"type": "response.output.delta", "kind": "audio", "audio": "AAAA"}', "data: [DONE]",
             'data: {"type": "response.done", "full_text": "hi"}', "data: not json"]
    evs = M.parse_sse(lines)
    assert [M.kind_of(e) for e in evs] == ["listen", "audio", "done"]
