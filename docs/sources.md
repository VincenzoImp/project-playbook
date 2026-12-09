# Sources

Published sources behind the rules, read on 2026-12-05 or 2026-12-06. The
other half of the evidence is measurements of earlier agent-built projects,
in the chapters, rounded, without names; a reader cannot check them. Practitioner sources are marked (P); vendor
measurements (V).

## Verification, review, done

- [METR, 2026-03-10](https://metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main/): maintainers would not merge about half of 296 agent PRs that pass the tests. Rules 8, 9.
- [ImpossibleBench, arXiv 2510.20270](https://arxiv.org/abs/2510.20270): agents pass conflicting tasks by exploiting the tests; prompt and test access change the rate. Rule 8.
- [Claude Code best practices](https://code.claude.com/docs/en/best-practices): done is a check the agent can run; a fresh reviewer; a reviewer asked to find problems always finds some. Rules 8, 14, 16.
- [Harness design for long-running apps](https://www.anthropic.com/engineering/harness-design-long-running-apps) (V): a separate evaluator works better; planner errors cascade; remove harness parts when a new model makes them useless. Rules 14, 15.

## Sessions, instructions, models

- [Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents), [prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices): a fixed start routine; a fresh context plus files beats a long compacted session. Rule 10: hence the coordinator's restarts; one project's single coordinator session measured continuity, not tokens.
- [Evaluating AGENTS.md, arXiv 2602.11988](https://arxiv.org/abs/2602.11988): context files give no general gain and cost over 20% more. [OpenAI, harness engineering](https://openai.com/index/harness-engineering/) (P): a short `AGENTS.md`; recurring clean-up agents. Rules 16, 17.
- [Model configuration](https://code.claude.com/docs/en/model-config): Opus is the default of every plan. [Choosing a model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model): tune effort before switching model; Fable when xhigh falls short. [Cost and intelligence](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence) (V): Fable as orchestrator cost 19% more for the same score; on one dependent chain one strong model wins. [0-profile.md](0-profile.md).
- [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents): start simple; add complexity only when it demonstrably improves outcomes. Rules 2, 22.

## Parallel agents and pace

- [Multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system) (V): multi-agent runs use about 15 times the tokens of a chat. Rule 13.
- [Cursor, scaling agents](https://cursor.com/blog/scaling-agents) (P): 20 agents under locks ran at the throughput of 2-3. Rule 12.
- [Netflix concurrency limits](https://github.com/Netflix/concurrency-limits) (P, analogy): add slowly, cut fast. [DORA, WIP limits](https://dora.dev/capabilities/wip-limits/) and [small batches](https://dora.dev/capabilities/working-in-small-batches/) (P). [METR, early-2025 study](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/): perceived and measured speed about 40 points apart. Rules 7, 12.

## Planning, scope, studies

- [Tracer bullets](https://www.artima.com/articles/tracer-bullets-and-prototypes): one thin path end to end. Rule 3.
- [Shape Up](https://basecamp.com/shapeup/2.2-chapter-08) (P): no new work in a running cycle; a cool-down. [Scrum Guide](https://scrumguides.org/scrum-guide.html) (P): nothing that endangers the goal. Rules 5, 19.
- [XP spike](http://www.extremeprogramming.org/rules/spike.html), [design docs at Google](https://www.industrialempathy.com/posts/design-docs-at-google/) (P): a time-boxed probe; alternatives considered; length by size. Rule 15.

## Code health and tests

- [Opportunistic refactoring](https://martinfowler.com/bliki/OpportunisticRefactoring.html), [is quality worth the cost](https://martinfowler.com/articles/is-quality-worth-cost.html), [to comment or not](https://testing.googleblog.com/2017/07/code-health-to-comment-or-not-to-comment.html) (P): clean as you go; a comment says why. Rules 8, 16.
- [GitClear 2025](https://www.gitclear.com/ai_assistant_code_quality_2025_research) (P, vendor study): cloned lines rose, refactored lines fell. Rule 16.
- [Mutation testing at scale, arXiv 2102.11378](https://arxiv.org/abs/2102.11378) and [arXiv 2103.07189](https://arxiv.org/abs/2103.07189): filtered mutants are affordable; mutants couple with real faults. [cargo-mutants, in-diff](https://mutants.rs/in-diff.html): fast, not a full run. [Flaky tests at Google](https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html) (P). Rule 16.

## GitHub

Read with `gh api` from 8 public repositories: none has size or risk labels;
4 have stale or unused milestones. [Issue types](https://github.blog/changelog/2025-04-08-evolving-github-issues-and-projects/). [Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions): free hosted minutes only for public repositories; [rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets) on a private one need a paid plan. `gh` 2.106.1 `--help`: every flag the kit uses.

## Claude Code, checked

[Permissions](https://code.claude.com/docs/en/permissions), [hooks](https://code.claude.com/docs/en/hooks), [subagents](https://code.claude.com/docs/en/sub-agents), [settings](https://code.claude.com/docs/en/settings), [CLI](https://code.claude.com/docs/en/cli-reference), [skills](https://code.claude.com/docs/en/skills), [memory](https://code.claude.com/docs/en/memory): deny rules at any depth; hooks in subagents; `--permission-mode auto`, `--permission-prompts none`; subagent `model`, `effort`, `isolation: worktree`, `maxTurns`, `tools`; settings `model`, `effortLevel`; `--bare` skips hooks and `CLAUDE.md`; in `-p`, Fable over the plan limit bills credits without asking.

## Verified and not verified

The one home of this status; each script states its own in its docstring.

| Item | Checked | Not checked |
|---|---|---|
| The tools | Each `--self-test` (halving, green trees, trust filter, `later`, inversions, diff-held lanes, fixes first, the supervisor, the long-run queue); `tests/e2e/run`, whose step titles list what it walks, from setup to the close pass | Every call against GitHub; what `gh ruleset check` prints; `systemd-run`; a real long job |
| The Claude Code kit | The syntax against the pages above; one `claude -p` run: a deny rule and the hook held | A real coordinator under `tools/tick --supervise`; `--permission-prompts none` outside `-p`; `/loop` as a first prompt; whether background subagents survive a restart; the Fable limit seen by a subagent; the future bare default |
| The profile | The arithmetic, by self-test | Every threshold and band: the sweep at 25 or 7 days, 6 hours or 40 turns, a day for fixes first, 6 hours of `main` lag, two workers fewer after a limit; 5 issues per lane-week; the effort trial (four issues) |
| Tokens, Codex, Windows | The transcript fields `tools/signs --tokens` reads, on one host | Tokens per merged PR in a real run; Codex; Windows |

Most pages were read through a tool that summarises. The studies of agent
behaviour measured models of 2024 and 2025.
