# AI release gate

[Back to the portfolio](../../README.md)

An automatic check that decides whether a change to an AI feature may ship, and records why. It starts with the [claims fact-checker](../claims-fact-checker/README.md) and is reused by the billing, payment recovery and board status projects.

**Status:** requirements approved. Not built. **Estimate:** 33 hours, after the fact-checker meets its targets.

## Problem

A new prompt, model or source can break cases that used to work, and an average score can hide it. Testing tools run the checks. Someone still has to decide what should block a release for a given product, and that rule is the product work here.

## What this project shows

- **AI:** normal run-to-run variation is measured first, and the AI judge is itself tested against human labels.
- **Adoption:** every exception has a named owner and a written reason.
- **Product management:** the ship or no-ship rule is agreed before the first change arrives.

## Who it is for

- The product owner needs a clear ship or no-ship answer for every change.
- The engineer needs to see what broke, with examples.
- The release approver needs a named, recorded way to accept an exception.

## What counts as a pass

| Goal | Measure | Target |
|---|---|---|
| Catch real regressions | Seeded regressions blocked | 3 of 3 |
| Protect critical cases | Protected cases passed | 100% |
| No safety failures | Guardrail misses | 0 |
| Trust the AI judge | Agreement with the 50 human labels kept for scoring (Cohen's kappa) | 0.7 or more |
| Stay practical | Cost per article and slowest 5% of runs | Limits set after the baseline |

## How it will work

```mermaid
flowchart TD
  A[Change to a prompt, model or source] --> B[Run old and new versions on the same cases]
  B --> C[Fixed checks]
  C --> D[AI judge, only where a fixed check cannot decide]
  D --> E{Meets the written policy?}
  E -->|Yes| F[Named person approves the release]
  F --> S[That version goes live, and the last good one can be restored]
  E -->|No| G[Blocked]
  G --> H[Named person may override with a reason]
  H --> S
  S --> R[Decision record]
```

## Design decisions

| Decision | Why | What it costs |
|---|---|---|
| Measure normal variation before setting limits | A small change on 50 cases may be noise | Three baseline runs |
| One broken protected case fails the release | A better average should not buy a worse critical case | Some good changes wait |
| 100 human labels are split, 50 to tune the judge and 50 to score it | A judge scored on its own tuning labels looks better than it is | A wider margin on the score |
| A weak judge becomes advisory | Only fixed checks should block if the judge cannot be trusted | Less automation |
| Only the version that was tested can go live | A late edit would skip the gate | A new test for every edit |
| A run that cannot finish counts as a fail | An untested change is an unknown | Reruns |

## Out of scope

A user interface, live production monitoring, and a testing product for sale.

## Risks

| Risk | Response |
|---|---|
| Limits set too tight block good changes | Set them from the measured spread |
| The set is too small to see small changes | State the smallest change it can detect |

## Ranked backlog

| Rank | Story | Done when | Priority | Stage |
|---|---|---|---|---|
| 1 | As a product owner, I want 20 adversarial cases and a frozen holdout, so that the checker is not tuned to its own test. | 20 new cases labelled; holdout never used for tuning; protected cases marked | Must | Define |
| 2 | As a product owner, I want the baseline run three times, so that I know what is noise. | Run-to-run variation recorded for each metric with caching off | Must | Test |
| 3 | As a product owner, I want a written gate policy, so that ship or no-ship is not argued case by case. | Sets minimum change, cost and p95 latency limits; protected cases must score 100%; zero guardrail misses | Must | Design |
| 4 | As an engineer, I want the gate to run on each pull request, so that a bad change cannot slip in. | Runs when prompts, model or sources change; returns pass or fail; blocks merge on fail | Must | Build |
| 5 | As a product owner, I want every case that changed result listed, so that an average cannot hide a broken group. | Baseline and candidate scored on the same cases; each flip shown with its example | Must | Build |
| 6 | As a product owner, I want 100 judge decisions labelled by a person, so that I know how far to trust the judge. | 100 labels recorded before the judge results are seen; split at random before any tuning, 50 to tune the judge and 50 to score it | Must | Test |
| 7 | As a product owner, I want judge agreement measured and attacked, so that a weak judge cannot pass bad work. | Cohen's kappa reported on the 50 scoring labels only, with its margin, not raw agreement; bad answers passed and good answers failed both counted; known-bad answers, including keyword stuffing, all fail | Must | Test |
| 8 | As a release approver, I want a decision record with a named override, so that every exception has an owner. | Record shows each check, the result and failing examples; an override needs a name and a reason | Should | Build |
| 9 | As a release approver, I want only a passed and approved version to go live, so that users never get an untested change. | A failed or unapproved version cannot be released; the approver's name is recorded; the last good version is restored in a test | Should | Build |
| 10 | As a product owner, I want three seeded regressions and one false alarm, so that I can see the gate working. | Model swap, prompt edit and chunking change all caught; the false alarm and its fix explained | Must | Test |
