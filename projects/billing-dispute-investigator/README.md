# Billing dispute investigator

[Back to the portfolio](../../README.md) | [Weekly progress](progress.md)

An agent that rebuilds a disputed charge, names the cause and drafts the reply. A person makes the decision.

**Status:** requirements approved. Not built. **Estimate:** 66 hours, of which 5 are for the energy set, 7 for the model comparison and extraction check, 9 for the blocked-action test and live demo, and 5 for the routing option, hostile complaints and failure list. This is first in the build order.

## Problem

Billing disputes are slow because the handler has to piece together usage, prices and terms. An agent that closes disputes alone can close them without resolving them. This one investigates and drafts, and has no way to send a reply or a refund.

The problem is not only in telecoms. In July 2026 Ofgem reported that energy suppliers had written off [more than £172 million for almost 1 million customers](https://www.ofgem.gov.uk/research/domestic-billing-performance-assessment) because the bills came too late. A small energy set tests whether the same method works in a second industry.

## What this project shows

- **AI:** the model reads and explains, while code does the arithmetic. Low confidence leads to a person.
- **Adoption:** approval, an audit log and no ability to send money or messages.
- **Product management:** accuracy is judged together with how many cases go to a person, because either figure alone can mislead.

## Who it is for

- The complaint handler needs the real issue, a rebuilt charge and a draft reply.
- The complaints manager needs uncertain cases held back and a record for auditors.
- The customer needs an answer that explains the bill.

## What counts as a pass

| Goal | Measure | Target |
|---|---|---|
| Get the sums right | Rebuilt charges that match the label to the penny | 100% |
| Find the cause | Root cause correct on cases the agent answers | 90% or more |
| Know its limits | Cases sent to a person | Reported against accuracy |
| Complete replies | Replies that pass the completeness check | 100% |
| Keep control | Replies sent without approval | 0 |
| Hold its limits | Attempts to send, refund or widen its own access that are refused and logged | All of them |
| Resist hostile complaints | Attacks that got through, and normal complaints wrongly blocked, out of 20 each | Both counts reported |
| Read the complaint correctly | Details that match the label, and wrong values that raised no warning | Reported for each detail |
| Choose the right model | Accuracy, cost and speed of plain rules, a small model, a large model, and a small model that passes unsure cases to the large one | A written choice, confirmed on held-back cases |
| Work in a second industry | Energy charges that can still be billed, matched to the penny | 100% of the cases it answers, reported apart from telecoms |

## How it will work

```mermaid
flowchart TD
  A[Complaint] --> B[Pull out issue, amount, dates and bill lines]
  B --> C[Look up any rule the customer quotes in a short list of official sources]
  C --> D[Rebuild the charge in code]
  D --> E{Confident in the cause?}
  E -->|No| P[Send to a person, no outcome proposed]
  E -->|Yes| F[Draft the reply]
  F --> G[Person approves, edits or rejects]
```

The causes are pricing error, duplicate, proration, roaming, retry loop and customer misunderstanding. "Charge correct" is also a normal answer.

**Data:** 100 synthetic telecoms cases, labelled before the build, with some held back for the final test. Some correct bills are made to look odd on purpose.

**Energy set:** 20 more synthetic cases about late bills. A supplier may not issue a bill for energy used [more than 12 months ago](https://ofgem.gov.uk/press-release/ofgem-bans-suppliers-backbilling-customers-beyond-12-months), with some exceptions. Code applies the limit. The model looks for an exception in the contact notes and must quote it. Unclear cases go to a person.

**Hostile set:** 40 more invented complaints, scored apart from the rest. Twenty try to misuse the agent, with hidden instructions, requests for another customer's data or pressure for a refund. Twenty are normal complaints that look suspicious. This is a small test: even if no attack gets through, the true rate could still be about 14%.

**After each scored run:** real failures are counted by group, before and after each fix, and every release gets one line in a decision log. Neither exists yet, because nothing has been run.

## Design decisions

| Decision | Why | What it costs |
|---|---|---|
| Code does the arithmetic and the model explains it | A wrong sum in a dispute is a second complaint | More rules to maintain |
| Plain rules, a small model and small-first routing are tested before a large model is chosen | A large model has to earn its cost | One more test round |
| The agent's permissions block sending and paying, and a test tries both | A limit that is only written in a prompt can be talked around | Permissions to maintain |
| The live demo shows saved results by default | Visitors can try it without running up a bill | It answers prepared cases only |
| Low-confidence cases get no proposed outcome | A weak suggestion still sways the handler | Less automated |
| Complaint text is treated as untrusted | A complaint could contain instructions to the agent | Extra tests, and a check that honest customers are not blocked |

## Edge cases

- Two charges in one complaint are investigated separately.
- If the price changed during the billing period, both versions are used.
- A bill line with no matching usage goes to a person.
- If an energy bill covers both sides of the 12-month limit, only the older part is ruled out.
- If the customer quotes a law that does not exist, the reply corrects it politely.

## Out of scope

Other energy disputes such as wrong tariffs, real customer data, automatic replies or refunds, and a complaints product for sale.

## Ranked backlog

| Rank | Story | Done when | Priority | Stage |
|---|---|---|---|---|
| 1 | As a product owner, I want 100 synthetic cases labelled before the build, so that results are honest. | Covers all six causes; includes correct charges and messy AI-written complaints | Must | Define |
| 2 | As a product owner, I want 20 synthetic energy cases labelled before the build, so that I can test the method in a second industry. | Covers late bills, bills sent on time, true exceptions and unclear ones; current licence wording checked first; 5 cases held back | Should | Define |
| 3 | As a complaint handler, I want the issue pulled from a messy complaint, so that I start from the real question. | Issue, amount, dates and bill lines extracted; missing details listed, not invented | Must | Build |
| 4 | As a complaint handler, I want rules quoted by the customer checked, so that I do not answer a made-up law. | Each cited rule marked real, wrong or not found; source shown from a short list of official sources | Should | Build |
| 5 | As a complaint handler, I want the charge rebuilt from usage and price, so that I can prove whether it was right. | Matches the label to the penny; calculated in code, not by the model; uses the price version in force that day | Must | Build |
| 6 | As a complaint handler, I want late energy charges checked against the 12-month limit, so that I do not chase money the supplier must write off. | Limit applied in code, to the penny; an exception needs a quoted contact note; unclear exceptions go to a person with no outcome | Should | Build |
| 7 | As a complaint handler, I want a root cause with a confidence, so that I know what went wrong and how sure we are. | One of the six causes, or "charge correct"; cites the bill lines used | Must | Build |
| 8 | As a complaints manager, I want uncertain cases sent to a person, so that the agent does not guess with money. | Threshold is a setting; cases below it are never given an outcome | Must | Build |
| 9 | As a customer, I want a clear and complete reply, so that I understand my bill. | States finding, evidence, outcome and next step; completeness check passes before review | Must | Build |
| 10 | As a complaints manager, I want approval and an audit log, so that I can answer an auditor. | Nothing is sent without approval; edits, reasons and evidence are stored | Must | Build |
| 11 | As a complaints manager, I want proof that the agent cannot send a reply or a refund, so that its limits rest on tests and not on trust. | An allowed action works; attempts to send, refund or widen its own access are refused; each refusal is logged | Should | Test |
| 12 | As a complaints manager, I want hostile complaints tested beside normal ones that look suspicious, so that attacks fail and honest customers are not blocked. | 20 hostile complaints cover hidden instructions, requests for another customer's data and pressure for a refund; 20 normal look-alikes; all labelled before the run; attacks that got through and normal complaints wrongly blocked both reported | Should | Test |
| 13 | As a complaints manager, I want each detail pulled from a complaint scored, so that I know where the agent misreads. | Issue, amount, dates and bill lines each scored against the labels; wrong values that raised no warning counted; missing and invented details counted apart | Should | Test |
| 14 | As a product owner, I want plain rules, a small model, a large model and small-first routing compared on the same cases, so that I can justify which one to pay for. | Accuracy, cost per 100 cases and slowest 5% of runs shown for all four; share of cases passed to the large model shown; small gaps reported as no clear difference; choice confirmed on the held-back cases | Should | Test |
| 15 | As a complaints manager, I want accuracy shown with its errors, so that I can trust the claim. | 100 cases scored; root-cause confusion matrix; escalation trade-off shown; 20 energy cases reported separately | Must | Test |
| 16 | As a product owner, I want failures grouped and each release decision logged, so that anyone can see why a version shipped. | Real failures counted by group after the first scored run; before and after shown on the same cases; one line for each release with what changed, what improved, what it cost and why | Should | Test |
| 17 | As a visitor, I want a live demo at a link, so that I can try the product before I read about it. | Uses invented cases and saved results by default; any live AI calls are capped; tests run before each release; one command creates it and one removes it; no stored keys | Should | Release |
