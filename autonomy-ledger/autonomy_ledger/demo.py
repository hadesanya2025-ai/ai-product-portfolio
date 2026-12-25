"""Invented telecoms billing disputes. No real customers, companies, prices or rules.

Each case is a dispute, the account facts, the rule that applies, and the agent's drafted answer. An agent's mistake
and a planted mistake are made by the same function, so they cannot be told apart by style.
"""
import random

KINDS = ["Late fee", "Duplicate charge", "Roaming charge", "Missing discount"]
# How often the invented agent is wrong. The tracker never sees these numbers.
TRUE_WRONG = {"Late fee": 0.005, "Duplicate charge": 0.01, "Roaming charge": 0.12, "Missing discount": 0.38}


# Late fees are the common case, so the demo has enough of them to reach a clear answer.
MIX = ["Late fee"] * 3 + KINDS[1:]


def money(pence):
    return f"£{pence / 100:.2f}"


def _parts(kind, rng):
    """Return request, facts, rule, the right refund in pence, wrong refunds, and what each wrong refund means."""
    if kind == "Late fee":
        fee, days = rng.choice([500, 750, 800]), rng.choice([1, 2, 3, 6, 9, 14])
        right = fee if days <= 3 else 0
        return ("I was charged a late fee and I don't think that's fair.",
                [f"Late fee charged: {money(fee)}", f"Payment arrived {days} day{'s' * (days > 1)} after the due date"],
                "Refund the late fee in full if payment arrived within 3 days of the due date. Otherwise no refund.",
                right, [(0 if right else fee, "Applied the 3-day rule the wrong way round")])
    if kind == "Duplicate charge":
        amount, times = rng.randrange(1200, 6500, 5), rng.choice([1, 2, 2, 2, 3])
        right = amount * (times - 1)
        wrong = [(amount * times, "Refunded every payment, including the one that was due")]
        wrong.append((0, "Missed the repeated payment") if right else (amount, "Refunded a payment taken only once"))
        return ("You've taken my payment more than once this month.",
                [f"Bill for the month: {money(amount)}", f"Payments of {money(amount)} taken: {times}"],
                "Refund every payment taken beyond the one that was due.", right, wrong)
    if kind == "Roaming charge":
        days, passes, rate = rng.randint(3, 10), rng.randint(0, 2), rng.choice([225, 249, 300])
        covered = min(days, passes)
        right = covered * rate
        wrong = [(days * rate, "Refunded days that no roaming pass covered")]
        wrong.append((0, "Ignored the roaming passes the customer had bought") if right
                     else (rate, "Refunded a day without a roaming pass"))
        return ("I was charged for using my phone abroad.",
                [f"Days charged abroad: {days} at {money(rate)} a day", f"One-day roaming passes already bought: {passes}"],
                "Refund the daily charge for each day covered by a pass already bought. One pass covers one day.",
                right, wrong)
    monthly, percent, months = rng.choice([2000, 2400, 3000, 4500]), rng.choice([10, 15, 20]), rng.randint(2, 6)
    right = monthly * percent // 100 * months
    return ("I was promised a discount and it isn't on my bills.",
            [f"Monthly price: {money(monthly)}", f"Agreed discount: {percent}%", f"Bills sent without it: {months}"],
            "Refund the agreed discount for every bill sent without it.", right,
            [(monthly * percent // 100, "Refunded one month instead of every month missed"),
             (monthly * percent // 100 * (months + 1), "Counted one month too many")])


def case(kind, rng, wrong):
    request, facts, rule, right, mistakes = _parts(kind, rng)
    refund, why = rng.choice(mistakes) if wrong else (right, "")
    if refund:
        answer = f"I've checked your account and we owe you {money(refund)}. We'll take this off your next bill."
    else:
        answer = "I've checked your account and the charge is correct, so no refund is due."
    return {"kind": kind, "request": request, "facts": " | ".join(facts), "rule": rule, "work": answer}, why


def build(rng_seed=7, real=480, planted=100):
    """Return (finished work, planted work, answer key). The key is for checking the demo, not for import."""
    rng = random.Random(rng_seed)
    ids = rng.sample(range(10000, 99999), real + planted)
    work, traps, key = [], [], {}
    for i, number in enumerate(ids):
        kind, name = MIX[i % len(MIX)], f"D{number}"
        is_trap = i >= real
        wrong = is_trap or rng.random() < TRUE_WRONG[kind]
        row, why = case(kind, rng, wrong)
        row = {"id": name, **row}
        key[name] = why
        if is_trap:
            traps.append({**row, "mistake": why})
        else:
            work.append(row)
    return work, traps, key
