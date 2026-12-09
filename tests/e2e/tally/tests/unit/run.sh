#!/bin/sh
bin/tally /nonexistent 2>/dev/null && { echo "FAIL missing file"; exit 1; }
echo "unit ok"
