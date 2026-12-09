# Architecture

Capped by `tools/profile`. Lock: `plan`. Only what must be decided before the
first row of real data, and what code cannot state yet. A section is deleted
when code or a test states it. If nothing in this product freezes, delete this
file.

## What freezes

What is costly to reverse at the size of the last row of the release train.
Each line has its row in `DECISIONS.md`, with the study that fixed it.

| What | Frozen from | Size at the last row of the train |
|---|---|---|
| <keys, sort order, identity, a file format, the set of engines> | <release> | <rows, bytes, rate> |

## Data model

<The entities, their keys and their order. Link to the code when it exists.>

## Size budget

<Rows, bytes and rate at the last row of the train, against the disks and memory of the target.>

## Reserved

<What a later row of the train needs from a freeze: a field, a version point. Nothing is built for it now.>
