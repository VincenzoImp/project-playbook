Title: The archive names its version
Type: Task
Lane: pack

**Goal.** `tally.tar.gz` holds a file `tally/VERSION`.

**Context.** `pack/build.sh` builds the archive.

**Design.** `git describe --always`. Out of scope: signing.

**Acceptance**
- [ ] `sh pack/build.sh && tar tzf tally.tar.gz` lists `tally/VERSION`.
- [ ] `tools/gate fast` passes.
- [ ] `pack/build.sh` has no other change.
