"""Polygon on-chain collector for Polymarket OrderFilled and ConditionalTokens Split/Merge/Redeem logs.

Uses POLYGON_RPC_URL if set, otherwise rotates through public Polygon RPC endpoints (no API key needed).
"""
from __future__ import annotations

import json
import os
import time
import urllib.request
from collections import deque

DEFAULT_RPCS = (
    "https://polygon.drpc.org",
    "https://1rpc.io/matic",
    "https://polygon-bor-rpc.publicnode.com",
)

EXCHANGE_ADDRS = [
    "0xe3333700ca9d93003f00f0f71f8515005f6c00aa",
    "0x4bFb41d5B3570DeFd03C39a9A4D8dE6Bd8B8982E",
    "0xC5d563A36AE78145C45a50134d48A1215220f80a",
]
ORDER_FILLED_TOPICS = [
    "0xd543adfd945773f1a62f74f0ee55a5e3b9b1a28262980ba90b1a89f2ea84d8ee",
    "0xd0a08e8c493f9c94f29311604c9de1b4e8c8d4c06bd0c789af57f2d65bfec0f6",
]

CTF_ADDRS = [
    "0x006f54f7f9a22e0000cc2ab60031000000ae9fef",
    "0x4D97DCd97eC945f40cF65F87097ACe5EA0476045",
]
SPLIT_TOPIC = "0x2e6bb91f8cbcda0c93623c54d0403a43514fabc40084ec96b6d5379a74786298"
MERGE_TOPIC = "0x6f13ca62553fcc2bcd2372180a43949c1e4cebba603901ede2f4e14f36b282ca"
REDEEM_TOPIC = "0x2682012a4a4f1973119f1c9b90745d1bd91fa2bab387344f044cb3586864d18d"
LEG_TOPICS = {SPLIT_TOPIC: "SPLIT", MERGE_TOPIC: "MERGE", REDEEM_TOPIC: "REDEEM"}


def _words(hex_data: str) -> list[int]:
    raw = bytes.fromhex(hex_data[2:] if hex_data.startswith("0x") else hex_data)
    return [int.from_bytes(raw[i:i + 32], "big") for i in range(0, len(raw) - (len(raw) % 32), 32)]


def decode_order_filled(log: dict, rt: float) -> dict | None:
    topics = log.get("topics") or []
    if len(topics) < 4:
        return None
    w = _words(log.get("data") or "0x")
    if len(w) < 5:
        return None
    return {
        "rt": round(rt, 3),
        "block": int(log["blockNumber"], 16),
        "tx": (log.get("transactionHash") or "").lower(),
        "log_idx": int(log["logIndex"], 16),
        "order_hash": topics[1].lower(),
        "maker": "0x" + topics[2][-40:].lower(),
        "taker": "0x" + topics[3][-40:].lower(),
        "maker_asset": str(w[0]),
        "taker_asset": str(w[1]),
        "maker_amt": w[2],
        "taker_amt": w[3],
        "fee": w[4],
    }


def decode_ctf_leg(log: dict, rt: float) -> dict | None:
    topics = log.get("topics") or []
    if not topics:
        return None
    kind = LEG_TOPICS.get(topics[0].lower())
    if not kind or len(topics) < 2:
        return None
    w = _words(log.get("data") or "0x")
    wallet = "0x" + topics[1][-40:].lower()
    if kind in ("SPLIT", "MERGE"):
        if len(topics) < 4 or not w:
            return None
        cond = topics[3].lower()
        amount = w[-1]
    else:  # REDEEM: conditionId is word 0 (non-indexed) or topics[3] in some versions; payout is last word
        if len(w) < 2:
            return None
        cond = topics[3].lower() if len(topics) >= 4 else f"0x{w[0]:064x}"
        amount = w[-1]
    return {
        "rt": round(rt, 3),
        "block": int(log["blockNumber"], 16),
        "tx": (log.get("transactionHash") or "").lower(),
        "log_idx": int(log["logIndex"], 16),
        "kind": kind,
        "wallet": wallet,
        "cond": cond,
        "amount": amount,
    }


class ChainCollector:
    def __init__(self, rpcs: list[str] | None = None):
        env_rpc = os.environ.get("POLYGON_RPC_URL", "").strip()
        self.rpcs = [env_rpc] if env_rpc else list(rpcs or DEFAULT_RPCS)
        self.rpc_idx = 0
        self.last_block: int | None = None
        self.seen: deque[tuple[str, int]] = deque(maxlen=50_000)
        self.seen_set: set[tuple[str, int]] = set()

    def _rpc(self, method: str, params: list) -> object:
        last_err = None
        payload = json.dumps({"jsonrpc": "2.0", "method": method, "params": params, "id": 1}).encode()
        for off in range(len(self.rpcs)):
            url = self.rpcs[(self.rpc_idx + off) % len(self.rpcs)]
            try:
                req = urllib.request.Request(
                    url, data=payload,
                    headers={"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"},
                )
                with urllib.request.urlopen(req, timeout=15) as r:
                    body = json.loads(r.read().decode())
                if "error" in body and body["error"]:
                    raise RuntimeError(str(body["error"]))
                self.rpc_idx = (self.rpc_idx + off) % len(self.rpcs)
                return body["result"]
            except Exception as e:  # noqa: BLE001
                last_err = e
        raise RuntimeError(f"All Polygon RPCs failed: {last_err}")

    def _mark_seen(self, key: tuple[str, int]) -> bool:
        if key in self.seen_set:
            return False
        if len(self.seen) == self.seen.maxlen:
            old = self.seen.popleft()
            self.seen_set.discard(old)
        self.seen.append(key)
        self.seen_set.add(key)
        return True

    def poll(self, active_tokens: set[str], active_conditions: set[str]) -> tuple[list[dict], list[dict]]:
        tip = int(self._rpc("eth_blockNumber", []), 16)
        if self.last_block is None:
            self.last_block = max(0, tip - 10)
        if tip <= self.last_block:
            return [], []
        hi = min(tip, self.last_block + 50)
        lo = self.last_block + 1
        rt = time.time()

        fill_logs = self._rpc("eth_getLogs", [{
            "fromBlock": hex(lo), "toBlock": hex(hi),
            "address": EXCHANGE_ADDRS, "topics": [ORDER_FILLED_TOPICS],
        }]) or []
        leg_logs = self._rpc("eth_getLogs", [{
            "fromBlock": hex(lo), "toBlock": hex(hi),
            "address": CTF_ADDRS, "topics": [list(LEG_TOPICS.keys())],
        }]) or []

        fills, legs = [], []
        for l in fill_logs:
            row = decode_order_filled(l, rt)
            if not row:
                continue
            if active_tokens and row["maker_asset"] not in active_tokens and row["taker_asset"] not in active_tokens:
                continue
            if self._mark_seen((row["tx"], row["log_idx"])):
                fills.append(row)

        for l in leg_logs:
            row = decode_ctf_leg(l, rt)
            if not row:
                continue
            if active_conditions and row["cond"] not in active_conditions:
                continue
            if self._mark_seen((row["tx"], row["log_idx"])):
                legs.append(row)

        self.last_block = hi
        return fills, legs
