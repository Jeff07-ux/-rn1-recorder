"""Typed configuration from config/default.toml."""
from __future__ import annotations

import os
import tomllib
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


@dataclass(frozen=True)
class Recorder:
    tags: tuple[str, ...]
    lookback_h: float
    horizon_h: float
    refresh_s: float
    shard_tokens: int
    feeds_per_shard: int
    part_s: float
    fills_poll_s: float
    rest_check_s: float
    kalshi_poll_s: float
    espn_poll_s: float


@dataclass(frozen=True)
class Config:
    wallet: str
    history_start: int
    data: Path
    min_free_gb: float
    recorder: Recorder
    live: bool


def load(path: Path = ROOT / "config" / "default.toml") -> Config:
    c = tomllib.loads(path.read_text(encoding="utf8"))
    r = dict(c["recorder"], tags=tuple(c["recorder"]["tags"]))
    return Config(c["target"]["wallet"], c["target"]["history_start"], ROOT / c["storage"]["root"],
                  c["storage"]["min_free_gb"], Recorder(**r), c["live"]["enabled"])


def background() -> None:
    """Call first in every heavy job: the live recorder shares this computer and its timestamps suffer when it waits."""
    if os.name == "nt":
        import ctypes
        k = ctypes.windll.kernel32
        k.GetCurrentProcess.restype = ctypes.c_void_p
        k.SetPriorityClass(ctypes.c_void_p(k.GetCurrentProcess()), 0x4000)       # below normal
    else:
        os.nice(10)
