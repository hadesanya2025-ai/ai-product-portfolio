# Claims fact-checker

[Back to the portfolio](../../README.md)

A checker that opens every paper a health article cites, compares it with the sentence, and stops wrong claims before they are published. A person signs off each article.

**Status:** requirements approved, test set drafted. Not built. **Estimate:** 32 hours.

## Problem

GoodLife is my food and wellness site. An audit read 50 research links across 18 published posts. It found 13 that led to the wrong paper or to nothing. Another 3 led to real papers that did not support the claim. Readers with a medical condition carry the most risk.

## What this project shows

- **AI:** paper lookup is done in code, and the model is used only where reading is needed. "Cannot tell" is an accepted answer.
- **Adoption:** a named editor signs off, and sees the source before the AI verdict.
- **Product management:** the labelled test set and both error targets were drafted before any build.

## Who it is for

- The editor needs to know which claims are safe without opening every paper.
- The reader needs not to be misled about their health.

## What counts as a pass

| Goal | Measure | Target |
|---|---|---|
| Catch bad claims | Known problems caught | 21 of 21 |
| Avoid false alarms | Good links wrongly flagged | No more than 2 of 22 |
| Never invent evidence | Quoted passages found word for word in the source | 100% |
| Know where it fails | Finding the right paper, scored apart from judging the claim | Both scores reported |
| Admit when it cannot tell | "Cannot tell" on the 10 unsure cases, and needless ones on the other 43 | Both counts reported |
| Know the cost | Cost per article | Recorded; limit set after the first run |

The test set has 53 cases: 21 to flag, 22 good and 10 unsure. Unsure cases stay out of the two accuracy targets and are used only for the "cannot tell" count.

## How it will work

```mermaid
flowchart TD
  A[Draft article] --> B[Pull out each claim and its link]
  B --> C[Look up the link in PubMed or Crossref]
  C -->|Wrong or dead link| X[Block publishing]
  C -->|Right paper| D[Find the passage and give one verdict]
  D --> E[Flag risky wording]
  E --> F[Editor reads the source, then the verdict, and signs off]
```

The lookup compares title, author and year in code. AI is used only after the paper is confirmed. The verdicts are supported, overstated, wrong source, no source, outdated and cannot tell.

## Design decisions

| Decision | Why | What it costs |
|---|---|---|
| Show the source text before the AI verdict | A verdict shown first makes reviewers less careful | Slower review |
| A paywalled paper gives "cannot tell" | A guess would look like evidence | More manual checks |
| A lookup service that is down never counts as a pass | Silence is not proof | Some articles wait |
| It suggests wording and never edits a page | The editor stays accountable | No one-click fix |

## Out of scope

Opinions and cooking tips, automatic publishing, and any "medically reviewed" badge.

## Risks

| Risk | Response |
|---|---|
| "Supported" becomes a rubber stamp | Source first, and a named sign-off |
| The test set is small | Report counts as well as percentages |
| Some links were only checked by title | Finish the partial checks before the first scored run |

## Ranked backlog

| Rank | Story | Done when | Priority | Stage |
|---|---|---|---|---|
| 1 | As a product owner, I want the 50 audited links stored as labelled cases, so that every version is measured on the same evidence. | All audited links stored as cases; 21 to flag, 22 good, 10 unsure; unsure cases left out of the score | Must | Define |
| 2 | As a product owner, I want the partly checked links read against their abstracts, so that the test set has no blind spots. | Each link has one of the six verdicts; "Cannot tell" gives its reason | Should | Define |
| 3 | As a GoodLife editor, I want claims and their links pulled from a draft, so that I do not list them by hand. | Numbers, studies, health effects and named sources are extracted; opinions and cooking tips are skipped | Must | Build |
| 4 | As a GoodLife editor, I want each link checked against PubMed and Crossref, so that a wrong paper never goes live. | Every wrong or dead link in the test set caught; vague labels such as "PubMed" rejected; no AI judgement in this step | Must | Build |
| 5 | As a GoodLife editor, I want one verdict per claim with the passage behind it, so that I can judge it myself. | One of six verdicts; passage found word for word in the source; abstract-only checks labelled; no passage gives "Cannot tell" | Must | Build |
| 6 | As a GoodLife editor, I want risky wording flagged, so that marketing pages stay within the rules. | Every word on the risk list and every percentage flagged | Should | Build |
| 7 | As a GoodLife reader, I want risky claims stopped before publishing, so that I am not misled about my health. | A wrong link, or a risk claim with no source, blocks publishing; medical topics go to a qualified reviewer; output never says "medically reviewed" | Must | Build |
| 8 | As a GoodLife editor, I want a report that I sign off, so that a person is accountable for each article. | Source text appears before the AI explanation; name and date recorded; nothing is rewritten or published automatically | Must | Build |
| 9 | As a product owner, I want finding the right paper scored apart from judging the claim, so that a failure points to its cause. | Lookup score and verdict score shown separately; each failure assigned to one step; "cannot tell" counted on the unsure cases, and needless ones on the rest; unsure cases left out of both accuracy scores | Should | Test |
| 10 | As a product owner, I want a full test run with a report, so that the release decision rests on evidence. | 21 of 21 known problems caught; no more than 2 of 22 good links wrongly flagged; failures listed | Must | Test |
