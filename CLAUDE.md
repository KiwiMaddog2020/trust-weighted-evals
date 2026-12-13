# trust-weighted-evals

## What this is

A small review loop where work from one AI is scored by others, and a combiner
weighs each reviewer's vote by earned trust. Companion to the published write-up
in docs/. An extract of one operator's system, not enterprise infrastructure.

## Build, test, run

- `bash bin/check.sh` runs everything (set `PYTHON=/path/to/python` if needed).
- `python3 -m pytest tests -q` expects 102 passed.
- `bash hooks/test-pre-commit.sh` expects "27 passed, 0 failed".

## Layout

- adjudicator/: trust-weighted adjudicator, policy JSON, weight applier.
- pipeline/: N-rater state and report scripts (bin/) and prompt templates.
- protocol/: SKILL.md and LOOP_CONTRACT.md.
- hooks/: privacy pre-commit hook and its test harness.
- tests/: pytest suite.
- docs/: GitHub Pages source for the write-up (the only published folder).
- bin/: local check script.

## House rules

- All work lands on the session branch, one commit per phase. No pull request unless asked. Never force-push or rewrite history.
- No GitHub Actions or other CI automation. Use the local check script.
- User-facing text has no em-dashes and keeps a PG-clean tone.
- Never skip or disable a test to get a pass.
- Published results, run data and pre-registrations are a research record and are never overwritten. New runs go in new folders.

## Invariants

- protocol/, pipeline/templates/ and hooks/ are the product, and tests assert on
  their text. Edits there need the matching test run.
- Four source tests are intentionally absent (README "What This Is Not"). Do not
  re-add them.
- adjudicator/trio_weight_apply.py is the sole writer of trust weights.
- Never edit a test or the privacy hook to make a check pass.
