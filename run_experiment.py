#!/usr/bin/env python3
"""Pilot comparison: researcher-written tests vs LLM-generated tests.

Google Colab:
    !pip install matplotlib pandas
    !python run_experiment.py

No network is required after those packages are present. matplotlib and
pandas are optional; the script still writes results.csv and results.json.
"""
from __future__ import annotations

import inspect
import json
import sys
import time
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from src import subjects as S
from src.mutants import MUTANTS, POOLS
from tests.manual_tests import MANUAL
from tests.ai_tests import AI

OUT = ROOT / "results"
OUT.mkdir(exist_ok=True)

NAMES = list(MUTANTS)


def call(fn, args):
    if not isinstance(args, tuple):
        args = (args,)
    try:
        return ("ok", fn(*args))
    except Exception as exc:
        return ("err", type(exc).__name__)


def equivalent(orig, mutant, pool):
    return all(call(orig, a) == call(mutant, a) for a in pool)


def run_test(test_fn):
    try:
        test_fn()
        return True
    except Exception:
        return False


def suite_passes(tests, name, impl):
    original = getattr(S, name)
    setattr(S, name, impl)
    try:
        return all(run_test(t) for t in tests)
    finally:
        setattr(S, name, original)


def kills(tests, name, orig, mutant):
    """A kill requires a pass on the original and a fail on the mutant."""
    if not suite_passes(tests, name, orig):
        return False
    return not suite_passes(tests, name, mutant)


def per_test_kills(tests, name, orig, mutants):
    """Return {test_name: set(mutant_id)} for tests that pass on the original."""
    killed = {}
    for t in tests:
        if not suite_passes([t], name, orig):
            killed[t.__name__] = set()
            continue
        got = set()
        for mid, mut in mutants:
            if not suite_passes([t], name, mut):
                got.add(mid)
        killed[t.__name__] = got
    return killed


def redundant_count(kill_map):
    names = list(kill_map)
    n = 0
    for i, name in enumerate(names):
        others = set()
        for j, other in enumerate(names):
            if i != j:
                others |= kill_map[other]
        if kill_map[name] <= others:
            n += 1
    return n


def line_coverage(name, tests):
    fn = getattr(S, name)
    lines, start = inspect.getsourcelines(fn)
    executable = set()
    for offset, line in enumerate(lines):
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or '"' * 3 in stripped:
            continue
        if stripped.startswith("def "):
            continue
        executable.add(start + offset)
    # docstring block: drop lines between the def and the first code line roughly
    # getsourcelines includes the docstring; remove a contiguous docstring.
    text = "".join(lines)
    if '"""' in text:
        body = text.split('"""', 2)
        if len(body) >= 3:
            doc_lines = body[1].count("\n") + 1
            # def line is start; docstring occupies the next doc_lines
            for ln in range(start + 1, start + 1 + doc_lines):
                executable.discard(ln)

    seen = set()

    def tracer(frame, event, arg):
        if event == "line" and frame.f_code.co_name == name and frame.f_code.co_filename.endswith("subjects.py"):
            seen.add(frame.f_lineno)
        return tracer

    original = getattr(S, name)
    sys.settrace(tracer)
    try:
        for t in tests:
            try:
                t()
            except Exception:
                pass
    finally:
        sys.settrace(None)
        setattr(S, name, original)
    hit = seen & executable
    denom = len(executable) or 1
    return len(hit), denom, round(100.0 * len(hit) / denom, 1)


def median_ms(tests, name, repeats=30):
    orig = getattr(S, name)
    samples = []
    for _ in range(repeats):
        t0 = time.perf_counter()
        suite_passes(tests, name, orig)
        samples.append((time.perf_counter() - t0) * 1000.0)
    samples.sort()
    return round(samples[len(samples) // 2], 4)


def main():
    rows = []
    excluded = []
    summary = {
        "manual": {"tests": 0, "killed": 0, "faults": 0, "redundant": 0, "cov_num": 0, "cov_den": 0, "ms": []},
        "ai": {"tests": 0, "killed": 0, "faults": 0, "redundant": 0, "cov_num": 0, "cov_den": 0, "ms": []},
    }
    both = only_m = only_a = neither = 0

    for name in NAMES:
        orig = getattr(S, name)
        live = []
        for mid, mut in MUTANTS[name]:
            if equivalent(orig, mut, POOLS[name]):
                excluded.append(f"{name}.{mid}")
            else:
                live.append((mid, mut))
        manual_tests = MANUAL[name]
        ai_tests = AI[name]
        m_map = per_test_kills(manual_tests, name, orig, live)
        a_map = per_test_kills(ai_tests, name, orig, live)
        m_killed = set()
        a_killed = set()
        for mid, mut in live:
            mk = kills(manual_tests, name, orig, mut)
            ak = kills(ai_tests, name, orig, mut)
            m_killed.add(mid) if mk else None
            a_killed.add(mid) if ak else None
            if mk and ak:
                both += 1
            elif mk:
                only_m += 1
            elif ak:
                only_a += 1
            else:
                neither += 1
            rows.append({
                "function": name,
                "mutant": mid,
                "manual_killed": mk,
                "ai_killed": ak,
            })
        m_hit, m_den, m_pct = line_coverage(name, manual_tests)
        a_hit, a_den, a_pct = line_coverage(name, ai_tests)
        m_ms = median_ms(manual_tests, name)
        a_ms = median_ms(ai_tests, name)
        summary["manual"]["tests"] += len(manual_tests)
        summary["ai"]["tests"] += len(ai_tests)
        summary["manual"]["killed"] += len(m_killed)
        summary["ai"]["killed"] += len(a_killed)
        summary["manual"]["faults"] += len(live)
        summary["ai"]["faults"] += len(live)
        summary["manual"]["redundant"] += redundant_count(m_map)
        summary["ai"]["redundant"] += redundant_count(a_map)
        summary["manual"]["cov_num"] += m_hit
        summary["manual"]["cov_den"] += m_den
        summary["ai"]["cov_num"] += a_hit
        summary["ai"]["cov_den"] += a_den
        summary["manual"]["ms"].append(m_ms)
        summary["ai"]["ms"].append(a_ms)
        rows.append({
            "function": name,
            "mutant": "_coverage",
            "manual_killed": m_pct,
            "ai_killed": a_pct,
        })

    faults = summary["manual"]["faults"]
    table = []
    for arm in ("manual", "ai"):
        s = summary[arm]
        cov = round(100.0 * s["cov_num"] / s["cov_den"], 1) if s["cov_den"] else 0
        rate = round(100.0 * s["killed"] / faults, 1) if faults else 0
        med = sorted(s["ms"])[len(s["ms"]) // 2]
        table.append({
            "arm": arm,
            "tests": s["tests"],
            "faults": faults,
            "faults_detected": s["killed"],
            "fault_detection_rate_pct": rate,
            "line_coverage_pct": cov,
            "redundant_tests": s["redundant"],
            "median_suite_ms": med,
        })

    overlap = {"both": both, "manual_only": only_m, "ai_only": only_a, "neither": neither, "excluded_equivalent": excluded}
    payload = {"table": table, "overlap": overlap, "rows": rows, "note": "Pilot. AI arm is this session's LLM, not ChatGPT/Gemini."}

    (OUT / "results.json").write_text(json.dumps(payload, indent=2))
    lines = ["function,mutant,manual_killed,ai_killed"]
    for r in rows:
        if r["mutant"] == "_coverage":
            continue
        lines.append(f"{r['function']},{r['mutant']},{int(r['manual_killed'])},{int(r['ai_killed'])}")
    (OUT / "kill_matrix.csv").write_text("\n".join(lines) + "\n")
    (OUT / "summary.csv").write_text(
        "arm,tests,faults,faults_detected,fault_detection_rate_pct,line_coverage_pct,redundant_tests,median_suite_ms\n"
        + "\n".join(
            f"{t['arm']},{t['tests']},{t['faults']},{t['faults_detected']},{t['fault_detection_rate_pct']},{t['line_coverage_pct']},{t['redundant_tests']},{t['median_suite_ms']}"
            for t in table
        )
        + "\n"
    )

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        labels = ["Fault detection %", "Line coverage %"]
        manual_vals = [table[0]["fault_detection_rate_pct"], table[0]["line_coverage_pct"]]
        ai_vals = [table[1]["fault_detection_rate_pct"], table[1]["line_coverage_pct"]]
        import numpy as np
        x = np.arange(len(labels))
        w = 0.36
        fig, ax = plt.subplots(figsize=(7.2, 4.2))
        ax.bar(x - w / 2, manual_vals, w, label="Manual", color="#4F46E5")
        ax.bar(x + w / 2, ai_vals, w, label="LLM", color="#0EA5E9")
        ax.set_xticks(x, labels)
        ax.set_ylim(0, 100)
        ax.set_ylabel("Percent")
        ax.set_title("Pilot: manual vs LLM unit tests")
        ax.legend()
        for i, (m, a) in enumerate(zip(manual_vals, ai_vals)):
            ax.text(i - w / 2, m + 1.5, str(m), ha="center", fontsize=9)
            ax.text(i + w / 2, a + 1.5, str(a), ha="center", fontsize=9)
        fig.tight_layout()
        fig.savefig(OUT / "comparison.png", dpi=140)
        plt.close()
    except Exception as exc:
        (OUT / "plot_error.txt").write_text(traceback.format_exc())

    print(json.dumps({"table": table, "overlap": overlap}, indent=2))


if __name__ == "__main__":
    main()
