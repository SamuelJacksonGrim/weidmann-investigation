# Retrieval log

## 2026-12-01 — Repository document import

Source: user-uploaded repository originals at commit `0fdb440e0c6e3c7137617aeef7df8e364d6d291c`.

| Document | Git blob SHA | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| 01-INVESTIGATIVE-DOSSIER.md | `360437955f0d8e4f8b655038f1433359523e7362` | 49674 | `1d726e348444d3fe7fe75e305803bbd141196566f8911d24af3aef6fb43215c7` |
| 02-FORENSIC-QUESTIONS.md | `4ab10716bc0bf84e3b458b1da5c7fc4a56d69e10` | 16842 | `af5c691c430fbb10bfd3176fd34a3ff1a4546555f254e8e68a09c253b89c8d62` |
| 03-PROFESSIONAL-CHRONOLOGY.md | `7404f5f2c7a8f24a155f9125154b061958bd9172` | 40152 | `1cdec6f824ff53ef154a48e1c965ed5654a3f0990b9d4c2ff2ad13472b703c3f` |

The exact Git blob bytes were retrieved using the base64 representation and hashed. SHA-256 implementation checked against the standard abc test vector. No independent comparison with the Gist was performed. External links were indexed, not retrieved or archived. Earlier Gist retrieval was unavailable.

## 2026-12-01/02: External source acquisition (Ember, with Raphael reviewing)

Captured into a local preservation archive outside this repository; every file is listed with source URL, UTC
retrieval time, SHA-256 and archive path in [external-captures.csv](external-captures.csv). Files were written once
and set read-only. Integrity check after the final cleanup: every file matches its recorded SHA-256; all 35 git
bundles pass `git bundle verify`; 0 problems.

| What | How | Result |
| --- | --- | --- |
| 33 own GitHub repositories + Codeberg Heretic mirror (+2 wikis) | `git clone --mirror`, frozen as `git bundle --all` | complete history, all branches, tags and PR heads |
| 5 forks of other people's projects | only his own commits kept, as `git format-patch` files | 25 commits |
| GitHub records for all 38 repositories | GitHub REST + GraphQL API | issues, comments, PRs, reviews, discussions, releases, events, edit histories |
| 66 threads he took part in on other projects | GitHub API | whole threads |
| 57 register sources | HTTP GET with an identifying user agent; Wayback copies where the live site refused | 49 live; thehawk.in and vault.fbi.gov via Wayback; FT not captured (paywall) |
| 4 Reddit threads | third-party Wayback copies of old.reddit (May 21 – Jul 18 2026, full comment trees) and select-all text from a logged-in browser | captured |
| arXiv papers (3) | abstract pages, PDFs, OAI-PMH metadata | captured |
| Hugging Face (30 models, 1 dataset) | Hub API: cards, file lists, commit histories (no weights) | captured |
| worldwidemann.com, heretic-project.org | HTTP GET, home page and linked pages | 27 + 5 pages |

Independent copies requested 2026-12-02 (public): Software Heritage save requests for Lophius (archived), the Codeberg
Heretic mirror and the p-e-w profile repository (accepted); Wayback captures of the two NPR station stories and the
Heretic Grimoire blog post (captured). Wayback requests for the four Reddit threads saved only Reddit's login page.