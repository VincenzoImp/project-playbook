# 9. Keeping the code small and the tests strong

Agents add code and tests faster than they remove them. Clean code is part of
done: the quality bar and the comment rule of `AGENTS.md`, the diff read of
worker step 3, the reviewer's `Simpler:` line. On top of that, the whole
repository is reviewed on a rhythm that the loop runs by itself.

## When: the close pass and the sweep

- **The close pass**, when only the "Close" issue of a milestone is left:
  `tools/next` prints `close` with the comments it lacks. Its agents follow
  `scale` ([0-profile.md](0-profile.md)); at `stakes` high, the tests target
  adds mutants. The next wave waits for the pass.
- **The sweep**, after 25 merged PRs or 7 days with a merge, counted from the
  last close-pass or sweep comment (choices): `tools/next` prints `sweep
  <target>`, rotating `code`, `drift`, `rules`, `tests`, `ci`. A due close
  pass cancels it; with one worker it runs only when no issue is READY.
- **Target `ci`** also on a signal (the median gate time doubled, a flaky
  train) and at each close at `scale` large.

Each run posts one comment on the "Close" issue that starts with its word
(`Dogfood:`, `Simplify:`, `Tests:`, `CI:`, `Sweep <target>:`): so `tools/next`
knows it ran.

## What is reviewed

| Item | Target or agent | When |
|---|---|---|
| Dead, stale, duplicate code; a module that can be smaller | `code` | close, sweep |
| Stale documents, copied figures, deprecated or duplicate dependencies | `drift` | sweep; close at small |
| Rules a script can check or the code states | `rules` | sweep |
| Weak or mergeable tests; tests that fail under load; mutation survivors | `tests` | close, sweep |
| CI health, flaky tests, what each check caught | `ci` | on a signal, sweep; close at large |
| Fragile code that works by accident; unreachable features | reviewer mode `milestone` | close at medium, large |
| Priorities, critical path, process numbers, old bugs | planner retrospective; `tools/signs` | close at medium, large |

Evidence, rounded: one clean-up found about a thousand dead lines; one sweep
found about 60 stale places in documents; every sweep of one project found
something, about one per 30 merges; a full review found half of the features
unreachable from the entry point; one property tested at five levels used a
third of the test CPU time; a mutation audit found about 200 survivors and
real defects. Duplicated code is rising in agent-era code bases, and
refactoring falling ([sources](sources.md)).

## The bounds

- One PR under 400 lines plus one comment per run; the rest are boxes;
  `maxTurns` is the time box.
- Never a file that an open PR touches; a path under a lock only when no
  in-flight issue holds it (`tools/next --locks`); never a frozen format or
  the owner's paths: those are boxes for the owner.
- Behaviour does not change. No test is weakened.
- The output is a box or a line, never a re-plan, a new issue or a roadmap
  edit. Code with no caller that an open issue or a train row names is
  wired, not deleted.
- A reviewer asked to find problems always finds something; fixing every
  finding adds layers. So a pass reports correctness and removal only.

Why: the re-plan after one unbounded review paused a product for days.

## Tests

A test is deleted only with proof: the test that still fails for the same
defect, shown by one seeded bug or mutant. A check is never dropped here
([7-speed.md](7-speed.md)). Lines do not buy strength: at about one test
line per code line, an audit found about 200 behaviours that no test
checked.

**Mutants** run at `stakes` high, at the close, on the critical paths changed
since the previous tag (`cargo mutants --in-diff`, `mutmut`): developers
who see mutants write better tests, and mutants couple with real faults; a
diff run is fast but no substitute for one full audit before a release that
freezes a format. Never per PR; daily only through `tools/longrun` when its
queue is idle.

The test pyramid for agent code weights checks whose expected result comes
from elsewhere:

1. **Differential and oracle checks first:** the same input through the
   product and an independent reference; round trips. All operations go
   through one harness. An untested oracle once accepted 10 of 10 wrong
   outputs, so the oracle has its own tests: seeded bugs it must reject.
2. **Property tests in place of many example tests:** one table or one
   strategy per rule.
3. **Few end-to-end tests on the real artefact:** 3 to 5, through the user's
   entry point.
4. Unit tests for private arithmetic only.

Time budgets (one project's target): the tests of the full gate in 2
minutes, none above 10 seconds; 60 minutes at night. A few dozen tests took
most of the time: move those. No cap on test lines: it invites weaker tests.
