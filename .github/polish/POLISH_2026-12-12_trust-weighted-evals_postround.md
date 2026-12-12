# Polish: trust-weighted-evals, round 1 re-rate

*Generated 2026-12-12 by Claude via the Polish protocol (Endenza `plugins/endenza/skills/polish/`).*

Re-rated every category from evidence at `claude/polish-dossier` @ baa7363 (the cleanup commit). Round 0 audit and plan: `.github/polish/POLISH_2026-12-12_trust-weighted-evals.md`. Ratings: `.github/polish/dossier/ratings/round-1.json`.

## Summary

```
Polish round 1: OVERALL 74.8/100 -> 81.7/100 (+6.9)
  craft 73.9 -> 81.0/100 · fit 75.8 -> 82.4/100

Top 3 closed gaps:
1. docs.claims-match: 6.5 -> 8.5 (README clamp and verbatim lines, LOOP_CONTRACT:405, page hook sentence)
2. showcase.try-it: 5.3 -> 8.5 (runnable example with its real output)
3. docs.readme-first: 6.8 -> 8.5 (status, quick start with expected counts, layout, license)

Top 3 still open:
1. writeup.writeup-checkable: at 7.5; the 21-defect tally and private line counts have no record in this repo (owner decision)
2. protocol.protocol-spec: at 7.8; 112 em dashes against the house rule, needs a text pass with the 30-test oracle
3. core.weight-applier: at 8.0; default changelog lands in the Pages folder, and a security item is held for the owner

Reports:
- .github/polish/POLISH_2026-12-12_trust-weighted-evals.md (audit + plan)
- .github/polish/POLISH_2026-12-12_trust-weighted-evals_postround.md (re-rate)
```

Bars: OVERALL 85 not met (81.7). No craft or fit below 7: met. Every weight-5 category at 8 or more: met.

Checks at HEAD: `python3 -m pytest tests -q` 94 passed; `bash hooks/test-pre-commit.sh` 27 passed, 0 failed; `ruff check --select E4,E7,E9,F .` clean (was 1 finding).

## What changed in Round 1

One cleanup commit, per the house rule of one commit per phase:

- README.md: status line, quick start (tested versions, expected counts), runnable adjudicator example with real output, layout and reading-order table, hook activation line, license and review-notes lines; claim fixes on the clamp line and the "verbatim" line; What This Is Not now names the gate, the shell reader and the cited specs that do not ship.
- protocol/LOOP_CONTRACT.md:405: describes the declared, family-locked adjudicator the code uses.
- docs/index.md:220 (live page, one sentence): "before code is saved and blocks secrets and personal data" became "before code is committed and blocks common secret and personal-data patterns".
- pipeline/bin/generate_converged_report.py:132: dropped a stray f prefix.

## 2. Per-theme tables

### Documentation

| # | Category | Craft | Fit | Weight | Score | Gap | Notes (with evidence) |
|---|---|---|---|---|---|---|---|
| DOCS1 | README first screen | 8.5 | 8.5 | 5 | 8.5 | 1.5 | README.md:5 adds a dated status line; README.md:7-17 a quick start with tested versions and the expected 94 and 27 counts; README.md:67-78 a layout table; README.md:102 a license line. The intro paragraph (README.md:3) is still one long sentence chain. Fit: Serves the companion goal: a reader can now run the checks and tell a good run. Weight: The portfolio and the write-up both link here; the README is the first thing read. Evidence: `README.md:5`, `README.md:9`, `README.md:17`, `README.md:67`, `README.md:102` |
| DOCS2 | Claims match code and data | 8.5 | 8.5 | 5 | 8.5 | 1.5 | All four overstatements fixed at HEAD: README.md:50 now says the policy reader clamps and the shell reader is not shipped; README.md:94 names the weight applier's adaptations instead of verbatim; protocol/LOOP_CONTRACT.md:405 now describes the declared, family-locked adjudicator that adjudicator/trio_adjudicate.py:295 implements; docs/index.md:220 says the hook blocks common secret and personal-data patterns before a commit, matching hooks/pre-commit:9. Counts re-checked: 513 lines, 25/12/27/30 = 94 tests, 27 hook cases. The page's story numbers still rest on records not in the repo (tracked under writeup-checkable). Fit: Serves checkability: every shipped mechanism claim now matches the code. Weight: The repo exists so readers can check the write-up; a wrong claim undercuts the whole point. Evidence: `README.md:50`, `README.md:94`, `protocol/LOOP_CONTRACT.md:405`, `adjudicator/trio_adjudicate.py:295`, `docs/index.md:220`, `hooks/pre-commit:9` |
| DOCS3 | What ships and what does not | 8.5 | 8.5 | 4 | 8.5 | 1.5 | README.md:88 says which principles shipped code enforces and which the source system's gate enforces; README.md:92 names the gate (goal.py gate), the shell reader and the cited specs that do not ship. Code comments still point at those files (adjudicator/trio_adjudicate.py:12), now explained. Fit: Serves the honest-extract goal. Weight: An extract is only honest if the reader can tell shipped code from described code. Evidence: `README.md:88`, `README.md:92`, `adjudicator/trio_adjudicate.py:12` |
| DOCS4 | Reading order and layout | 8.0 | 8.0 | 2 | 8.0 | 2.0 | README.md:67-78 gives a layout and reading-order table, from the write-up to the adjudicator, policy, applier, pipeline and contract. LOOP_CONTRACT is still 994 lines with only a section hint. Fit: Serves a cold reader. Weight: Helps a cold reader, but the repo is small enough to browse. Evidence: `README.md:67`, `protocol/LOOP_CONTRACT.md` |

### Published write-up

| # | Category | Craft | Fit | Weight | Score | Gap | Notes (with evidence) |
|---|---|---|---|---|---|---|---|
| WRITEUP1 | Argument and clarity | 8.5 | 8.5 | 5 | 8.5 | 1.5 | docs/index.md states five principles, each tied to a mechanism; a primer for forwarded readers (docs/index.md:12); the self-review story with a table that sums 4+10+6+1=21 (docs/index.md:161-167); one design rule called out (docs/index.md:190). Weak point: the defect story rests on records that are not in this repo. Fit: Serves the goal directly: a non-specialist can follow it and a specialist can check most of it. Weight: The write-up is the showcase piece the portfolio points to. Evidence: `docs/index.md:12`, `docs/index.md:161`, `docs/index.md:190` |
| WRITEUP2 | Checkable numbers | 7.5 | 7.5 | 4 | 7.5 | 2.5 | The inventory at docs/index.md:211-224 matches the repo (510 lines, 27, 12, 30, 27). The 21-defect tally (docs/index.md:167) and the private-system line counts (docs/index.md:222) cannot be checked from this repo and are not marked as author-reported. The 27-case link at docs/index.md:220 points at the repo root, not hooks/. Fit: Serves checkability for code facts; the story numbers rely on trust. Weight: The page invites readers to prove it wrong, so its numbers must be traceable. Evidence: `docs/index.md:211`, `docs/index.md:167`, `docs/index.md:222` |
| WRITEUP3 | Page build and markup | 8.0 | 8.0 | 3 | 8.0 | 2.0 | docs/_layouts/default.html has a skip link (:50), theme set before first paint (:38), OG and Twitter meta with image size (:12-29), JSON-LD (:42-47) and a canonical link (:11). CSS, JS and fonts come from the hub site in another repo (:39-40), so this repo alone does not render. Read time says 8 min for about 2,360 words (docs/index.md:10). Fit: Serves sharing well; depends on another repo for its look. Weight: The page has to render well when shared, but the content matters more. Evidence: `docs/_layouts/default.html:11`, `docs/_layouts/default.html:38`, `docs/_layouts/default.html:50`, `docs/index.md:10` |
| WRITEUP4 | Page links | 7.0 | 7.5 | 2 | 7.3 | 3.0 | Links to the repo and GitHub profile (docs/_layouts/default.html:55-56) and to the hub root (docs/_layouts/default.html:60 and :66, docs/index.md:233). The live site could not be loaded from this session and the hub repo was not readable, so no link was checked live. Fit: Serves navigation; unchecked. Weight: Broken links hurt, but there are few of them. Evidence: `docs/_layouts/default.html:55`, `docs/index.md:233` |

### Adjudicator and weights

| # | Category | Craft | Fit | Weight | Score | Gap | Notes (with evidence) |
|---|---|---|---|---|---|---|---|
| CORE1 | Trust-weighted adjudicator | 8.5 | 9.0 | 5 | 8.8 | 1.5 | adjudicator/trio_adjudicate.py keeps predicates pure with I/O only in load_policy (:1-35), locks the adjudicator to a declared family and excludes sub-top models (:295-312), clamps NaN confidences (:114-121), combines per-family bests by noisy-or (:315, :366-372). 25 tests including clamp order (tests/test_trio_adjudicate.py:224). Comments cite docs that do not ship (:12); README.md:92 now explains them. Fit: Serves the objective exactly: disagreement escalates, authority is declared; the README example shows it run (README.md:19-46). Weight: The core claim of the project lives in this file. Evidence: `adjudicator/trio_adjudicate.py:295`, `adjudicator/trio_adjudicate.py:114`, `tests/test_trio_adjudicate.py:224`, `README.md:92` |
| CORE2 | Weight applier | 8.0 | 8.0 | 4 | 8.0 | 2.0 | adjudicator/trio_weight_apply.py lists its refusals (:20-29) and enforces them (MAX_DELTA 0.1 at :65, MIN_VERIFIED_MATCHES 15 at :67); --auto refuses in this extract (:308); dry run is the default; 12 tests. Its default changelog path is docs/WEIGHTS_CHANGELOG.md (:62), inside the Pages folder, so a real --confirm run would publish it. A security item is held for the owner. Fit: Serves the bounded-learning goal; the changelog default fights the publish boundary. Weight: Principle five rests on this file refusing bad changes. Evidence: `adjudicator/trio_weight_apply.py:20`, `adjudicator/trio_weight_apply.py:62`, `adjudicator/trio_weight_apply.py:308`, `tests/test_trio_weight_apply.py:120` |
| CORE3 | Policy config | 8.0 | 8.5 | 3 | 8.3 | 2.0 | adjudicator/trio_policy.json declares the adjudicator and sensitive authors (:14-15) and per-domain tables (:44-68). Its comments still name the shell reader and a docs spec (:2) and spawn scripts (:24-41) that do not ship; README.md:92 now says so. Fit: Serves trust-as-a-number; references now explained for the extract. Weight: Trust as config is a principle, but the file is small. Evidence: `adjudicator/trio_policy.json:2`, `adjudicator/trio_policy.json:14`, `README.md:92` |
| CORE4 | N-rater pipeline | 8.5 | 8.0 | 4 | 8.3 | 2.0 | pipeline/bin/update_state.py fails closed on a missing rater (tests/test_peer_audit_pipeline.py:275) and rejects inf (tests/test_peer_audit_pipeline.py:519); 27 subprocess tests pass. ruff E4/E7/E9/F is clean after the F541 fix at pipeline/bin/generate_converged_report.py:132; unsorted imports remain under ruff's broader defaults (:22). Fit: Serves fail-closed convergence. Weight: The convergence gate is where scores become decisions. Evidence: `pipeline/bin/update_state.py`, `tests/test_peer_audit_pipeline.py:519`, `pipeline/bin/generate_converged_report.py:132` |

### Protocol docs

| # | Category | Craft | Fit | Weight | Score | Gap | Notes (with evidence) |
|---|---|---|---|---|---|---|---|
| PROTOCOL1 | SKILL and LOOP_CONTRACT | 7.5 | 8.0 | 4 | 7.8 | 2.5 | protocol/LOOP_CONTRACT.md:405 now matches the family-locked predicate in adjudicator/trio_adjudicate.py:295; the 30-test oracle still passes. 90 em dashes in SKILL.md and 22 in LOOP_CONTRACT.md remain against CLAUDE.md:29; both docs are dense for a cold reader. Fit: Serves the protocol goal; house style still drifts. Weight: The protocol is shipped as a product and guarded by tests. Evidence: `protocol/LOOP_CONTRACT.md:405`, `protocol/SKILL.md:10`, `CLAUDE.md:29`, `tests/test_forge_skill.py` |
| PROTOCOL2 | Prompt templates and schema | 7.5 | 7.5 | 2 | 7.5 | 2.5 | pipeline/templates prompts anchor the bar before scoring (pipeline/templates/CODEX_PROMPT_code.md:20); the state schema is validated by tests (tests/test_peer_audit_pipeline.py:475). Em dashes: 13 in CODEX_PROMPT_code.md, 12 in CODEX_PROMPT_plan.md. Fit: Serves the pipeline. Weight: Supporting files for the pipeline. Evidence: `pipeline/templates/CODEX_PROMPT_code.md:20`, `pipeline/templates/state_schema.json`, `tests/test_peer_audit_pipeline.py:475` |

### Tests and checks

| # | Category | Craft | Fit | Weight | Score | Gap | Notes (with evidence) |
|---|---|---|---|---|---|---|---|
| VERIFY1 | Test suite | 8.5 | 9.0 | 5 | 8.8 | 1.5 | python3 -m pytest tests -q: 94 passed in 2.1 s at BASE (30 + 27 + 25 + 12, matching README.md:50-60; expected counts now also in README.md:17). Regressions pin named bugs: inf scores (tests/test_peer_audit_pipeline.py:519), absent rater (:275), family-locked seat (tests/test_trio_adjudicate.py:47). The protocol oracle is mostly text assertions (tests/test_forge_skill.py:120-584). Fit: Serves the prove-it-wrong goal directly. Weight: Clone and run the tests is the page's call to action. Evidence: `tests/test_peer_audit_pipeline.py:519`, `tests/test_trio_adjudicate.py:47`, `tests/test_forge_skill.py:120` |
| VERIFY2 | Privacy hook and harness | 8.5 | 9.0 | 4 | 8.8 | 1.5 | hooks/pre-commit states coverage and limits (:9-19) and reports a match number and category, never the value; harness 27 passed, 0 failed at HEAD. README.md:64 now gives the activation command and points at the limits. The allowlist is still line-global (documented at :22-29). Fit: Serves the checkable-tool goal; a reader can now turn it on. Weight: The page calls this the easiest piece to check yourself. Evidence: `hooks/pre-commit:9`, `README.md:64`, `hooks/test-pre-commit.sh` |
| VERIFY3 | Lint | 7.0 | 7.0 | 2 | 7.0 | 3.0 | ruff E4/E7/E9/F is clean at HEAD (F541 fixed at pipeline/bin/generate_converged_report.py:132). ruff 0.16.9 defaults still report 19 (9 PLW1510, 2 PLR0124 that are intentional NaN checks at adjudicator/trio_adjudicate.py:119, 2 I001, others). No lint config in the repo. Fit: Partly serves: the classic set is clean, the broader default is not agreed. Weight: Code hygiene signal for reviewers; tests carry the correctness load. Evidence: `pipeline/bin/generate_converged_report.py:132`, `adjudicator/trio_adjudicate.py:119` |
| VERIFY4 | Local check script | 8.0 | 8.5 | 3 | 8.3 | 2.0 | bin/check.sh runs pytest then the hook harness with a PYTHON override (bin/check.sh:5-7); about 4 s. No CI by house rule (CLAUDE.md:28). Fit: Serves the no-CI rule well. Weight: The house rule replaces CI with this script. Evidence: `bin/check.sh:5`, `CLAUDE.md:28` |
| VERIFY5 | Requirements and expected output | 8.0 | 8.0 | 3 | 8.0 | 2.0 | README.md:9 names Python 3 with pytest, bash and git, the tested versions (Python 3.13, pytest 9.1, Linux) and the optional jsonschema; README.md:17 gives the expected counts. Only one platform and version were tested. Fit: Serves a reader on another machine. Weight: A reader on another machine needs to know what to install and what a pass looks like. Evidence: `README.md:9`, `README.md:17` |

### Repo hygiene and safety

| # | Category | Craft | Fit | Weight | Score | Gap | Notes (with evidence) |
|---|---|---|---|---|---|---|---|
| HYGIENE1 | Privacy in a public repo | 8.0 | 8.0 | 4 | 8.0 | 2.0 | No employer named; hook rules find no secrets. The author name is public (README.md:106, LICENSE:3). The page carries a contact address on purpose, allowlisted for the hook (docs/index.md:20). A policy comment mentions the owner's plan tier (adjudicator/trio_policy.json:37) and the changelog writer records the owner's first name (adjudicator/trio_weight_apply.py:328). Fit: Serves the public-flip goal; the contact address is a deliberate owner choice. Weight: Public repo; personal data must be deliberate. Evidence: `docs/index.md:20`, `adjudicator/trio_policy.json:37`, `adjudicator/trio_weight_apply.py:328` |
| HYGIENE2 | Security | 7.5 | 8.0 | 3 | 7.8 | 2.5 | Subprocess calls use list arguments (adjudicator/trio_weight_apply.py:97); refusals exit non-zero; the hook never echoes matched values. A security item is held for the owner (local CLI, low severity). Fit: Serves the safety story; one held item. Weight: Safety boundaries are the subject; the code should not undercut them. Evidence: `adjudicator/trio_weight_apply.py:97`, `hooks/pre-commit` |
| HYGIENE3 | Tree hygiene | 8.5 | 8.5 | 2 | 8.5 | 1.5 | .gitignore covers caches (.gitignore:1-3); 28 tracked files, none generated or stray. adjudicator/trio_weight_apply.py has a shebang but is not executable (ruff EXE001). Fit: Serves a clean first look. Weight: Clutter costs little here. Evidence: `.gitignore:1`, `adjudicator/trio_weight_apply.py:1` |
| HYGIENE4 | License visibility | 8.5 | 8.5 | 2 | 8.5 | 1.5 | README.md:102 names the MIT license and points at LICENSE (LICENSE:1-3, unchanged). Fit: Serves reuse. Weight: Readers want to know reuse terms; the file exists. Evidence: `README.md:102`, `LICENSE:1` |
| HYGIENE5 | House rules kept | 7.0 | 7.5 | 2 | 7.3 | 3.0 | CLAUDE.md:25-40 sets clear rules and invariants. The em-dash rule holds in README and the page (0 each) but not in protocol/ and pipeline/templates/ (125 in total). Fit: Serves the agent-discipline story partly. Weight: The repo's own rules are a quality signal for agent-written work. Evidence: `CLAUDE.md:25`, `protocol/SKILL.md` |

### Showcase readiness

| # | Category | Craft | Fit | Weight | Score | Gap | Notes (with evidence) |
|---|---|---|---|---|---|---|---|
| SHOWCASE1 | Two-minute impression | 8.0 | 8.0 | 5 | 8.0 | 2.0 | The first screen now has the hook (README.md:3), a dated status with the checked counts (README.md:5), a three-command quick start (README.md:7-17) and, just below, a runnable example with its output (README.md:19-46). The defect story's numbers still live only on the page. Fit: Serves the showcase bar: the idea and the code both show themselves. Weight: This is the bar the portfolio sets. Evidence: `README.md:3`, `README.md:5`, `README.md:19` |
| SHOWCASE2 | Runnable example | 8.5 | 8.5 | 4 | 8.5 | 1.5 | README.md:19-46 gives a copy-paste adjudicator example and its real output, run at HEAD from the repo root, then says in plain words what each verdict means. Fit: Serves a reader who wants to see it work. Weight: Seeing the adjudicator decide is the fastest proof of the idea. Evidence: `README.md:19`, `README.md:46`, `adjudicator/trio_adjudicate.py` |
| SHOWCASE3 | Status line | 7.5 | 7.5 | 2 | 7.5 | 2.5 | README.md:5 gives the publish month and the date the checks last passed. It does not say whether changes are expected. Fit: Serves a reader deciding whether the repo is alive. Weight: Tells a reader whether to expect changes. Evidence: `README.md:5` |

## 3. Composite score (importance-weighted /100)

```
theme                              CRAFT/10  FIT/10    WEIGHT(Σraw)   contrib
─────────────────────────────────────────────────────────────────────────────
Documentation (4 cats)                 8.44    8.44      16 (17.2%)     14.52
Published write-up (4 cats)            7.89    7.96      14 (15.1%)     11.95
Adjudicator and weights (4 cats)       8.28    8.41      16 (17.2%)     14.42
Protocol docs (2 cats)                 7.50    7.83       6 ( 6.5%)      4.97
Tests and checks (5 cats)              8.15    8.50      17 (18.3%)     15.28
Repo hygiene and safety (5 cats)       7.88    8.08      13 (14.0%)     11.18
Showcase readiness (3 cats)            8.09    8.09      11 (11.8%)      9.57
─────────────────────────────────────────────────────────────────────────────
Σraw weight = 93
Overall Craft /100 = 10 × Σ(wᵢ·craftᵢ) = 81.0
Overall Fit   /100 = 10 × Σ(wᵢ·fitᵢ)   = 82.4
OVERALL       /100 = (Craft + Fit) / 2 = 81.7
```

**OVERALL 81.7 / 100** (craft 81.0, fit 82.4).

Bars: OVERALL ≥ 85: not met. No craft or fit below 7: met. Every weight-5 category at 8 or more: met.

## 4. Top 10 highest-leverage gaps

| # | Gap | Category | Gap × weight | Estimated cost | Round target |
|---|---|---|---|---|---|
| 1 | Owner decision on marking or publishing the run records (unverifiable-marked); point the hook link at hooks/ (link-target). | writeup.writeup-checkable Checkable numbers | 10.0 | S | R2 |
| 2 | Em-dash pass with the oracle run after each file (house-style). | protocol.protocol-spec SKILL and LOOP_CONTRACT | 10.0 | M | R2 |
| 3 | Hold; story records tracked under writeup-checkable. | showcase.first-impression Two-minute impression | 10.0 | S | deferred |
| 4 | Owner decision on the changelog path and the held item (changelog-path, held-item). | core.weight-applier Weight applier | 8.0 | S | R2 |
| 5 | Hold; import order goes with the lint config (verify.lint). | core.pipeline N-rater pipeline | 8.0 | S | deferred |
| 6 | Owner confirms the page contact address (owner-reviewed). | hygiene.privacy-public Privacy in a public repo | 8.0 | S | R2 |
| 7 | Hold; a shorter intro sentence is a Round 2 owner choice. | docs.readme-first README first screen | 7.5 | S | deferred |
| 8 | Hold; the remaining unverifiable numbers are tracked under writeup-checkable. | docs.claims-match Claims match code and data | 7.5 | S | deferred |
| 9 | Hold; story sources are tracked under writeup-checkable. | writeup.writeup-argument Argument and clarity | 7.5 | M | deferred |
| 10 | Hold. | core.adjudicator Trust-weighted adjudicator | 7.5 | S | deferred |

## Deltas against round 0

OVERALL 74.8 → 81.7 (Δ +6.9); craft 73.9 → 81.0; fit 75.8 → 82.4.

| Category | Before | After | Δ |
|---|---|---|---|
| docs.readme-first README first screen | 6.8 | 8.5 | +1.7 |
| docs.claims-match Claims match code and data | 6.5 | 8.5 | +2.0 |
| docs.scope-honesty What ships and what does not | 7.0 | 8.5 | +1.5 |
| docs.docs-index Reading order and layout | 6.5 | 8.0 | +1.5 |
| core.policy-config Policy config | 7.8 | 8.3 | +0.5 |
| core.pipeline N-rater pipeline | 8.0 | 8.3 | +0.3 |
| protocol.protocol-spec SKILL and LOOP_CONTRACT | 7.3 | 7.8 | +0.5 |
| verify.privacy-hook Privacy hook and harness | 8.5 | 8.8 | +0.3 |
| verify.lint Lint | 6.3 | 7.0 | +0.7 |
| verify.reproducibility Requirements and expected output | 6.3 | 8.0 | +1.7 |
| hygiene.license-meta License visibility | 7.5 | 8.5 | +1.0 |
| showcase.first-impression Two-minute impression | 7.0 | 8.0 | +1.0 |
| showcase.try-it Runnable example | 5.3 | 8.5 | +3.2 |
| showcase.status Status line | 5.5 | 7.5 | +2.0 |

## Stall guard

One round done. Round 1 closed 6.9 of the 10.2 points between round 0 and the 85 target (68% of the remaining gap), so it was not a weak round. Round 2 would do the em-dash pass on protocol/ and pipeline/templates/ with the oracle run after each file, add an agreed lint config, and check the live page and hub assets from a machine that can reach the site. That is worth about 1 to 1.5 points. The rest of the gap to 85 sits behind owner decisions (open questions 1 to 4), not more polishing: without them, a second round would likely be weak and the loop should park there.

## Open questions for human judgment

1. The 21-defect tally and the private-system line counts on the page cannot be checked from this repo. Publish the run records in a new folder, mark them as author-reported, or leave as is?
2. The page carries a contact email on purpose (allowlisted for the hook). Keep it?
3. The weight applier's default changelog path is inside `docs/`, the Pages folder. Move it, or keep it to match the source system?
4. A security item is held for the owner (low severity, local CLI). Details are in the worker report, not here.
5. The page wording change at docs/index.md:220 goes live when this merges. Keep "committed", or pick a plainer word for lay readers?
6. CLAUDE.md says "no pull request unless asked". The polish run asked for one; close it if that was not wanted.
