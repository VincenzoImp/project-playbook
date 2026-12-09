# 1. Setup

One code repository per product. Steps 1-5 run before the first session
inside the new repository: inside it, the deny rules refuse edits of the
held-out checks, the settings and the gate scripts ([4-verify.md](4-verify.md)).

## The order

An **owner** step needs the owner's terminal and `gh` login.

0. **Owner:** choose `budget` and `stakes`, and state the planned duration
   ([0-profile.md](0-profile.md)), with the agent's recommendation. At
   `budget` high, turn off usage credits or set a spend limit.
1. Copy the templates.
   ```sh
   mkdir <name> && cd <name> && git init -b dev
   cp -R /path/to/project-playbook/templates/. .
   git config core.hooksPath tools/hooks
   ```
2. Write `ROADMAP.md`: product sentence, non-goals, the whole train, the
   lanes, the exit criteria of release 0 ([2-plan.md](2-plan.md)). Its issue
   count gives `scale`. Write `docs/ARCHITECTURE.md` when something freezes,
   else delete it. List the studies that must answer before a freeze.
3. Fill every placeholder `<...>`; an unneeded one (no setup command,
   one platform) goes with its cell or job. In `tools/gate`, each
   `todo` line becomes a command, and `LIMIT` a memory bound or `none:` with
   the reason (macOS has no `ulimit -v`). In `.claude/settings.json`, one
   `Bash(<program> *)` rule per program the gate runs, never a shell or an
   interpreter alone: `Bash(make *)`. Write the
   values and the owner's login into `tools/project.json`, then run
   `tools/profile --apply` and `tools/profile`. This prints nothing:
   ```sh
   grep -nE '<[A-Za-z0-9][^>]*>' AGENTS.md ROADMAP.md docs/*.md tools/gate \
     tools/project.json .github/workflows/ci.yml .claude/settings.json
   ```
   Checks over 10 minutes go into `JOBS` of `tools/longrun`; none: delete it.
4. Add the smallest skeleton that builds, a `README.md`, a `LICENSE`, and
   one held-out check `tests/acceptance/<name>.sh` per exit criterion that is
   a command ([4-verify.md](4-verify.md)). Only this code has no issue.
5. The self-tests and `tools/gate fast` pass. Commit.
   With more than one lane: `tools/profile --measure-host`, then commit
   `tools/project.json`.
6. **Owner:** create the repository, the labels and the rulesets (below).
   Public is recommended: hosted minutes are free only there, and rulesets
   on a private repository need a paid plan. Without them the pre-push hook
   and the train are an honour system; the handoff says so and goes on.
   ```sh
   gh repo create <owner>/<name> --public --source . --push
   gh repo edit --default-branch dev --enable-squash-merge \
     --enable-merge-commit=false --enable-rebase-merge=false --delete-branch-on-merge
   ```
7. Write the first wave: one file per issue in `plan/wave/`, not committed
   ([5-release.md](5-release.md), "The next wave"): studies that gate a
   freeze first, one "Hardening" issue per lane, one "Close v0.0" issue. At
   `scale` small, every milestone at once when the train fits the cap. The
   owner reads the files. **Owner:** publish, then delete the folder.
   ```sh
   tools/publish-issues --dry-run plan/wave --milestone v0.0
   tools/publish-issues plan/wave --milestone v0.0 && rm -r plan
   ```
   Compare the train with the pace (about 5-10 merged PRs a week on a low
   budget, a judgement).
8. Wait for the first hosted run on `dev` to be green; `tools/promote` then
   creates `main`. The handoff checks of the project's `docs/LOOP.md` pass.
9. Hand the project to an agent ([3-run.md](3-run.md)).

## In an existing repository

1. Write `ROADMAP.md` from what exists; close each far issue into its train
   row. Replace the labels; open issues get `Lane:` and `Depends on:`.
2. Copy `.claude/`, `tools/`, `tests/acceptance/run` and `docs/LOOP.md`. Cut
   the rules to an `AGENTS.md` inside its cap. Project scripts go to
   `scripts/`: `tools/` is the owner's.
3. Rename the branches, add the rulesets, and move the PR checks to the
   three tiers ([7-speed.md](7-speed.md)).

## AGENTS.md

`CLAUDE.md` is one line, `@AGENTS.md`: Claude Code reads `AGENTS.md` only
when no `CLAUDE.md` exists. Keep both in git.

## Labels and milestones

Delete the default labels; create six. Issue types replace type labels.

```sh
gh label list --json name --jq '.[].name' | while read -r l; do gh label delete "$l" --yes; done
gh label create needs-owner --description "Hardware, account, money, 2FA"
gh label create blocked --description "The reason is in the last comment"
gh label create critical --description "Needs the independent reviewer"
gh label create pull-ahead --description "Later milestone; may start now"
gh label create correctness --description "Wrong result or data loss: first"
gh label create later --description "Beyond the wave; never started"
```

A milestone is a release named by the first word of its train row;
`tools/publish-issues` creates it, with a due date.

## The Project (optional)

A board, never a second home: a Project with a single-select field `Lane`
(token scope `project`); its number in `tools/project.json`.

## Rulesets on dev and main

A merge into `dev` needs a pull request, a linear history and the commit
status `gate/full`, which `tools/gate full` and `tools/merge-train` write.
`main` allows no deletion and no force-push.

```sh
gh api repos/{owner}/{repo}/rulesets --method POST --input .github/ruleset-dev.json
gh api repos/{owner}/{repo}/rulesets --method POST --input .github/ruleset-main.json
gh ruleset check dev && gh ruleset check main
```

`strict` stays false ([8-parallel.md](8-parallel.md)); no bypass actor.

## Tokens and hosts

- No agent session runs on the deployment host or holds its credential.
- A fine-grained token for this one repository: Contents, Issues, Pull
  requests, Commit statuses read and write; Actions read.
- The token lives in a file outside the repository:
  `GH_TOKEN=$(cat <token file>) claude`. Registry logins and 2FA stay with
  the owner.
- Start agents inside the repository: Claude Code loads the settings, hook
  and subagents of the start directory only.

Leave out CODEOWNERS, required approvals, a stale bot, sign-off checks and
any script that copies GitHub state into files.
