#!/usr/bin/env bash
# Start the archived development player from turn one and open its native replay.
set -euo pipefail

policy_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
engine_checkout=${TOTENGINE_DIR:-/workspace/scratch/tot-ebcf3c06}
export CIVTOT_HOME=${CIVTOT_HOME:-/workspace/scratch/CIVTOT-lab}
export SEAT="$engine_checkout/target/release/examples/seat"
export PYTHONDONTWRITEBYTECODE=1

if [[ ! -x $SEAT || ! -x $engine_checkout/target/release/totdesktop ]]; then
    echo "Build the release seat and totdesktop in the ebcf3c06 checkout at $engine_checkout." >&2
    exit 1
fi

run_dir=$(mktemp -d)
trap 'rm -rf -- "$run_dir"' EXIT
PYTHONPATH="$policy_dir" JOBS=1 python3 "$engine_checkout/tools/player/judge.py" \
    alexander_king 32103 --difficulty 3 --barbarians 2 --orders "$run_dir"
orders="$run_dir/alexander_king-32103.orders"
test -s "$orders"
"$engine_checkout/target/release/totdesktop" "--replay=$orders" --follow=1 --speed=4 --turn=150
