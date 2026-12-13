#!/usr/bin/env bash
set -euo pipefail
usage() { printf 'Usage: %s -s <solution_name> [-c <case> [<case> ...]] [--from-solution <name> --from-run <timestamp>] [--no-keep-out-dir] [--gpu]\n' "${0##*/}"; }
die() { printf 'Error: %s\n' "$*" >&2; exit 2; }
solution=
from_solution=
from_run=
keep=1
gpu_args=()
all_cases=(aes aes/scan jpeg jpeg/scan nyuzi coralnpu)
cases=()
while (($#)); do
    case "$1" in
        -s) [[ $# -ge 2 && -z "$solution" ]] || die 'Specify -s once with a solution name.'; solution=$2; shift 2 ;;
        -c)
            [[ ${#cases[@]} -eq 0 ]] || die 'Specify -c only once.'
            shift
            while (($#)) && [[ "$1" != -* ]]; do
                case "$1" in
                    aes|aes/scan|jpeg|jpeg/scan|nyuzi|coralnpu) ;;
                    *) die "Unknown case: $1. Valid cases: ${all_cases[*]}" ;;
                esac
                for selected in "${cases[@]}"; do
                    [[ "$selected" != "$1" ]] || die "Duplicate case: $1"
                done
                cases+=("$1")
                shift
            done
            ((${#cases[@]})) || die 'Specify at least one case after -c.'
            ;;
        --from-solution) [[ $# -ge 2 && -z "$from_solution" && -n "$2" && "$2" != -* ]] || die 'Specify --from-solution once with a name.'; from_solution=$2; shift 2 ;;
        --from-run) [[ $# -ge 2 && -z "$from_run" && -n "$2" && "$2" != -* ]] || die 'Specify --from-run once with a timestamp.'; from_run=$2; shift 2 ;;
        --gpu) [[ ${#gpu_args[@]} -eq 0 ]] || die "Specify --gpu only once."; gpu_args=(--gpus all); shift ;;
        --no-keep-out-dir) keep=0; shift ;;
        --keep-out-dir) keep=1; shift ;; # Backward compatibility
        -h|--help) usage; exit 0 ;;
        *) die "Unknown argument: $1" ;;
    esac
done
[[ "$solution" =~ ^[A-Za-z0-9][A-Za-z0-9_.-]*$ && "$solution" != solution_template ]] || { usage >&2; exit 2; }
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
root=$(cd "$here/../.." && pwd -P)
solver="$root/contestant_tools/solutions/$solution"
[[ -d "$solver" && ! -L "$solver" && -f "$solver/run.sh" && ! -L "$solver/run.sh" ]] || die "Missing solution entry: $solver/run.sh"
image=${ISPD27_IMAGE:-udxs/ispd27:v2}
threads=${NUM_THREADS:-8}
[[ "$threads" =~ ^[1-9][0-9]*$ ]] || die 'NUM_THREADS must be a positive integer.'
command -v python3 >/dev/null || die 'Host python3 is required.'
if [[ -n "$from_solution" || -n "$from_run" ]]; then
    [[ "$from_solution" =~ ^[A-Za-z0-9][A-Za-z0-9_.-]*$ && "$from_run" =~ ^[0-9]{8}T[0-9]{6}$ ]] ||
        die 'Use --from-solution <name> and --from-run <YYYYMMDDTHHMMSS> together.'
    (( ${#cases[@]} <= 1 )) || die 'Select one source case with -c, or omit -c to reuse all source cases.'
    original="$root/contestant_tools/solutions/$from_solution"
    previous="$original/runs/$from_run"
    [[ -d "$previous" && ! -L "$previous" && ! -L "$original/runs" && ! -L "$original" ]] ||
        die "Missing source run: $from_solution/$from_run"
    chosen=$(python3 "$here/internal/chain_run.py" preflight "$previous" "${cases[@]}") || exit $?
    mapfile -t cases <<< "$chosen"
elif ((${#cases[@]} == 0)); then
    cases=("${all_cases[@]}")
fi
image_id=$(docker image inspect -f '{{.Id}}' "$image") || die "Local image unavailable: $image"
results_root="$solver/runs"
[[ ! -L "$results_root" ]] || die "Result directory must not be a symlink: $results_root"
mkdir -p -- "$results_root"
# Reserve a unique second even if two invocations start together.
while :; do
    stamp=$(TZ=Asia/Taipei date +%Y%m%dT%H%M%S)
    result="$results_root/$stamp"
    if mkdir -- "$result" 2>/dev/null; then break; fi
    [[ -d "$result" && ! -L "$result" ]] || die "Cannot create result directory: $result"
    sleep 1
done
mkdir -- "$result/data"
python3 "$here/internal/chain_run.py" manifest "$result" "$solution" "$from_solution" "$from_run" "${cases[@]}"
printf 'Results: %s\nCases: %s\n' "$result" "${cases[*]}"
docker_rc=0
docker run --rm --pull=never --network=none "${gpu_args[@]}" --user "$(id -u):$(id -g)" \
    --mount "type=bind,src=$root,dst=/source,readonly" \
    --mount "type=bind,src=$result,dst=/export" \
    -e "NUM_THREADS=$threads" -e "KEEP_RUN_ARTIFACT=$keep" \
    -e "FROM_SOLUTION=$from_solution" -e "FROM_RUN=$from_run" --entrypoint /bin/bash "$image_id" \
    /source/contestant_tools/scripts/internal/run_cases.sh "$solution" "${cases[@]}" || docker_rc=$?
report_rc=0
report="$result/report.md"
if [[ -n "$from_run" ]]; then
    python3 "$here/internal/chain_run.py" report "$result" "$root/evaluator/reference_results" || report_rc=$?
else
    bash "$here/internal/generate_score_report.sh" "$result" --output "$report" -c "${cases[@]}" || report_rc=$?
    # A resumed run never refreshes the contest-style best pointer.
    if ! python3 "$here/internal/update_best.py"; then
        printf 'Warning: best could not be refreshed; run results were retained.\n' >&2
    fi
fi
printf 'Report: %s\n' "$report"
if (( docker_rc != 0 || report_rc != 0 )); then
    printf 'Run incomplete or failed (container=%d, report=%d); see terminal output.\n' "$docker_rc" "$report_rc" >&2
    exit 1
fi
