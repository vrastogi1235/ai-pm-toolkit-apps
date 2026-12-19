"""Lint user stories, one per line: "As a <who>, I want <what> so that <why>", with no vague words."""
import re
import sys

STORY = re.compile(r"^as an? .+?,?\s+i want .+? so that .+", re.I)
VAGUE = ("fast", "easy", "better", "user-friendly", "seamless", "intuitive")


def lint(lines):
    out = []
    for n, line in enumerate((l.strip() for l in lines), 1):
        if not line:
            continue
        if not STORY.match(line):
            out.append(f"line {n}: not in 'As a, I want, so that' form")
        out += [f"line {n}: vague word '{w}'" for w in VAGUE if re.search(rf"\b{w}\b", line, re.I)]
    return out


if __name__ == "__main__":
    problems = lint(open(sys.argv[1], encoding="utf-8").read().splitlines())
    print("\n".join(problems) or "ok")
    sys.exit(bool(problems))
