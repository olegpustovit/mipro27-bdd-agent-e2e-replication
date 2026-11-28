#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# ///
"""Paired comparisons of approaches on the same builds (amended analysis, see bench/plan/analysis-amendment.md).

For every pair of approaches and every build both ran, compare the first repetition:
- catches on bug builds (the one-run catch rule of score.py), and
- false alarms on healthy builds (in Moodle, the healthy build after the change).
Report both counts, the discordant pairs and an exact two-sided McNemar test.
"""
import argparse
from math import comb
import json
from pathlib import Path
import sys

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parents[1] / "runner")]
from cells import BENCH, cells
from ledger import Ledger, digest, file_digest, locked
from report import load_targets
from score import AGENTS, BASELINE, STALE, paired_units, proportion, read_cells


def mcnemar(b, c):
    """Exact two-sided McNemar p-value from the two discordant counts."""
    n = b + c
    if n == 0:
        return 1.0
    tail = sum(comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n
    return min(1.0, 2 * tail)


def pair(a_values, b_values):
    keys = sorted(set(a_values) & set(b_values))
    a = [a_values[k] for k in keys]
    b = [b_values[k] for k in keys]
    only_a = sum(x and not y for x, y in zip(a, b))
    only_b = sum(y and not x for x, y in zip(a, b))
    return {"builds": len(keys), "a": sum(a), "b": sum(b), "only_a": only_a, "only_b": only_b,
            "a_rate": proportion(sum(a), len(keys), interval=True),
            "b_rate": proportion(sum(b), len(keys), interval=True),
            "difference": (sum(a) - sum(b)) / len(keys) if keys else None,
            "mcnemar_p": mcnemar(only_a, only_b)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", type=Path, default=BENCH / "plan/plan.json")
    parser.add_argument("--ledger", type=Path, default=BENCH / "ledger")
    args = parser.parse_args()
    plan_bytes = args.plan.read_bytes()
    plan = json.loads(plan_bytes)
    with locked(args.ledger):
        ledger = Ledger(args.ledger)
        ledger_hash = file_digest(ledger.path)
    targets, targets_hash = load_targets()
    results, excluded, invalid = read_cells(cells(plan), ledger.history, targets)
    if excluded or invalid:
        parser.error("comparisons need a complete ledger with every cell valid")
    units, unpaired = paired_units(results)

    def build(key):  # the build a cell ran on, without the approach
        app, version, scenario, change, phase, _arm = key
        return (app, version, scenario, change, phase)

    catches, alarms = {}, {}
    for key, unit in units.items():
        catches.setdefault((key[0], key[5]), {})[build(key)] = unit["one_run"]
    for (key, condition), cell in results.items():
        if condition != "healthy" or (key[0] == "mdl" and key[4] != "post"):
            continue
        alarms.setdefault((key[0], key[5]), {})[build(key)] = cell["outcomes"][0] != "correct"

    comparisons = []
    for app in ("pay", "mdl"):
        for agent in AGENTS:
            for other in (BASELINE[app], STALE[app]):
                comparisons.append({
                    "app": app, "a": agent, "b": other,
                    "catches": pair(catches[(app, agent)], catches[(app, other)]),
                    "false_alarms": pair(alarms[(app, agent)], alarms[(app, other)]),
                })
    # Holm correction over every test reported (catches and false alarms of all pairs).
    tests = [(c, field) for c in comparisons for field in ("catches", "false_alarms")]
    order = sorted(range(len(tests)), key=lambda i: tests[i][0][tests[i][1]]["mcnemar_p"])
    running = 0.0
    for rank, i in enumerate(order):
        comparison, field = tests[i]
        running = max(running, min(1.0, (len(tests) - rank) * comparison[field]["mcnemar_p"]))
        comparison[field]["holm_p"] = running
    print(json.dumps({"ledger_sha256": ledger_hash, "ledger_head_sha256": ledger.head,
                      "plan_sha256": digest(plan_bytes), "targets_sha256": targets_hash,
                      "unit": "build (first repetition)", "comparisons": comparisons},
                     indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
