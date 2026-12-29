#!/bin/bash
# saves the result files on the branch rewards-judge-results
cd "$RESULTS_DIR" && git add -A && git diff --cached --quiet && exit 0
git commit -q -m "$1"
for i in 1 2 3 4 5; do git pull -q --rebase origin rewards-judge-results && git push -q origin HEAD:rewards-judge-results && exit 0; sleep 5; done
exit 1
