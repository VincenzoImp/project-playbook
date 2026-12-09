Title: A file's words are counted
Type: Task
Labels: critical
Lane: core
Depends on: target

**Goal.** `bin/tally FILE` prints one `count word` line per word, most frequent first.

**Context.** `bin/tally` prints the words.

**Design.** `tr`, `awk`, `sort`. Out of scope: options.

**Acceptance**
- [ ] `tests/acceptance/v0.0-count.sh` exits 0.
- [ ] `tests/unit/run.sh` has a case with the expected lines `2 a` and `1 b`.
- [ ] `tools/gate fast` passes.
