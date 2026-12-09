"""Score an LLM feature on a golden set: pass rate with a Wilson 95% interval, so small sets do not look precise."""
import json
import math
import sys


def wilson(passed, total, z=1.96):
    if total == 0:
        raise ValueError("empty golden set")
    p = passed / total
    d = 1 + z * z / total
    centre = (p + z * z / (2 * total)) / d
    half = z * math.sqrt(p * (1 - p) / total + z * z / (4 * total * total)) / d
    return max(0.0, centre - half), min(1.0, centre + half)


def evaluate(cases):
    """cases: [{"expected": ..., "got": ...}]. Exact match after strip and lowercase."""
    passed = sum(str(c["expected"]).strip().lower() == str(c["got"]).strip().lower() for c in cases)
    lo, hi = wilson(passed, len(cases))
    return {"passed": passed, "total": len(cases), "rate": passed / len(cases), "low": lo, "high": hi}


if __name__ == "__main__":
    r = evaluate(json.load(open(sys.argv[1])))
    print(f"{r['passed']}/{r['total']} = {r['rate']:.0%} (95% interval {r['low']:.0%} to {r['high']:.0%})")
