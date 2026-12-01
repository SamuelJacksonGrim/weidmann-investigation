#!/usr/bin/env python3
"""Print a status summary of the existing numbered question register."""
import json
from collections import Counter, defaultdict
from pathlib import Path
root = Path(__file__).resolve().parents[1]
questions = json.loads((root / "investigation/question-register.json").read_text(encoding="utf-8"))["questions"]
groups = defaultdict(Counter)
for q in questions:
    groups[q["id"].rsplit("-", 1)[0]][q["status"]] += 1
print("# Investigation status")
print(f"\nNumbered questions: {len(questions)}\n")
for status, count in sorted(Counter(q["status"] for q in questions).items()):
    print(f"- {status}: {count}")
print("\n## By group\n")
for group, counts in sorted(groups.items()):
    print(f"- {group}: " + ", ".join(f"{k}={v}" for k,v in sorted(counts.items())))
