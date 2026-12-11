"""Precision, recall and F1 for a yes/no classifier (fraud flag, escalation, KYC), plus a threshold sweep."""
import json
import sys


def metrics(pairs):
    """pairs: [(actual, predicted)] booleans. Undefined ratios come back as None, not 0."""
    tp = sum(a and p for a, p in pairs)
    fp = sum((not a) and p for a, p in pairs)
    fn = sum(a and not p for a, p in pairs)
    prec = tp / (tp + fp) if tp + fp else None
    rec = tp / (tp + fn) if tp + fn else None
    f1 = 2 * prec * rec / (prec + rec) if prec and rec else None
    return {"tp": tp, "fp": fp, "fn": fn, "precision": prec, "recall": rec, "f1": f1}


def sweep(scored, thresholds):
    """scored: [(actual, score)]. Predict yes when score >= threshold."""
    return {t: metrics([(a, s >= t) for a, s in scored]) for t in thresholds}


if __name__ == "__main__":
    fmt = lambda v: "n/a" if v is None else f"{v:.2f}"
    for t, m in sweep(json.load(open(sys.argv[1])), [0.3, 0.5, 0.7]).items():
        print(f"threshold {t}: precision {fmt(m['precision'])} recall {fmt(m['recall'])} f1 {fmt(m['f1'])}")
