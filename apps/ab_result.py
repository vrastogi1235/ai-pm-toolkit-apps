"""Read an A/B result on a rate: lift, 95% interval on the difference and a two-sided p-value."""
import math
import sys
from statistics import NormalDist


def ab_result(conv_a, n_a, conv_b, n_b):
    if not (0 <= conv_a <= n_a and 0 <= conv_b <= n_b and n_a > 0 and n_b > 0):
        raise ValueError("conversions must be between 0 and the arm size")
    pa, pb = conv_a / n_a, conv_b / n_b
    pooled = (conv_a + conv_b) / (n_a + n_b)
    se0 = math.sqrt(pooled * (1 - pooled) * (1 / n_a + 1 / n_b))
    z = (pb - pa) / se0 if se0 else 0.0
    p = 2 * (1 - NormalDist().cdf(abs(z)))
    se = math.sqrt(pa * (1 - pa) / n_a + pb * (1 - pb) / n_b)
    d = pb - pa
    return {"a": pa, "b": pb, "diff": d, "low": d - 1.96 * se, "high": d + 1.96 * se, "p": p}


if __name__ == "__main__":
    r = ab_result(*map(int, sys.argv[1:5]))
    print(f"A {r['a']:.2%}, B {r['b']:.2%}, diff {r['diff']:+.2%} "
          f"(95% interval {r['low']:+.2%} to {r['high']:+.2%}), p = {r['p']:.3f}")
