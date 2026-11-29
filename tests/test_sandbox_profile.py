"""The deny-network profile (engine/config/sandbox.sb, A16) on macOS: a public host cannot be reached, a name cannot
be resolved, loopback and unix sockets work. Skipped where sandbox-exec does not exist (CI on Linux). The public
host is reached first without the sandbox (the control); if that fails the test is skipped, not passed."""
import shutil
import socket
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / "engine" / "config" / "sandbox.sb"
SX = shutil.which("sandbox-exec")
pytestmark = pytest.mark.skipif(SX is None, reason="sandbox-exec is macOS only")

CONNECT = ("import socket,sys\ns=socket.socket(); s.settimeout(5)\n"
           "try:\n s.connect((sys.argv[1],int(sys.argv[2]))); print('CONNECTED')\nexcept OSError: print('BLOCKED')\n")


def _sandboxed(code, *args, **kw):
    return subprocess.run([SX, "-f", str(PROFILE), sys.executable, "-c", code, *args], capture_output=True, text=True,
                          timeout=30, **kw)


def test_public_host_blocked_with_a_working_control():
    try:
        ip = socket.gethostbyname("huggingface.co")
    except OSError:
        pytest.skip("no network on this machine")
    control = subprocess.run([sys.executable, "-c", CONNECT, ip, "443"], capture_output=True, text=True, timeout=30)
    if "CONNECTED" not in control.stdout:
        pytest.skip("the public host is unreachable without the sandbox too")
    assert _sandboxed(CONNECT, ip, "443").stdout.strip() == "BLOCKED"


def test_names_do_not_resolve_but_localhost_does():
    code = ("import socket\nfor h in ('example.com','localhost'):\n"
            " try: socket.getaddrinfo(h,443); print(h,'ok')\n except OSError: print(h,'no')\n")
    assert _sandboxed(code).stdout.split() == ["example.com", "no", "localhost", "ok"]


def test_loopback_server_and_client_both_sandboxed():
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        port = probe.getsockname()[1]
    server = subprocess.Popen([SX, "-f", str(PROFILE), sys.executable, "-c",
                               "import socket,sys\ns=socket.socket();s.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)\n"
                               f"s.bind(('127.0.0.1',{port}));s.listen(1);c,_=s.accept();print(c.recv(8).decode())"],
                              stdout=subprocess.PIPE, text=True)
    time.sleep(0.8)
    assert _sandboxed(CONNECT, "127.0.0.1", str(port)).stdout.strip() == "CONNECTED"
    server.wait(timeout=10)
    with tempfile.TemporaryDirectory(dir="/tmp") as d:     # AF_UNIX paths are limited to 104 bytes on macOS
        sock = Path(d) / "s.sock"
        code = f"import socket\ns=socket.socket(socket.AF_UNIX);s.bind({str(sock)!r});s.listen(1);print('ok')"
        assert _sandboxed(code).stdout.strip() == "ok"
