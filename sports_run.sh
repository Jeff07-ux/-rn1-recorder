#!/usr/bin/env bash
# Runs the Oracle3 sports constraint scan (paper only) until $STOP (epoch seconds), saves every 30 minutes and at the end. Called by paper-sports.yml from the repository root.
set -uo pipefail
data="$RUNNER_TEMP/paper_sports"
mkdir -p "$data" paper_sports
git config user.name "paper-bot"; git config user.email "paper-bot@users.noreply.github.com"
git pull -q --rebase || exit 1                               # the run before this one may have saved after our checkout
cp paper_sports/* "$data/" 2>/dev/null || true

save() {
  python - "$data" <<'EOF' || return 1                      # copy only whole lines and whole files: the scan may be writing
import json, pathlib, sys
for f in pathlib.Path(sys.argv[1]).iterdir():
    t = f.read_text(encoding='utf8')
    if f.suffix == '.jsonl': t = t[:t.rfind('\n') + 1]
    elif f.suffix == '.json': json.loads(t)
    elif f.suffix != '.md' or not t: continue
    pathlib.Path('paper_sports', f.name).write_text(t, encoding='utf8')
EOF
  git add paper_sports
  git diff --cached --quiet && return 0
  git commit -q -m "paper-sports: $(date -u +%Y-%m-%dT%H:%MZ)"
  for i in 1 2 3 4 5; do git pull -q --rebase && git push -q && return 0; sleep 7; done
  return 1
}

( # a crashed bot is started again; the saved files tell it where it was
  while left=$(( STOP - $(date -u +%s) )); [ "$left" -gt 60 ]; do
    timeout -k 60 $(( left + 300 )) python oracle3_sports/scan.py watch --until "$STOP" --out "$data"
    sleep 20
  done
) & bot=$!
( sleep "${FIRST_SAVE:-420}"; while :; do save || echo "save failed, next try in 30 minutes"; sleep 1800; done ) & loop=$!
wait "$bot"
kill "$loop" 2>/dev/null; sleep 5
git rebase --abort 2>/dev/null
save
