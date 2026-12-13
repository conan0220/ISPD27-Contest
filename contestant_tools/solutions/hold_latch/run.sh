#!/usr/bin/env bash
set -euo pipefail
if [[ $# != 4 ]]; then
    printf 'Usage: %s <input_dir> <platform_dir> <output_dir> <top_module>\n' "$0" >&2
    exit 2
fi
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
input_dir=$1
output_dir=$3
name=$(basename -- "$input_dir")
if [[ "$name" == scan ]]; then name="$(basename -- "$(dirname -- "$input_dir")")_scan"; fi
mkdir -p -- "$output_dir"
export PLATFORM_DIR=$2 DESIGN_NAME=$4 SLA_RUNTIME="$here/runtime"
export MCMM_CONFIG="${MCMM_CONFIG:-$input_dir/mcmm.tcl}"
export INPUT_DEF="${INPUT_DEF:-$input_dir/input.def}"
export OUTPUT_DEF="${OUTPUT_DEF:-$output_dir/$name.def}"
export OUTPUT_VERILOG="${OUTPUT_VERILOG:-$output_dir/$name.v}"
export NUM_CORES="${NUM_THREADS:-8}"
# Resolve the manifest once before the OpenROAD process. Never shell out between stages.
SLA_STAGES=$(python3 "$here/runtime/manifest.py" "$here/pipeline.json")
export SLA_STAGES
exec "${OPENROAD_EXE:-/install/OpenROAD/bin/openroad}" -no_init -no_splash -exit "$here/runtime/pipeline.tcl"
