# Project playbook

A method and a kit to plan and run a software project that coding agents
(Claude Code, Codex) build under one human owner: from weeks with one agent
to months with several.

## The parameters

Three choices adapt the whole kit. Each has a default, lives in
`tools/project.json`, and can change later. Every rule or tool that varies
reads them through `tools/profile`; nothing else is a setting.

| Parameter | Values (default) | How to choose |
|---|---|---|
| `scale` | small, medium, large (medium) | Issues in the whole release train: up to about 50, up to about 300, more. Before a train is drafted: weeks × lanes × 5; then its count wins |
| `budget` | low, mid, high (mid) | low: Pro or Team standard. mid: Max or Team premium. high: Ultra. API: under $100 a month, $100-300, more |
| `stakes` | normal, high (normal) | high when a silent defect can cost a user what cannot be got back: keys, money, data that cannot be fetched again, a published format or protocol, safety |

Lanes and host capacity are measured; the worker count adapts to the run.
Details: [docs/0-profile.md](docs/0-profile.md).

## Start

**As the owner.** Read the rules below, then [docs/1-setup.md](docs/1-setup.md),
up to the handoff sentence. You decide the product, the order of releases,
what freezes, each mechanism and the three values; you do the steps that
need hands.

**As an agent.** You were given this repository and a product to set up:

1. Read this file, [docs/0-profile.md](docs/0-profile.md),
   [docs/1-setup.md](docs/1-setup.md) and [docs/2-plan.md](docs/2-plan.md).
2. Do "The order" of `1-setup.md`. Ask the owner only for a real decision,
   with your recommendation; give the commands of each **owner** step.
3. Stop when the handoff checks of the project's `docs/LOOP.md` pass.

The [skill](#use-it-as-a-claude-code-skill) gives the same path.

**Status.** The run-time rules come from one project's measured run of about
130 PRs in four days. The kit itself is not proven: `tests/e2e/run` reruns it
with no network (a bare remote, a stub of `gh`, stand-ins for CI and
sessions), on Ubuntu and macOS. Not run yet: real GitHub through a full
milestone, the supervisor with a real session ([docs/sources.md](docs/sources.md)).

## Requirements

`git`, POSIX `sh`, Python 3.9+, the GitHub CLI `gh` (written against
2.106.1); `tmux` for a supervised run. `.claude/` and `tools/tick` need
Claude Code v2.1.302+; Codex can read `AGENTS.md` and run the tools, not
tried. Check the kit on your host:

```sh
tests/e2e/run                       # in a clone of this repository
cd templates && for t in profile next status merge-train promote publish-issues tick signs longrun; do
  tools/$t --self-test || break; done; .claude/hooks/protect-tests.py --self-test
```

## The method on one page

1. **The plan is complete; the detail is rolling.** `ROADMAP.md` holds the whole product as an ordered train of releases. Every goal has a place; nothing is cut for being large. Only the current wave has detailed issues.
   Why: most issues written six milestones ahead in one project were closed or moved within a week.
2. **Keep the goals; triage the mechanisms.** A product goal stays by default. A mechanism (an engine, a durability level, a protocol, a process step) enters only on a number at the size the product must reach; until then it is a reserved row with its trigger.
   Why: a mechanism costs code before it protects anything; add complexity only when it demonstrably improves outcomes.
3. **Order: critical chains first, the most important capabilities first. Every milestone ends in something that runs and installs.** Release 0 is a tracer bullet on the real target within the first tenth of the planned duration, at most two weeks.
   Why: a thin path end to end finds integration problems first.
4. **A wave is what the lanes finish in one wave length** (`scale`: 7 or 14 days): the open milestone plus pull-ahead issues. `tools/profile` caps the open issues.
   Why: a large queue hides the critical chain: one issue of thousands of words blocked over a hundred others.
5. **Scope is sequenced, never reopened.** New work enters a running wave only for a red `dev`, a security or correctness defect, or a failing exit criterion; anything else is a finding line, a train row or a `later` issue of one sentence (the test: `templates/AGENTS.md`).
   Why: new work restarts a running cycle. One project opened about 30 issues while it completed under 20.
6. **One home per fact.** GitHub holds the issues; the repository holds `AGENTS.md`, `ROADMAP.md`, `DECISIONS.md`, `docs/ARCHITECTURE.md`, `tools/project.json`. No script syncs them. No prose restates code.
   Why: each copy needs a commit to stay true. One project made almost two bookkeeping commits per code commit.
7. **One issue = one branch = one PR = one mechanism.** At most 400 words and 3-6 boxes (1-6 for an owner, Hardening, Close or Study issue); aim under 400 changed lines of product code. No edit after work starts.
   Why: size drives rework. Small PRs needed about 1.5 CI runs and 20 minutes; very large ones about 5 runs and 2 hours.
8. **Done means every box is ticked in the PR with its evidence, and the code is clean.** A criterion is never relaxed quietly; a test is never weakened to get green. Deny rules, a hook and the owner's step protect the checks.
   Why: maintainers rejected about half of the agent PRs that passed; agents passed impossible tasks by exploiting tests.
9. **The owner's hands come first; the owner runs the product at each milestone.** Hardware, accounts, money, 2FA: label `needs-owner`, published first.
   Why: no agent can do these steps, so they decide the date.
10. **Sessions are short and start from the repository and GitHub alone.** A worker ends when its PR is open. The coordinator is one Opus session that restarts at a quiet point: after 6 hours, a rule change or a close.
    Why: a fresh context plus files beats a long compacted session; a running session does not see a rule change.
11. **Three check tiers, each as early as it can be; two branches.** A fast gate before every push; a full gate on the host that a merge requires; hosted CI on every push to `dev`, in batches. `main` holds only commits with a green hosted run. A red `dev` stops nobody: each failed job opens its own issue, closed by its fix.
    Why: CI was half of a PR's life. One project merged about 130 PRs in four days with `dev` red a sixth of the time; `main` was never red.
12. **Parallelism is the number of disjoint lanes,** capped by the budget and the host, and it adapts: workers fall on collisions, slow gates or rework, and rise slowly while work waits. Defects set the speed: one over a day old puts fixes first.
    Why: agents that share files wait for each other; merges per agent-hour fell as open PRs grew.
13. **Throughput per week is the weekly quota divided by the tokens per merged PR.** Cut tokens per PR (`tools/signs --tokens`) before you add agents. After a usage limit, two workers fewer for a week.
    Why: six to eight agents used a weekly quota in under two days, then stood still for over three.
14. **Review by risk.** A reviewer with a fresh context for each critical PR (`stakes` says which), each plan PR, and the product at a close. One round; a fourth failed round sends the issue back to the plan.
    Why: agents praise their own work; a separate evaluator finds more.
15. **Study before you freeze.** A `Study:` issue measures on real data first, compares the simplest option with the best-known one, reads literature only for a named question, and ends in one page and a `DECISIONS.md` row that the owner accepts.
    Why: a measurement is cheaper than the code it removes.
16. **The whole repository is reviewed on a rhythm:** a close pass at each milestone (sized by `scale`) and a sweep every 25 merged PRs or 7 days with a merge; one small PR and one comment per agent, never a re-plan.
    Why: agents add faster than they remove; every sweep in one project found something.
17. **Size caps are mechanical, and rules only shrink.** Tools enforce them on every file an agent reads at its start. A lesson becomes a tool check, or one rule that replaces another.
    Why: context files cost over 20% more for no general gain; in one project, prose rules doubled in three days while rules in tools held.
18. **GitHub: issue types Bug, Feature, Task. Labels `needs-owner`, `blocked`, `critical`, `pull-ahead`, `correctness` (first), `later` (never started).** Milestones are releases, in train order.
    Why: a label that no tool reads is noise; one project's size labels predicted nothing.
19. **A milestone closes with a checklist:** exit criteria, the close pass, owner dogfood, a report, the artefact, the next wave with a retrospective.
    Why: without a checklist, "closed" does not mean "done".
20. **Secrets never go through the chat. Tokens are least-privilege. The development host is not the deployment host.**
    Why: a chat is stored in transcripts and logs.
21. **Banned:** evidence ledgers, receipts, traceability files, review-of-review rounds, a plan with no runnable artefact before its end, a mechanism with no number, a rewrite with no measured reason, lists written by hand in several places.
    Why: they look like progress; one project had hundreds of evidence files and almost no product.
22. **A mechanism or a practice is added or removed only with the failure it guards against, its evidence, and the parameter values where it applies.** Before one is accepted, a reviewer asks: is there a simpler one with the same guarantee?
    Why: the first proposal is seldom the simplest; a practice dropped at one size can be needed at another.

Each "why" is a mechanism and a measurement of earlier agent-built projects,
rounded, or a source ([docs/sources.md](docs/sources.md)).

## Map

| Path | Content |
|---|---|
| [docs/0-profile.md](docs/0-profile.md) | The matrix of the three parameters, models per role, workers that adapt |
| [docs/1-setup.md](docs/1-setup.md) | The setup order, labels, rulesets, tokens |
| [docs/2-plan.md](docs/2-plan.md) | Release train, what freezes, mechanism triage, studies, order, waves |
| [docs/3-run.md](docs/3-run.md) | Worker loop, status screen, review, the coordinator, the handoff |
| [docs/4-verify.md](docs/4-verify.md) | Evidence, protected checks and paths, the human gate |
| [docs/5-release.md](docs/5-release.md) | Milestone close, release notes, the next wave, re-planning |
| [docs/6-failure-modes.md](docs/6-failure-modes.md) | Failure mode, early sign as a number, countermeasure |
| [docs/7-speed.md](docs/7-speed.md) | Where time goes: the three check tiers, the two branches |
| [docs/8-parallel.md](docs/8-parallel.md) | Lanes, merge train, worker lifecycle, the coordinator |
| [docs/9-maintenance.md](docs/9-maintenance.md) | Close pass, sweep, the test pyramid |
| [docs/sources.md](docs/sources.md) | Sources; what was verified and what was not |
| [templates/](templates/) | The kit: `AGENTS.md`, `ROADMAP.md`, `docs/LOOP.md`, `.claude/` (settings, hook, four subagents), `tools/`, CI, rulesets |
| [tests/](tests/) | `e2e/run`, the end-to-end run of the kit; `caps.sh`, the size caps |
| [skill/project-playbook/](skill/project-playbook/SKILL.md) | A Claude Code skill with six entry points |

Words: the **owner** is the one human; a **wave** is the issues that can run
now; a **lane** is a set of paths for one worker at a time; the **gate** is
the checks a merge requires; `dev` is the fast branch, `main` the verified
one; the **owner's paths** are `tests/acceptance/`, `.claude/`, `.github/`,
`tools/`.

## Use it as a Claude Code skill

```sh
ln -s /path/to/project-playbook/skill/project-playbook ~/.claude/skills/project-playbook
```

Then ask: "start a project", "plan the next wave", "hand the project to an
agent", "run one session", "close a milestone", "run a maintenance pass".

## Size caps of this playbook

`README.md` plus `docs/`: 11,000 words; a chapter 900; `templates/AGENTS.md`
60 lines and 700 words; each agent file 700 words; `templates/docs/LOOP.md`
1,100. `tests/caps.sh` checks them.

## Contributing

Open an issue with a measurement, a failing self-test, or a step where you
had to guess. A change keeps the caps and follows rule 22.

## License

MIT. See [LICENSE](LICENSE).
