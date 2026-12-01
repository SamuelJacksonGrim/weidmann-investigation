#!/usr/bin/env python3
"""Validate source and question registers and artifact checksum index."""
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))
def require(condition, message):
    if not condition:
        raise SystemExit(message)
m = load("verification/manifest.json")
s = load("verification/source-register.json")
q = load("investigation/question-register.json")
for key, rows in [("source IDs", [x["id"] for x in s["sources"]]),
                  ("source URLs", [x["url"] for x in s["sources"]]),
                  ("question IDs", [x["id"] for x in q["questions"]]),
                  ("artifact paths", [x["path"] for x in m["artifacts"]])]:
    require(len(rows) == len(set(rows)), "Duplicate " + key)
require(dict(Counter(x["status"] for x in q["questions"])) == q["status_counts"], "Status count mismatch")
for x in m["artifacts"]:
    require(re.fullmatch(r"[0-9a-f]{64}", x["sha256"]), "Invalid SHA-256")
    require((ROOT / x["path"]).is_file(), "Missing artifact " + x["path"])
expected = {x["sha256"] + "  " + x["path"] for x in m["artifacts"]}
actual = set((ROOT / "verification/SHA256SUMS.txt").read_text(encoding="utf-8").splitlines())
require(expected == actual, "Checksum index mismatch")
for x in q["questions"]:
    require((ROOT / x["source_document"]).is_file(), "Missing question source")
    require(x["source_line"] > 0, "Invalid question source line")
print(f"OK: {len(m['artifacts'])} artifacts, {len(s['sources'])} source references, {len(q['questions'])} questions")
