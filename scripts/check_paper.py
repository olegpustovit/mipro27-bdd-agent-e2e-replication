#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""Recompute the paper's numbers from the run ledger and compare them with the published values.

Run from anywhere:  uv run scripts/check_paper.py

1. Re-runs the frozen scoring code (bench/scoring/report.py and compare.py) on bench/ledger. The ledger's
   hash chain and every raw artifact hash are verified on the way. The fresh output must equal the stored
   bench/plan/results.json and bench/plan/comparisons.json.
2. Derives every table value of the paper from the fresh output and compares it with the value printed in
   the paper (bench/plan/paper-values.json): Tables III and IV (counts, Wilson 95% intervals, best of 3,
   any of 3), the 24 Holm-corrected McNemar p values, the cost table and the numbers quoted in the text.

Any of 3 is computed from the per-cell outcomes: a healthy build counts when any of its three runs did not
pass. (The field best_of_3_false_alarms in results.json means "none of the three runs passed" and is not used.)

Prints PASS or FAIL per item and exits with status 1 on any FAIL. Offline, standard library only.
"""
from collections import defaultdict
import json
import re
from math import sqrt
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
BENCH = ROOT / "bench"
PLAN = BENCH / "plan"
AGENTS = ("luna", "terra", "sol")
failures = []


def check(label, expected, actual):
    ok = expected == actual
    print(f"{'PASS' if ok else 'FAIL'}  {label}: paper {expected!r}" + ("" if ok else f", recomputed {actual!r}"))
    if not ok:
        failures.append(label)


def wilson(k, n, z=1.959963984540054):
    if n == 0:
        return (0.0, 1.0)
    p = k / n
    centre = p + z * z / (2 * n)
    half = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    denominator = 1 + z * z / n
    return (max(0.0, (centre - half) / denominator), min(1.0, (centre + half) / denominator))


def with_interval(k, n):
    low, high = wilson(k, n)
    return f"{k}/{n} ({round(100 * low)}–{round(100 * high)}%)"


def p_text(p, printed):
    """Format p the way the paper prints it, at the precision of the printed value."""
    if printed == "<0.001":
        return "<0.001" if p < 0.001 else f"{p:.3f}"
    if printed == "1":
        return "1" if round(p, 2) == 1 else f"{p:.2g}"
    decimals = len(printed.split(".")[1])
    return f"{p:.{decimals}f}"


def run_json(script, *args):
    result = subprocess.run([sys.executable, str(script), *args], cwd=ROOT, capture_output=True, text=True)
    if result.returncode != 0:
        sys.exit(f"{script.relative_to(ROOT)} failed:\n{result.stderr}")
    return json.loads(result.stdout)


def main():
    attempts = BENCH / "ledger/attempts.jsonl"
    if not attempts.exists():
        sys.exit("bench/ledger/attempts.jsonl is missing: the run ledger is required (see REPRODUCE.md)")
    paper = json.loads((PLAN / "paper-values.json").read_text(encoding="utf-8"))

    print("== 1. Frozen scoring code re-run on the ledger")
    results = run_json(BENCH / "scoring/report.py", "--plan", str(PLAN / "plan.json"),
                       "--ledger", str(BENCH / "ledger"), "--metadata", str(PLAN / "scoring-metadata.json"))
    comparisons = run_json(BENCH / "scoring/compare.py", "--plan", str(PLAN / "plan.json"),
                           "--ledger", str(BENCH / "ledger"))
    for name, fresh in (("results.json", results), ("comparisons.json", comparisons)):
        stored = json.loads((PLAN / name).read_text(encoding="utf-8"))
        check(f"bench/plan/{name} equals the fresh recomputation", True, fresh == stored)
    check("ledger head (chain verified)", "546e0433f873", results["ledger_head_sha256"][:12])

    records = [json.loads(line) for line in attempts.read_text(encoding="utf-8").splitlines()]
    check("measured runs", paper["text"]["measured_runs"], len(records))
    check("agent runs", paper["text"]["agent_runs"], sum(r["arm"] in AGENTS for r in records))
    check("invalid runs (package integrity; every counted run is valid)", 0, sum(not r["valid"] for r in records))

    # Per (app, arm): first-repetition catches, best of 3, false alarms, any of 3.
    units = defaultdict(list)
    for unit in results["paired_scenarios"]:
        units[(unit["app"], unit["arm"])].append(unit)
    healthy = defaultdict(list)
    for cell in results["cells"]:
        if cell["condition"] == "healthy" and (cell["app"] == "pay" or cell["phase"] == "post"):
            healthy[(cell["app"], cell["arm"])].append(cell)

    def row(app, arm, columns):
        caught = [u["one_run"] for u in units[(app, arm)]]
        best = [u["best_of_3"] for u in units[(app, arm)]]
        first = [c["outcomes"][0] != "correct" for c in healthy[(app, arm)]]
        anyrun = [any(o != "correct" for o in c["outcomes"]) for c in healthy[(app, arm)]]
        values = {"caught": with_interval(sum(caught), len(caught)),
                  "false_alarms": with_interval(sum(first), len(first)),
                  "best_of_3": f"{sum(best)}/{len(best)}",
                  "any_of_3": f"{sum(anyrun)}/{len(anyrun)}"}
        return [values[c] for c in columns]

    for key, app, title in (("table_iii_payment", "pay", "Table III (payment)"),
                            ("table_iv_moodle", "mdl", "Table IV (Moodle)")):
        print(f"\n== 2. {title}")
        table = paper[key]
        for arm, printed in table["rows"].items():
            for column, expected, actual in zip(table["columns"], printed, row(app, arm, table["columns"])):
                check(f"{title} {arm} {column}", expected, actual)

    print("\n== 3. Holm-corrected McNemar p values (24 tests, Section IV text)")
    holm = paper["holm_p"]
    by_key = {(c["app"], c["b"], c["a"]): c for c in comparisons["comparisons"]}
    tests = [(c, m) for c in comparisons["comparisons"] for m in ("catches", "false_alarms")]
    check("number of Holm-corrected tests", 24, len(tests))
    for c, m in tests:
        t = c[m]
        print(f"      {c['app']} {c['a']:5} vs {c['b']:8} {m:12}  {t['a']:>2} vs {t['b']:>2} of {t['builds']}, "
              f"discordant {t['only_a']}/{t['only_b']}, raw p {t['mcnemar_p']:.4g}, Holm p {t['holm_p']:.4g}")
    for label, claim in holm["claims"].items():
        words = label.split()
        app, other, kind = words[0], words[1], words[-1]
        measures = [words[2]] if len(words) == 4 else ["catches", "false_alarms"]
        group = [c[m]["holm_p"] for c, m in tests if c["app"] == app and c["b"] == other and m in measures
                 and c[m]["a"] != c[m]["b"]]
        if kind == "min":
            lowest = min(group)  # exact: the bound must hold without rounding
            check(f"Holm p {label} ({claim['text']}; lowest is {lowest:.4g})",
                  f">= {claim['at_least']}", f">= {claim['at_least']}" if lowest >= float(claim["at_least"])
                  else f"{lowest:.4g}")
        else:
            low, high = claim["range"]
            check(f"Holm p {label} ({claim['text']})", [low, high],
                  [p_text(min(group), low), p_text(max(group), high)])
    equal = [f"{c['app']} {c['b']} {c['a']} {m}" for c, m in tests if c[m]["a"] == c[m]["b"]]
    check("comparisons with equal counts", sorted(holm["equal_counts"]), sorted(equal))
    for label, printed_row in holm["rows"].items():
        app, other, measure = label.split()
        for agent, printed in zip(holm["columns"], printed_row):
            test = by_key[(app, other, agent)][measure]
            check(f"Holm p {app} {agent} vs {other} {measure}", printed, p_text(test["holm_p"], printed))
    for key, app, title in (("table_iii_payment", "pay", "Table III"), ("table_iv_moodle", "mdl", "Table IV")):
        stale = {"pay": "sd-stale", "mdl": "sd-old"}[app]
        marked = sorted([c["a"], {"catches": "caught", "false_alarms": "false_alarms"}[m]] for c, m in tests
                        if c["app"] == app and c["b"] == stale and c[m]["holm_p"] < 0.05)
        check(f"{title} cells marked * (Holm p < 0.05 against outdated)",
              sorted(paper[key]["significant_vs_outdated"]["cells"]), marked)
    others = [f"{c['app']} {c['a']} vs {c['b']} {m}" for c, m in tests
              if c["b"] in ("sd-cur", "sd-new", "sd-stale") and c[m]["holm_p"] < 0.05]
    check("no significant difference outside Moodle-vs-outdated", [], others)

    print("\n== 4. Table V: cost of the step-definition update attempts")
    # Agent suite cost recomputed from the ledger: tokens of the first-repetition healthy runs
    # of all 20 payment scenarios on one version.
    suite = defaultdict(lambda: {"tokens": 0, "input": 0, "cached": 0, "minutes": 0.0, "runs": 0})
    for r in records:
        item = r["item_id"].split(".")
        if item[0] == "pay" and item[3] == "healthy" and item[-1] == "r1" and r["arm"] in AGENTS:
            s = suite[(item[1], r["arm"])]
            s["tokens"] += r["tokens"]["input"] + r["tokens"]["output"]
            s["input"] += r["tokens"]["input"]
            s["cached"] += r["tokens"]["cached"]
            s["minutes"] += r["minutes"]
            s["runs"] += 1
    for (version, arm), s in suite.items():
        stored = next(x for x in results["suites"] if x["app"] == "pay" and x["version"] == version and x["arm"] == arm)
        check(f"suite {version} {arm}: 20 runs, tokens equal results.json",
              (20, stored["cost"]["one_run"]["tokens"]), (s["runs"], s["tokens"]))
    updates = {f"{u['version']} {u['session']}": u for u in results["maintenance"]}
    ratios = []
    for label, printed in paper["cost_table"]["rows"].items():
        update = updates[label]
        actual = [f"{update['tokens'] / 1e6:.2f}", f"{update['minutes']:.1f}"]
        for arm in AGENTS:
            ratio = update["tokens"] / suite[(update["version"], arm)]["tokens"]
            ratios.append(ratio)
            actual.append(f"{ratio:.2f}")
        for column, expected, value in zip(paper["cost_table"]["columns"], printed, actual):
            check(f"cost change {label.replace('v', '').replace(' ', ', attempt ')} {column}", expected, value)

    log = (PLAN / "p5-sessions.log").read_text(encoding="utf-8")
    used = {f"v{change}": int(session) for change, session in
            re.findall(r"P5 change-(\d) FIRST PASS: session (\d)", log)}
    expected_used = {k: v for k, v in paper["cost_table"]["used_attempts"].items() if k != "note"}
    check("update attempt the runs use (first to pass, bench/plan/p5-sessions.log)", expected_used, used)
    example = updates["v1 2"]
    check("worked example: change 1, attempt 2", paper["text"]["cost_example_change_1_attempt_2"],
          [f"{example['tokens'] / 1e6:.2f}", f"{example['minutes']:.1f}"]
          + [f"{example['tokens'] / suite[('v1', arm)]['tokens']:.2f}" for arm in AGENTS])

    print("\n== 5. Numbers quoted in the text")
    text = paper["text"]
    values = list(suite.values())
    check("suite tokens range (M)", text["suite_tokens_millions"],
          [f"{min(s['tokens'] for s in values) / 1e6:.1f}", f"{max(s['tokens'] for s in values) / 1e6:.1f}"])
    shares = [100 * s["cached"] / s["input"] for s in values]
    check("suite cached input range (%)", text["suite_cached_input_percent"], [f"{min(shares):.0f}", f"{max(shares):.0f}"])
    check("suite minutes range", text["suite_minutes"],
          [f"{min(s['minutes'] for s in values):.0f}", f"{max(s['minutes'] for s in values):.0f}"])
    tokens = [u["tokens"] for u in results["maintenance"]]
    minutes = [u["minutes"] for u in results["maintenance"]]
    check("update tokens range (M)", text["update_tokens_millions"], [f"{min(tokens) / 1e6:.1f}", f"{max(tokens) / 1e6:.1f}"])
    check("update minutes range", text["update_minutes"], [f"{min(minutes):.0f}", f"{max(minutes):.0f}"])
    check("update cost in agent suite runs, range", text["update_in_suite_runs"], [f"{min(ratios):.1f}", f"{max(ratios):.1f}"])

    luna = [r for r in records if r["item_id"].startswith("mdl.") and r["arm"] == "luna"]
    check("Luna Moodle runs where it said it could not decide", text["luna_moodle_unresolved_runs"],
          f"{sum(r['unresolved_cause'] == 'agent_declared' for r in luna)}/{len(luna)}")
    pre = {arm: sum(c["outcomes"][0] != "correct" for c in results["cells"]
                    if c["app"] == "mdl" and c["arm"] == arm and c["condition"] == "healthy" and c["phase"] == "pre")
           for arm in AGENTS}
    check("Moodle healthy builds before the change that failed (first repetition)",
          text["moodle_pre_change_healthy_failures"], pre)
    recurring = sum(all(o != "correct" for o in c["outcomes"]) for c in healthy[("pay", "sol")]
                    if c["outcomes"][0] != "correct")
    check("Sol's payment false alarms (first run) that recur in all three runs",
          text["sol_payment_false_alarms_recur_in_every_run"], recurring)
    stale = {v: sum(c["outcomes"][0] != "correct" for c in healthy[("pay", "sd-stale")] if c["version"] == v)
             for v in ("v1", "v2")}
    check("payment scenarios broken by change 1 and change 2 (outdated step definitions)", {"v1": 4, "v2": 8}, stale)
    on_stale = {c["a"]: (c["catches"]["a"], c["false_alarms"]["a"])
                for c in comparisons["comparisons"] if c["app"] == "pay" and c["b"] == "sd-stale"}
    check("agents on the 40 changed payment builds: catches 36–38, false alarms 1–3",
          ((36, 38), (1, 3)), ((min(v[0] for v in on_stale.values()), max(v[0] for v in on_stale.values())),
                               (min(v[1] for v in on_stale.values()), max(v[1] for v in on_stale.values()))))
    alarms = [c["scenario"] for arm in AGENTS for c in healthy[("pay", arm)] if c["outcomes"][0] != "correct"]
    check("payment agent false alarms: total, from hold-out scenarios, most in one scenario", (7, 6, 4),
          (len(alarms), sum(s.startswith("hold-") for s in alarms), max(alarms.count(s) for s in set(alarms))))
    missed_pass = sum(1 for c in results["cells"] if c["app"] == "pay" and c["condition"] == "bug"
                      and "missed" in c["outcomes"])
    check("payment bug builds that any setup passed", 0, missed_pass)

    print("\n== 6. Abstract")
    abstract = paper["abstract"]
    claim = lambda key: (f"abstract: {abstract[key]['text']}", abstract[key]["value"])
    caught = [c["catches"]["a"] for c in comparisons["comparisons"] if c["app"] == "pay" and c["b"] == "sd-cur"]
    total = {c["catches"]["builds"] for c in comparisons["comparisons"] if c["app"] == "pay" and c["b"] == "sd-cur"}
    check(*claim("pay_agents_caught"), [str(min(caught)), str(max(caught)), "/".join(map(str, sorted(total)))])
    check(*claim("pay_agents_vs_updated_significant"),
          [c["a"] for c in comparisons["comparisons"] if c["app"] == "pay" and c["b"] == "sd-cur"
           and c["catches"]["holm_p"] < 0.05])
    gaps = {}
    for app, stale in (("pay", "sd-stale"), ("mdl", "sd-old")):
        rows = [c["false_alarms"] for c in comparisons["comparisons"] if c["app"] == app and c["b"] == stale]
        gaps[app] = [rows[0]["b"], rows[0]["builds"], min(r["a"] for r in rows), max(r["a"] for r in rows)]
    check(*claim("outdated_more_false_alarms_than_agents"), gaps)
    check(*claim("false_alarms_significant_vs_outdated"),
          {app: sorted(c["a"] for c in comparisons["comparisons"] if c["app"] == app and c["b"] == stale
                       and c["false_alarms"]["holm_p"] < 0.05) for app, stale in (("pay", "sd-stale"), ("mdl", "sd-old"))})
    check(*claim("mdl_catches_significant_vs_outdated"),
          sorted(c["a"] for c in comparisons["comparisons"] if c["app"] == "mdl" and c["b"] == "sd-old"
                 and c["catches"]["holm_p"] < 0.05))
    check(*claim("mdl_frontier"), [row("mdl", "sol", ["caught"])[0].split()[0], row("mdl", "sol", ["false_alarms"])[0].split()[0]])
    check(*claim("update_in_suite_runs"), [f"{min(ratios):.1f}", f"{max(ratios):.1f}"])

    print(f"\n{'ALL PASS' if not failures else f'{len(failures)} FAIL'}")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
