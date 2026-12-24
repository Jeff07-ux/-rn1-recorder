#!/usr/bin/env bash
# Runs the cheap-level paper bot until $STOP (epoch seconds), saves every 30 minutes and at the end. Called by paper-cheap.yml from the repository root.
set -uo pipefail
data="$RUNNER_TEMP/paper_cheap"
git config user.name "paper-bot"; git config user.email "paper-bot@users.noreply.github.com"
git pull -q --rebase || exit 1   # the run before this one may have saved after our checkout; without this every save ends in a conflict
python cheap_state.py restore "$data" || exit 1

save() {
  python cheap_state.py save "$data" || return 1
  python cheap_report.py "$data" || return 1
  mkdir -p paper_cheap
  for f in SCORECARD.md trades.jsonl signals.jsonl balance.csv; do [ -f "$data/$f" ] && cp "$data/$f" paper_cheap/; done
  git add paper_cheap
  git diff --cached --quiet && return 0
  git commit -q -m "paper-cheap: $(date -u +%Y-%m-%dT%H:%MZ)"
  for i in 1 2 3 4 5; do git pull -q --rebase && git push -q && return 0; sleep 7; done
  return 1
}

( # a crashed bot is started again; the saved files tell it where it was
  while left=$(( STOP - $(date -u +%s) )); [ "$left" -gt 60 ]; do
    timeout -k 60 $(( left + 300 )) python paper_cheap.py run --hours "$(awk "BEGIN{print $left/3600}")" --out "$data"
    sleep 20
  done
) & bot=$!
( sleep "${FIRST_SAVE:-300}"; while :; do save || echo "save failed, next try in 30 minutes"; sleep 1800; done ) & loop=$!
wait "$bot"
kill "$loop" 2>/dev/null; sleep 5
git rebase --abort 2>/dev/null
save
