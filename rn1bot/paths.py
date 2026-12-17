"""Filesystem layout. Everything is relative to the project root unless overridden by env."""
from __future__ import annotations

import os
from pathlib import Path

ROOT = Path(os.getenv("RN1_ROOT", Path(__file__).resolve().parent.parent))
DATA = ROOT / "data"
RAW = DATA / "raw"
STATE = DATA / "state"
PRICE_HISTORY = DATA / "price_history"
REPORTS = ROOT / "reports"
CHARTS = REPORTS / "charts"

# Previously collected v2 wallet feeds (cursor-paginated, raw pages archived) from the
# research project next door. Imported with provenance; never modified.
SOURCE_PROCESSED = Path(os.getenv("RN1_SOURCE_PROCESSED", r"D:\test\rn1_clone\data\processed"))

for _p in (DATA, RAW, STATE, PRICE_HISTORY, REPORTS, CHARTS):
    _p.mkdir(parents=True, exist_ok=True)

TARGET_WALLET = "0x2005d16a84ceefa912d4e380cd32e7ff827875ea"
