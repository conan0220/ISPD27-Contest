#!/usr/bin/env python3
"""Point best/run at the highest complete six-case run on this checkout."""
import argparse
import fcntl
import hashlib
import json
import math
import os
from pathlib import Path
import re
import tempfile

from score_json2md import CASES, REFERENCES, score_directory, unpack, verify_reference

OFFICIAL = frozenset(("baseline", "official_resizer"))
RESERVED = frozenset(("best", "scripts", "solution_template"))
SOLUTION_NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]*")
SOLUTIONS = Path(__file__).resolve().parents[2] / "solutions"


def total_for(run, solution, policy_hash):
    if run.is_symlink() or not run.is_dir() or not (run / "report.md").is_file():
        return None
    directory = score_directory(run)
    if directory.is_symlink() or not directory.is_dir():
        return None
    scores = []
    try:
        if {p.name for p in directory.glob("*_score.json")} != {f"{case}_score.json" for case in CASES}:
            return None
        for case in CASES:
            path = directory / f"{case}_score.json"
            if path.is_symlink():
                return None
            data = json.loads(path.read_text(encoding="utf-8"))
            if data["design"] != case.replace("_scan", "/scan") or data["inputs"]["config"]["sha256"] != policy_hash:
                return None
            if solution in OFFICIAL:
                verify_reference(data, case, solution)
            scores.append(unpack(data, allow_reference=solution in OFFICIAL)[0])
        return math.fsum(scores)
    except (OSError, ValueError, TypeError, KeyError, AttributeError, OverflowError):
        return None


def set_link(path, target):
    if path.is_symlink() and os.readlink(path) == target:
        return
    if path.exists() and not path.is_symlink():
        raise ValueError(f"Unexpected non-symlink: {path}")
    with tempfile.TemporaryDirectory(prefix=".best-", dir=path.parent) as temp:
        staged = Path(temp) / path.name
        staged.symlink_to(target, target_is_directory=True)
        staged.replace(path)


def solution_directories(solutions):
    for path in sorted(solutions.iterdir()):
        if path.name in RESERVED or SOLUTION_NAME.fullmatch(path.name) is None:
            continue
        if path.is_symlink() or not path.is_dir():
            continue
        entry = path / "run.sh"
        if entry.is_file() and not entry.is_symlink():
            yield path


def update(solutions=SOLUTIONS):
    best = solutions.parent / "best"
    if best.is_symlink():
        raise ValueError("best must be a directory, not a symlink")
    best.mkdir(exist_ok=True)
    pointer = best / "run"
    solution_link = best / "solution"
    policy = REFERENCES.parent / "config/scoring_config.json"
    policy_hash = hashlib.sha256(policy.read_bytes()).hexdigest()
    # Keep the lock file so concurrent updaters always lock the same inode.
    with (best / ".lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if pointer.exists() and not pointer.is_symlink():
            raise ValueError(f"Unexpected non-symlink: {pointer}")
        # Migrate the old alias without touching the directory it pointed at.
        if solution_link.is_symlink():
            if os.readlink(solution_link) != "run/../..":
                raise ValueError(f"Unexpected symlink: {solution_link}")
            solution_link.unlink()
        solution_link.mkdir(exist_ok=True)
        managed_links = []
        for path in solution_link.iterdir():
            if (SOLUTION_NAME.fullmatch(path.name) is None or path.name in RESERVED
                    or not path.is_symlink() or os.readlink(path) not in (f"../../{path.name}", f"../../solutions/{path.name}")):
                raise ValueError(f"Unexpected entry: {path}")
            managed_links.append(path)
        incumbent = os.readlink(pointer) if pointer.is_symlink() else None
        if incumbent and re.fullmatch(r"[.][.]/[^/]+/runs/[^/]+", incumbent):
            incumbent = "../solutions/" + incumbent.removeprefix("../")
        candidates = []
        for solution in solution_directories(solutions):
            name = solution.name
            runs = solution / "runs"
            if runs.is_symlink() or not runs.is_dir():
                continue
            for run in sorted(runs.iterdir()):
                value = total_for(run, name, policy_hash)
                if value is not None:
                    candidates.append((value, f"../solutions/{name}/runs/{run.name}"))
        if not candidates:
            if pointer.is_symlink():
                pointer.unlink()
            for link in managed_links:
                link.unlink()
            return None
        # Exact ties retain the current winner; otherwise use path order.
        score, target = min(candidates, key=lambda x: (-x[0], x[1] != incumbent, x[1]))
        winner = Path(target).parts[2]
        set_link(solution_link / winner, f"../../solutions/{winner}")
        set_link(pointer, target)
        for stale in managed_links:
            if stale.name != winner:
                stale.unlink()
        return score, target


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    try:
        winner = update()
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Best update failed: {exc}\n")
    if winner is None:
        print("Best: no complete comparable six-case run")
    else:
        score, path = winner
        print(f"Best: {path.removeprefix('../')} ({score:+.6f})")


if __name__ == "__main__":
    main()
