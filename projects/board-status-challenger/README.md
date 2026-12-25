# Board status challenger

[Back to the portfolio](../../README.md)

An agent that checks a project manager's red, amber or green status against the evidence and shows what contradicts it. The project manager still owns the status.

**Status:** requirements approved. Not built. **Estimate:** 35 hours, after the release gate.

## Problem

Status reports lean optimistic. A project can look green on the board page while its tickets, risks and messages say otherwise. This agent puts a proposed status beside the submitted one, with evidence for each difference.

## What this project shows

- **AI:** every sentence must cite evidence, and each report states what it cannot show.
- **Adoption:** the project manager can override the agent and keeps the last word.
- **Product management:** the main measure is the costly error, a red project reported as green.

## Who it is for

- The PMO lead needs to challenge a weak green with facts.
- The project manager needs to stay responsible and explain a disagreement.
- The board member needs to know in a minute where to act.

## What counts as a pass

| Goal | Measure | Target |
|---|---|---|
| Catch hidden reds | False-green rate | 10% or less |
| Match expert judgement | Status agreement | 80% or more |
| Cite real evidence | Citation precision | 95% or more |
| Find what matters | Key-risk recall | 75% or more |
| Stay practical | Cost and time per report | Under $0.10 and under 60 seconds |

## How it will work

```mermaid
flowchart TD
  A[Tickets, RAID items, messages and submitted status] --> B[Warning signals calculated in code]
  B --> C[AI weighs them against a written rubric]
  C --> D[Proposed status with cited evidence]
  D --> E[Contradictions and blind spots listed]
  E --> F[Project manager accepts, or overrides with a reason]
  F --> G[One-page board report]
```

RAID items are risks, assumptions, issues and dependencies.

**Data:** one synthetic programme with 4 workstreams, 1 supplier and 8 weeks of history. It has about 300 tickets, 40 RAID items and 400 messages. The 40 test weeks include 15 hidden reds.

## Design decisions

| Decision | Why | What it costs |
|---|---|---|
| Warning signals come from code | They can be checked without trusting the model | More up-front rules |
| Every report states what it cannot show | Much delivery truth is never written down | A less tidy page |
| Messages are evidence about work, never about people | A tool that scores individuals would not be trusted | Some signals ignored |
| The project manager has the last word | Ownership of the status should not move to a tool | Overrides need review |

## Edge cases

- Almost no data for a week gives "not enough evidence", never green.
- If sources disagree, both are shown.
- A submitted status that is worse than the evidence is flagged too.

## Out of scope

Live Jira, Slack or Teams connections, real company data and end-date forecasts.

## Ranked backlog

| Rank | Story | Done when | Priority | Stage |
|---|---|---|---|---|
| 1 | As a product owner, I want a synthetic programme with history, so that the agent has something real to read. | 4 workstreams, 1 supplier and 8 weeks; about 300 tickets, 40 RAID items and 400 messages | Must | Define |
| 2 | As a product owner, I want 40 labelled weekly scenarios, so that false greens can be counted. | 15 hidden reds, 10 honest reds and 15 true greens or ambers, labelled before the build | Must | Define |
| 3 | As a PMO lead, I want warning signals calculated from the data, so that the facts do not depend on AI. | Covers ageing, blockers, overdue or ownerless RAID items, moved dates, added scope and unlogged blockers | Must | Build |
| 4 | As a PMO lead, I want a proposed status with cited evidence, so that I can challenge a weak green. | Each sentence cites an evidence ID; contradictions listed; states what the report does not show | Must | Build |
| 5 | As a project manager, I want to accept or override with a reason, so that I stay responsible for my status. | Overrides logged with name and reason; no silent changes | Must | Build |
| 6 | As a product owner, I want the metrics scored by script, so that results can be repeated. | False-green rate, agreement, citation precision, risk recall, cost and time from one command | Must | Test |
| 7 | As a product owner, I want targets met through the release gate, so that the claims hold. | False-green 10% or less; agreement 80% or more; citation precision 95% or more; risk recall 75% or more | Must | Test |
| 8 | As a board member, I want one page per week, so that I can act in a minute. | Status, change since last week, top risks and contradictions on one page | Must | Build |
