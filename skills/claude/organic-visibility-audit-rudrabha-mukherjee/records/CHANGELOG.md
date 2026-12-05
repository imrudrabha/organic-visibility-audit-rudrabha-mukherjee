<!-- SPDX-FileCopyrightText: 2026 Rudrabha Mukherjee -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->
# Document control, version history and changelog

| Field | Value |
|---|---|
| Title | Rudrabha Mukherjee's Organic Visibility Audit |
| Purpose | End-to-end, evidence-based organic visibility audit (SEO, AEO, GEO) of any website from a catalogue of 433 factors and 41 field checks, for Claude, ChatGPT and Gemini |
| Document ID | organic-visibility-audit-rudrabha-mukherjee |
| Current version | 1.11.1 |
| Status | First public edition, v1.11.1 (5 December 2026). See AUDIT-LOG.md |
| Created | 1 December 2026 |
| Last updated | 5 December 2026 |
| Conceived, designed and owned by | Rudrabha Mukherjee |
| Copyright | Copyright 2026 Rudrabha Mukherjee. Documents CC BY 4.0; code Apache-2.0. See policies/NOTICE.md |
| Source catalogue | RM-SEO-001 v4.5.2, 1 December 2026 |

**UPDATE RULES (people and AI tools).** Every change is a new version, however small. Before saying "done": (1) update the version and "Last updated" (date in IST; no times) here and in SKILL.md `metadata.version`; (2) add a new top row to the version history below; (3) add a changelog entry; (4) add a row to LEARNINGS-LOG.md if anything was learned; (5) add a row to AUDIT-LOG.md for any test or review; (6) rebuild all three platform packages so they stay identical. Versioning: major = method or structure changed; minor = new content; patch = corrections.

## Version history (newest first)

| Version | Date (IST) | Summary |
|---|---|---|
| 1.11.1 | 5 Dec 2026 | Full name only: the short code RM-OVA is dropped (it names a lab test); user agent renamed; first public edition |
| 1.11.0 | 5 Dec 2026 | Prepared as the first public edition (replaced by 1.11.1 before publication): checkable releases (checksums and signed build records), safer install by link, runner rule with a test, pages written for the public repository |

Versions 1.0.0 to 1.10.13 (1 to 4 December 2026) are the development history before the first public edition. It is kept privately; its user-facing changes are summarised at the end of the changelog below.

## Changelog

### 1.11.1 (5 December 2026)

The first public edition.

- **Full name only.** The short code "RM-OVA" is no longer used: in Indian lab testing the same letters name a common stool test (routine and microscopic examination plus ova and cysts). The tool is called by its full name, Rudrabha Mukherjee's Organic Visibility Audit, and introduces itself to audited websites as `organic-visibility-audit-rudrabha-mukherjee/1.11.1`. A test keeps the old code out of every shipped file.
- **First public edition.** Version 1.11.0 was prepared as the first public edition but never published; 1.11.1 replaces it, with the same content apart from the name.

### 1.11.0 (5 December 2026)

Prepared 5 December 2026 as the first public edition; replaced by 1.11.1 before publication.

- **A fresh start.** This repository begins with one new first commit. The development history before this edition (versions 1.0.0 to 1.10.13, 1 to 4 December 2026) is kept privately; the summary below lists its user-facing changes.
- **Checkable releases.** The release zips are built from the version tag by a workflow on GitHub-hosted runners, listed in `SHA256SUMS.txt`, and carry signed build records (artifact attestations). Nothing is uploaded by hand. How to check a download: the repository README, section "Check a download".
- **Safer install by link.** `INSTALL-WITH-AI.md` now uses the release zip by default and checks it (SHA-256, then the signed build record where the GitHub CLI is available) before anything is unpacked. The zip is unpacked into a temporary folder, its paths are checked, and the fingerprint check runs before the skill is copied into place.
- **Runner rule with a test.** `tools/check_hosted_only.py` refuses any self-hosted runner, unpinned action, pull-request trigger or wide default token in this repository's workflows; `tests/test_hosted_only.py` proves each refusal.
- **Clearer pages.** README, SECURITY, CONTRIBUTING, the docs and the offline guide describe this public repository. Security reports can also use GitHub's private vulnerability reporting. The safety claims in SECURITY.md are limited to this project's own scripts, packages and workflows. "How it works" no longer says hidden page instructions are "never obeyed": they are treated as untrusted data and may still influence the model.
- **Numbers and words agree.** The scanner implements 75 `SCRIPT-*` rows (one page said 74); the scanner "labels" 60 to 64 factors (one page said "verifies"); the FAQ no longer names an old version. The review-wording test also refuses "adversarial audit", "audit fixes" and "outside audit report" unless the line says the review was AI-assisted.
- **Licences.** `REUSE.toml` marks the scripts inside the packages as Apache-2.0 and the other package files as CC BY 4.0. `NOTICE` names the portrait exception, as `LICENSE.md` already did.

### Before 1.11.0 (summary of the private development history)

- **1.0.0 to 1.2.0 (1 December 2026):** first release: three platform packages (Claude, ChatGPT, Gemini) built from one shared core; named Rudrabha Mukherjee's Organic Visibility Audit, with a scope statement.
- **1.3.0:** YouTube module: 66 factors, a checker that uses only the official YouTube Data API with the user's own key, and a YouTube API notice.
- **1.4.0 and 1.4.1:** trust model, official source watch, release checksums; structured data found in microdata and RDFa as well as JSON-LD.
- **1.5.0 to 1.7.0:** fixes for findings of AI-assisted reviews (not independent or human audits), each with a regression test: hard time and size limits in the scanner, and local notes that are validated and confirmed by the user.
- **1.6.0:** independent after installation, with opt-in freshness checks, a locked core and a maintenance disclosure.
- **1.8.0 to 1.10.7 (2 and 3 December 2026):** new front page and diagrams, install by link (`INSTALL-WITH-AI.md`), an offline guide, a short licensing page, Antigravity's own skills folder, and a factual check of llms.txt.
- **1.10.8 to 1.10.13 (4 December 2026):** stricter redirect checks in the scanner (scheme, host and secret-looking values); "verified" split into official and observed evidence; a SKILL.md header valid for strict YAML (fixes the ChatGPT upload); no false "changed" warning when an app re-quotes SKILL.md; accurate review wording, guarded by a test.
