#!/usr/bin/env python3
"""Check the source and question registers hold together: no duplicate source IDs or URLs, no duplicate question
IDs, the status counts add up, and every question points at a real line in an original document."""
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def require(condition, message):
    if not condition:
        raise SystemExit("FAIL: " + message)


s = load("verification/source-register.json")
q = load("investigation/question-register.json")
for key, rows in [("source IDs", [x["id"] for x in s["sources"]]),
                  ("source URLs", [x["url"] for x in s["sources"]]),
                  ("question IDs", [x["id"] for x in q["questions"]])]:
    require(len(rows) == len(set(rows)), "duplicate " + key)
require(dict(Counter(x["status"] for x in q["questions"])) == q["status_counts"], "question status counts don't add up")
for x in q["questions"]:
    doc = ROOT / x["source_document"]
    require(doc.is_file(), f"{x['id']}: missing source document {x['source_document']}")
    require(0 < x["source_line"] <= len(doc.read_text(encoding="utf-8").splitlines()),
            f"{x['id']}: line {x['source_line']} is outside {x['source_document']}")
print(f"OK: {len(s['sources'])} sources, {len(q['questions'])} questions")
