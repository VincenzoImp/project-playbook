#!/bin/sh
# Issue 3 (usage): tally with no file prints its usage and exits 2.
python3 - <<'PY'
p = "bin/tally"; t = open(p).read()
t = t.replace('[ -r "${1:-}" ]', '[ $# -gt 0 ] || { echo "usage: tally FILE" >&2; exit 2; }\n[ -r "${1:-}" ]', 1)
open(p, "w").write(t)
PY
