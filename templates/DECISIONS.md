# Decisions

Append only. One row per decision. To change a decision, add a row that names
the row it replaces. Studies end here: question, answer, numbers, source.
Only an issue that holds the lock `plan` edits this file.

- Decision: what was decided, in one sentence. For a mechanism (an engine, a
  durability level, a protocol, a configuration system, a process step): the
  property it protects, at what size, and the cheapest mechanism that keeps
  that property at that size.
- Reason: a measurement, from the running product or from a study, with
  its source. An argument is not enough for a mechanism beyond the simplest:
  until a number exists, the row says "reserved" and names its trigger.
- What would change it: the observation that reopens it.
- Status: `holds`, `replaced by <date>`, or `refuted: <what was measured>`. A
  refuted assumption stays, so that nobody makes it again.

| Date | Decision | Reason | What would change it | Status |
|---|---|---|---|---|
