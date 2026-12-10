"""Cost of an LLM feature per task and per month. Prices are inputs, because they change."""
import sys


def cost(in_tokens, out_tokens, in_price_per_m, out_price_per_m, tasks_per_month, retry_rate=0.0):
    """retry_rate 0.1 means 10% of tasks run twice."""
    if min(in_tokens, out_tokens, in_price_per_m, out_price_per_m, tasks_per_month, retry_rate) < 0:
        raise ValueError("inputs must not be negative")
    per_task = (in_tokens * in_price_per_m + out_tokens * out_price_per_m) / 1e6 * (1 + retry_rate)
    return per_task, per_task * tasks_per_month


if __name__ == "__main__":
    a = [float(x) for x in sys.argv[1:]]
    per_task, monthly = cost(*a)
    print(f"{per_task:.4f} per task, {monthly:,.2f} per month")
