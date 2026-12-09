# 0. The profile

What each value of `scale`, `budget` and `stakes` sets, and why. How to
choose them: [README](../README.md), "The parameters".

## The matrix

`tools/profile --matrix` prints these tables (`tests/caps.sh` compares). A
model cell is `model/effort`.

| By `scale` | small | medium | large |
|---|---|---|---|
| Study depth; one planner session, one page | probe on real data | + options table: the simplest and the best-known option, measured | + literature for named questions, critical path, feasibility |
| Close pass | one sweeper run, code+drift+tests; the owner's run is the dogfood; the retrospective is the "what slipped" lines | reviewer milestone mode (dogfood); sweeper code, sweeper tests; planner retrospective with process numbers | as medium, + sweeper ci |
| Wave and default due date, days | 7 | 14 | 14 |

| By `budget` | low | mid | high |
|---|---|---|---|
| Deep roles: planner, reviewer plan and milestone modes, escalation | opus/xhigh | opus/xhigh | fable/high |
| Workers: implementer (also fixes), sweeper | sonnet/high | opus/high | opus/high |
| Light issue: no lane, only the locks docs or plan | sonnet/medium | opus/medium | opus/medium |
| Worker ceiling | 1 | 3 | 6 |

| By `stakes` | normal | high |
|---|---|---|
| `critical` | frozen format, durable state the product cannot rebuild, keys, auth | + every issue of a lane marked critical |
| Reviewer PR mode | opus/high | opus/xhigh |
| A PR waits for the owner when it changes | tests/acceptance, .claude/settings.json, .claude/hooks, tools/project.json; the other owner's paths get the reviewer | the owner's paths: tests/acceptance, .claude, .github, tools |
| Done adds, critical lanes | - | oracle or differential check; nightly fuzz per parser; fault injection for durable writes |
| Close pass adds | - | mutants on critical paths changed since the previous tag; a full audit before a release that freezes a format |

## Fixed for every value

The coordinator runs opus/high; the reviewer in PR mode as the stakes row
says. Also fixed: the gate, the merge train, `dev` and `main`, held-out
checks, evidence per box, one review round, the sweep, the caps. The
coordinator's form follows `C`: at 1 the owner's session, agents in the
foreground; at 2 or more a supervised session with background agents
(`docs/LOOP.md`). Another row (a plan review, the dogfood, round 3 of a fix,
a light issue) is a `model=` on its line of `tools/status`; the coordinator
chooses no model itself.

## Why these models

- **Coordinator.** It decides, so Opus at every budget: the default of every
  plan; a long-lived coordinator held about a tenth of the cache reads, so a
  cheaper model would save about 5%. Fable as orchestrator cost 19% more for
  the same score in a vendor test.
- **Deep roles.** Planning errors cascade into the build. The vendor advice
  is to raise effort before switching model: xhigh first, Fable at `high`
  only; `low` keeps them, they hold a small share of the tokens. Fable over
  the plan limit bills credits (setup step 0).
- **Workers.** Subagents held about 90% of the cache reads; Sonnet costs
  about half. In one trial on four issues, medium effort left three
  must-fixes and high one or none. Sonnet at `low` is a judgement.
- **Sweeper ci at `large`.** Many lanes load hosted CI, which was half of a
  PR's life; a signal sees only the local gate.
- **Light issues.** Docs, moves and decided edits need no high effort; one
  project ran them on a medium tier. A judgement.
- **Ceiling.** Merges per slot-hour fell from about 0.6 to 0.4 as open PRs
  grew; quota was the harder limit (rule 13).

## Workers that adapt

`C` = min(lanes, the worker ceiling, `host_slots`); `S` = min(C, 3).
The signals come from `.git/loop.log`, which `tools/merge-train` writes.
Window: the last 10 merged PRs. Signals:

1. more than 2 conflicts in the train;
2. under 70% of the PRs merged with no drop by the train;
3. the median gate time of the last 10 trains over twice that of the 10 before;
4. more than one fix per merged PR.

Two signals or more: one worker. One: S − 1. None: S, and one more per 10
clean merges while READY issues wait, up to C. Add slowly, cut fast, raise
only while work waits: developers misjudged their own speed by about 40
points in a controlled trial. The thresholds are judgement.

**After a usage limit** (`tools/tick --limit`) the ceiling is two lower for
7 days, about a quota week: most idle hours measured came from one quota
stop. `tools/signs --tokens` reads tokens per merged PR from the transcripts.

## Where the values live

`tools/project.json`: the three values, `host_slots`, `open_issues` (0 = 10
per lane plus 10), the Project number and the owner's login (the trusted
author). Agents cannot change it: the deny
rules, the owner step of the train, and `tools/profile`, which refuses an
uncommitted working copy. To change a
value: edit, commit, `tools/profile --apply` (front matter and
`.claude/settings.json`), commit.

Not parameters: the lanes; `host_slots` (`tools/profile --measure-host`);
the worker count; the deadline and the platforms. No per-rule overrides.
