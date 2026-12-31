# AI product portfolio

This portfolio is about three things: how AI systems behave and fail, what it takes to get AI adopted in an enterprise, and how to manage an AI product.

**Start with [Autonomy Ledger](autonomy-ledger/README.md), the one working prototype here.** It shows a team lead which kinds of work an AI agent can do with less checking, and whether the people checking it really catch mistakes.

[![Autonomy Ledger track records page, showing a suggestion for each kind of work](docs/images/autonomy-ledger-track-records.png)](autonomy-ledger/README.md)

| | |
|---|---|
| **Built** | Release 1, on invented telecoms billing cases |
| **Tested** | It met the three simulated pass marks set before the build. [See the results](autonomy-ledger/docs/simulation.md) |
| **Known weakness** | If planted mistakes are easier to spot than real ones, it trusts a poor agent too often: 73% of runs in one stress test |
| **Still to do** | The fourth pass mark: three people must explain a suggestion without help. No real team has used it yet |

## Completed evaluation

**[Should a team adopt Session Master Kit?](evaluations/session-master-kit/README.md)** A test of a free tool that coordinates AI coding agents, run 32 times with a decision rule set in advance. The answer for small tasks was no: it doubled the cost per run. The page also explains why four apparent failures were probably the test's fault.

## Planned projects

None of these has been built, so there are no results to report. The pages show scope, trade-offs, test design and targets.

| Order | Project | Problem it takes on | Main measure | Status |
|---|---|---|---|---|
| 1 | [Billing dispute investigator](projects/billing-dispute-investigator/README.md) | Disputed charges that are slow to explain | Charge rebuilt to the penny, root cause correct | Requirements approved |
| 2 | [AI adoption pilot](projects/ai-adoption-pilot/README.md) | Knowing if a tool is worth keeping in one real team | Time, cost, quality and use, before and after | Requirements approved; no organisation yet |
| 3 | [Billing disputes in a public benchmark](projects/benchmark-billing-disputes/README.md) | Telecoms agents scored without a wrong-bill test | A clear answer from the maintainers | Requirements approved; not proposed yet |
| 4 | [AI coding tool adoption](projects/ai-coding-tool-adoption/README.md) | Getting AI tools approved and used in engineering squads | Every figure has a named source | Case study in preparation |
| 5 | [Claims fact-checker](projects/claims-fact-checker/README.md) | Health articles that cite the wrong paper | Known problems caught, good links wrongly flagged | Requirements approved; 53 test cases drafted |
| 6 | [AI release gate](projects/ai-release-gate/README.md) | A prompt or model change that quietly breaks something | Seeded regressions blocked | Requirements approved |
| 7 | [Payment recovery agent](projects/payment-recovery-agent/README.md) | Failed payments retried without regard to scheme rules | Rule compliance, extra recovery against a holdout | Requirements approved |
| 8 | [Board status challenger](projects/board-status-challenger/README.md) | Programmes reported green while the evidence says otherwise | False-green rate | Requirements approved |

## Where to look for each area

| Area | Question it answers | Best places to look |
|---|---|---|
| Understanding of AI | Where should a model be used, and how do you know it is right? | [Autonomy Ledger's rule and stress tests](autonomy-ledger/docs/simulation.md). [Billing](projects/billing-dispute-investigator/README.md): code does the sums, the model explains. [Release gate](projects/ai-release-gate/README.md): checking an AI judge against human labels |
| Enterprise AI adoption | What lets an organisation approve AI, use it and stay accountable? | [Autonomy Ledger](autonomy-ledger/README.md): when a person can check less. [Adoption pilot](projects/ai-adoption-pilot/README.md): teams affected, guardrails, training and a signed decision. [Tool adoption](projects/ai-coding-tool-adoption/README.md): approval and rollout |
| AI product management | What is worth building, what counts as good enough, and when do you stop? | [Billing](projects/billing-dispute-investigator/README.md): targets set before the build. [Payment recovery](projects/payment-recovery-agent/README.md): value measured against a holdout. [Roadmap](docs/roadmap.md): order and dependencies |

## How the planned projects fit together

```mermaid
flowchart LR
  A[Billing dispute investigator] --> B[Benchmark proposal]
  C[Claims fact-checker] --> D[AI release gate]
  D -. later changes .-> A
  D --> E[Payment recovery agent]
  D --> F[Board status challenger]
  G[AI adoption pilot]
  H[AI coding tool adoption]
```

The billing project waits for nothing and has its own frozen test. Its labelled cases feed the benchmark proposal. Once the release gate exists, later billing changes go through it, and the last two agents wait for it.

## Rules every AI product here follows

- A person makes the final decision. No agent publishes, sends or pays by itself.
- Code does the sums and the lookups. AI explains and drafts.
- Test cases are labelled before the build, and some are held back.
- Synthetic data is always labelled as synthetic.
- Failures are published next to the successes.

More detail: [how I run the work](docs/how-i-work.md) and the [roadmap](docs/roadmap.md).

---

The documents and the code were written with AI assistance (Claude).
