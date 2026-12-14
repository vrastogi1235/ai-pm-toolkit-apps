"""Check a multi-step AI flow (retrieve, model call, tool call) against a latency budget."""
import json
import sys


def check(steps, budget_ms):
    """steps: [{"name", "p50", "p95"}] in ms. Summing p95s overstates the true p95, so it is a cautious bound."""
    p50, p95 = sum(s["p50"] for s in steps), sum(s["p95"] for s in steps)
    return {"p50": p50, "p95_bound": p95, "over": p95 > budget_ms,
            "slowest": max(steps, key=lambda s: s["p95"])["name"]}


if __name__ == "__main__":
    r = check(json.load(open(sys.argv[1])), float(sys.argv[2]))
    print(f"p50 {r['p50']} ms, p95 bound {r['p95_bound']} ms, slowest step: {r['slowest']}")
    print("OVER BUDGET" if r["over"] else "within budget")
