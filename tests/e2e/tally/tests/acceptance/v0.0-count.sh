#!/bin/sh
t=$(mktemp); printf 'a b a\n' > "$t"
[ "$(bin/tally "$t" | head -1)" = "2 a" ]
