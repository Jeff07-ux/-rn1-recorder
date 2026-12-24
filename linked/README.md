# Linked markets, read-only recorder

Finds pairs of open Polymarket markets in different events where one result forces another, and records the order books of both for 7 days
(until 2026-12-31 14:08 UTC). Places no orders, uses no account and no secrets. Rules, written before the first look: `gaps/B2_linked_rules.md`.

- Books: releases `rwl-YYYYMMDD`, one `c_<time>_<run>.tar.gz` per recording cycle.
- Gaps of each run: `gaps_<run>.parquet` in the same releases. One result out of all runs: `python -m gaps.b2_report merge gaps_*.parquet`
