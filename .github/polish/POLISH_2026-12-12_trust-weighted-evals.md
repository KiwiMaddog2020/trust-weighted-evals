# Polish: trust-weighted-evals, round 0

*Generated 2026-12-12 by Claude via the Polish protocol (Endenza `plugins/endenza/skills/polish/`).*

## 1. Subject + bar

- **Subject:** the whole repo: README, published write-up (`docs/`), adjudicator and weight applier, N-rater pipeline, protocol docs, tests and the privacy hook.
- **Project:** Trust Weighted Evals.
- **Project objectives (from README.md:3 and CLAUDE.md:3-7):** (1) be the public, checkable companion to the write-up "An evaluation framework you can trust"; (2) show a small review loop where one AI's work is scored by others, votes are weighted by earned trust, and disagreement and safety limits are surfaced, not smoothed away; (3) be an honest extract of one operator's system, not enterprise infrastructure.
- **Bar:** showcase-ready. A hiring reviewer at an AI lab opens this repo cold from the portfolio site. Bars: OVERALL 85 or more, no craft or fit below 7, every weight-5 category at 8 or more.
- **Methodology:** three numbers per category (craft 0-10 with file:line evidence, fit 0-10 against the objectives, importance weight 1-5). Score = (craft + fit) / 2, gap = 10 - min(craft, fit), OVERALL = 10 x importance-weighted mean of scores. Arithmetic by `polish_gen.py` from `.github/polish/dossier/ratings/round-0.json`.
- **Rated at:** `main` @ c7e5a29. Checks at that commit: `python3 -m pytest tests -q` 94 passed; `bash hooks/test-pre-commit.sh` 27 passed, 0 failed.
- **Where this lives:** `.github/polish/`, because `docs/` is the GitHub Pages source and must not carry review notes.

## 2. Per-theme tables

### Documentation

| # | Category | Craft | Fit | Weight | Score | Gap | Notes (with evidence) |
|---|---|---|---|---|---|---|---|
| DOCS1 | README first screen | 7.0 | 6.5 | 5 | 6.8 | 3.5 | README.md:3 says what and why in one paragraph; components list a run command each (README.md:7-20); one check command (README.md:39). No requirements, no expected output (the 94 and 27 counts live only in CLAUDE.md:13-14), no layout map, no status or license line. Fit: Serves the companion goal partly: a reader can run checks but is not told what a pass looks like. Weight: The portfolio and the write-up both link here; the README is the first thing read. Evidence: `README.md:3`, `README.md:39`, `CLAUDE.md:13` |
| DOCS2 | Claims match code and data | 6.5 | 6.5 | 5 | 6.5 | 3.5 | Every count checks: adjudicator 513 lines vs roughly 510 (README.md:7), tests 25/12/27/30 = 94, hook harness 27; weights 9/8.5/8 and the UI inversion match adjudicator/trio_policy.json:8-12 and :57-59. Four overstatements: README.md:7 says both readers clamp but only the Python reader ships; README.md:34 says everything else runs verbatim while adjudicator/trio_weight_apply.py:4 carries an extract note (paths adapted, --auto stubbed); protocol/LOOP_CONTRACT.md:405 still gives the old weight-derived is_adjudicator that adjudicator/trio_adjudicate.py:295 replaced; docs/index.md:219 says the hook fires before code is saved and blocks secrets and personal data, while hooks/pre-commit:9 lists what it does not catch. Fit: Mostly serves the checkability goal; the four lines above each claim a little more than the repo shows. Weight: The repo exists so readers can check the write-up; a wrong claim undercuts the whole point. Evidence: `README.md:7`, `README.md:34`, `adjudicator/trio_weight_apply.py:4`, `protocol/LOOP_CONTRACT.md:405`, `adjudicator/trio_adjudicate.py:295`, `docs/index.md:219`, `hooks/pre-commit:9` |
| DOCS3 | What ships and what does not | 7.0 | 7.0 | 4 | 7.0 | 3.0 | README.md:30-34 names the dispatch tooling that does not ship; protocol/SKILL.md:10 and protocol/LOOP_CONTRACT.md:20 carry extract notes. Not named: the doer-not-rater gate (goal.py gate, protocol/LOOP_CONTRACT.md:551) is described but not shipped, while README.md:24 lists the principle; code comments cite specs that do not ship (adjudicator/trio_adjudicate.py:12, adjudicator/trio_policy.json:2, adjudicator/weight_sources.json:2). Fit: Serves the honesty goal well for tooling, less for the gate and the cited specs. Weight: An extract is only honest if the reader can tell shipped code from described code. Evidence: `README.md:30`, `README.md:24`, `protocol/LOOP_CONTRACT.md:551`, `adjudicator/trio_adjudicate.py:12`, `adjudicator/trio_policy.json:2` |
| DOCS4 | Reading order and layout | 6.5 | 6.5 | 2 | 6.5 | 3.5 | The folder map exists only in CLAUDE.md:15-23, written for agents; README has no reading order between the write-up, the adjudicator and the 994-line LOOP_CONTRACT. Fit: Partly serves: a reviewer can find files but not where to start. Weight: Helps a cold reader, but the repo is small enough to browse. Evidence: `CLAUDE.md:15`, `protocol/LOOP_CONTRACT.md` |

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
| CORE1 | Trust-weighted adjudicator | 8.5 | 9.0 | 5 | 8.8 | 1.5 | adjudicator/trio_adjudicate.py keeps predicates pure with I/O only in load_policy (:1-35), locks the adjudicator to a declared family and excludes sub-top models (:295-312), clamps NaN confidences (:114-121), combines per-family bests by noisy-or (:315, :366-372). 25 tests including clamp order (tests/test_trio_adjudicate.py:224). Comments cite docs that do not ship (:12). Fit: Serves the objective exactly: disagreement escalates, authority is declared. Weight: The core claim of the project lives in this file. Evidence: `adjudicator/trio_adjudicate.py:295`, `adjudicator/trio_adjudicate.py:114`, `tests/test_trio_adjudicate.py:224` |
| CORE2 | Weight applier | 8.0 | 8.0 | 4 | 8.0 | 2.0 | adjudicator/trio_weight_apply.py lists its refusals (:20-29) and enforces them (MAX_DELTA 0.1 at :65, MIN_VERIFIED_MATCHES 15 at :67); --auto refuses in this extract (:308); dry run is the default; 12 tests. Its default changelog path is docs/WEIGHTS_CHANGELOG.md (:62), inside the Pages folder, so a real --confirm run would publish it. A security item is held for the owner. Fit: Serves the bounded-learning goal; the changelog default fights the publish boundary. Weight: Principle five rests on this file refusing bad changes. Evidence: `adjudicator/trio_weight_apply.py:20`, `adjudicator/trio_weight_apply.py:62`, `adjudicator/trio_weight_apply.py:308`, `tests/test_trio_weight_apply.py:120` |
| CORE3 | Policy config | 7.5 | 8.0 | 3 | 7.8 | 2.5 | adjudicator/trio_policy.json declares the adjudicator and sensitive authors (:14-15) and per-domain tables (:44-68). Its _comment names bin/lib/trio_policy.sh and a docs spec, neither shipped (:2); the engines block names spawn scripts that do not ship (:24-41), covered in general by README.md:32. Fit: Serves trust-as-a-number well. Weight: Trust as config is a principle, but the file is small. Evidence: `adjudicator/trio_policy.json:2`, `adjudicator/trio_policy.json:14`, `README.md:32` |
| CORE4 | N-rater pipeline | 8.0 | 8.0 | 4 | 8.0 | 2.0 | pipeline/bin/update_state.py fails closed on a missing rater (tests/test_peer_audit_pipeline.py:275) and rejects inf (tests/test_peer_audit_pipeline.py:519); 27 subprocess tests. Lint: F541 at pipeline/bin/generate_converged_report.py:132; unsorted imports at :22 and pipeline/bin/parse_polish_output.py:29. Fit: Serves fail-closed convergence. Weight: The convergence gate is where scores become decisions. Evidence: `pipeline/bin/update_state.py`, `tests/test_peer_audit_pipeline.py:519`, `pipeline/bin/generate_converged_report.py:132` |

### Protocol docs

| # | Category | Craft | Fit | Weight | Score | Gap | Notes (with evidence) |
|---|---|---|---|---|---|---|---|
| PROTOCOL1 | SKILL and LOOP_CONTRACT | 7.0 | 7.5 | 4 | 7.3 | 3.0 | protocol/SKILL.md (364 lines) and protocol/LOOP_CONTRACT.md (994 lines) carry extract notes (SKILL.md:10, LOOP_CONTRACT.md:20) and a 30-test oracle. protocol/LOOP_CONTRACT.md:405 still gives the weight-derived adjudicator predicate the code replaced. 90 em dashes in SKILL.md and 22 in LOOP_CONTRACT.md against the house rule (CLAUDE.md:29). Fit: Serves the protocol goal; one stale rule and house-style drift. Weight: The protocol is shipped as a product and guarded by tests. Evidence: `protocol/SKILL.md:10`, `protocol/LOOP_CONTRACT.md:405`, `CLAUDE.md:29`, `tests/test_forge_skill.py` |
| PROTOCOL2 | Prompt templates and schema | 7.5 | 7.5 | 2 | 7.5 | 2.5 | pipeline/templates prompts anchor the bar before scoring (pipeline/templates/CODEX_PROMPT_code.md:20); the state schema is validated by tests (tests/test_peer_audit_pipeline.py:475). Em dashes: 13 in CODEX_PROMPT_code.md, 12 in CODEX_PROMPT_plan.md. Fit: Serves the pipeline. Weight: Supporting files for the pipeline. Evidence: `pipeline/templates/CODEX_PROMPT_code.md:20`, `pipeline/templates/state_schema.json`, `tests/test_peer_audit_pipeline.py:475` |

### Tests and checks

| # | Category | Craft | Fit | Weight | Score | Gap | Notes (with evidence) |
|---|---|---|---|---|---|---|---|
| VERIFY1 | Test suite | 8.5 | 9.0 | 5 | 8.8 | 1.5 | python3 -m pytest tests -q: 94 passed in 2.1 s at BASE (30 + 27 + 25 + 12, matching README.md:7-17). Regressions pin named bugs: inf scores (tests/test_peer_audit_pipeline.py:519), absent rater (:275), family-locked seat (tests/test_trio_adjudicate.py:47). The protocol oracle is mostly text assertions (tests/test_forge_skill.py:120-584). Fit: Serves the prove-it-wrong goal directly. Weight: Clone and run the tests is the page's call to action. Evidence: `tests/test_peer_audit_pipeline.py:519`, `tests/test_trio_adjudicate.py:47`, `tests/test_forge_skill.py:120` |
| VERIFY2 | Privacy hook and harness | 8.5 | 8.5 | 4 | 8.5 | 1.5 | hooks/pre-commit states coverage and limits (:9-19) and reports a match number and category, never the value; bash hooks/test-pre-commit.sh: 27 passed, 0 failed. The allowlist is line-global (documented at :22-29); activation is manual (:4-7) and README does not say how. Fit: Serves the checkable-tool goal. Weight: The page calls this the easiest piece to check yourself. Evidence: `hooks/pre-commit:9`, `hooks/pre-commit:4`, `hooks/test-pre-commit.sh` |
| VERIFY3 | Lint | 6.0 | 6.5 | 2 | 6.3 | 4.0 | No lint config in the repo. ruff 0.16.9 with its defaults reports 20 findings (9 PLW1510, 2 PLR0124 which are intentional NaN checks at adjudicator/trio_adjudicate.py:119, 2 I001, 1 F541, others); with the classic E4/E7/E9/F set, 1 (F541 at pipeline/bin/generate_converged_report.py:132). Fit: Partly serves: a reviewer running ruff sees noise. Weight: Code hygiene signal for reviewers; tests carry the correctness load. Evidence: `pipeline/bin/generate_converged_report.py:132`, `adjudicator/trio_adjudicate.py:119` |
| VERIFY4 | Local check script | 8.0 | 8.5 | 3 | 8.3 | 2.0 | bin/check.sh runs pytest then the hook harness with a PYTHON override (bin/check.sh:5-7); about 4 s. No CI by house rule (CLAUDE.md:28). Fit: Serves the no-CI rule well. Weight: The house rule replaces CI with this script. Evidence: `bin/check.sh:5`, `CLAUDE.md:28` |
| VERIFY5 | Requirements and expected output | 6.0 | 6.5 | 3 | 6.3 | 4.0 | No stated Python version or test dependency (only pytest beyond the standard library); README.md:39 gives the command but not the expected output. Fit: Partly serves: runs, but a reader cannot tell a good run. Weight: A reader on another machine needs to know what to install and what a pass looks like. Evidence: `README.md:39`, `bin/check.sh` |

### Repo hygiene and safety

| # | Category | Craft | Fit | Weight | Score | Gap | Notes (with evidence) |
|---|---|---|---|---|---|---|---|
| HYGIENE1 | Privacy in a public repo | 8.0 | 8.0 | 4 | 8.0 | 2.0 | No employer named; hook rules find no secrets. The author name is public (README.md:42, LICENSE:3). The page carries a contact address on purpose, allowlisted for the hook (docs/index.md:20). A policy comment mentions the owner's plan tier (adjudicator/trio_policy.json:37) and the changelog writer records the owner's first name (adjudicator/trio_weight_apply.py:328). Fit: Serves the public-flip goal; the contact address is a deliberate owner choice. Weight: Public repo; personal data must be deliberate. Evidence: `docs/index.md:20`, `adjudicator/trio_policy.json:37`, `adjudicator/trio_weight_apply.py:328` |
| HYGIENE2 | Security | 7.5 | 8.0 | 3 | 7.8 | 2.5 | Subprocess calls use list arguments (adjudicator/trio_weight_apply.py:97); refusals exit non-zero; the hook never echoes matched values. A security item is held for the owner (local CLI, low severity). Fit: Serves the safety story; one held item. Weight: Safety boundaries are the subject; the code should not undercut them. Evidence: `adjudicator/trio_weight_apply.py:97`, `hooks/pre-commit` |
| HYGIENE3 | Tree hygiene | 8.5 | 8.5 | 2 | 8.5 | 1.5 | .gitignore covers caches (.gitignore:1-3); 28 tracked files, none generated or stray. adjudicator/trio_weight_apply.py has a shebang but is not executable (ruff EXE001). Fit: Serves a clean first look. Weight: Clutter costs little here. Evidence: `.gitignore:1`, `adjudicator/trio_weight_apply.py:1` |
| HYGIENE4 | License visibility | 7.5 | 7.5 | 2 | 7.5 | 2.5 | MIT LICENSE present (LICENSE:1-3); README does not name the license. Fit: Serves reuse. Weight: Readers want to know reuse terms; the file exists. Evidence: `LICENSE:1` |
| HYGIENE5 | House rules kept | 7.0 | 7.5 | 2 | 7.3 | 3.0 | CLAUDE.md:25-40 sets clear rules and invariants. The em-dash rule holds in README and the page (0 each) but not in protocol/ and pipeline/templates/ (125 in total). Fit: Serves the agent-discipline story partly. Weight: The repo's own rules are a quality signal for agent-written work. Evidence: `CLAUDE.md:25`, `protocol/SKILL.md` |

### Showcase readiness

| # | Category | Craft | Fit | Weight | Score | Gap | Notes (with evidence) |
|---|---|---|---|---|---|---|---|
| SHOWCASE1 | Two-minute impression | 7.0 | 7.0 | 5 | 7.0 | 3.0 | README.md:3 has a strong opening and links the write-up; the write-up is strong (docs/index.md). In the README a reviewer sees no example, no result numbers and no status, so the code's behaviour is visible only through tests. Fit: Partly serves: the idea lands, the code does not show itself. Weight: This is the bar the portfolio sets. Evidence: `README.md:3`, `docs/index.md` |
| SHOWCASE2 | Runnable example | 5.0 | 5.5 | 4 | 5.3 | 5.0 | No usage example in README; tests are the only usage docs (tests/test_trio_adjudicate.py:116-185). Fit: Does not yet serve a reader who wants to see it work. Weight: Seeing the adjudicator decide is the fastest proof of the idea. Evidence: `tests/test_trio_adjudicate.py:116`, `README.md:5` |
| SHOWCASE3 | Status line | 5.0 | 6.0 | 2 | 5.5 | 5.0 | No status or maintenance line anywhere; the page is dated June 2026 (docs/index.md:3). Fit: Partly serves. Weight: Tells a reader whether to expect changes. Evidence: `docs/index.md:3`, `README.md:42` |

## 3. Composite score (importance-weighted /100)

```
theme                              CRAFT/10  FIT/10    WEIGHT(Σraw)   contrib
─────────────────────────────────────────────────────────────────────────────
Documentation (4 cats)                 6.78    6.62      16 (17.2%)     11.56
Published write-up (4 cats)            7.89    7.96      14 (15.1%)     11.95
Adjudicator and weights (4 cats)       8.06    8.31      16 (17.2%)     14.13
Protocol docs (2 cats)                 7.17    7.50       6 ( 6.5%)      4.75
Tests and checks (5 cats)              7.68    8.06      17 (18.3%)     14.45
Repo hygiene and safety (5 cats)       7.73    7.92      13 (14.0%)     10.97
Showcase readiness (3 cats)            5.91    6.27      11 (11.8%)      7.23
─────────────────────────────────────────────────────────────────────────────
Σraw weight = 93
Overall Craft /100 = 10 × Σ(wᵢ·craftᵢ) = 73.9
Overall Fit   /100 = 10 × Σ(wᵢ·fitᵢ)   = 75.8
OVERALL       /100 = (Craft + Fit) / 2 = 74.8
```

**OVERALL 74.8 / 100** (craft 73.9, fit 75.8).

Bars: OVERALL ≥ 85: not met. No craft or fit below 7: not met (docs.readme-first, docs.claims-match, docs.docs-index, verify.lint, verify.reproducibility, showcase.try-it, showcase.status). Every weight-5 category at 8 or more: not met (docs.readme-first, docs.claims-match, showcase.first-impression).

## 4. Top 10 highest-leverage gaps

| # | Gap | Category | Gap × weight | Estimated cost | Round target |
|---|---|---|---|---|---|
| 1 | Add a five-line example with its real output (example, output-shown). | showcase.try-it Runnable example | 20.0 | S | R1 |
| 2 | Add a quick start with expected counts, a layout map, status and license lines (quick-start, layout, status-license). | docs.readme-first README first screen | 17.5 | S | R1 |
| 3 | Reword README.md:7 and :34, fix LOOP_CONTRACT.md:405, make one minimal page wording fix (readme-wording, protocol-stale, page-wording). | docs.claims-match Claims match code and data | 17.5 | S | R1 |
| 4 | Add the example and a short results block (example, numbers). | showcase.first-impression Two-minute impression | 15.0 | S | R1 |
| 5 | Extend What This Is Not with the gate and the cited specs (names-gate, names-specs). | docs.scope-honesty What ships and what does not | 12.0 | S | R1 |
| 6 | Fix LOOP_CONTRACT.md:405 now (matches-code); em dashes need a text pass with the oracle run (house-style). | protocol.protocol-spec SKILL and LOOP_CONTRACT | 12.0 | M | R1 |
| 7 | State tested versions and counts in the quick start (requirements-stated, expected-output). | verify.reproducibility Requirements and expected output | 12.0 | S | R1 |
| 8 | Owner decision on marking or publishing the run records (unverifiable-marked); point the hook link at hooks/ (link-target). | writeup.writeup-checkable Checkable numbers | 10.0 | S | R2 |
| 9 | Add a status line (status-line). | showcase.status Status line | 10.0 | S | R1 |
| 10 | Owner decision on the changelog path and the held item (changelog-path, held-item). | core.weight-applier Weight applier | 8.0 | S | R2 |

## 5. Sequenced plan to 10/10

House rules (CLAUDE.md:25-31) shape the plan: one commit per phase, no CI, no em dashes in user-facing text, never edit a test or the hook to make a check pass, never overwrite published results.

- **Round 1 (this pass, one cleanup commit):**
  - Slot a, README: add a quick start with tested versions and expected pass counts, a runnable adjudicator example with its real output, a layout and reading-order table, hook activation, status and license lines (readme-first, try-it, first-impression, reproducibility, docs-index, privacy-hook, license-meta, status).
  - Slot b, claims: reword README.md:7 ("both readers clamp": only the Python reader ships) and README.md:34 ("runs verbatim": the weight applier carries an extract note); extend What This Is Not with the doer-not-rater gate and the specs cited in code comments (claims-match, scope-honesty, policy-config, adjudicator).
  - Slot c, spec and lint: fix protocol/LOOP_CONTRACT.md:405 to describe the declared, family-locked adjudicator the code uses, then run the 30-test oracle; remove the stray f prefix at pipeline/bin/generate_converged_report.py:132 (protocol-spec, pipeline, lint).
  - Slot d, page: one minimal wording fix at docs/index.md:219-220 so the hook sentence matches the hook's stated coverage. Listed for the owner (claims-match).
- **Round 2 (after Round 1 merges):**
  - Em-dash pass on protocol/ and pipeline/templates/ with the oracle run after each file (protocol-spec, templates, house-rules).
  - Owner decisions below, then: mark or publish the 21-defect records, point the page's hook link at hooks/, move the weight applier's default changelog out of docs/, close the held security item (writeup-checkable, weight-applier, security).
  - A lint config (ruff rule set) agreed with the owner, then fix what it reports (lint).
  - Live link and hub-asset check from a machine that can reach the site (page-links, page-build).
- **Deferred / out of scope:**
  - writeup-argument: already strong; the remaining gap is the source records, tracked under writeup-checkable.
  - local-check, tree-hygiene: at 8 or above; more work buys little.
  - Shipping the source system's gate code (goal.py) or shell reader: outside an extract by design (README.md:32).

## 6. Cost estimate

- Round 1: one worker, about 40-60k tokens, 30-45 min wall time, 10 min of owner review.
- Round 2: two slots, about 60-90k tokens, 45-90 min, plus owner decisions (15-30 min).
- To 9.0+ overall: Round 2 plus published run records for the defect story. To 10/10: not cost-effective for lint config, status and page-links; those cap at about 9.

## 7. Open questions for human judgment

1. The 21-defect tally and the private-system line counts on the page cannot be checked from this repo. Publish the run records, mark them as author-reported, or leave as is?
2. The page carries a contact email on purpose (allowlisted). Keep it?
3. The weight applier's default changelog path is inside `docs/`, the Pages folder. Move it, or keep it because the source system needs it there?
4. A security item is held for the owner (low severity, local CLI). Details are in the worker report, not here.
5. CLAUDE.md says "no pull request unless asked". This pass opens one because the polish run asks for it; close it if that was not wanted.
6. Which ruff rule set should the repo hold itself to?

## 8. Honesty checklist

- [x] Every CRAFT grade cites at least one specific piece of evidence
- [x] Every FIT grade cites the project objective it serves (or fails to serve)
- [x] Every WEIGHT has a one-line justification tied to the objectives (not uniform 3s)
- [x] OVERALL /100 is shown with its arithmetic and is not a round ten
- [x] Zero forbidden phrases (grep run before publishing)
- [x] At least one weakness per theme that is not at 10/10
- [x] Calibrated against this project's stated bar, not generic best practices
- [x] No flattery without evidence
- [x] Plan includes both low-cost wins (Round 1) and hard categories (Round 2, deferred)
