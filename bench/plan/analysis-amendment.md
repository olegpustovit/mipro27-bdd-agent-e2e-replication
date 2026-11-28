# Analysis amendment (28 Nov 2026, after the runs, before the paper)

## What changes
The frozen plan judged each agent against absolute reference levels: at least 95% catch retention and at most 1.5%
false alarms, with a three-way verdict from Wilson intervals. That measurement cannot work at this study's size. With
60 healthy builds per agent, even an agent with no false alarm has a Wilson upper bound of about 6%, above 1.5%, so
the verdict can never be "good enough". Pooling the three repetitions does not fix it, because the false alarms
cluster in a few scenarios. About 200 healthy builds over different scenarios would be needed (bench/plan/levels.md).

The analysis therefore becomes comparative, as in accepted MIPRO SSE comparison studies: each agent is compared with
the up-to-date and with the not-updated step definitions on the same builds (first repetition), for catches on bug
builds and false alarms on healthy builds. Each comparison gives both counts, the discordant builds and an exact
two-sided McNemar test, with Holm correction over all 24 tests. The reference levels are no longer used for a verdict.

## What does not change
No run, item, scenario, bug, target, model or outcome rule changes. Every number comes from the same 2,394 runs
(ledger head 546e0433f873). The frozen plan and its earlier verdicts stay published in this repository's releases.

## Files
- bench/scoring/compare.py: the paired comparisons.
- bench/plan/comparisons.json: their output.
- bench/plan/results.json: the frozen descriptive results (catch and false-alarm counts with Wilson intervals).
