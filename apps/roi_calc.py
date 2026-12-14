"""Payback for an AI feature: build cost against monthly benefit minus monthly run cost. All inputs are yours to justify."""
import sys


def payback(build_cost, monthly_benefit, monthly_run_cost):
    """Months to recover the build cost, or None if the feature never pays for itself."""
    net = monthly_benefit - monthly_run_cost
    return build_cost / net if net > 0 else None


if __name__ == "__main__":
    m = payback(*map(float, sys.argv[1:4]))
    print("never pays back" if m is None else f"payback in {m:.1f} months")
