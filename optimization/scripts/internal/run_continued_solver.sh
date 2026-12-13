#!/usr/bin/env bash
# run_submission times this exec but still evaluates against the original benchmark.
set -euo pipefail
stage=$1
case_name=$2
runner=$3
solver=$4
shift 5 # Drop adapter args and the original input_dir.
[[ $# == 3 ]]
export INPUT_DEF="$stage/input.def" INPUT_VERILOG="$stage/input.v"
export BENCHMARK_DIR="$stage" MCMM_CONFIG="$stage/mcmm.tcl" BENCHMARK_REL="$case_name"
exec "$runner" "$solver" "$stage" "$@"
