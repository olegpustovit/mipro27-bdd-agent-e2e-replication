# Replication package: LLM Browser Agents or Step Definitions in Behavior-Driven Testing

Replication package for the paper "LLM Browser Agents or Step Definitions in Behavior-Driven Testing: An Empirical
Comparison" (MIPRO 2027, Software and Systems Engineering). The study runs the same Gherkin scenarios on the same
builds through five setups: updated step definitions, outdated step definitions, and the browser agents Luna, Terra
and Sol. Every scenario runs on a healthy build and on a build with one bug, three times each: 2,394 measured runs
on 27-28 Nov 2026.

Everything the paper reports comes from the folder `bench/`. Some code under `study/`, `adapters/`, `scripts/`,
`manifests/` and `docker/` is shared with `bench/` (see [Shared code](#shared-code-outside-bench)). Other top-level
folders hold earlier campaigns that the paper does not use (see [Not used by the paper](#not-used-by-the-paper)).

## Check the paper's numbers (one command)

Requires [uv](https://docs.astral.sh/uv/). Offline, Python standard library only, a few seconds.

```sh
uv run scripts/check_paper.py
```

The script re-runs the frozen scoring code on the run ledger. On the way it verifies the ledger's hash chain and the
hash of every raw run file. It then checks that:

- the fresh output equals the stored `bench/plan/results.json` and `bench/plan/comparisons.json`;
- Tables III and IV match: catches and false alarms in the first run with Wilson 95% intervals, "caught, any run",
  "false alarm, any run", and the significance stars of Table IV and Fig. 3;
- all 24 Holm-corrected McNemar p values match;
- Table V (cost of the step-definition updates) and the numbers quoted in the text match.

"Caught, any run" is the field `best_of_3` in `results.json`: the bug was caught in one of the three runs and the
same setup got past the targeted step on the healthy build in one of its runs. "False alarm, any run" is counted from
the per-run outcomes in `cells`: a healthy build counts when any of its three runs did not pass. The field
`best_of_3_false_alarms` in `results.json` means something else (none of the three runs passed) and is not used.

The script prints PASS or FAIL for each item and exits with status 1 if any item fails. The values it expects are
the values printed in the paper, listed in `bench/plan/paper-values.json`. The output for this release is in
`results/check-paper.txt`.

## From the paper to the files

| Paper item | Files |
|---|---|
| Table I, payment interface changes (19 edits) | `bench/apps/pay/specs/change-1.md`, `change-2.md` (the specifications), `bench/apps/pay/edit-map.md` (edit by edit), `bench/apps/pay/v1.patch`, `v2.patch` (applied to Cypress Real World App commit `0729f68`) |
| Table II, Moodle changes | `bench/apps/moodle/changes.json` (all 21 mined changes; the five with `"decision": "chosen"` are B01 = MDL-85795, B04 = MDL-87662, B05 = MDL-81608, B07 = MDL-87834, B15 = MDL-85281, with their before and after commits), `bench/apps/moodle/README.md` (how they were selected), `bench/plan/PLAN.html` (selection rule and the two excluded cases) |
| Table III (payment) and Table IV (Moodle) | `bench/plan/results.json`: `paired_scenarios` (one entry per bug case and setup: `one_run`, `best_of_3`), `cells` (outcomes of the three runs for each build and setup), `by_app_arm` (rates and Wilson intervals). Recomputed by `bench/scoring/report.py` |
| Holm-corrected p values (24 tests, Section IV) | `bench/plan/comparisons.json` (for each test: both counts, discordant builds, exact McNemar p, Holm p), produced by `bench/scoring/compare.py` |
| Table V, cost of the updates | `bench/plan/scoring-metadata.json` (`updates`: tokens and minutes of each update attempt), `bench/plan/results.json` (`maintenance`: the same attempts divided by one agent run of the suite, `break_even` with mode `one_run`; `suites`: the token cost of one suite run) |
| Fig. 1, study design and scoring | `bench/plan/PLAN.html` (design), `bench/scoring/score.py` (scoring rules: catch at the targeted step, false alarm on a healthy build), `bench/plan/targets.json` (the targeted step of every bug) |
| Fig. 2, worked example | scenario `bank-delete` in `study/scenarios.feature`; bug `bench/bugs/pay-bank-delete/`; step definition `bench/stepdefs/pay/v2/steps.mjs` (step "is visibly marked deleted"); agent run `bench/ledger/raw/pay.v2.bank-delete.bug.terra.r1/` (`answer.json` holds the answer and reason, `codex.jsonl` the agent's actions) |
| Fig. 3, catches and false alarms | the same data as Tables III and IV (first run); the asterisks are the Holm p values below 0.05 in `comparisons.json` |
| Each measured run | `bench/ledger/attempts.jsonl` (2,394 records, hash-chained, one per run) and `bench/ledger/raw/<run>/1/` (agent runs: prompt, answer, agent and browser logs; coded runs: Cucumber or Behat result) |

Run IDs read `app.version.scenario.condition.setup.repetition`, for example `pay.v2.bank-delete.bug.terra.r1`.
Moodle runs read `mdl.change.scenario.phase.condition.setup.repetition`, where the phase is `pre` or `post` (before or
after the developers' change). Setup names in the files: `sd-cur` and `sd-stale` are the updated and outdated payment
step definitions, `sd-new` and `sd-old` the Moodle developers' step definitions from after and before the change,
`luna`, `terra` and `sol` the agents.

### Bugs (37)

`bench/bugs/` has one folder per bug: 20 payment bugs (`pay-<scenario>`) and 19 Moodle folders (`mdl-<change>-<scenario>`).
Two Moodle folders are not among the paper's 37 bugs: `mdl-B05-S044` (the scenario has 136 steps, more than the
250 tool calls an agent may use) and `mdl-B05-S047` (the developers' test passes on the bug build). They were
excluded before the measured runs (`bench/plan/PLAN.html`, plan-3) and have no runs in the ledger.

Each folder holds `source.md` (the public bug report the bug re-creates, with its link), `symptom.md` (what goes wrong),
`patch.diff` (the bug), `applies-to.json` (the versions it applies to) and `check.mjs` (the independent check that
confirms the bug without any of the compared setups). `bench/plan/bug-checks.jsonl` records those checks.

### Scenarios, step definitions, prompt, models

| Item | Files |
|---|---|
| Payment scenarios (20) | 12 original: `study/scenarios.feature` (10, one tag per scenario) and `bench/scenarios/pay/social-like.feature`, `social-comment.feature`; 8 hold-out: `bench/scenarios/pay/hold-out/hold-01.feature` to `hold-08.feature` |
| Moodle scenarios (17 cases, 14 scenarios) | `bench/scenarios/moodle/<change>/<scenario>.pre.feature` and `.post.feature` (text quoted from Moodle's feature files) |
| Payment step definitions | v0: `study/steps.mjs`, `actions.mjs`, `locators.mjs`, `world.mjs` and `bench/stepdefs/pay/v0/`; v1 and v2: `bench/stepdefs/pay/v1/`, `v2/`. `SESSION.md` in v1 and v2 records the update attempt whose code the runs use (change 1: attempt 2, the first to finish; change 2: attempt 1); `bench/plan/p5-sessions.log` lists all six attempts |
| Moodle step definitions | the developers' own Behat step definitions at the before and after commits in `bench/apps/moodle/changes.json`, run by `bench/runner/coded/moodle.mjs` |
| Agent prompt | `bench/prompt/template.md` and `bench/prompt/glossary.md`; the practice scenarios used to write the prompt are in `bench/prompt/practice/` and are not part of the results |
| Agent runner | `bench/agent/` (Codex CLI with Playwright MCP as the only tool), `bench/runner/` (`run-item`, `worker.py`) |
| Models and versions | `bench/env.lock.json`: GPT-6 Luna (`gpt-6-luna`, medium effort), GPT-5.6 Terra (`gpt-5.6-terra`, medium), GPT-6.2 Sol (`gpt-6.2-sol`, high); Codex CLI 0.169.0, Playwright MCP 0.0.84, Playwright 1.65.0-alpha-2026-10-30, Node 24.22.1; image digests. Each ledger record repeats the model, effort, tool versions, image digests and prompt hash it used. Step-definition updates: Claude Opus 5.5 (`claude-opus-5-5`) in Claude Code (`bench/plan/scoring-metadata.json`) |
| Applications | Cypress Real World App commit `0729f68ac220f7cda4ad09c5693dba11d7c532c6` (fetched at build time, not included); Moodle `MOODLE_503_STABLE` commit `cfe123f26fc7071981fe949cb16cd5a08a8234f1` and the change commits above. Image builds: `bench/images/` |

### Study plan and analysis amendment

The plan was published as GitHub releases before the measured runs. Their timestamps are part of the record:

| Release | Published (UTC) | What it fixes |
|---|---|---|
| [`plan-1`](https://github.com/olegpustovit/mipro27-bdd-agent-e2e-replication/releases/tag/plan-1) | 2026-11-27 17:43:44 | first frozen plan |
| [`plan-2`](https://github.com/olegpustovit/mipro27-bdd-agent-e2e-replication/releases/tag/plan-2) | 2026-11-27 18:11:20 | amended after a 20-run pilot |
| [`plan-3`](https://github.com/olegpustovit/mipro27-bdd-agent-e2e-replication/releases/tag/plan-3) | 2026-11-27 23:05:03 | plan in force: 2,394 runs, Moodle S044 and S047 excluded |
| [`analysis-amendment-1`](https://github.com/olegpustovit/mipro27-bdd-agent-e2e-replication/releases/tag/analysis-amendment-1) | 2026-11-28 19:03:16 | paired comparisons with McNemar tests and Holm correction replace the fixed target levels |

Files: `bench/plan/PLAN.html` (the plan text), `plan.json` (every run item; sha256 in the plan-3 notes),
`targets.json` (targeted steps), `levels.md` (the target levels the amendment dropped), `analysis-amendment.md`,
`corrections.md` (timing notes published on 28 Nov), `bench/PRETASKS.md` (pre-task acceptance records).

The first counted runs started at 18:11:40 UTC on 27 Nov, after plan-2 and before plan-3; `bench/plan/corrections.md`
lists what that covers. Every record in the ledger names its plan and the harness commit it ran on.

## Re-running the study

`REPRODUCE.md`, section A, explains how to build the images and re-run all or part of the 2,394 runs. A rerun makes new
measurements with live models, so its outcomes will differ from the recorded ones.

## Shared code outside bench

`bench/` reuses some code from the earlier campaign. These folders are used by the paper's runs:

- `study/`: the payment scenarios (`scenarios.feature`) and the v0 step definitions (`steps.mjs`, `actions.mjs`,
  `locators.mjs`, `world.mjs`). Other files in `study/` belong to the earlier campaign.
- `adapters/moodle/`, `manifests/moodle.yaml`, `manifests/moodle/patches/`, `docker/moodle/`: building and running Moodle.
- `scripts/`: a few helpers that `bench/` imports (`scripts/fixture.mjs` and others), and `scripts/check_paper.py`.

## Not used by the paper

These folders hold earlier campaigns (1-18 Nov 2026) and follow-up work that the paper does not report. They stay in
the package unchanged, as the record of that work; [README-earlier.md](README-earlier.md) and `REPRODUCE.md`, section B,
describe them.

| Folder | What it holds |
|---|---|
| `data/` | payment-app campaigns A-D of 1 Nov 2026 |
| `experiment-4/` | a follow-up comparison of four agent configurations |
| `moodle-ledger/` | the Moodle campaign of 16 Nov and the payment follow-ups E and F of 18 Nov |
| `clock-recovery/` | re-graded traces of the 18 Nov follow-ups |
| `followups-2026-11/` | follow-up streams A-E (trace audit, seeded faults, Moodle replay, the "single set") |
| `results/` | reports and counts of the earlier campaigns (except `results/check-paper.txt`, the output of the paper check) |
| `provenance/` | how the earlier campaigns were launched and graded |
| `scripts/counts/`, `scripts/reproduce_counts.py`, `scripts/reproduce_single_set.py`, most of `scripts/` | count and analysis code for the earlier campaigns |
| `ui/`, `deploy/`, `docs/` | a local trace console and ledger contracts for the earlier campaigns |
| `bench/plan/review.md`, `scenario-review.md`, `smoke-report.md`, `exploratory-log.md`, `startup.json`, `gate.jsonl` | pre-task reviews and checks before the measured runs |

## Checksums

`RELEASE.SHA256SUMS` lists every tracked file except itself. From the repository root:

```sh
sha256sum --quiet -c RELEASE.SHA256SUMS
```

The earlier checksum files still verify: `followups.SHA256SUMS`, `results/moodle.SHA256SUMS` (from the root),
`experiment-4/EXECUTION.SHA256SUMS` and `clock-recovery/SHA256SUMS` (from their folders), and `data/SHA256SUMS`
(hashes of the decompressed campaign files; see `REPRODUCE.md`, section B).

## Licence

- Code is under the MIT licence (`LICENSE`): `bench/` code (`*.mjs`, `*.py`, the extensionless scripts in
  `bench/runner/`, `bench/tools/`, `bench/agent/`, `bench/scoring/`, `bench/smoke/`, `bench/sync/`, Makefiles and
  Dockerfiles), `scripts/`, `adapters/`, `study/*.mjs`, `provenance/orchestration/*.mjs` and `*.sh`, `docker/`,
  `deploy/`, `ui/`, `package.json`, `package-lock.json`.
- Data and text (run records, results, plans, scenarios written for the study, bug descriptions, documentation)
  are under CC BY 4.0 (`LICENSE-DATA`).
- Third-party material keeps its licence. Moodle source excerpts remain under the GNU GPL v3 or later: the Moodle bug
  patches `bench/bugs/mdl-*/patch.diff`, scenario text quoted from Moodle feature files (`bench/scenarios/moodle/`),
  `manifests/moodle/patches/` and the step-definition diffs in `moodle-ledger/blobs/`. The patches in
  `bench/apps/pay/` and `bench/bugs/pay-*/` modify the Cypress Real World App, which is MIT-licensed and is not included.

## Run status

The runs were made under the owner's direction without a pass of the internal Evidence gate; every record says
`status: exploratory-owner-directed` (see `AGENTS.md`). The paper describes the work as an exploratory comparison.
