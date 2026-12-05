<!-- SPDX-FileCopyrightText: 2026 Rudrabha Mukherjee -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->
# Audit log (tests and reviews of this skill)

Newest first. One row per test or review.

Rows before 1.11.0 (1 to 4 December 2026) belong to the development history before the first public edition and are kept privately.

| Date (IST) | Version | Check | Result |
|---|---|---|---|
| 5 Dec 2026 | 1.11.2 (public) | Readiness check (AI-assisted; not independent or human): public/private separation of every public ref, release file and run log; then the open points of the owner's readiness brief checked against the code | Separation clean (no shared history, no platform link, no private detail). Confirmed and fixed in 1.11.3: crawl and site files on the www twin used another origin's robots rules; per-attempt connection time could exceed the request limit; an unreadable start address raised an error (made worse in 1.11.2); saved YouTube items were not validated; tested status did not name the package version. 11 new tests |
| 5 Dec 2026 | 1.11.1 (public) | AI-assisted review (ChatGPT; not independent or human) of the public repository and release, then each claim checked against the code and with the REUSE tool | Passed: release hashes, signed build records, privacy, workflows, rulesets. 8 findings (4 medium, 4 low, none critical): 7 confirmed, 1 partly (packaged scripts resolve to Apache-2.0 only; the real gap was LICENSE.md wording). All fixed in 1.11.2 with tests |
| 5 Dec 2026 | 1.11.1 (preview) | Name check before publication: web search, the US trademark register and the platforms' brand rules; then all local checks after the rename | The short code RM-OVA names a common lab test, so it was dropped; no clash found for the full name; results in the 1.11.1 release notes |
| 5 Dec 2026 | 1.11.0 (preview) | Dry run of the public copy (owner's clean-copy tool 1.1.0: exclude list, public-edition overlay, rebuild), then all checks inside the copy | 178 files; tests OK; REUSE compliant; runner rule OK; zips rebuilt and checksums verified; commit identity only the GitHub no-reply address. Found: the public ignore rules hid the YouTube API sample used by the tests, so a fresh public repository would have lacked it. Fixed with an ignore exception and a new test |
| 5 Dec 2026 | 1.11.0 (preview) | Local checks before the first public edition: full test suite, REUSE lint, private-details check, runner rule, package build | 192 tests OK (3 skipped); REUSE 3.3 compliant; runner rule: 2 workflows, standard GitHub-hosted runners only, actions pinned; private-details check: nothing found; three packages rebuilt without errors. Not yet done: a run of the public workflows on GitHub (they run only once the public repository exists) and install tests in each app |
