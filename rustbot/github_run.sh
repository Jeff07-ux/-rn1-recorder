#!/usr/bin/env bash
# Runs both paper bots until $STOP (epoch seconds), saves every 30 minutes and at the end. Called by rustbot.yml from the repository root.
set -uo pipefail
root=$PWD; export RUSTBOT_EXE="$root/rustbot/target/release/rustbot" RUSTBOT_DATA="$RUNNER_TEMP/rustbot"
git config user.name "paper-bot"; git config user.email "paper-bot@users.noreply.github.com"
git pull -q --rebase || exit 1   # the run before this one may have saved after our checkout; without this every save ends in a conflict
python rustbot/state.py restore "$RUSTBOT_DATA" || exit 1

bot() { # a crashed bot is started again; the saved files tell it where it was
  cd "$root/rustbot" || return 1   # stations.csv is read from here
  while left=$(( STOP - $(date -u +%s) )); [ "$left" -gt 60 ]; do
    timeout -k 60 $(( left + 600 )) "$RUSTBOT_EXE" "$1" "$(awk "BEGIN{print $left/3600}")" 2>&1 | sed -u "s/^/$1: /"
    sleep 20
  done
}
save() {
  python rustbot/state.py save "$RUSTBOT_DATA" || return 1
  python rustbot/state.py reports "$RUSTBOT_DATA" || return 1
  git add rustbot_results
  git diff --cached --quiet && return 0
  git commit -q -m "rustbot: $(date -u +%Y-%m-%dT%H:%MZ)"
  for i in 1 2 3 4 5; do git pull -q --rebase && git push -q && return 0; sleep 7; done
  return 1
}

if [ $(( STOP - $(date -u +%s) )) -le 60 ]; then   # test over: only fetch the last results
  ( cd rustbot && "$RUSTBOT_EXE" live 0 && "$RUSTBOT_EXE" fast 0 ); save; exit $?
fi
bot live & a=$!
bot fast & b=$!
( sleep "${FIRST_SAVE:-300}"; while :; do save || echo "save failed, next try in 30 minutes"; sleep 1800; done ) & loop=$!
wait "$a" "$b"
kill "$loop" 2>/dev/null; sleep 5
git rebase --abort 2>/dev/null
save
