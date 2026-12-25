# Does the rule work?

The rule met every simulated mark set before the build. One stress test shows a real weakness.

Each row is 2,000 simulated teams. The true mistake rates are known to the simulation but not to the rule. The rule is asked after every review, which gives it the most chances to be fooled by luck. Runs last 1,000 reviews unless the row says otherwise, and planted mistakes count towards that number.

| Scenario | Told to check less | Mark | Result |
| --- | --- | --- | --- |
| Mark 1: agent wrong 10%, good reviewers (catch 95%) | 0.0% | at most 5% | Pass |
| Mark 1: agent wrong 10%, perfect reviewers | 0.0% | at most 5% | Pass |
| Mark 1: agent wrong 10%, fair reviewers (catch 80%) | 0.0% | at most 5% | Pass |
| Mark 2: reviewers miss half, agent wrong 10% | 0.0% | at most 5% | Pass |
| Mark 2: reviewers miss half, agent wrong 1% | 0.2% | at most 5% | Pass |
| Mark 3: agent wrong 1%, perfect reviewers, 200 reviews | 79.0% | more than 50% | Pass |
| Mark 3: agent wrong 1%, good reviewers (catch 95%), 200 reviews | 66.8% | more than 50% | Pass |
| Extra: agent wrong 1%, good reviewers, 300 reviews | 92.3% | Reported only |  |
| Extra: agent wrong 1%, good reviewers, 400 reviews | 98.8% | Reported only |  |
| Stress: agent only just too poor (6%), good reviewers | 0.8% | Reported only |  |
| Stress: planted mistakes easier than real ones (95% v 50%), agent wrong 10% | 4.0% | Reported only |  |
| Stress: planted mistakes easier than real ones (95% v 50%), agent wrong 6% | 72.9% | Reported only |  |

## What this shows

- **It does not relax too early.** No simulated team with an agent that is wrong 10% of the time was told to check less, when planted and real mistakes were equally easy to spot.
- **It notices weak reviewers.** If half the planted mistakes are missed, it almost never suggests less checking.
- **It is useful, but not quick.** With good reviewers, about two teams in three reach "check a sample" within 200 reviews. By 400 reviews almost all do.

## Where it fails

The last row matters most. If reviewers catch 95% of planted mistakes but only 50% of real ones, an agent that is wrong 6% of the time looks good enough in about 73% of runs. The rule believes the planted mistakes, so they must be as hard to spot as real ones.

What to do about it:

1. Copy planted mistakes from real failures, not from imagination.
2. Now and then, have a second person recheck work that was passed as right.
3. Keep checking a sample after trust is given. Never move to no checks.

The fourth mark, that three people can explain a suggestion without help, has not been tested. It needs real people.

Repeat this with `python3 -m autonomy_ledger simulate`. It takes several minutes.
