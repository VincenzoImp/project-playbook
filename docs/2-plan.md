# 2. Plan

The plan is complete; the detail is rolling. The whole product has a place in
`ROADMAP.md`. Only the running wave has detailed issues.

## The release train

The train is an ordered table in `ROADMAP.md`, one row per release: what a
user can do after it. Every goal has a row; nothing is cut for being large. A
later release is one row, with no issues and no design.

- Release 0 is a tracer bullet: one thin path, in product code, on the real
  target, within the first tenth of the planned duration and at most two
  weeks. For a device: one operation on the real hardware.
- Every milestone ends in an artefact that installs and runs.

## What freezes

Keys, sort order, identity, file formats, the set of engines: at the last
row's size, a change after real data exists is a rewrite. Before issue 1:

1. List what is costly to reverse at the size of the last row of the train.
   Each is a row in `DECISIONS.md`, fixed by a study of the first wave.
2. The data model and the size budget live in `docs/ARCHITECTURE.md`.
3. Release 0 of a store writes to a disposable volume; production rows start
   after the freeze.
4. Before a freeze, read every later row and reserve what it needs; build
   nothing for it.

## Triage the mechanisms

A goal stays by default. A mechanism must earn its cost: write the property
it protects, at what size, and the cheapest mechanism that keeps it there.
Two common cases for data that can be fetched again:

| Mechanism often proposed | Property | Cheapest mechanism that keeps it |
|---|---|---|
| A log of its own and a synchronized receipt before every acknowledgement | No record is lost | Advance a source cursor after the insert is confirmed; fetch again after a crash |
| Several storage engines, each record stored more than once | Online reads, exports | One indexed store and file exports |

A mechanism beyond the simplest enters on a number; until then its row says
"reserved" and names the trigger.

## Studies

A study answers a question that can remove work or fixes what freezes; each
costly-to-reverse item gets one. It is a `Study:` issue, done by the planner
in one session, as deep as `scale` says ([0-profile.md](0-profile.md)):

1. Measure on real data, and audit the code that exists.
2. Compare the simplest option with the best-known production one.
3. Read literature or the web only for a question the issue names.

The output: one comment of at most a page with an options table of measured
numbers, and a draft PR "Plan decision" that adds the `DECISIONS.md` row; the
owner accepts it, then the gated issues start.
A missed target starts the issue's fallback. Studies run beside
the tracer bullet; nothing freezes before its answer.

Why: short probes changed plans within hours; a literature review with no
named question cost days and found less than a code audit.

## Order

1. The owner's hands (a device, an account, 2FA): `needs-owner` issues with
   the exact command, first; also those of later rows with a lead time.
2. Critical chains: the longest dependency chain, and the issue that most
   others wait for (`blocks N` in `tools/next`).
3. The most important capability first, with a box that runs it through the
   user's entry point: in one project a user reached under half of a dozen.
4. An issue of a later milestone that starts a long chain, or that a lane
   with no open issue can do now, is pulled ahead: it keeps its milestone and
   gets the label `pull-ahead`. An issue that waits on one of a later
   milestone without it is an inversion: `tools/next` prints it.
5. A change of results (speed, output) starts by recording the baseline on
   real data.
6. Split an issue that others need only in part.

## The wave, its cap and the inflow

The wave is the open milestone plus the pull-ahead issues: what the lanes
finish in one wave length ([0-profile.md](0-profile.md)). At `scale` small,
when the whole train fits the cap, all milestones publish at setup.
`tools/publish-issues` refuses a wave over the cap of `tools/profile`: 10
per lane plus 10, or a measured `open_issues`.

- New work enters the running wave only by the entry test of `AGENTS.md`;
  anything else is a finding line, a train row or a `later` issue: one
  sentence and its source, no box, by any role, with no commit and no lock.
  `tools/next` never starts one; the close gives each a fate. A correctness
  defect is never `later`.
- Each lane has one "Hardening" issue per milestone, done last: the
  cool-down slot for its finding lines.

## How to write an issue

The anatomy is `.github/ISSUE_TEMPLATE/task.md`; `tools/publish-issues`
checks the size and the boxes. Good:

```markdown
A file of one word prints one line

Lane: core
Depends on: #32

**Goal.** [...] **Context.** [...] **Design.** [...]

**Acceptance**
- [ ] Test `one_word_one_line` passes.
- [ ] `printf 'a\n' | bin/tally -` prints `1 a` and exits 0.
```

Bad, seen in one project: five outcomes in the title, about 30 boxes, over a
hundred issues waiting for it: 7 issues in one.
