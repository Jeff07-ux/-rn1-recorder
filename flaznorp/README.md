# Flaznorp study recorder

Read-only market recorder used by `.github/workflows/record-flaznorp.yml`. It places no orders and needs no keys.
Output: releases `flaz-<YYYYMMDD>`, one tar per hour and run. Token numbers in the book files belong to one run and are
listed in that run's `assets.jsonl`. Remove this folder and the workflow to stop it for good.
