# Payment recovery agent

[Back to the portfolio](../../README.md)

An agent that picks the best allowed action after a failed payment, explains it, and measures its value against a holdout group.

**Status:** requirements approved. Not built. **Estimate:** 40 hours, after the release gate.

## Problem

Some subscriptions end because a payment failed, although the customer never chose to leave. Retrying every decline in the same way can break card scheme rules and add fees. Reporting everything recovered also overstates the result, because some of it would have been recovered anyway.

## What this project shows

- **AI:** fixed rules narrow the choices before the model sees them.
- **Adoption:** each decision is logged with its rule and reason, and vulnerable customers get a human route.
- **Product management:** success means extra recovery against a holdout, not total recovery.

## Who it is for

- The payments manager needs to recover more without breaking a rule, and to see the true lift.
- The customer needs a clear message, a way to fix the payment and a way to leave.

## What counts as a pass

| Goal | Measure | Target |
|---|---|---|
| Never break a rule | Compliance on 120 rule cases | 100% |
| Choose well | Agreement with labelled actions | 90% or more |
| Treat customers fairly | Pass rate on 80 message cases | 95% or more |
| Prove value | Extra recovery against the holdout, with a confidence interval | Reported; no target, because the data is simulated |

## How it will work

```mermaid
flowchart TD
  A[Failed payment and decline code] --> B[Fixed rules remove every action not allowed]
  B --> C[AI picks from what is left]
  C --> D[Retry later]
  C --> E[Ask for a new card or another method]
  C --> F[Pause or pass to a person]
  D --> L[Log the rule, action and reason]
  E --> L
  F --> L
  L --> R[Weekly readout against the holdout]
```

Visa, Mastercard and Bacs limits will sit in a versioned policy. Each limit must be checked against a current source and dated before it is used, so none is quoted here.

## Customer protection rules

These are design choices, separate from scheme rules.

- No chasing while a dispute or billing ticket is open.
- Retries stop at least 24 hours before the next renewal.
- A backup card is never charged without recorded consent.
- One message per failed payment.
- Declines that need authentication go to the customer.
- Usage-based services are reduced in steps before they are cut off.

## Design decisions

| Decision | Why | What it costs |
|---|---|---|
| The model never sees a forbidden action | Compliance should not depend on a prompt | A policy to maintain |
| One rule violation fails the build | Compliance is a limit and cannot be averaged | Slower releases |
| Hold out 10–20% of customers | It separates real lift from payments that would have recovered anyway | Fewer customers treated |

## Edge cases

- An unknown decline code goes to a person.
- If the customer pays while a retry is waiting, the retry is cancelled.
- If two rules conflict, the stricter one wins.

## Out of scope

Live payments, real customer data and sending messages. Simulated recovery tests the method. It says nothing about revenue.

## Ranked backlog

| Rank | Story | Done when | Priority | Stage |
|---|---|---|---|---|
| 1 | As a payments manager, I want scheme limits held as a versioned policy, so that no retry breaks a rule. | Every limit has a source and a check date; codes that must never be retried are blocked; retry counters enforced | Must | Define |
| 2 | As a merchant, I want six customer-protection rules enforced, so that recovery does not harm customers. | Covers open disputes, renewal overlap, backup cards, duplicate messages, authentication and staged service cuts | Must | Define |
| 3 | As a product owner, I want 120 labelled rule cases, so that compliance is proven at the edges. | Every category, code and limit edge has a case | Must | Define |
| 4 | As a product owner, I want a synthetic failed-payment generator, so that the holdout has something to measure. | Same seed gives the same data; ranges cite a source; output labelled synthetic | Must | Build |
| 5 | As a payments manager, I want the best allowed action for each failure, so that recoverable payments are recovered. | Chooses only from allowed actions; at least 90% agreement with labels; 100% rule compliance | Must | Build |
| 6 | As a product owner, I want 80 labelled message cases, so that message quality is measured. | Covers required fields, tone, pressure language and a visible cancel route | Must | Define |
| 7 | As a customer, I want a clear and fair message, so that I can fix it or leave. | States amount, date and cancel link; gentler copy and a human route when a vulnerability flag is set | Must | Build |
| 8 | As a payments manager, I want each decision explained, so that I can defend it. | Log holds rule fired, action and reason for every decision | Must | Build |
| 9 | As a payments manager, I want a 10-20% holdout, so that I see true lift. | Customers randomised; platform default only in holdout; no mixing between groups | Must | Test |
| 10 | As a payments manager, I want a weekly readout, so that I can decide whether to keep it. | Shows lift with a confidence interval, fees avoided, complaints proxy and policy violations; target for violations is zero | Must | Test |
