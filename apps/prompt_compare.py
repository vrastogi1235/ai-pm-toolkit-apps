"""Did prompt B really beat prompt A? Exact McNemar test on the same golden set, one pass/fail pair per case."""
import json
import math
import sys


def compare(pairs):
    """pairs: [(old_passed, new_passed)]. Only cases where the two disagree carry information."""
    gained = sum((not o) and n for o, n in pairs)
    lost = sum(o and not n for o, n in pairs)
    n = gained + lost
    if n == 0:
        return {"gained": 0, "lost": 0, "p": 1.0}
    k = min(gained, lost)
    tail = sum(math.comb(n, i) for i in range(k + 1)) / 2**n
    return {"gained": gained, "lost": lost, "p": min(1.0, 2 * tail)}


if __name__ == "__main__":
    r = compare(json.load(open(sys.argv[1])))
    print(f"gained {r['gained']}, lost {r['lost']}, p = {r['p']:.3f}")
