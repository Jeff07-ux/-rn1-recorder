# rn1-recorder

Read-only recorder for Polymarket sports order books. It places no orders and needs no keys.

It records:
- **Order books:** the CLOB websocket market channel, as compact parquet files.
- **Market metadata:** Gamma metadata for every recorded market.
- **One wallet's fills:** the public fills and merges of one wallet, from the Data API.

It runs on GitHub Actions:
- **Start a run:** Actions → record → Run workflow.
- **Run length:** each run records for `hours`, then starts the next run while `chain` is above 0.
- **Output:** recordings are uploaded as artifacts named `rec-<run id>-chain<n>`. They are kept for 30 days.

To run it locally:

```
pip install -r requirements.txt
python record.py --max-markets 200 --hours 1
```

## Downloading data during a run

Every 10 minutes, each finished hour is uploaded to the GitHub Release `rec-<YYYYMMDD>` as `rec_<YYYYMMDD>_<HH>_<run id>.tar`. The last hours are uploaded when the run ends. Downloads need no login:

```
https://github.com/Jeff07-ux/-rn1-recorder/releases/download/rec-<YYYYMMDD>/rec_<YYYYMMDD>_<HH>_<run id>.tar
```

## Paper trading: rewards bot

`.github/workflows/paper-rewards.yml` runs every hour at :25. It downloads the newly finished hours of the rewards recorder, replays them with a frozen quoting strategy (virtual orders only: calibrated queue fill model plus the official liquidity-reward formula), and commits `paper/ledger.csv`, `paper/markets.csv`, `paper/state.json` and `paper/SCORECARD.md`. No real orders are placed and no secrets are used.
