"""Plumbing between the engine and MiniCPM-o's language model (Qwen3-8B) during streaming (D155 point 2, D158):
**read** its hidden state after each decode step, and **write** a per-layer vector into its residual stream before the
next (llama.cpp's control vectors, `llama_set_adapter_cvec`). This carries no coupling content: what is written, and
when, is the research/mechanism/ design. Never prompt text (D155): the bridge moves only float vectors.

Transport: a Unix-domain socket the engine listens on (local only); the patched omni runtime connects to it when
AFFECT_BRIDGE names its path (engine/interaction/omni_bridge.patch). Frames, little-endian:
  runtime -> engine  b"AFH1", uint32 n_past, uint32 n_embd, float32[n_embd]          the last token's hidden state
  engine -> runtime  b"AFC1", int32 il_start, int32 il_end, uint32 n_embd, uint32 n_layers, float32[n_embd * n_layers]
                     (n_layers = 0 clears the vector; the runtime applies the latest frame before its next decode)
"""
from __future__ import annotations

import os
import socket
import struct
import threading

import numpy as np

H_MAGIC, C_MAGIC = b"AFH1", b"AFC1"
H_HEAD, C_HEAD = struct.Struct("<4sII"), struct.Struct("<4siiII")


def encode_hidden(n_past: int, h) -> bytes:
    h = np.asarray(h, dtype="<f4").ravel()
    return H_HEAD.pack(H_MAGIC, n_past, h.size) + h.tobytes()


def encode_cvec(il_start: int, il_end: int, vectors=None, n_embd: int = 0) -> bytes:
    """vectors: [n_layers, n_embd] for layers il_start..il_end (inclusive), or None to clear."""
    if vectors is None:
        return C_HEAD.pack(C_MAGIC, il_start, il_end, n_embd, 0)
    v = np.asarray(vectors, dtype="<f4")
    if v.ndim != 2 or v.shape[0] != il_end - il_start + 1:
        raise ValueError("one vector per layer from il_start to il_end inclusive")
    return C_HEAD.pack(C_MAGIC, il_start, il_end, v.shape[1], v.shape[0]) + v.tobytes()


def _recv_exact(conn, n: int) -> bytes:
    buf = b""
    while len(buf) < n:
        chunk = conn.recv(n - len(buf))
        if not chunk:
            raise ConnectionError("bridge closed")
        buf += chunk
    return buf


class OmniBridge:
    """The engine's end. `latest()` is the last hidden state and its position; `write(il_start, il_end, vectors)`
    sends a control vector (None clears it). One runtime connection at a time."""

    def __init__(self, path: str):
        self.path = path
        if os.path.exists(path):
            os.unlink(path)
        self.srv = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        self.srv.bind(path)
        os.chmod(path, 0o600)                              # this user only
        self.srv.listen(1)
        self.conn = None
        self.lock = threading.Lock()
        self._latest = None
        self.frames = 0
        self._stop = threading.Event()
        self.thread = threading.Thread(target=self._serve, daemon=True)
        self.thread.start()

    def _serve(self) -> None:
        while not self._stop.is_set():
            try:
                conn, _ = self.srv.accept()
            except OSError:
                return
            with self.lock:
                self.conn = conn
            try:
                while True:
                    magic, n_past, n_embd = H_HEAD.unpack(_recv_exact(conn, H_HEAD.size))
                    if magic != H_MAGIC:
                        raise ConnectionError(f"bad frame {magic!r}")
                    h = np.frombuffer(_recv_exact(conn, 4 * n_embd), dtype="<f4").copy()
                    with self.lock:
                        self._latest = (n_past, h)
                        self.frames += 1
            except (ConnectionError, OSError):
                with self.lock:
                    self.conn = None
                conn.close()

    def latest(self):
        with self.lock:
            return self._latest

    def write(self, il_start: int, il_end: int, vectors=None, n_embd: int = 0) -> bool:
        msg = encode_cvec(il_start, il_end, vectors, n_embd)
        with self.lock:
            if self.conn is None:
                return False
            self.conn.sendall(msg)
            return True

    def close(self) -> None:
        self._stop.set()
        try:
            self.srv.close()
        finally:
            if os.path.exists(self.path):
                os.unlink(self.path)
