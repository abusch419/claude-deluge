#!/bin/bash
# Usage: ./jam.sh [minutes]  (default 30). Survives Deluge restarts.
cd "$(dirname "$0")"
end=$((SECONDS + ${1:-30} * 60))
while [ $SECONDS -lt $end ]; do python3 tempo.py 2>/dev/null; sleep 2; done
