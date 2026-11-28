# Corrections (28 Nov 2026)

Earlier text in this repository and in the plan-3 release notes overstated what happened before the counted runs.

- The first counted agent run started 27 Nov 18:11:40 UTC; the first counted coded run started 23:05:16 UTC. 72 counted
  agent runs (18:11 to 19:51 UTC) predate the plan-3 release. Their images, models, tools and agent inputs are unchanged.
- Payment step definitions were repaired in four scenarios between 21:24 and 22:59 UTC, after trial runs showed coded
  tests failing on healthy builds or missing their bug. No check was removed or weakened. The up-to-date step
  definitions' catches and zero false alarms are therefore a precondition of the comparison.
- Moodle unit S047 was excluded at 21:58 UTC, after its coded test had passed on the bug build in trial runs.
- In the 5-repeat check (1,425 runs) two cells differed in one run each. Both were addressed and 70 further runs gave
  the expected result. Not-updated and old step definitions do not pass every healthy build; they break by design.
- 71 recorded attempts on earlier setups (6 invalid) and 8 interrupted runs are not counted.
