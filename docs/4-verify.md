# 4. Verify

## Evidence beside every box

The PR copies the acceptance boxes of the issue. A box is ticked only with its
evidence on the same line: a command and its output, a test name, or a file.

```markdown
Closes #12

## Acceptance
- [x] `printf 'a\n' | bin/tally -` exits 0: `1 a`
- [x] Test `one_word_one_line` passes: `make test T=one_word_one_line`, `1 passed`
- [ ] `docs/format.md` states the output line: not done, moved to #19

## Not checked
- The run on the real target (#2, needs-owner)
```

- An open box is honest when it names its leftover issue, open; the merge
  train sends a PR whose open box names no open issue back to a fix.
- A criterion is never relaxed quietly. The issue is not edited to fit the code.
- Evidence lives in the PR and in issue comments. No evidence file, receipt
  or ledger in the repository.

## Checks protected by mechanism

Ordinary tests live beside the code, and the agent writes them. Held-out
checks live in `tests/acceptance/`: one script for each exit criterion that is
a command; `tests/acceptance/run` runs them all. They are written at planning
time, so they fail until the work is done; they are not part of the gate. The agent runs them and cannot change them.

A sentence in `AGENTS.md` does not hold: agents passed conflicting tasks by
exploiting the tests, for example by deleting a failing one
([sources](sources.md)). So four mechanisms, and the human gate:

1. **Deny rules.** The `Edit(...)` deny rules of
   `templates/.claude/settings.json` are the one list of paths an agent may
   not edit: the held-out checks, the settings, the hook, `tools/project.json`
   and the owner's scripts. Other deny rules stop a merge by hand, a commit
   status by hand, a push to `main`, a force push, `--no-verify`,
   `gh release create` and `tools/merge-train --owner`.
2. **The hook.** `hooks/protect-tests.py` reads the same list and denies an
   edit of such a path at any depth, and a shell command that can change one.
   Its docstring says what passes.
3. **The train.** A PR on a protected path waits at step `owner` until the
   owner runs `tools/merge-train --owner N`. At `stakes` high that is every
   owner's path (`tests/acceptance/`, `.claude/`, `.github/`, `tools/`); a day's
   tool findings go into one issue, so the owner reads one PR a day. At normal it is the held-out checks, the settings, the hook and
   `tools/project.json`; another change to `tools/`, `.github/` or
   `.claude/` gets the reviewer, and `tools/gate full` runs every tool's
   self-test. One project merged tool changes with no owner step for four
   days, no harm seen: one owner who delegated everything.
4. **Trusted authors.** The train sees only PRs of this repository by the
   owner's login or the login of `gh`, and counts only their `Review:`
   comments; a fork PR would run its code on the host in the gate.

Limits:

- This is not a sandbox. A command that reaches a path without naming it
  passes the hook, and a Bash rule matches the command text. The Claude
  Code sandbox is the answer at OS level.
- The agent works with the owner's token and name, so a log by author proves
  nothing. The last guard is a box of the close checklist: the owner reads
  the diff of the owner's paths since the last tag.
- A held-out file must pass the formatter when the owner adds it. The agent
  cannot fix it later.

## The gate and the human gate

Three tiers run the checks ([7-speed.md](7-speed.md)). What matters here:
`tools/merge-train` runs the full gate on the exact tree that `dev` gets,
and nothing merges without it.

At the end of each milestone the owner runs the product on the real target,
for its purpose. Ten minutes are often enough; a service needs a soak, for
example 7 days of real traffic on the real host. The tag waits for the soak.
The lanes do not: they take pull-ahead issues. An agent's demo or a log does
not count; at `scale` medium and large, the reviewer's dogfood comes first.

Tests prove what they run. Release 0 on the real target, the held-out checks
and the owner's hands prove the product ([9-maintenance.md](9-maintenance.md)
keeps the tests strong).
