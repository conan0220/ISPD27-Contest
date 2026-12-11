#!/usr/bin/env bash
set -euo pipefail
usage() { printf 'Usage: %s -s <solution_name>\n' "${0##*/}"; }
die() { printf 'Error: %s\n' "$*" >&2; exit 2; }
if [[ $# == 1 && ( "$1" == -h || "$1" == --help ) ]]; then usage; exit 0; fi
if [[ $# != 2 || "$1" != -s ]]; then usage >&2; exit 2; fi
solver=$2
[[ "$solver" =~ ^[A-Za-z0-9][A-Za-z0-9_.-]*$ && "$solver" != solution_template && "$solver" != best ]] ||
    die 'Use a folder name such as my_solution (solution_template and best are reserved).'

root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
dest="$root/$solver"
[[ ! -e "$dest" && ! -L "$dest" ]] || die "Already exists: $dest"

stage=$(mktemp -d "$root/.create_solver.XXXXXXXX")
trap 'rm -rf -- "$stage"' EXIT
mkdir -- "$stage/$solver"
cat > "$stage/$solver/run.sh" <<'SOLVER_STARTER_EOF'
#!/usr/bin/env bash
# Implement your optimizer here. This starter intentionally makes no netlist changes.
set -euo pipefail
if [[ $# != 4 ]]; then
    printf 'Usage: %s <input_dir> <platform_dir> <output_dir> <top_module>\n' "$0" >&2
    exit 2
fi
input_dir=$1
output_dir=$3
name=$(basename -- "$input_dir")
if [[ "$name" == scan ]]; then name="$(basename -- "$(dirname -- "$input_dir")")_scan"; fi
mkdir -p -- "$output_dir"
# Write or call your own optimization algorithm here.
# Replace the two example copy commands below with code that writes the final DEF and Verilog.
cp -- "$input_dir/input.def" "${OUTPUT_DEF:-$output_dir/$name.def}"
cp -- "$input_dir/input.v" "${OUTPUT_VERILOG:-$output_dir/$name.v}"
SOLVER_STARTER_EOF
chmod +x -- "$stage/$solver/run.sh"
# Do not replace a destination created by a concurrent invocation.
mv -nT -- "$stage/$solver" "$dest"
[[ ! -e "$stage/$solver" ]] || die "Already exists: $dest"
printf 'Created: %s\nEdit: %s/run.sh\n' "$dest" "$dest"
