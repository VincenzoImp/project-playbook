# 8. How many agents

As many as there are disjoint lanes, no more than the budget pays for, and
no more than the host builds at one time: `tools/profile` computes the
number and lowers it on collisions ([0-profile.md](0-profile.md)). Ready
issues are not the limit: with up to 8 agents, dozens of issues were ready
and there was room for 3.

## Lanes

A lane is a set of paths that one worker at a time may change.

- **Find the seams:** packages, modules, services. PRs open together in
  different lanes shared a code file in about 2% of pairs; in the same lane,
  in about half.
- **One owner per shared interface.** Other lanes ask through its issues.
- **A lock for a file outside every lane:** a hot file, a frozen format, the
  dependency lock file, the CI workflow, the plan files.

Lanes and locks are two tables of `ROADMAP.md`, each row with its paths; each
issue has `Lane:` and `Locks:`. `tools/next` never shows two `READY` issues
that share one, and holds a lane or lock while an open PR's diff touches its
paths: a declared line can be wrong, and the diff check costs one call per
open PR (skipped with one lane). Split an issue that crosses lanes; an
interface change that must land with its callers names every lane: in one
project, lanes on neighbouring code kept re-merging `dev` until such a change
ran alone.

## What limits the lanes

| Limit, measured | Remedy |
|---|---|
| A shared document: over a third of code PRs edited one file that copied the code | Generate it or delete it |
| A list written by hand in 6 files | One registry; the others iterate it |
| A hot file of thousands of lines | Split it by concern, as a pure move, when no PR is open on it |

About half of the code PRs carried a "merge dev into branch" commit: each is
a CI round and an agent turn.

Start with the lanes you can prove disjoint (`tools/signs` lists the files
most PRs touch). Throughput per slot falls before it looks wrong: from about
0.6 merges per slot-hour with 2-3 code PRs open to 0.4 with 6-8. So the
worker count rises one at a time and falls at once.

## The merge train

PRs that are each green can break `dev` together: half of the code PRs
merged on a base their last CI run never saw.

`tools/merge-train` builds `dev` plus the squash of every ready PR (the
script defines "ready"; oldest first), runs the full gate once on the
result, and merges in that order. The tree of `dev` must then equal the tree
that passed; a tree that passed before is not gated again. A red train is
halved: `dev` alone first (red there: no PR is dropped, the run stops), then
the first half, then the second on top of what passed. One bad PR in n costs
about log2 n more gates, not n. The PR that turns the gate red gets a failure
status and the log; none red in the end logs `flaky`. In one project 8 of 30
trains at a close were red. Only PRs of this repository by trusted logins
are seen. Each line goes to
`.git/loop.log`, which feeds the signals.

No "require up to date": each merge would force a sync and a CI run on every
other open PR.

## Worker lifecycle

- **A worker ends when its PR is open.** About half of the commits of a code
  PR came after it opened: the worker stayed alive through CI and review
  rounds. Subagents used about 90% of the tokens.
- **Each worker is its own subagent**, started in the background by the
  coordinator at `C` ≥ 2, so a close pass never holds a review.
- **A red gate, a conflict or a must-fix starts a fix:** the author resumed
  while its session is within the cache life, else a fresh implementer with
  the issue, the diff and the log.
- **An agent hands over** when work leaves its issue's boxes, lanes or locks;
  its report gives the turns used. In one project, agents of over 300 turns
  held about half of the cache reads of a milestone; `maxTurns` is the
  backstop.
- **One push per round:** over a hundred CI runs were cancelled by a newer one.
- **A short brief:** the issue, and an `AGENTS.md` inside its cap. One rules
  file was over 90 KB, about 23k tokens in every turn.

## The coordinator and the budget

The coordinator is one session with a table, line and action
([3-run.md](3-run.md)); it judges twice: the reason it gives a fix, and the
first line of a review comment. Merging, status, starts and publishing are
scripts. One coordinator kept as one conversation grew to thousands of
messages, each with hundreds of thousands of tokens: hence the restarts.

Throughput per week = weekly quota ÷ tokens per merged PR, which
`tools/signs --tokens` reads from the transcripts. Cut tokens per PR first:
the points of "Worker lifecycle".
