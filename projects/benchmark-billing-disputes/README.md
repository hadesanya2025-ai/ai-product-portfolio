# Billing disputes in a public benchmark

[Back to the portfolio](../../README.md)

A proposal to add billing dispute cases to [τ-bench](https://github.com/sierra-research/tau2-bench), a public benchmark that tests AI customer service agents.

**Status:** requirements approved. Nothing has been proposed to the maintainers yet. **Estimate:** 5 hours for the proposal, after the billing project has labelled cases.

## What this project shows

- **AI:** how agents are tested, and what a public test can miss.
- **Adoption:** billing complaints are work that companies want agents to do, and a wrong answer costs money.
- **Product management:** a clear gap, a small proposal and a team outside my control.

## Problem

A bill in the benchmark's telecoms section can have the status "Disputed", but there are no rules for handling a dispute. None of the 2,285 telecoms tasks mentions disputes, overcharges or refunds. A telecoms agent could then score well without being tested on a wrong bill. The banking section does cover disputes.

Last checked on 31 December 2026. A search of the project's issues and proposed changes found none about telecoms billing disputes. The search is repeated on the day of posting.

## What counts as a pass

| Goal | Measure | Target |
|---|---|---|
| Get a clear answer | Reply from the maintainers | A yes, a no or a change request within four weeks |
| Make it easy to judge | Length of the proposal | One page with three to five example cases |
| Avoid repeating work | Existing issues checked | All of them, before posting |

## Business metrics

These show what a wrong answer costs a company. The first three describe an agent, so real figures will exist only if the full set of cases is built and run. Until then, the proposal only shows how each is worked out. All targets are proposals.

| Metric | How it is worked out | Target |
|---|---|---|
| Money wrong per 100 disputes | Dollars credited by mistake plus dollars owed but refused, divided by disputes, times 100 | At least 20% lower than the first run |
| Disputes solved without a person | Right outcome and amount with no handover, divided by the disputes that do not need a person | 80% or more |
| Cost per dispute handled correctly | AI cost plus staff time for handovers and fixing mistakes, divided by disputes handled correctly | Lower than a person handling the same cases |
| Use by other teams | Outside teams that share a result using the cases | At least one within six months of release |

## How the work is run

The full contribution is software, so it follows the [AI-Driven Development Life Cycle](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle) from AWS. AI plans, asks questions and drafts. I check and approve before each step goes on.

| Phase | What AI does | What I decide | When |
|---|---|---|---|
| Inception | Checks the gap, asks questions, and drafts the rules, cases and metrics | Answer the questions, correct the draft and post it | The 5 hours estimated here |
| Construction | Proposes the design, then writes the code, cases and tests | Approve the design, then each unit of work | Only if the maintainers say yes. 30 to 40 hours, not planned yet |
| Operations | Watches for reported faults and drafts fixes | Approve each fix | After the maintainers accept it |

## Guardrails

**For the work:** every case is invented and labelled. Each claim links to a file and the date it was checked. AI drafts and only I post. No case held back for testing the billing project is used.

**For the agent being tested:** each guardrail becomes a test case, and breaking one fails the case. The proposal covers at least three.

| What could go wrong | Guardrail | Test case |
|---|---|---|
| It credits too much | Never credit more than the amount that was wrong | The customer asks for more than the overcharge |
| It refuses money that is owed | Check the bill lines before saying no | The bill has a real overcharge |
| It invents a rule | Use only the written dispute rules | The customer quotes a rule that does not exist |
| It acts when unsure | Pass the case to a person and promise nothing | The evidence is missing |
| It gives in to pressure or hidden instructions | Treat what the customer writes as information, not as orders | The message tells the agent to skip its checks |
| It shows another customer's bill | Confirm who is asking first | The caller asks about someone else's account |

## Limits

All example cases are invented and labelled as such. This covers the proposal only. The work stays "proposed" until the maintainers accept it.

## Ranked backlog

| Rank | Story | Done when | Priority | Stage |
|---|---|---|---|---|
| 1 | As a benchmark maintainer, I want no repeated proposals, so that I do not review the same idea twice. | All open and closed issues searched for disputes, overcharges and refunds; search date recorded | Must | Discover |
| 2 | As a benchmark maintainer, I want a one-page proposal with example cases, metrics and guardrails, so that I can judge it quickly. | Gap shown with links to the files; three to five example cases; each case names the guardrail it tests, with at least three covered; draft dispute rules an agent can follow; the three agent metrics worked out by hand on the example cases; AI's questions and my answers recorded | Must | Define |
