"""The engine end of the MiniCPM-o hidden-state bridge, against a stand-in runtime that speaks the same frames."""
import socket
import struct
import time

import numpy as np
import pytest

from engine.interaction import omni_bridge as B


def test_frames_round_trip_and_validate():
    h = np.arange(8, dtype=np.float32)
    msg = B.encode_hidden(5, h)
    magic, n_past, n = B.H_HEAD.unpack(msg[:B.H_HEAD.size])
    assert (magic, n_past, n) == (b"AFH1", 5, 8) and np.allclose(np.frombuffer(msg[B.H_HEAD.size:], "<f4"), h)
    with pytest.raises(ValueError):
        B.encode_cvec(10, 12, np.zeros((2, 4)))
    assert B.encode_cvec(3, 4, None, 4096)[-4:] == struct.pack("<I", 0)


def test_bridge_reads_hidden_states_and_writes_a_vector():
    import os
    import tempfile
    d = tempfile.mkdtemp(prefix="afb")                 # macOS caps Unix socket paths at 104 bytes; tmp_path is longer
    path = os.path.join(d, "b.sock")
    br = B.OmniBridge(path)
    rt = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    rt.connect(path)
    for k in range(3):
        rt.sendall(B.encode_hidden(100 + k, np.full(16, k, np.float32)))
    t0 = time.time()
    while br.frames < 3 and time.time() - t0 < 5:
        time.sleep(0.01)
    n_past, h = br.latest()
    assert n_past == 102 and np.allclose(h, 2.0)
    v = np.ones((2, 16), np.float32)
    assert br.write(10, 11, v)
    head = rt.recv(B.C_HEAD.size)
    magic, a, b, n_embd, n_layers = B.C_HEAD.unpack(head)
    data = b""
    while len(data) < 4 * n_embd * n_layers:
        data += rt.recv(4 * n_embd * n_layers - len(data))
    assert (magic, a, b, n_embd, n_layers) == (b"AFC1", 10, 11, 16, 2) and np.allclose(np.frombuffer(data, "<f4"), 1)
    rt.close()
    br.close()
    os.rmdir(d)
