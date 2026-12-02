# Retrieval log

## 2026-12-01 — Repository document import

Source: user-uploaded repository originals at commit `0fdb440e0c6e3c7137617aeef7df8e364d6d291c`.

| Document | Git blob SHA | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| 01-INVESTIGATIVE-DOSSIER.md | `360437955f0d8e4f8b655038f1433359523e7362` | 49674 | `1d726e348444d3fe7fe75e305803bbd141196566f8911d24af3aef6fb43215c7` |
| 02-FORENSIC-QUESTIONS.md | `4ab10716bc0bf84e3b458b1da5c7fc4a56d69e10` | 16842 | `af5c691c430fbb10bfd3176fd34a3ff1a4546555f254e8e68a09c253b89c8d62` |
| 03-PROFESSIONAL-CHRONOLOGY.md | `7404f5f2c7a8f24a155f9125154b061958bd9172` | 40152 | `1cdec6f824ff53ef154a48e1c965ed5654a3f0990b9d4c2ff2ad13472b703c3f` |

The exact Git blob bytes were retrieved using the base64 representation and hashed. SHA-256 implementation checked against the standard abc test vector. No independent comparison with the Gist was performed. External links were indexed, not retrieved or archived. Earlier Gist retrieval was unavailable.

## 2026-12-01/02: Source acquisition and filing

Done by Ember (Claude) for Samuel, with Raphael reviewing. Every source now has a page under `evidence/` with what it
says, its links and its weight; [capture-log.csv](capture-log.csv) lists when each was saved and its archived copy.

| What | How | Where it is now |
| --- | --- | --- |
| His 32 own GitHub repositories and the Codeberg Heretic mirror | full git history, saved as git bundles | [repositories/](../repositories/README.md) |
| His commits in 5 forks of other people's projects | his commits only, as patch files | [additional repositories](../repositories/additional-repositories/README.md) |
| Everything he wrote on GitHub (4,173 posts, incl. 66 threads in other projects) | GitHub API | [his GitHub posts](../evidence/primary-statements/github/README.md) |
| His posts in the four Reddit threads | read from independent Wayback copies (May 21 to Jul 18, 2026) | [primary statements](../evidence/primary-statements/README.md) |
| His 30 Hugging Face models | his model-card sections and reproduction settings | [Hugging Face](../repositories/huggingface/README.md) |
| His sites (worldwidemann.com, heretic-project.org) | page text | [repository records](../evidence/repository-records/README.md) |
| News, interviews, reports, official pages | read, summarized, key lines quoted exactly (checked word for word), linked | each source's page |

Not captured: the Financial Times article (paywall), the Matrix room history, his Reddit profile page.

Other people: their comments on Reddit and GitHub are not copied and private individuals are not named. Home addresses
and family members' names reported in the press are left out.

Independent copies requested on 2026-12-02 (public): Software Heritage archived Lophius and accepted the Codeberg Heretic
mirror and the p-e-w profile repository; the Wayback Machine saved the two NPR station stories and the Heretic Grimoire
blog post.
