# Billing disputes in a public benchmark

[Back to the portfolio](../../README.md)

A proposal to add billing dispute cases to [τ-bench](https://github.com/sierra-research/tau2-bench), a public benchmark that tests AI customer service agents.

**Status:** requirements drafted. Nothing has been proposed to the maintainers yet. **Estimate:** 5 hours for the proposal, after the billing project has labelled cases.

## What this project shows

- **AI:** how agents are tested, and what a public test can miss.
- **Adoption:** billing complaints are work that companies want agents to do, and a wrong answer costs money.
- **Product management:** a clear gap, a small proposal and a team outside my control.

## Problem

A first check in December 2026 found that a bill in the benchmark's telecoms section can have the status "Disputed", but there are no rules for handling a dispute. A telecoms agent could then score well without being tested on a wrong bill. The banking section does cover disputes. This has to be checked again before anything is proposed.

## What counts as a pass

| Goal | Measure | Target |
|---|---|---|
| Get a clear answer | Reply from the maintainers | A yes, a no or a change request within four weeks |
| Make it easy to judge | Length of the proposal | One page with three to five example cases |
| Avoid repeating work | Existing issues checked | All of them, before posting |

## Limits

All example cases are invented and labelled as such. This covers the proposal only. The work stays "proposed" until the maintainers accept it.

## Ranked backlog

| Rank | Story | Done when | Priority | Stage |
|---|---|---|---|---|
| 1 | As a benchmark maintainer, I want no repeated proposals, so that I do not review the same idea twice. | All open and closed issues searched for disputes, overcharges and refunds; search date recorded | Must | Discover |
| 2 | As a benchmark maintainer, I want a one-page proposal with example cases, so that I can judge it quickly. | Gap shown with links to the files; three to five example cases; draft dispute rules an agent can follow | Must | Define |
