# 7. Where time goes and how to get it back

Measure four numbers; run each check in the earliest tier that can. Below,
a project that ran every check on every PR.

## CI is capacity before latency

One PR run had about 25 jobs against an account limit of 20, about 130
runner-minutes, two thirds of them in job families that found under a tenth
of the defects; merged PRs took about 3 runs each, and half of a PR's life
was CI. Lint used about 1% of the minutes and caught about half of the
defects.

## Three tiers

| Tier | Runs | Time | Result |
|---|---|---|---|
| 1. Fast gate: format, lint, compile check | Before every push, as a git hook | Seconds | The push stops |
| 2. Full gate: every check the host can run | Once per merge train, in a clean checkout | Minutes | The status `gate/full` that a merge requires |
| 3. Hosted CI: other platforms, long checks, the clean release build | Every push to `dev`, in batches; nightly | Up to an hour | Green: `main` moves. Red: one issue per failed job |

Of the failed PR runs, a fast gate would catch about a third and the full
gate a fifth more.

## The costs of a local gate

| Cost | Guard |
|---|---|
| Honour system | The merge needs the status; the agent may not merge or write a status by hand. This stops a skip, not an attack |
| A dirty tree or a warm cache | A clean checkout; the clean build is a tier 3 job |
| Host shared with the agents | One gate per train; `LIMIT` in `tools/gate`; `host_slots` measured; independent steps in parallel under one job limit (one project cut its median gate to about a third) |
| One machine | Host down: nothing merges, no PR is blamed |

## Two branches

Merges on local evidence alone were fast, but about 25 merged PRs were never
tested on other platforms. Two branches keep the speed and the verdict.

- `dev` is the fast, default branch; work enters only through
  `tools/merge-train`. `main` points only to commits of `dev` whose hosted
  push run is green; tags and releases are cut from it.
- Hosted CI runs on each push to `dev`, never on a PR: every job, no path
  filter (subsets caused about half of the red runs on the base branch).
  One concurrency group per branch, `cancel-in-progress: false`: one run in
  progress, one waiting, replaced by a newer push. That is the batch.
- Only `tools/promote`, which `tools/merge-train` calls first, moves
  `main`: to the newest `dev` commit with a green push run, fast-forward.
  The pre-push hook refuses any other push.
- Each failed job of a red run opens its own reporter issue, `ci/JOB
  failed`, with the suspects: the commits `main` lacks. The fix goes to the
  suspect's author and closes it with `Closes #N`. The train goes on: a red
  `dev` stops nobody, `main` waits at the last green commit. In one project
  `main` was never red in about 130 merges; a stop on every red would have
  held merges about a sixth of the time (est.). A nightly job with no issue
  failed most nights unseen; a failed job's issue closed in about an hour.

`dev` is the default branch, so "Closes #N" works and schedules run there.

## Moving a check

A check moves to a later tier only with its delay stated. It is dropped
only on a number that shows what it caught, and added only for a defect
class that was seen. No advisory checks: one job that never passed was
merged over a dozen times. Measured:

| Check | Cost per PR run | Caught | Moves to | Protection delayed |
|---|---|---|---|---|
| 5-minute fuzz campaigns | a quarter of the minutes | none | Nightly | A crash is found up to a day later |
| Sanitizer jobs, other platforms | over a third | a handful | `dev` batch | A failure appears after the merge, in a batch of a few commits |

A new worktree starts with a cold build: share the build cache between
worktrees (`AGENTS.md` says how). A job's time limit is about 1.5 times its
slowest run; a network step is retried once; a flaky test goes into
quarantine with an issue.

## Long checks leave the critical path

A check over 10 minutes (fuzzing, soak, mutants, a matrix) goes into
`tools/longrun` on the host: one job at a time under `nice`, a time limit and
a memory limit (Linux only; macOS has none), in a clean checkout of `dev`. A
result is `ok` only with evidence, a count above 0; `empty` or `failed` opens
a reporter issue, and a job queued for twice its cadence counts as `late` in
`fixes first`. No agent waits on it. `tools/profile --check` refuses limits
that add up to more than the host's memory. One project's long runs asked
for more memory than the host had and lost several results.
