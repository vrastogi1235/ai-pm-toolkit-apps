"""Lint a PRD in markdown: which required sections are missing or empty."""
import re
import sys

REQUIRED = ["Problem", "Users", "Goals", "Non-goals", "Success metrics", "Requirements", "Risks", "Open questions"]


def lint(text):
    """Return (missing, empty) section names. Headings match case-insensitively at any level."""
    parts = re.split(r"^#{1,6}\s+(.+?)\s*$", text, flags=re.M)
    body = {parts[i].strip().lower(): parts[i + 1].strip() for i in range(1, len(parts) - 1, 2)}
    missing = [s for s in REQUIRED if s.lower() not in body]
    empty = [s for s in REQUIRED if s.lower() in body and not body[s.lower()]]
    return missing, empty


if __name__ == "__main__":
    missing, empty = lint(open(sys.argv[1], encoding="utf-8").read())
    print("missing:", ", ".join(missing) or "none")
    print("empty:", ", ".join(empty) or "none")
    sys.exit(bool(missing or empty))
