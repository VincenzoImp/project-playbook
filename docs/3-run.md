# 3. Run

## The worker loop

A worker is an implementer for one claimed issue. It starts from the
repository alone and ends when its PR is open: the five steps of
`templates/AGENTS.md`.

```sh
gh issue view 12 --comments            # step 1: the whole brief
git switch -c 12-one-word origin/dev
tools/gate fast && git push -u origin HEAD     # step 3: one push
gh pr create --title "<issue title>" --body-file /tmp/pr.md    # step 4
```

The worker does not wait for the gate or fix a later red; the next issue
gets a new session.

## The status screen

Real output of `tests/e2e/run`:

```
$ tools/status
dev    f00ac8d  hosted CI success at f00ac8d, finished 12-09 10:31 UTC
main   f00ac8d  dev is 0 ahead; the newest hosted run on dev: success at f00ac8d
loop   no supervisor: one interactive session
profile small/mid/normal  workers 2 (2 while READY issues wait); signals: none
pace   v0.0: 1 of 7 closed in 1 d; due 12-12; at this pace 12-15
PR     #8    train  gate none     closes #5: The archive names its version
PR     #9    review gate none     closes #2: A file's words are counted
v0.0: 0 ready, 0 held, 2 in flight, 4 blocked, 0 loose
  FLIGHT  #2    core  A file's words are counted  <- PR #9
  FLIGHT  #5    pack  The archive names its version  <- PR #8
  blocked #3    core  tally with no file prints its usage  <- #2
  blocked #4    core  Hardening v0.0: core  <- #2, #3
  blocked #6    pack  Hardening v0.0: pack  <- #5
  blocked #7    -     Close v0.0  <- #2, #3, #4, #5, #6
  start   nothing  <- workers 2, 2 in flight
```

From `v0.0:` on, the lines are `tools/next`; `tools/merge-train` gives each
PR its step. Each script defines its words at its top. Text by an author
who is not trusted shows as `[data from @login]`.

## Review by risk

| Change | Review |
|---|---|
| A PR that closes or refers to a `critical` issue (`stakes` says which) | Reviewer, mode `pr`, one round |
| A plan PR: a wave, a restructure, a freeze | Reviewer, mode `plan`: a simpler mechanism? lost after a crash, retry, restore? holds at the last row's size? |
| The product at a milestone close (`scale` medium, large) | Reviewer, mode `milestone`: the dogfood |
| A PR on the owner's paths | The owner; at `stakes` normal only the settings, hook, held-out checks and `tools/project.json`, the rest the reviewer |
| The rest | The gate |

The reviewer has a fresh context and sees the issue and the diff, not the
author's reasoning. Its report is one PR comment that starts with `Review:`;
a `Simpler:` line is advice. Only comments by trusted logins count. With a
must-fix, an implementer adds the failing input as a test; the train takes
the next commit with no second review. Each must-fix or drop is a round:
round 3 runs on the deep model; round 4 labels the issue `blocked` with a
`rewrite:` line for the planner.

## The coordinator

One session runs the turns of the project's `docs/LOOP.md`: its order of
work, its table, its restart rule. At `C` = 1 it is the owner's session,
agents in the foreground. At 2 or more, `tools/tick --supervise` keeps one
interactive session alive under tmux: a self-paced `/loop`, agents as
background subagents, so a close pass never holds a review. At a quiet point
after 6 hours or 40 turns, a rule change or a close, the session runs
`tools/tick --restart`; the supervisor starts a fresh one from
`tools/status` alone, also after a crash.

Why one session: one project ran about 130 PRs in four days this way, idle
hours down from two thirds to a tenth. Why restarts: a running session does
not see a rule change, and a long context costs every turn.

The session runs with `--permission-mode auto --permission-prompts none`: a
classifier reviews each action. Project `allow` rules need a trusted folder:
open one interactive session there first. Never `--bare`.

## Handing the project to an agent

The owner's whole instruction, in a new session inside the repository:

```
Run the project <repo>: milestones <A>, <B>. Follow AGENTS.md and docs/LOOP.md.
```

The session runs the "Handoff" checks of the project's `docs/LOOP.md` and
`tools/tick --start <A>,<B>`; at `C` = 1 it then runs the turns, else it
reports and ends. The run does not stop at a close: the lanes take
pull-ahead issues while the next wave is written. It is complete when the
last named milestone is closed.

## What the owner does

| When | The owner |
|---|---|
| Planning | Writes the product sentence. Decides the train, what freezes, each mechanism and the three values. Reads each wave before it is published |
| During the run | Reads `tools/status` daily. Does each `OWNER` issue within a day. Reads each PR at step `owner`, then `tools/merge-train --owner N`. Answers a `blocked` issue. An instruction in chat is written down in the same turn |
| End of a milestone | Runs the product on the real target. Tags. Closes the milestone |
