"""Rank risks by likelihood x impact (both 1 to 5). 15 and above is High, 8 and above Medium."""
import json
import sys


def rank(risks):
    out = []
    for r in risks:
        if not (1 <= r["likelihood"] <= 5 and 1 <= r["impact"] <= 5):
            raise ValueError(f"likelihood and impact must be 1 to 5: {r['risk']}")
        s = r["likelihood"] * r["impact"]
        out.append({**r, "score": s, "level": "High" if s >= 15 else "Medium" if s >= 8 else "Low"})
    return sorted(out, key=lambda r: -r["score"])


if __name__ == "__main__":
    for r in rank(json.load(open(sys.argv[1]))):
        print(f"{r['score']:>3} {r['level']:<6} {r['risk']}")
