"""Net Promoter Score from 0 to 10 answers: % promoters (9-10) minus % detractors (0-6)."""
import sys


def nps(scores):
    if not scores or any(not 0 <= s <= 10 for s in scores):
        raise ValueError("need at least one score, all between 0 and 10")
    promoters = sum(s >= 9 for s in scores)
    detractors = sum(s <= 6 for s in scores)
    return round(100 * (promoters - detractors) / len(scores))


if __name__ == "__main__":
    print(nps([float(x) for x in sys.argv[1:]]))
