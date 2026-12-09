#!/bin/sh
# The size caps of the playbook, and the matrix of docs/0-profile.md against tools/profile. usage: tests/caps.sh
# Caps: README.md plus docs/ 11,000 words; a chapter 900; templates/AGENTS.md 60 lines and 700 words; every other file
# an agent reads at its start (templates/.claude/agents/*.md) 700 words; templates/docs/LOOP.md 1,100 words.
cd "$(dirname "$0")/.." || exit 2
fail=0
check() { if [ "$2" -le "$3" ]; then echo "ok   $1: $2 / $3"; else echo "FAIL $1: $2 / $3"; fail=1; fi; }
check "README.md plus docs/, words" "$(cat README.md docs/*.md | wc -w | tr -d ' ')" 11000
for f in docs/*.md; do check "$f, words" "$(wc -w < "$f" | tr -d ' ')" 900; done
check "templates/AGENTS.md, lines" "$(wc -l < templates/AGENTS.md | tr -d ' ')" 60
check "templates/AGENTS.md, words" "$(wc -w < templates/AGENTS.md | tr -d ' ')" 700
for f in templates/.claude/agents/*.md; do check "$f, words" "$(wc -w < "$f" | tr -d ' ')" 700; done
check "templates/docs/LOOP.md, words" "$(wc -w < templates/docs/LOOP.md | tr -d ' ')" 1100
# The tables under "## The matrix" of docs/0-profile.md are the output of tools/profile --matrix, line for line.
awk '/^## The matrix/ { on = 1; next } /^## / { on = 0 } on && /^\|/' docs/0-profile.md > "${TMPDIR:-/tmp}/matrix.doc"
python3 templates/tools/profile --matrix | grep '^|' > "${TMPDIR:-/tmp}/matrix.tool"
if diff "${TMPDIR:-/tmp}/matrix.doc" "${TMPDIR:-/tmp}/matrix.tool"; then echo "ok   docs/0-profile.md matrix = tools/profile --matrix"
else echo "FAIL docs/0-profile.md matrix differs from tools/profile --matrix (diff above)"; fail=1; fi
# Public text names no project: no issue number of three digits or more, no commit hash.
if grep -rnE '#[0-9]{3,}|\b[0-9a-f]{8,40}\b' README.md docs/; then echo "FAIL README.md or docs/ name an issue or a commit (above)"; fail=1
else echo "ok   README.md and docs/ name no issue number or commit hash"; fi
exit $fail
