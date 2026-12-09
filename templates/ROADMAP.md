# Roadmap

Capped by `tools/profile`. The whole product is here, as an ordered train of releases:
every goal has a place, and nothing is cut for being large. Only the wave has
issues. Work items are GitHub issues, not lines in this file.

## Product

<One sentence: what the product is, for whom, and what the user runs.>

Not in the product: <non-goal>, <non-goal>.

## Release train

In order. One row per release: what a user can do after it and not before
it. The first word of a row is the title of its milestone; `tools/next`
reads the order of the milestones here. A new goal gets a row here, or a
`later` issue. A row moves with a row in `DECISIONS.md`; it is never dropped
silently.

| Release | A user can | Artefact |
|---|---|---|
| v0.0 tracer bullet | <one thin path through the real target: input, core step, output> | <what is installed or run> |
| v0.1 <name> | <capability, the most important first> | <artefact> |
| v0.2 <name> | <capability> | <artefact> |
| <...> | <every goal of the product, to the last one> | |

## Exit criteria of v0.0, due <date: within the first tenth of the planned duration, at most two weeks>

3 to 5, each observable. Those of a later release are written when its wave
is planned.

- <a command on the real target and its expected result>
- <a second command on the real target and its expected result>
- <the artefact installs and starts on a clean target: command>

## Lanes

One worker per lane at a time. Lanes share no files. A shared interface has
one owner lane. `tools/next` holds a lane or a lock while an open PR's diff
touches its paths.

| Lane | Paths | Owns the interface | Critical |
|---|---|---|---|
| <lane> | <directories> | <interface, or none> | <yes or no: at stakes high every issue of a critical lane is critical> |

## Locks

A file outside every lane changes only in an issue that names its lock. A
frozen format changes only under its lock.

| Lock | Paths |
|---|---|
| plan | `ROADMAP.md`, `DECISIONS.md`, `docs/ARCHITECTURE.md`, `AGENTS.md` |
| deps | <manifests, the lock file> |
| ci | `.github/workflows/`, `scripts/` |
| docs | `README.md`, `docs/` |
| <lock> | <a hot file; a frozen format or interface> |
