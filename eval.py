"""
eval.py - a quality harness for the briefs SA Copilot produces.

It grades a brief two ways - the same approach you'd use to evaluate any LLM system:
  1. Code-based checks  - fast, deterministic structural/quality checks.
  2. LLM-as-judge       - rubric scoring of the harder-to-measure quality.

Run it on briefs you've already generated (no pipeline re-run needed):
    python3 eval.py                      # evaluates every output/*.md brief
    python3 eval.py output/brief_X.md    # evaluates one specific brief
"""
import os
import re
import sys
import glob
import json
from llm import ask, banner, trace, GREEN, YELLOW, RESET
import config

# --------------------------------------------------------------------------
# 1. CODE-BASED CHECKS (objective, free, instant)
# --------------------------------------------------------------------------
SECTION_KEYS = [
    ("Executive Summary", r"executive summary"),
    ("Company / Industry Context", r"context"),
    ("Where AI Can Create Value", r"create value|where ai"),
    ("Prioritized Use-Case Shortlist", r"prioriti[sz]ed|shortlist"),
    ("Solution & Architecture", r"architecture"),
    ("Risks & Discovery Questions", r"discovery question"),
    ("Next Steps / Roadmap", r"next step|roadmap"),
]


def code_checks(text):
    t = text.lower()
    checks = {}
    for name, pat in SECTION_KEYS:
        checks[f"Has section: {name}"] = bool(re.search(pat, t))
    checks["Has value model (benchmarks / inputs / assumptions)"] = bool(
        re.search(r"benchmark|inputs needed|assumption|value model", t))
    checks["Has discovery questions (3+ '?')"] = t.count("?") >= 3
    checks["Has at least one table"] = bool(re.search(r"\|[-:\s|]{3,}\|", text))
    checks["No stale model versions (e.g. GPT-4o, Claude 3.5)"] = not re.search(
        r"gpt-4o|claude 3\.5|gpt-4 ", t)
    checks["Substantial length (> 4000 chars)"] = len(text) > 4000
    return checks


# --------------------------------------------------------------------------
# 2. LLM-AS-JUDGE (scales to nuanced quality; validate against your own judgment)
# --------------------------------------------------------------------------
JUDGE_SYSTEM = """You are a demanding partner grading an AI pre-sales brief. Score each dimension 1-5 and return ONLY valid JSON, nothing else:
{"answer_first": n, "company_specificity": n, "credible_value": n, "actionability": n, "technical_soundness": n, "overall": n, "one_line": "a short verdict"}

Guidance:
- answer_first: leads with a clear recommendation.
- company_specificity: tailored to this company, not generic.
- credible_value: hypothesis-driven, assumptions labeled, no fluffy/unsupported numbers.
- actionability: concrete next steps and discovery questions.
- technical_soundness: right-sized approach, sensible build-vs-buy, deployment/security covered."""


def llm_judge(text):
    out, _ = ask(config.REVIEWER_MODEL, JUDGE_SYSTEM, f"Brief to grade:\n\n{text}", max_tokens=400)
    m = re.search(r"\{.*\}", out, re.S)
    if not m:
        return {"error": "could not parse judge output", "raw": out[:200]}
    try:
        return json.loads(m.group(0))
    except Exception:
        return {"error": "invalid JSON from judge", "raw": out[:200]}


def evaluate(path):
    text = open(path, encoding="utf-8").read()
    banner(f"EVAL: {os.path.basename(path)}", GREEN)

    checks = code_checks(text)
    passed = sum(checks.values())
    for name, ok in checks.items():
        mark = f"{GREEN}PASS{RESET}" if ok else f"{YELLOW}FAIL{RESET}"
        print(f"  [{mark}] {name}")
    print(f"\n  Code checks: {passed}/{len(checks)} passed")

    trace("Judge", "scoring against the rubric...")
    scores = llm_judge(text)
    print("  LLM-judge:")
    for k, v in scores.items():
        print(f"     {k}: {v}")
    return passed, len(checks), scores


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    paths = args or sorted(glob.glob("output/*.md"))
    if not paths:
        raise SystemExit("No briefs found. Generate one first (python3 run.py), or pass a path.")
    for p in paths:
        evaluate(p)
