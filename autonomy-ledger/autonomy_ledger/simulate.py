"""Test the rule on simulated agents and reviewers whose true error rates are known.

The rule is asked after every single review, which is the hardest case for it: a lead who looks constantly gets
the most chances to be told to relax by luck.
"""
import random

from .rule import SAMPLE, Policy, suggest

PLANTED_SHARE = 0.15


def first_trust(rng, wrong, catch, horizon, policy, catch_real=None, share=PLANTED_SHARE):
    """Number of reviews (planted ones included) before the rule first says "sample", or None."""
    catch_real = catch if catch_real is None else catch_real
    reviews = mistakes = planted = caught = 0
    for step in range(1, horizon + 1):
        if rng.random() < share:
            planted += 1
            caught += rng.random() < catch
        else:
            reviews += 1
            mistakes += rng.random() < wrong and rng.random() < catch_real
        # Cheap checks first. None of these can lead to "sample", so skipping them changes nothing.
        if (planted < policy.min_planted or caught < policy.min_catch * planted
                or mistakes > policy.mistake_line * reviews):
            continue
        if suggest(reviews, mistakes, planted, caught, policy).level == SAMPLE:
            return step
    return None


# name, agent wrong, planted caught, real caught, horizon, comparison, mark. A mark of None means "reported only".
SCENARIOS = [
    ("Mark 1: agent wrong 10%, good reviewers (catch 95%)", .10, .95, None, 1000, "<=", .05),
    ("Mark 1: agent wrong 10%, perfect reviewers", .10, 1.0, None, 1000, "<=", .05),
    ("Mark 1: agent wrong 10%, fair reviewers (catch 80%)", .10, .80, None, 1000, "<=", .05),
    ("Mark 2: reviewers miss half, agent wrong 10%", .10, .50, None, 1000, "<=", .05),
    ("Mark 2: reviewers miss half, agent wrong 1%", .01, .50, None, 1000, "<=", .05),
    ("Mark 3: agent wrong 1%, perfect reviewers, 200 reviews", .01, 1.0, None, 200, ">", .50),
    ("Mark 3: agent wrong 1%, good reviewers (catch 95%), 200 reviews", .01, .95, None, 200, ">", .50),
    ("Extra: agent wrong 1%, good reviewers, 300 reviews", .01, .95, None, 300, None, None),
    ("Extra: agent wrong 1%, good reviewers, 400 reviews", .01, .95, None, 400, None, None),
    ("Stress: agent only just too poor (6%), good reviewers", .06, .95, None, 1000, None, None),
    ("Stress: planted mistakes easier than real ones (95% v 50%), agent wrong 10%", .10, .95, .50, 1000, None, None),
    ("Stress: planted mistakes easier than real ones (95% v 50%), agent wrong 6%", .06, .95, .50, 1000, None, None),
]


def run(runs=2000, seed=20261225, policy=Policy()):
    rows = []
    for i, (name, wrong, catch, real, horizon, op, mark) in enumerate(SCENARIOS):
        rng = random.Random(seed + i)
        steps = [first_trust(rng, wrong, catch, horizon, policy, real) for _ in range(runs)]
        share = sum(s is not None for s in steps) / runs
        passed = None if mark is None else (share <= mark if op == "<=" else share > mark)
        rows.append({"name": name, "horizon": horizon, "share": share, "op": op, "mark": mark, "passed": passed})
    return rows


def table(rows):
    out = ["| Scenario | Told to check less | Mark | Result |", "| --- | --- | --- | --- |"]
    for r in rows:
        mark = "Reported only" if r["mark"] is None else f"{'at most' if r['op'] == '<=' else 'more than'} {r['mark']:.0%}"
        result = {None: "", True: "Pass", False: "**Fail**"}[r["passed"]]
        out.append(f"| {r['name']} | {r['share']:.1%} | {mark} | {result} |")
    return "\n".join(out)
