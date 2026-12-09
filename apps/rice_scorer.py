"""Rank backlog items with RICE: reach * impact * confidence / effort."""
import json
import sys


def score(item):
    if item["effort"] <= 0:
        raise ValueError(f"effort must be positive: {item['name']}")
    return item["reach"] * item["impact"] * item["confidence"] / item["effort"]


def rank(items):
    return sorted(({**i, "rice": round(score(i), 2)} for i in items), key=lambda i: -i["rice"])


if __name__ == "__main__":
    for r in rank(json.load(open(sys.argv[1]))):
        print(f"{r['rice']:>8}  {r['name']}")
