#!/usr/bin/env bash
set -euo pipefail
if [[ $# == 0 ]]; then printf 'Usage: %s <run_directory> [--output <report>] [-c <case> ...]\n' "$0" >&2; exit 2; fi
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
exec python3 "$here/score_json2md.py" "$@"
