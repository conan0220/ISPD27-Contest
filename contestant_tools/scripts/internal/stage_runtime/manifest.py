"""Emit validated stage paths in manifest order."""
import json
from pathlib import Path
import re
import sys

path = Path(sys.argv[1])
data = json.loads(path.read_text())
if data.get("version") != 1 or not data.get("stages"):
    sys.exit("Unsupported or empty solution pipeline")
for stage in data["stages"]:
    file = stage["file"]
    name = stage["name"]
    if not re.fullmatch(r"stages/[0-9]+\.tcl", file) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", name):
        sys.exit("Invalid solution pipeline entry")
    if not (path.parent / file).is_file():
        sys.exit(f"Missing pipeline stage: {file}")
    print(f"{name}\t{file}")
