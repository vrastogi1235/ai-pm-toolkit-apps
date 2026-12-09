"""Count themes in customer feedback, one comment per line. Keyword rules, no model, so every count can be audited."""
import json
import sys
from collections import Counter

DEFAULT_THEMES = {
    "support": ["support", "no reply", "ticket", "nobody responded"],
    "pricing": ["fee", "price", "charge", "expensive"],
    "reliability": ["failed", "down", "error", "crash", "timeout"],
    "refunds": ["refund", "money back"],
}


def mine(lines, themes=DEFAULT_THEMES):
    """Return (theme counts, number of comments matching no theme). A comment can hit several themes."""
    counts, unmatched = Counter(), 0
    for line in lines:
        low = line.lower()
        hit = [t for t, words in themes.items() if any(w in low for w in words)]
        counts.update(hit)
        unmatched += not hit
    return counts, unmatched


if __name__ == "__main__":
    themes = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else DEFAULT_THEMES
    lines = [l for l in open(sys.argv[1], encoding="utf-8").read().splitlines() if l.strip()]
    counts, unmatched = mine(lines, themes)
    for t, n in counts.most_common():
        print(f"{n:>4} {n / len(lines):>5.0%}  {t}")
    print(f"{unmatched:>4} {unmatched / len(lines):>5.0%}  (no theme)")
