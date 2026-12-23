# rustbot

Paper-only Polymarket bot in Rust. Strategy 1: buy near-certain outcomes (90c to 99.5c) and hold to the result.
There is no wallet, no key and no code that can send an order.

## Commands (Git Bash)

    . /d/test/_runtimes/rust/env.sh
    export CARGO_TARGET_DIR=D:/test/_runtimes/rust/target-rustbot CARGO_INCREMENTAL=0
    cargo test --release
    cargo run --release -- markets 40     # list closed markets of the last 40 days
    cargo run --release -- trades 3000    # real trades, random sample, at most 3000 markets per category (resumes)
    cargo run --release -- report         # data/REPORT.md
    cargo run --release -- live 168       # live paper test for 168 hours (resumes)
    cargo run --release -- live-report    # data/LIVE_REPORT.md

## Rules

- Past data, taker: a real trade shows the price. The bot pays the price of the next real trade at least 5 seconds
  later, plus the taker fee. No later trade within 10 minutes means no fill.
- Past data, maker: bid 1c under the seen price for one hour. Filled only when a trade goes through the bid.
- Live: when an ask is in a price band and the best bid is within 4c, wait 5 seconds, read the book again and pay
  the asks that are really there ($25 a buy, 5 shares minimum).
- One buy per market, time window and price band. A market with an unclear payout is left out.
- The first 60% of the period (by scheduled end) picks the groups. The last 40% is the exam.
- 95% ranges resample whole events. Crypto markets that end at the same time count as one event.

## Known limits

- A past trade proves the price existed, not that more shares were left for us.
- Very busy markets are read back 12,000 trades only; earlier windows of those markets are skipped.
- The live test needs this PC on and online. Buys and results are saved, so it can be started again.

## Real-world check (src/check.rs)

- `cargo run --release -- checks` runs it at every past decision moment (data/checks.jsonl), `report` compares yes and no.
- Crypto: Binance price and recent volatility against the market's level or opening price. Weather: airport reports of the
  day so far, and how much the high or low still moved after the same local hour last winter. Past reports count as public
  9 minutes after the observation.
- `stations.csv` holds winter UTC offsets. Rebuild it before clocks change in March 2027.
- Verdict 2026-12-23: as a filter it did not improve the exam result. The live test records it but does not use it.

## Fast crypto Up or Down test (src/fast.rs)

- `cargo run --release -- fast 168` runs it, `fast-report` scores it (data/FAST_REPORT.md).
- Asks are read twice per second by request. The websocket stream was measured at 1.3 MB/s and is not used.
- Every signal gets a separate paper buy after 0, 1, 2 and 5 seconds. Judged group, fixed before any result: 90-97c, last
  hour, 1 second.
- These markets settle on Chainlink's 60-second average. The live Chainlink feed needs a key, so the check uses Binance.
  On 450 finished markets both gave the same winner in 98.9%; every disagreement was a move under 0.02%.

## On GitHub (since 2026-12-23)

- `.github/workflows/rustbot.yml` runs both bots until 2026-12-30 15:27 UTC, in runs of about 5.4 hours. `watchdog.yml` restarts a broken chain.
- The data files live in the release `rustbot-state` (newest 4 copies, saved every 30 minutes). `seed/` is the copy taken from the PC at `seed/CUTOVER`.
- `rustbot_results/ALL_*` counts every buy, `GITHUB_ONLY_*` only the buys made after the move. GitHub's servers have another network delay than the PC.
- Expect a gap of a few minutes between runs.
