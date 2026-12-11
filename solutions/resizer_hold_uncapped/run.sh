#!/usr/bin/env bash
set -euo pipefail
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
root=$(cd "$here/../.." && pwd -P)
[[ $# == 4 ]]
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
export AB_TMP=$tmp AB_LOADER=$tmp/loader.tcl
export PHASE=gradient_export RUN_RESIZER=1 NUM_CORES=4 DESIGN_NAME=$4 OUTPUT_DIR=$3
export CORNERS='TC BC WC' LIBRARY_CORNERS='TC BC WC'
SCENES=$(python3 -B -c 'import sys,json; print(" ".join(json.load(open(sys.argv[1])).get("scenes",["TC","BC","WC"])))' "$1/benchmark.json")
export SCENES
case "${BENCHMARK_REL:-$(basename -- "$1")}" in nyuzi|coralnpu) export AB_BUFFER_PERCENT=100 ;; *) export AB_BUFFER_PERCENT="" ;; esac
python3 - "$root/evaluator/internal/evaluation.tcl" "$AB_LOADER" <<'PY'
from pathlib import Path
import sys
src=Path(sys.argv[1]).read_text()
prefix=src.split("report_units\n",1)[0]
assert len(prefix)<len(src)
Path(sys.argv[2]).write_text("\n".join(x for x in prefix.splitlines() if "legality_snapshot.tcl" not in x)+"\n")
PY
"$OPENROAD_EXE" -no_init -no_splash -exit "$here/optimize.tcl"
