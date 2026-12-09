---
name: project-playbook
description: Plan and run a software project of any size that coding agents build under one owner, with the project-playbook method - from weeks with one agent to months with several. Use it when the user starts a new repository or project, chooses or changes the scale, budget or stakes of a project, plans a wave or a milestone, asks to hand a project or its milestones to an agent, asks to do the next issue or to run a session, closes a milestone, or asks for a maintenance pass or a sweep (simplify code, check tests, check CI speed).
---

# Project playbook

The method lives in the playbook repository. This skill does not repeat it:
each entry point names the files to read, the points that need the owner, and
the test for done.

## Find the playbook

The playbook root is two levels above this skill, after symbolic links are
resolved:

```sh
PLAYBOOK=$(cd -P "${CLAUDE_SKILL_DIR}/../.." && pwd)
test -f "$PLAYBOOK/README.md" && test -d "$PLAYBOOK/templates" && echo "$PLAYBOOK"
```

If the test fails, ask the owner for the path of the clone. Do not guess.
To check the kit on this host before a first use: `$PLAYBOOK/tests/e2e/run` (no
network; a scratch directory from `mktemp -d`).

## Always

- Read `$PLAYBOOK/README.md`, sections "The parameters" and "The method on
  one page", once per session. The 22 rules there are the canon; what varies
  with the project varies only through `tools/profile`
  (`$PLAYBOOK/docs/0-profile.md`).
- Never reduce what gets built. A goal that does not fit now gets a later row
  in the release train. Only a mechanism can be replaced, and only with the
  property it protects, its size and a number written down.
- Ask the owner only for a real decision (product sentence, order of the
  train, what freezes, a mechanism, a step that needs hands). Give a
  recommendation with the question.
- Add no process: nothing that rule 21 bans, no extra labels, no extra
  planning files, no script that copies GitHub state. An idea beyond the
  wave is a `later` issue of one sentence.
- The project's `AGENTS.md` wins over this skill.

## 1. Start a project

Read `$PLAYBOOK/docs/0-profile.md`, `$PLAYBOOK/docs/1-setup.md` and
`$PLAYBOOK/docs/2-plan.md`. Do the steps of "The order" in `1-setup.md`, in
that order. For a repository that exists: "In an existing repository".

- Step 0: ask `budget`, `stakes` and the planned duration, each with your
  recommendation. `scale` follows the draft train of step 2.

- Step 2: get the product sentence, the release train, the lanes and what
  freezes from the owner, or propose them and get a yes. Show the owner the
  list of steps that need the owner's hands, and the mechanism table.
- Step 6 is the owner's. Give the owner the commands. Do not run them unless
  this session uses the owner's own `gh` login and the owner says go.
- Step 7: write the first wave yourself, by the rules of entry point 2. The
  `planner` subagent is not loaded in the conversation that created the
  repository, and the first wave needs no PR.
- Step 9 is entry point 3, in a new session inside the repository: only
  there are the deny rules, the hook and the subagents loaded.

Done when: the placeholder `grep` of step 3 prints nothing and the handoff
checks of the project's `docs/LOOP.md` pass.

## 2. Plan the next wave

Read `$PLAYBOOK/docs/2-plan.md` and the section "The next wave" of
`$PLAYBOOK/docs/5-release.md`. Do its steps. Inside the repository, use the
`planner` subagent with the milestone, and the lanes or "all".

- The issue files in `plan/wave/` are for the owner to read. Publish only
  after the owner's yes, under the owner's `gh` login:
  `tools/publish-issues`, first with `--dry-run`.
- A change of the train, and each new mechanism, is the owner's decision:
  propose the row for `DECISIONS.md`.
- Delete `plan/wave/` in the same PR after the publish.

Done when: `tools/next` shows the new issues (as pull-ahead while the
earlier milestone is open), `tools/profile --check` passes, each issue has a lane
and the anatomy of `2-plan.md`, the milestone has one "Close" issue, and
`plan/wave/` does not exist.

## 3. Hand the project to an agent

Read "Handing the project to an agent" in `$PLAYBOOK/docs/3-run.md` and the
project's `docs/LOOP.md`. If the working directory at the start of this
session is not the repository root: stop and say so.

- Run the handoff checks of `docs/LOOP.md`. A check that fails goes to the
  owner; do not start the run over it. With no rulesets: say "no ruleset:
  honour system" and go on.
- Run `tools/tick --start` with the milestones the owner named. With one
  worker (`C` = 1 in `tools/profile`) this session is the coordinator: go on
  as entry point 4. With more, the command starts the supervisor in tmux, or
  prints the command for the owner; report the status screen and how to
  stop, and end. Do no issue yourself.

Done when: every check passed, and at `C` ≥ 2 `.git/loop.log` gets a
"session start" line and the owner has the stop command.

## 4. Run one session

If the working directory at the start of this session is not the repository
root, or the `reviewer` subagent is not in your agent list: stop and say so.

You are the coordinator in its `C` = 1 form, at the top of the project's
`docs/LOOP.md`. Read it and `AGENTS.md`, run `tools/status`, and act on each
line once, in its order of work, as the table says. An issue the owner names
is claimed and given to an `implementer` subagent; do no issue yourself. An
instruction the owner gives is written down in the same turn. Then run
`tools/merge-train`. Asked for more: run another pass, or hand the project
over (entry point 3). Details: `$PLAYBOOK/docs/3-run.md` and
`$PLAYBOOK/docs/4-verify.md`.

Done when: each line of the first screen was acted on or waits for the
owner, each PR at step `review` has its "Review:" comment, and
`tools/merge-train` ran after the subagents ended.

## 5. Close a milestone

Read `$PLAYBOOK/docs/5-release.md`. Work through the boxes of the "Close"
issue.

- The close pass is entry point 6: `tools/next` prints the `close` line
  when only the close issue is left.
- The report is one comment on the close issue, not a file.
- A command on the real target: prepare it with its expected result. The
  owner runs it. Do not tick that box for the owner.
- The tag, and a public release if the owner wants one: write the notes and
  give the owner the commands of `5-release.md`. The owner runs them.
- The rest of the next wave is entry point 2.

Done when: the tag is on a commit of `main`, the artefact installs
on a clean target, the report comment exists, the milestone is closed and the
next wave is published.

## 6. Run a maintenance pass

Read `$PLAYBOOK/docs/9-maintenance.md`. Inside the repository, act on the
`close`, `sweep` or `ci` line of `tools/status` as the table of the project's
`docs/LOOP.md` says: the `sweeper` subagent with its targets. With no such
line and an explicit request: one sweep with the target the owner names, on
the open "Close" issue.

- Each run ends in one comment on that issue and at most one small PR.
  Nothing else: no new issues, no re-plan, no roadmap edit.
- A finding on the owner's paths (`tests/acceptance/`, `.claude/`,
  `.github/`, `tools/`) goes to the owner as a box.

Done when: each agent named by the line has posted its comment, each PR went
through `tools/merge-train`, and the line is gone from `tools/status`.
