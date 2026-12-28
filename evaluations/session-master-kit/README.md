# Evaluation: should a team adopt Session Master Kit?

[Back to the portfolio](../../README.md)

**Recommendation: do not adopt it for small coding tasks.** In this test the kit doubled the cost of each run and made it more than twice as slow. That alone meets the reject rule, which was agreed the day before the test ran. The kit's lower score on correct answers is probably a fault in the automatic check, as explained below.

[Session Master Kit](https://github.com/lsliwko/session-master-kit) is a free tool that lets several AI coding agents share one plan, task list and cost report. This test compared Claude Code with and without it on four small tasks.

## Results

32 runs on 26 December 2026: 4 tasks, 4 repeats, with and without the kit. Model: Claude Sonnet. Total AI cost: $1.98.

| Measure | Without the kit | With the kit | Difference |
|---|---|---|---|
| Average cost per run | $0.040 | $0.083 | 106% higher |
| Average time per run | 5.8 seconds | 13.8 seconds | 138% longer |
| Marked correct by the automatic check | 16 of 16 | 12 of 16 | 4 fewer, probably a checking fault |
| Timed out | 0 | 0 | None |

| Task | Cost without | Cost with | Difference | Correct without | Correct with |
|---|---|---|---|---|---|
| Find a function | $0.034 | $0.046 | 35% higher | 4 of 4 | 4 of 4 |
| Change a tax rate | $0.042 | $0.121 | 189% higher | 4 of 4 | 0 of 4 |
| Add a shipping function | $0.051 | $0.118 | 130% higher | 4 of 4 | 4 of 4 |
| Answer from the docs | $0.034 | $0.048 | 42% higher | 4 of 4 | 4 of 4 |

## The decision rule

It was written before any results were seen.

| Recommendation | Correct tasks, compared with no kit | Cost per run, compared with no kit |
|---|---|---|
| Adopt for a team trial | At most 1 fewer | At least 15% lower |
| **Reject for small tasks** | 3 or more fewer | **Or at least 15% higher** |
| Inconclusive | Anything else | Anything else |

The cost result decides it. Leaving out the disputed tax task, the kit still cost 77% more per run.

## Two results that needed a second look

**The four failed runs are probably a fault in the check, not in the work.** All four were the tax task. The automatic check accepts the line `TAX_RATE = 0.25` only if nothing follows it, so a correct change with a comment on the same line is marked wrong. The kit's own rules tell the agent to document every code change with a comment. One extra run with the kit, which kept its files, showed exactly this: the edit was correct and the unit tests passed, but the check rejected it.

The files from the four recorded runs were deleted, so the same cause is likely but not proven. The score stays at 12 of 16, and the extra run is not counted. This page does not claim that the kit makes the work worse.

**The token counts miss part of the kit's work.** The report says both sides used about the same number of tokens (47,865 and 48,875 a run), yet the kit cost twice as much. For every run without the kit, the recorded tokens explain the cost. For all eight kit runs that changed code, they leave $0.04 to $0.12 unexplained. The kit's rules tell the main agent to hand coding to helper agents, and the notes from the run say all eight did so. The report appears to leave out those helpers' tokens, so cost is the fairer measure here.

## What this does not show

- **It does not test the kit's claim of 33.3% fewer input tokens per agent.** That figure came from one large project, compared before and after a change.
- **It does not cover the work the kit is built for**, which is long sessions with several agents. These tasks were short.
- **It is small:** one model, one sample project and 16 runs a side.
- **The kit's rule templates were loaded without being filled in**, as its own benchmark does. A team that adapted them might see different results.

## What a team should do

1. Don't add the kit to everyday small tasks.
2. If you run long jobs with several agents, try it on one real project first. Measure total cost and accepted work, not token counts.
3. Check privacy before any trial. The kit sends no usage data to its author, but it can pass project content to other AI providers when work is delegated to them.

## How it was run

- **Version:** Session Master Kit 15.3.0, using its own with-and-without benchmark.
- **Fairness:** both sides got the same prompts, and the order alternated.
- **First change to the benchmark:** time-outs count as failures. The original leaves them out of the success rate. No run timed out, so this did not affect the figures.
- **Second change:** the option `--strict-mcp-config` was added to the command, before any Sonnet results. It stops the account's own connectors loading into every run on both sides.
- **Earlier trials:** there were three small trials on Claude Haiku. In the first, every run on both sides returned an error and used no tokens. In the other two, all eight runs were marked correct, including the kit's two tax runs. The connectors were still loading in the second trial, so its costs are higher. The trials are too small to add to the results.
- **Who did what:** Hafeez approved the plan, the decision rule, each run and its cost limit. Claude proposed the rule, ran the benchmark on Hafeez's computer, checked the figures against the raw data and drafted this page.

## Raw results

- [Benchmark report](results/live-sonnet-20261226-182608.md) and [data for all 32 runs](results/live-sonnet-20261226-182608.json)
- Haiku trials: [first](results/live-haiku-20261226-155921.json), [second](results/live-haiku-20261226-161211.json), [third](results/live-haiku-20261226-162702.json)

## Contribution back to the project

The time-out problem and a fix, with a test, were sent to the author as [pull request 1](https://github.com/lsliwko/session-master-kit/pull/1) on 26 December 2026. The author merged it the same day, and it is listed in the project's [changelog](https://github.com/lsliwko/session-master-kit/blob/main/CHANGELOG.md) under release 15.7.0.

## Next step

Report the checking fault to the author separately.
