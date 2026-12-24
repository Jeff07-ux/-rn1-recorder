#!/usr/bin/env bash
# Runs the range-set paper bot until $STOP (epoch seconds), saves every 30 minutes and at the end. Called by paper-sets.yml from the repository root.
set -uo pipefail
data="$RUNNER_TEMP/paper_sets"
mkdir -p "$data" paper_sets
git config user.name "paper-bot"; git config user.email "paper-bot@users.noreply.github.com"
git pull -q --rebase || exit 1                               # the run before this one may have saved after our checkout
for f in state.json log.csv balance.csv replay.json; do [ -f "paper_sets/$f" ] && cp "paper_sets/$f" "$data/"; done

save() {
  python sets_report.py "$data" || echo "report failed"
  for i in 1 2 3; do                                          # the bot writes state.json last: take a copy in which log and state belong together
    a=$(md5sum "$data/state.json" 2>/dev/null)
    for f in log.csv balance.csv replay.json SCORECARD.md state.json; do [ -f "$data/$f" ] && cp "$data/$f" paper_sets/; done
    [ "$a" = "$(md5sum "$data/state.json" 2>/dev/null)" ] && break
    sleep 5
  done
  git add paper_sets
  git diff --cached --quiet && return 0
  git commit -q -m "paper-sets: $(date -u +%Y-%m-%dT%H:%MZ)"
  for i in 1 2 3 4 5; do git pull -q --rebase && git push -q && return 0; sleep 7; done
  return 1
}

( # a crashed bot is started again; the saved files tell it where it was
  while left=$(( STOP - $(date -u +%s) )); [ "$left" -gt 60 ]; do
    timeout -k 60 $(( left + 300 )) python paper_sets.py run --hours "$(awk "BEGIN{print $left/3600}")" --out "$data"
    sleep 20
  done
) & bot=$!
( sleep "${FIRST_SAVE:-300}"; while :; do save || echo "save failed, next try in 30 minutes"; sleep 1800; done ) & loop=$!
wait "$bot"
kill "$loop" 2>/dev/null; sleep 5
git rebase --abort 2>/dev/null
save
