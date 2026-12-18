"""Lint an OKR: the objective is qualitative, each key result says "from X to Y"."""
import json
import re
import sys

FROM_TO = re.compile(r"from\s+[\d.,]+\s*\S*\s+to\s+[\d.,]+", re.I)


def lint(okr):
    out = []
    if re.search(r"\d", okr["objective"]):
        out.append("objective contains a number: move it to a key result")
    if not okr.get("key_results"):
        out.append("no key results")
    out += [f"key result has no 'from X to Y': {kr}" for kr in okr.get("key_results", []) if not FROM_TO.search(kr)]
    return out


if __name__ == "__main__":
    problems = lint(json.load(open(sys.argv[1])))
    print("\n".join(problems) or "ok")
    sys.exit(bool(problems))
