# AI PM toolkit apps

Small, runnable tools for product managers who ship AI features. Each one is a single Python file with no dependencies and no API key, so you can read it in a minute and run it in ten seconds.

They cover the work that comes around an LLM feature: deciding what to build, sizing the test, writing the spec, reading customer feedback and checking the feature against a golden set. None of them calls a model. That is deliberate: every number they print can be audited by hand.

| App | What it does | Run |
|---|---|---|
| [rice_scorer](apps/rice_scorer.py) | Ranks backlog items by reach, impact, confidence and effort | `python apps/rice_scorer.py examples/rice.json` |
| [sample_size](apps/sample_size.py) | Users needed per arm for an A/B test on a rate | `python apps/sample_size.py 0.04 0.01` |
| [metrics_tree](apps/metrics_tree.py) | Prints a metric tree and flags leaves with no owner or lever | `python apps/metrics_tree.py examples/metrics_tree.json` |
| [prd_lint](apps/prd_lint.py) | Reports missing or empty sections in a PRD | `python apps/prd_lint.py examples/prd.md` |
| [feedback_miner](apps/feedback_miner.py) | Counts themes in customer feedback with keyword rules | `python apps/feedback_miner.py examples/feedback.txt` |
| [eval_harness](apps/eval_harness.py) | Pass rate on a golden set with a 95% Wilson interval | `python apps/eval_harness.py examples/golden.json` |
| [cost_per_task](apps/cost_per_task.py) | Cost of an LLM task and per month from token counts and prices | `python apps/cost_per_task.py 2000 500 3 15 10000 0.1` |
| [ab_result](apps/ab_result.py) | Lift, 95% interval and p-value for an A/B test on a rate | `python apps/ab_result.py 400 10000 500 10000` |
| [classifier_metrics](apps/classifier_metrics.py) | Precision, recall and F1 with a threshold sweep | `python apps/classifier_metrics.py examples/scored.json` |
| [prompt_compare](apps/prompt_compare.py) | Exact McNemar test: did the new prompt really beat the old one? | `python apps/prompt_compare.py examples/paired.json` |
| [latency_budget](apps/latency_budget.py) | Check a multi-step AI flow against a latency budget | `python apps/latency_budget.py examples/latency.json 3000` |
| [roi_calc](apps/roi_calc.py) | Payback months for an AI feature | `python apps/roi_calc.py 60000 15000 5000` |
| [risk_register](apps/risk_register.py) | Rank risks by likelihood times impact | `python apps/risk_register.py examples/risks.json` |
| [nps](apps/nps.py) | Net Promoter Score from raw 0 to 10 answers | `python apps/nps.py 10 9 8 7 3` |
| [okr_lint](apps/okr_lint.py) | Lint an OKR: qualitative objective, key results with from-to numbers | `python apps/okr_lint.py examples/okr.json` |
| [user_story_lint](apps/user_story_lint.py) | Lint user stories for the who, what, why form and vague words | `python apps/user_story_lint.py examples/stories.txt` |

Needs Python 3.9 or newer. Tests: `python -m unittest discover -s tests`.

## Limits

- `feedback_miner` matches keywords, so it misses sarcasm and phrasing it has no rule for. It prints how many comments matched no theme so you can see the gap.
- `sample_size` assumes a two-sided test on two proportions with equal arms. It does not handle sequential testing or multiple metrics.
- `eval_harness` scores exact matches only. A 4-case golden set gives a very wide interval, and the tool shows that on purpose.
- `cost_per_task` takes prices as inputs and ignores caching discounts, batching and any fixed infrastructure cost. Args: input tokens, output tokens, input and output price per million tokens, tasks per month, retry rate.
- `ab_result` is a fixed-horizon z-test on two proportions. Peeking at the result early and testing many metrics both invalidate the p-value. Args: conversions and users for A, then for B.
- `classifier_metrics` treats every error as equally costly. For fraud or escalation, weigh a miss against a false alarm before picking a threshold.
- `prompt_compare` needs the same cases run through both prompts. It ignores how bad each failure is, and a small golden set rarely reaches significance.
- `latency_budget` sums p95 values, which overstates the true p95 of the whole flow, so a pass is trustworthy and a fail may be pessimistic. It assumes steps run in sequence.
- `roi_calc` is only as good as its benefit estimate. It ignores discounting and ramp-up. Args: build cost, monthly benefit, monthly run cost.
- `risk_register` multiplies two 1-to-5 guesses, so the order is a conversation starter and not a measurement.
- `nps` hides how many people answered. Report the response count with the score.
- `okr_lint` checks form only. A well-formed key result can still measure the wrong thing.
- `user_story_lint` checks wording only. A well-formed story can still describe the wrong need.
- The examples are made up. Do not read them as real company data.

## Contributing

New apps are welcome if they are one file, run offline, come with a test, and print something a PM can act on. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

MIT.
