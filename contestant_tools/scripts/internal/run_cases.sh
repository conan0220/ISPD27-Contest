#!/usr/bin/env bash
# Runs inside the disposable container. Only /export persists.
set -eo pipefail
solution=$1
keep=${KEEP_RUN_ARTIFACT:-0}
export_data=/export/data
[[ -d "$export_data" ]] || export_data=/export/scores
shift
if (($# == 0)); then set -- aes aes/scan jpeg jpeg/scan nyuzi coralnpu; fi
work=$(mktemp -d /tmp/ispd27.XXXXXXXX)
export HOME="$work/home" TMPDIR="$work/tmp" PYTHONDONTWRITEBYTECODE=1
mkdir -p "$HOME" "$TMPDIR" "$work/repo/solutions" "$work/runs"
# Do not preserve ownership/permissions from the host mount into the container.
cp -RP /source/benchmarks /source/platform /source/evaluator "$work/repo/"
# Keep the legacy layout in scratch for standalone solvers with repo-relative resources.
# Stage only the solver's source, not previous or currently mounted results.
solver_src="/source/contestant_tools/solutions/$solution"
solver_dst="$work/repo/solutions/$solution"
mkdir -- "$solver_dst"
(
    shopt -s dotglob nullglob
    for entry in "$solver_src"/*; do
        case "${entry##*/}" in runs|eval_result|eval_results) continue ;; esac
        cp -RP -- "$entry" "$solver_dst/"
    done
)
cd "$work/repo"
source /opt/miniconda3/etc/profile.d/conda.sh
conda activate base
export PATH="/opt/oss-cad-suite/bin:/install/OpenROAD/bin:$PATH"
export OPENROAD_EXE=/install/OpenROAD/bin/openroad YOSYS_EXE=/opt/oss-cad-suite/bin/yosys
set -u
failed=0
chain=/source/contestant_tools/scripts/internal/chain_run.py
chain_exec=/source/contestant_tools/scripts/internal/run_continued_solver.sh
previous=
if [[ -n "${FROM_RUN:-}" ]]; then
    previous="/source/contestant_tools/solutions/$FROM_SOLUTION/runs/$FROM_RUN"
fi
for bench in "$@"; do
    name=$(printf '%s' "$bench" | tr / _)
    out="$work/runs/$name"
    log="$work/runs/$name.log"
    printf 'START %s %s\n' "$(date -u -Is)" "$bench"
    stage=prepare
    staged=
    ready=1
    for file in input.def input.v; do
        path="benchmarks/$bench/$file"
        if [[ ! -f "$path" ]] && ! gzip -dk -- "$path.gz" >> "$log" 2>&1; then ready=0; fi
    done
    if (( ready )); then
        stage=run_submission
        command=(bash "$work/repo/solutions/$solution/run.sh")
        if [[ -n "$previous" ]]; then
            # Keep the official benchmark directory intact for legality and equivalence.
            official="$work/repo/benchmarks/$bench"
            staged="$work/continuation/benchmarks/$bench"
            stage=continuation_input
            if python3 "$chain" prepare "$previous" "$bench" "$official" "$staged" "$export_data" >> "$log" 2>&1; then
                command=(bash "$chain_exec" "$staged" "$bench" "${command[@]}")
            else
                ready=0
            fi
        fi
        if (( ready )); then
            stage=run_submission
        fi
        if (( ready )) && python3 evaluator/run_submission.py "$bench" "$out" -- "${command[@]}" >> "$log" 2>&1; then
            if [[ -n "$previous" ]]; then
                stage=continuation_export
                if python3 "$chain" collect "$bench" "$out" "$staged" "$export_data" >> "$log" 2>&1; then
                    stage=pass
                fi
            else
                stage=score
                ref="evaluator/reference_results/$bench"
                if python3 evaluator/score.py --baseline "$ref/baseline.csv" \
                        --candidate "$out/evaluation/summary.csv" --reference "$ref/resizer.csv" \
                        --runtimes "$out/evaluation/runtimes.json" --output "$out/evaluation/score.json" >> "$log" 2>&1; then
                    stage=export
                    if python3 /source/contestant_tools/scripts/internal/raw_metrics.py \
                            "$out/evaluation/score.json" "$export_data/.$name.json.tmp" \
                            "$ref/baseline.csv" "$out/evaluation/summary.csv" "$ref/resizer.csv" >> "$log" 2>&1 &&
                            cp -- "$out/evaluation/summary.csv" "$export_data/.$name.csv.tmp" &&
                            mv -- "$export_data/.$name.csv.tmp" "$export_data/${name}_summary.csv" &&
                            mv -- "$export_data/.$name.json.tmp" "$export_data/${name}_score.json"; then
                        stage=pass
                    else
                        rm -f -- "$export_data/.$name.json.tmp" "$export_data/.$name.csv.tmp"
                    fi
                fi
            fi
        fi
    fi
    if [[ "$stage" == pass ]]; then
        printf 'PASS %s\n' "$bench"
    else
        printf 'FAIL %s (%s)\n' "$bench" "$stage" >&2
        for detail in "$log" "$out/submission_failure.json" "$out/tool.log" "$out/evaluation.log"; do
            if [[ -s "$detail" ]]; then
                printf -- '--- %s ---\n' "${detail##*/}" >&2
                tail -n 20 -- "$detail" >&2
            fi
        done
        failed=1
    fi
    if [[ "$keep" == 1 && -d "$out" ]]; then
        # The out_dir basename is the testcase name; keep it beside report.md.
        if ! cp -RP -T -- "$out" "/export/$name"; then
            printf 'FAIL %s (artifact export)\n' "$bench" >&2
            failed=1
        fi
    fi
    # These scratch outputs belong exclusively to this container invocation.
    rm -rf -- "$out" "$log"
    if [[ -n "${staged:-}" ]]; then rm -rf -- "$staged"; fi
done
exit "$failed"
