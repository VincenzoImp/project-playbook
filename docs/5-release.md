# 5. Release

A milestone is done when a tag and an artefact that installs and runs exist,
and the owner has run the product. A public release is optional.

## Milestone close checklist

The checklist is one issue per milestone, "Close <milestone>", from
`templates/.github/ISSUE_TEMPLATE/close.md`, with the label `needs-owner`,
the lock `plan`, and every other issue of the milestone as a dependency. Its five boxes: nothing else of the milestone is open, and each
`later` issue of the next milestone or of none has a fate; the close pass ran
and each finding has a place, tests that fail under load fixed first, a move
showing equal tests and outputs before and after; one comment reports each
exit criterion on the real target, what slipped and why; the owner ran the
product and read the diff of the owner's paths ([4-verify.md](4-verify.md));
the tag and the artefact exist, the milestone is closed and the next wave is
published. In one project, load-sensitive tests were three of eight red
batches at a close, and none after they were fixed first.

The close issue is the inbox of the milestone: late findings, the close
pass and the sweeps are comments on it. When only it is left, `tools/next`
prints `close` and the close pass of `scale` runs
([9-maintenance.md](9-maintenance.md)). The owner runs what touches the real
target, then tags `main`: the artefact of its green hosted run is the
release artefact.

```sh
tools/promote && tools/status     # main is current
git fetch origin main && git tag v0.1 origin/main && git push origin v0.1
gh run download "$(gh run list -c "$(git rev-parse v0.1)" -w ci -e push \
  -s success -L 1 --json databaseId --jq '.[0].databaseId')" -n <artefact name>
gh release create v0.1 --verify-tag --prerelease --title "v0.1" \
  --notes-file /tmp/notes.md <artefact>      # optional
gh api repos/{owner}/{repo}/milestones --jq '.[] | "\(.number) \(.title)"'
gh api -X PATCH repos/{owner}/{repo}/milestones/<number> -f state=closed
```

Of 8 public repositories read, 4 had stale or unused milestones.

## Release notes

Notes written by hand, short:

- What a user can do now and could not do before.
- How to get it and run it: the exact commands, the artefact name.
- Known limits, in plain words ("one device, test data only").
- What was not verified.

Not a list of merged PRs; no claim nobody saw on the real target.

## The next wave

Three moments write issues: the setup (the first wave), a lane with no open
issue (`plan` on the status screen: that lane's issues of the next milestone,
with the label `pull-ahead`), and the close (the rest of the next milestone).
Waiting for the tag would stop every lane for a whole soak. After the setup
([1-setup.md](1-setup.md)):

1. The `planner` reads the train, the `later` issues, the comments of the
   close and hardening issues, and the code as it now is. It writes one draft PR "Plan
   the wave <milestone>": one file per issue in `plan/wave/`, the exit
   criteria, the rows for new mechanisms. At `scale` medium and large, the
   PR body starts with the retrospective (its items: `planner.md`): tools
   first; at most one new rule, by replacement.
2. The reviewer reads the PR in mode `plan` (at `scale` small only a PR
   that freezes); a must-fix there is the owner's decision.
3. The owner reads the PR: the order, the lanes, the size, the fate of each
   `later` issue. For each exit criterion that is
   a command, the owner commits the held-out check that the PR body gives to
   `tests/acceptance/` on the branch of the PR.
4. Publish from the branch, under the owner's login. Then delete the files in
   the same PR, make it ready, and send it: `tools/merge-train --owner N`.

   ```sh
   tools/publish-issues --dry-run plan/wave --milestone v0.2
   tools/publish-issues plan/wave --milestone v0.2
   git rm -r plan/wave && git commit -m "Publish the v0.2 wave"
   tools/next && tools/profile --check
   ```

`tools/publish-issues` checks the files and the cap before any call; a rerun
skips what is published.

## When to re-order, when to stop

`tools/next` prints `replan` when the issue that blocks the most others is
`blocked`, or has been startable for over 3 days with nobody on it, or when
the milestone is past its due date by over half a wave. The planner then
drafts "Plan restructure <milestone>: <trigger>": it moves rows, splits the
bottleneck, rewrites issues; it adds no train row. One review; the owner
merges or closes it. No second `replan` while it is open.

| Situation | Action |
|---|---|
| Release 0 does not run on the real target inside its time box | Stop. Choose a thinner path or fix the target. The product sentence changes only by the owner's decision |
| No runnable artefact fits before the end | Re-order: the thinnest path that runs becomes release 0 |
| A milestone is late | Move its last rows to the next release; keep the artefact and the date. Nothing leaves the train |
| The owner wants a rewrite or a new repository | First the failing measurement and the target, in `DECISIONS.md`. A late milestone is not a reason |
