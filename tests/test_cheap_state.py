import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cheap_state as S


def test_pack_and_unpack_whole_lines(tmp_path):
    a = tmp_path / "a"; a.mkdir()
    (a / "state.json").write_text('{"x": 1}'); (a / "trades.jsonl").write_bytes(b'{"t": 1}\n{"t'); (a / "lock").write_text("")
    S.pack(a, tmp_path / "x.tar.gz"); S.unpack(tmp_path / "x.tar.gz", tmp_path / "b")
    assert sorted(f.name for f in (tmp_path / "b").iterdir()) == ["state.json", "trades.jsonl"]
    assert (tmp_path / "b/state.json").read_text() == '{"x": 1}' and (tmp_path / "b/trades.jsonl").read_bytes() == b'{"t": 1}\n'


def test_never_starts_from_zero_by_mistake(tmp_path, monkeypatch):
    monkeypatch.setattr(S, "copies", lambda tag: [])
    with pytest.raises(SystemExit):
        S.restore(tmp_path)
    monkeypatch.setattr(S, "copies", lambda tag: None)
    S.restore(tmp_path)


def test_first_save_creates_both_releases(tmp_path, monkeypatch):
    (tmp_path / "state.json").write_text("{}"); (tmp_path / "mids").mkdir(); (tmp_path / "mids/20261224.jsonl.gz").write_bytes(b"x"); calls = []
    monkeypatch.setattr(S, "copies", lambda tag: None); monkeypatch.setattr(S, "gh", lambda *a: calls.append(a[:3]))
    S.save(tmp_path)
    assert calls == [("release", "create", S.STATE), ("release", "create", S.PRICES), ("release", "upload", S.PRICES)]
