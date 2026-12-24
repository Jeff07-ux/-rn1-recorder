"""Keeps the recorder running: restarts it after a crash and keeps the PC from idling to sleep meanwhile.

  start:  scripts/start_recorder.ps1        stop:  create data/recorded/STOP (scripts/stop_recorder.ps1)
"""
from __future__ import annotations

import ctypes
import os
import socket
import subprocess
import sys
import time

from common.config import ROOT, load


def main() -> None:
    lock = socket.socket()                     # one instance per machine; freed by the OS if we die
    try:
        lock.bind(("127.0.0.1", 47821))
    except OSError:
        sys.exit("recorder supervisor is already running")
    if os.name == "nt":
        ctypes.windll.kernel32.SetThreadExecutionState(0x80000000 | 0x00000001)   # until this process ends
    root = load().data / "recorded"
    root.mkdir(parents=True, exist_ok=True)
    stop = root / "STOP"
    stop.unlink(missing_ok=True)
    env = dict(os.environ, PYTHONPATH=str(ROOT / "src"), PYTHONUNBUFFERED="1", PYTHONUTF8="1")
    while not stop.exists():
        t = time.time()
        with (root / "recorder.log").open("a", encoding="utf8") as f:
            f.write(f"--- start {time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime())} UTC\n")
            f.flush()
            code = subprocess.call([sys.executable, "-m", "recorder.run"], cwd=ROOT, env=env, stdout=f, stderr=f,
                                   creationflags=getattr(subprocess, "ABOVE_NORMAL_PRIORITY_CLASS", 0))
            f.write(f"--- exit code {code}\n")
        time.sleep(1 if time.time() - t > 60 else 15)


if __name__ == "__main__":
    main()
