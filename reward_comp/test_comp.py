"""Tests of the reward competition recorder. No network."""
import gzip
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
import comp

T = 1798214400 + 15 * 60          # 2026-12-25 16:15:00 UTC


def market(cid="0xA", rate=10.0, number=1.5, start="2026-12-01", end="2500-12-31"):
    return {"condition_id": cid, "market_competitiveness": number, "rewards_max_spread": 3.5, "rewards_min_size": 50,
            "tokens": [{"token_id": "11", "outcome": "Yes", "price": 0.4}, {"token_id": "22", "outcome": "No", "price": 0.6}],
            "rewards_config": [{"rate_per_day": rate, "start_date": start, "end_date": end}], "question": "Q?"}


def test_row_keeps_what_the_reward_share_needs():
    assert comp.rows([market()], T) == [["0xa", "11", 1.5, 10.0, 50.0, 3.5]]


def test_a_pool_that_is_not_active_today_counts_zero_and_is_left_out():
    assert comp.rows([market(end="2026-12-24"), market(start="2026-12-26")], T) == []


def test_a_missing_number_stays_missing_and_does_not_become_zero():
    m = market()
    del m["market_competitiveness"]
    assert comp.rows([m], T)[0][2] is None


def test_snapshot_reads_pages_until_the_pools_end_and_keeps_each_market_once():
    pages = {None: {"data": [market("0xA"), market("0xB")], "next_cursor": "p2"},
             "p2": {"data": [market("0xB"), market("0xC", rate=0)], "next_cursor": "p3"},
             "p3": {"data": [market("0xD", rate=0)], "next_cursor": "p4"}}   # p4 does not exist: it must not be read
    assert [r[0] for r in comp.snapshot(lambda cur: pages[cur], T)] == ["0xa", "0xb"]


def test_a_failed_page_gives_no_partial_snapshot():
    def get(cur):
        if cur:
            raise OSError("down")
        return {"data": [market()], "next_cursor": "p2"}
    with pytest.raises(OSError):
        comp.snapshot(get, T)


def test_file_name_fits_the_hourly_uploader(tmp_path):
    f = comp.save([["0xa", "11", 1.5, 10.0, 50.0, 3.5]], T, tmp_path)
    assert f == tmp_path / "20261225" / "16_1500_comp.json.gz"
    d = json.loads(gzip.decompress(f.read_bytes()))
    assert d["t"] == T and d["rows"][0][2] == 1.5 and d["cols"][2] == "competitiveness"
    assert [p.name for p in tmp_path.glob("*/*")] == [f.name]      # no temporary file is left


def test_next_time_is_the_next_quarter_hour():
    assert comp.next_quarter(T) == T + 900 and comp.next_quarter(T + 1) == T + 900 and comp.next_quarter(T + 899.9) == T + 900
