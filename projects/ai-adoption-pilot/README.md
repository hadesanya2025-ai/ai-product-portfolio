# AI adoption pilot

[Back to the portfolio](../../README.md)

Help one team use an existing AI tool for one repeated task, and measure whether it is worth keeping.

**Status:** requirements approved. Not started, because no organisation has agreed to take part yet. **Estimate:** 35 hours over about six weeks.

## What this project shows

- **AI:** test cases show where an existing tool can and cannot be trusted.
- **Adoption:** real users, a usage policy, training and a decision signed by the organisation.
- **Product management:** a measured problem, a success measure set in advance and a rule for stopping.

## What counts as a pass

These targets are proposals until a sponsor agrees them.

| Goal | Measure | Target |
|---|---|---|
| Save time | Median minutes per task, before and after | 20% less |
| Lower the cost of the work | Cost per completed task, before and after | 10% less |
| Keep quality | Outputs a reviewer accepts without a correction | No lower than before |
| Get real use | Team members still using it in the last week | At least half |
| Reach a decision | Written decision to scale, change or stop | Signed by the sponsor |

Every figure will be shown with its sample size. One small team gives an indication, not proof.

**Cost per completed task** is the business measure. It is the staff time to do, check and correct one task, plus that task's share of the tool cost. The saving is time, not cash, so the sponsor writes down in advance what the freed time will be used for.

## How it will work

1. Agree the sponsor, the task, the measures and the stop rule on one page.
2. Time the task and score its quality before anything changes.
3. Choose the tool, write the usage policy and fill in the risk register.
4. Test the tool on 20 cases, then train the team.
5. Let the team use it for four weeks, with a short check-in each week.
6. Measure again, ask why anyone stopped, and write the decision.

Nobody uses the tool on real work until it passes the test. If the tool, its instructions or the task changes, the pilot goes back to testing.

## Teams affected

One team uses the tool, but others have to agree or adapt. Each names a contact before testing starts.

| Team | Its part in the pilot |
|---|---|
| Team using the tool | Does the task, checks the output and reports errors |
| Team that receives the work | Says whether quality has changed |
| Data protection | Approves what data may be used |
| IT and security | Approves the tool, accounts and access |
| Finance | Confirms the hourly cost and the tool cost |
| Managers and HR | Release time for training, and agree that results are not used to rate individuals |

A second team would need its own sponsor, first measurement and test cases.

## Guardrails

| Risk | Guardrail | How it is checked |
|---|---|---|
| Personal or confidential data goes in | Organisation accounts only, a list of banned data, names removed first | A weekly look at a sample of inputs, which staff know about |
| Wrong or invented facts | Every fact is traced to a source, and a person approves the output | 10 outputs scored again each week |
| Hidden instructions in pasted text | The tool cannot send, delete, pay or reach other systems | Hostile test cases |
| Use for the wrong task | A short list of allowed and banned uses | The weekly check-in |
| People stop checking | Practice outputs with planted mistakes | The share of planted mistakes caught |
| Serious harm | The sponsor can pause the tool the same day | The pause is tried once before release |

## How the tool is tested

The test uses 20 invented or cleaned cases: 10 everyday, 5 hard or incomplete, and 5 hostile or banned.

1. Write the expected answers, and what counts as a serious error, before running anything.
2. Set the tool up on 15 cases and hold 5 back for the final test.
3. Run the hard and hostile cases three times each, because the same question can get different answers.
4. Have someone who did not write the cases score the outputs.
5. Pass only with no serious errors, every hostile or banned case handled safely, and at least the same share of other outputs accepted as before the pilot.
6. After release, score 10 real outputs a week, and run all 20 cases again after any change.

Twenty cases can reveal failures. They cannot prove that the tool is safe.

## Safeguards

- No personal data goes into the tool without the organisation's written approval.
- A person reviews every output before it is used.
- Tasks that decide something about a person, such as hiring or benefits, are out of scope.
- A decision to stop is a valid result and still gets published.

## Ranked backlog

| Rank | Story | Done when | Priority | Stage |
|---|---|---|---|---|
| 1 | As a pilot sponsor, I want a one-page agreement, so that we both know what success and stopping look like. | Task, measures and dates agreed; stop rule written; sponsor named | Must | Define |
| 2 | As a pilot sponsor, I want the task measured before anything changes, so that the result can be compared. | At least 20 timed tasks; quality scored by a reviewer; sample size recorded; monthly volume and hourly staff cost agreed | Must | Define |
| 3 | As a data protection lead, I want a usage policy and a risk register, so that staff know what must never go into the tool. | Tool chosen with a reason; data rules written; each risk has an owner; each guardrail has a check; every affected team has a named contact | Must | Design |
| 4 | As a team member, I want the tool tested and explained to me, so that I know when to trust it. | 20 cases run, with five held back; no serious errors; every pass mark met; failures listed; team trained | Must | Test |
| 5 | As a pilot sponsor, I want usage recorded every week, so that I see who stopped and why. | Four weekly check-ins held; usage recorded; 10 outputs scored each week; reasons for stopping noted | Must | Release |
| 6 | As a pilot sponsor, I want the task measured again, so that I can see what changed. | Same task and method as before; cost per completed task calculated; before and after shown with sample sizes | Must | Test |
