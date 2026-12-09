Title: tally with no file prints its usage
Type: Task
Lane: core
Depends on: count

**Goal.** `bin/tally` with no argument prints `usage: tally FILE` on standard error and exits 2.

**Context.** `bin/tally` reads one file.

**Design.** One check of `$#` before the read. Out of scope: options.

**Acceptance**
- [ ] `bin/tally; echo $?` prints the usage line and `2`.
- [ ] `tests/unit/run.sh` passes.
- [ ] `tools/gate fast` passes.
