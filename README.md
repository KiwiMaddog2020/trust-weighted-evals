# Trust Weighted Evals

When AI agents write code on their own, something has to decide whether the work is any good, and letting the AI grade itself does not count. This is the public companion to the write-up ["An evaluation framework you can trust"](https://kiwimaddog2020.github.io/trust-weighted-evals/): a small review loop where work from one AI is scored by others, a combiner weighs each reviewer's vote by how much it has earned trust, and disagreement, safety limits, and honest failure are treated as part of the output rather than smoothed away.

Status: published with the write-up in June 2026. On 2026-12-12 all 94 tests and the 27 hook cases passed.

## Quick start

You need Python 3 with pytest, plus bash and git for the hook harness. Tested with Python 3.13 and pytest 9.1 on Linux. `jsonschema` is optional: one test uses it when it is installed.

```bash
git clone https://github.com/KiwiMaddog2020/trust-weighted-evals
cd trust-weighted-evals
bash bin/check.sh
```

A good run ends with `94 passed` from pytest, then `27 passed, 0 failed` from the hook harness.

## Try it

The adjudicator is plain Python with no dependencies. From the repo root:

```python
import sys; sys.path.insert(0, "adjudicator")
import trio_adjudicate as adj

findings = [
    {"engine": "codex",  "confidence": 0.6, "claim": "off-by-one in pager"},
    {"engine": "gemini", "confidence": 0.6, "claim": "off-by-one in pager"},
    {"engine": "gemini", "confidence": 0.5, "claim": "rename helper"},
]
for r in adj.adjudicate(findings, sensitive=False):
    print(r["claim"], "->", r["verdict"], "|", r["reason"])
for r in adj.adjudicate([{"engine": "gemini", "confidence": 0.99, "claim": "token logged"}], sensitive=True):
    print(r["claim"], "->", r["verdict"], "|", r["reason"])
```

Output:

```text
off-by-one in pager -> act | non-sensitive: cross-engine agreement
rename helper -> dismiss | non-sensitive: force 4.0 < 6.0
token logged -> escalate | sensitive: non-adjudicator finding(s) escalated to Opus (single engine, never dropped)
```

Two model families agreeing is enough to act. One low-confidence finding is dropped on ordinary work. On sensitive work a lone finding from a lower-ranked reviewer is never dropped and never acts alone: it goes up to the adjudicator.

## Components

- `adjudicator/`: a roughly 510-line trust-weighted adjudicator that combines findings by engine family, confidence, and sensitivity. Authority is declared, not derived: who may author sensitive work and who adjudicates are explicit config lists, never computed from the tunable weights, and the policy reader clamps weight edits that would cross a safety boundary; the source system's matching shell reader is not shipped here. (That guard rail exists because a cross-model review of this very code found the boundary leak; the fix and its tests shipped the same day.)
  Run (25 tests): `python3 -m pytest tests/test_trio_adjudicate.py`

- `adjudicator/trio_weight_apply.py`: the sole writer of trust-weight changes, with its refusal set (one bounded change per cycle, no safety-boundary crossings, no adjudicator ties, evidence-count gates) and a provenance changelog. Weights are priors with an evidence trail, and the file that lists who may author sensitive work is declared config the learner can never reach. `adjudicator/weight_sources.json` is the firewalled source list for the weekly research pass.
  Run (12 tests): `python3 -m pytest tests/test_trio_weight_apply.py`

- `pipeline/`: the generalized N-rater state and report pipeline, with 27 tests including the fail-closed regression and the score-validation fixes from the cross-lineage review (scores must be finite floats in range; `inf` used to converge).
  Run: `python3 -m pytest tests/test_peer_audit_pipeline.py`

- `protocol/`: two protocol docs, `protocol/SKILL.md` and `protocol/LOOP_CONTRACT.md`, guarded by a 30-test static oracle.
  Run: `python3 -m pytest tests/test_forge_skill.py`

- `hooks/`: a 27-case privacy-gate harness for public-flip checks.
  Run: `bash hooks/test-pre-commit.sh`
  Turn the hook on in your own clone with `git config core.hooksPath hooks`. It catches common secret and personal-data patterns; `hooks/pre-commit` lists what it does not catch.


## Layout and reading order

| Read | Path | What it is |
| --- | --- | --- |
| 1 | [write-up](https://kiwimaddog2020.github.io/trust-weighted-evals/) | The argument, in plain language. Source: `docs/index.md`. |
| 2 | `adjudicator/trio_adjudicate.py` | How findings become act, escalate or dismiss. |
| 3 | `adjudicator/trio_policy.json` | The trust weights and the declared authority lists. |
| 4 | `adjudicator/trio_weight_apply.py` | The only writer of weight changes, and what it refuses. |
| 5 | `pipeline/bin/update_state.py` | The N-rater convergence gate. |
| 6 | `protocol/LOOP_CONTRACT.md` | The full loop spec (long; read section 2 first). |
| - | `tests/`, `hooks/`, `bin/check.sh` | The checks. |
| - | `docs/` | GitHub Pages source for the write-up, the only published folder. |

## Principles

- The doer never rates its own work.
- Trust is a number in a data file.
- Disagreement is the product.
- The bar lives outside the doer's reach.
- Permission to fail honestly.

Shipped code here enforces the trust weights, the declared authority lists, the escalation rule and the bounded weight changes. The doer-never-rates-its-own-work gate and the out-of-reach target are specified in `protocol/LOOP_CONTRACT.md` and enforced by the source system's gate, which is not shipped (see below).

## What This Is Not

This is an extract of one operator's personal system, not enterprise infrastructure. The engine dispatch tooling is not included: spawn scripts, decision buffering, halt fences, and live runtime question tools are referenced by the protocol because they matter to the architecture, but they are not shipped here. The same goes for the anti-gaming gate that rejects a self-score or a same-family score (`goal.py gate` in `protocol/LOOP_CONTRACT.md`), the shell policy reader (`bin/lib/trio_policy.sh`), and the design specs that code comments cite under `docs/` (for example `docs/TRIO_TRUST_MODEL_2026-06-03.md`). Those comments are kept as written in the source.

Four tests from the source repo are intentionally dropped because they assert pieces that do not ship: two protocol-oracle tests (the dispatch drivers existing on disk, the skill's registration in the source repo's plugin registry) and two weight-apply tests (the shell-side policy reader, and a round-trip through the source repo's weekly retro). Everything else runs as in the source, except `adjudicator/trio_weight_apply.py`: its paths are adapted to this layout and its `--auto` path is stubbed to refuse (see the EXTRACT NOTE at the top of the file).

## Checks

```bash
bash bin/check.sh   # pytest suite, then the privacy-hook harness; set PYTHON=/path/to/python to choose an interpreter
```

License: MIT, see `LICENSE`.

Review notes: `.github/polish/` holds a Polish-protocol rating and its dossier. It is not part of the published site.

Author: Kevin Madson

Write-up: ["An evaluation framework you can trust"](https://kiwimaddog2020.github.io/trust-weighted-evals/)
