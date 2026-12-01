# Verification

- [Source index](source-index.md)
- [Source register (JSON)](source-register.json) / [CSV](source-register.csv)
- [Artifact manifest](manifest.json) / [SHA-256 checksums](SHA256SUMS.txt)
- [Retrieval log](retrieval-log.md)

Three uploaded originals are hashed from their Git blob bytes. No external source has been archived or independently rechecked during this import. Earlier review statuses are retained as historical claims, not new verification.

Run `python scripts/verify_integrity.py` and `python scripts/validate_manifest.py` from a clone.
