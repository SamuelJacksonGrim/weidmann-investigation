#!/usr/bin/env python3
"""Verify exact bytes of imported originals against the recorded manifest."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
manifest = json.loads((ROOT / "verification/manifest.json").read_text(encoding="utf-8"))
failed = False
for artifact in manifest["artifacts"]:
    p = ROOT / artifact["path"]
    if not p.is_file():
        print("MISSING", artifact["path"])
        failed = True
        continue
    data = p.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    git_digest = hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()
    ok = (digest == artifact["sha256"] and len(data) == artifact["bytes"]
          and git_digest == artifact["git_blob_sha"])
    print("OK" if ok else "FAIL", artifact["path"])
    failed |= not ok
raise SystemExit(int(failed))
