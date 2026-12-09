# 6. Failure modes

Each row has an early sign that is a number; the thresholds are choices.
`tools/signs` prints them; the worker signals of `tools/profile` act on their
own; the retrospective reads the rest at each close.

| Failure mode | Early sign | Countermeasure |
|---|---|---|
| The plan becomes the product | 17 or more of the last 50 commits touch only Markdown | Rules 1, 6, 17: delete the file that is kept by hand |
| No runnable artefact | 0 tags after the time box of release 0 | Rule 3 |
| The backlog grows | Open issues above the cap; issues opened outside a wave exceed issues closed | Rules 4, 5: the entry test |
| The wave is reopened | An issue enters the wave and none leaves; a second re-plan | Rule 5, a `later` issue |
| Capture grows into plans | A `later` issue with a box or over 60 words (`tools/signs`) | Cut it to one sentence |
| Priority inversion | An `inversion` line of `tools/next` | Pull the later issue ahead, or re-order |
| Far work is detailed | Open issues in a later milestone without the label `pull-ahead` | Rule 1: close them into their train row |
| A banned item appears | A file named evidence, receipt, ledger or traceability; a mechanism with no number; a second code repository | Rule 21: delete it |
| The owner's step is last | An `OWNER` line other than the close issue waiting over a day | Rule 9 |
| Green tests, product not usable | No box runs on the real target; a capability with no box through the user's entry point; dogfood findings | Rules 3, 8, 9 |
| Rework rounds | More than one fix per merged PR; under 70% merged with no drop | Rules 7, 11; the worker count falls |
| Collisions | More than 2 conflicts in 10 merged PRs; a document among the 5 files most PRs touch; PRs with a "merge dev" commit | Rule 12, [8-parallel.md](8-parallel.md); the worker count falls |
| Slow gate | Median gate time doubled; `tools/gate full` above 10 minutes | [7-speed.md](7-speed.md); the sweeper, target `ci` |
| Defects pile up | A reporter, `correctness` or `late` item over a day old; `main` behind `dev` by over 6 hours | `fixes first`: only defects start (rule 12) |
| Large PRs | Median merged PR above 800 changed lines, all files | Rule 7 |
| Quota burn | A usage limit; tokens per merged PR rising (`tools/signs --tokens`) | Rule 13: two workers fewer for a week |
| A stuck bottleneck | The issue that blocks most is `blocked`, or startable for 3 days with nobody on it | `replan` ([5-release.md](5-release.md)) |
| A late milestone | Past its due date by half a wave | `replan` |
| Endless session | A coordinator past 6 hours at a quiet point; any context summary; a worker alive after its PR opened | Rule 10 |
| Old bugs | Open bugs older than 30 days (`tools/signs`) | The retrospective places each |

## What to do with a sign

One sign is enough to act. Do not add a rule. Use the countermeasure that
exists: move a row of the train, ship the artefact, turn issues into comment
lines, move a check, delete a list. A defect kind that comes back moves its
check one tier earlier. If none fits, replace a rule, with the failure it
guards against and its evidence (rule 22).
