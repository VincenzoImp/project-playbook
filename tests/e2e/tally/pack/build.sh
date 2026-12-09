#!/bin/sh
set -e
d=$(mktemp -d); mkdir -p "$d/tally/bin"; cp bin/tally "$d/tally/bin/"
tar czf tally.tar.gz -C "$d" tally; echo "built tally.tar.gz"
