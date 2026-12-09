"""Per-arm sample size for an A/B test on a conversion rate (two-sided, two proportions)."""
import math
import sys
from statistics import NormalDist


def sample_size(baseline, mde, alpha=0.05, power=0.8):
    """baseline: current rate (0.04). mde: absolute lift to detect (0.005)."""
    p1, p2 = baseline, baseline + mde
    if not (0 < p1 < 1 and 0 < p2 < 1):
        raise ValueError("baseline and baseline+mde must be between 0 and 1")
    za = NormalDist().inv_cdf(1 - alpha / 2)
    zb = NormalDist().inv_cdf(power)
    pbar = (p1 + p2) / 2
    n = (za * math.sqrt(2 * pbar * (1 - pbar)) + zb * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2 / mde**2
    return math.ceil(n)


if __name__ == "__main__":
    b, m = float(sys.argv[1]), float(sys.argv[2])
    print(f"{sample_size(b, m)} users per arm")
