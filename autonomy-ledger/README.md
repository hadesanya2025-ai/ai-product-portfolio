# Autonomy Ledger

Shows a team lead which kinds of work an AI agent can do with less checking, and whether the people checking it really catch mistakes.

**Status:** release 1, a working prototype on invented telecoms billing cases. No real team has used it yet. The name is a working title.

## The problem

Teams keep a person in the loop, then have no sound way to tell when that person can step back. A high approval rate can mean a good agent or a tired reviewer. This tool separates the two.

## How it works

1. Import the agent's finished work, labelled by kind.
2. Reviewers check it. About one case in seven has a planted mistake, and reviewers are told this happens.
3. The tool keeps two records: how often the agent is wrong, and how many planted mistakes reviewers catch.
4. For each kind of work it suggests one of four answers: check everything, check a sample, stop, or not enough evidence yet.
5. A named person decides and says why. The tool never changes a level itself.

## Try it

You need Python 3.10 or newer. There is nothing else to install.

```sh
python3 -m autonomy_ledger demo --reviews 420
python3 -m autonomy_ledger serve
```

Then open http://127.0.0.1:8780. The page runs on your computer only.

To use your own data, import a CSV with the columns `id, kind, request, facts, rule, work`. Separate facts with `|`. Planted cases also need a `mistake` column.

```sh
python3 -m autonomy_ledger --data my-team import work.csv
python3 -m autonomy_ledger --data my-team import planted.csv --planted
```

Use invented or public data unless your organisation has agreed otherwise. Cases are stored as plain text.

## The rule

| Suggestion | When |
| --- | --- |
| Check a sample | The mistake rate is likely to be 5% or lower, allowing for mistakes reviewers miss |
| Check everything | The mistake rate is above 5%, or reviewers catch fewer than 80% of planted mistakes |
| Stop | At least 20% of the work is likely to be wrong |
| Not enough evidence yet | Anything else |

"Likely" means exact 95% binomial bounds. The agent's worst plausible mistake rate is divided by the reviewers' worst plausible catch rate. The code is in [rule.py](autonomy_ledger/rule.py).

## Does it work?

It met every simulated pass mark set before the build. See [the results](docs/simulation.md), including one stress test where it fails.

## Known limits

- If planted mistakes are easier to spot than real ones, the tool will trust the agent too much.
- Reviewers' results are pooled across all kinds of work, so a weakness in one kind can be hidden.
- One person reviews at a time. There are no user accounts.
- When a person chooses "check a sample", one case in five goes to review. A drop in quality then takes longer to show.
- The tool cannot tell when the agent changes. Start a new ledger for a new version.
- Checking planted cases is extra work, about 15% of all reviews.

## Tests

```sh
python3 -m unittest discover -s tests
```

They also run on every pull request to this repository, on Python 3.10 and 3.13.

## Credit

The shape of the tool, with one lead, plain files and a local page, was inspired by [session-master-kit](https://github.com/lsliwko/session-master-kit). No code was copied.
