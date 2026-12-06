<!-- SPDX-FileCopyrightText: 2026 Rudrabha Mukherjee -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->
# Learnings log and learning policy

## Learning policy

1. **What to record.** Anything that went wrong, anything that surprised us, any rule that changed, and any fix to the method or scripts.
2. **How.** One row per learning: ID, date (IST), what happened, what we changed. Newest first.
3. **Where it goes next.** A learning that changes how audits run must also change `references/methodology.md`, `blind-spots.md` or a script, and get a version bump in `CHANGELOG.md`.
4. **After each audit.** If an audit found a gap in the catalogue (a factor that should exist, or a check that gave a wrong result), add a learning row before closing the audit.
5. **No personal data** in learnings. Describe sites by type ("a news site"), not by people.

## Learnings (newest first)

Learnings L01 to L67 (1 to 4 December 2026) belong to the development history before the first public edition and are kept privately. Those that changed how audits run are already built into `references/methodology.md`, `references/blind-spots.md`, the scripts and the tests; some tests still name the learning they came from.

| ID | Date (IST) | Learning | Change made |
|---|---|---|---|
| L76 | 6 Dec 2026 | "Zero tokens" was true of the scripts alone but read as "the audit costs no AI". Readers take a headline at its widest meaning. | Wording changed everywhere to "the scripts call no AI model" and "lower AI cost"; never "zero tokens" or "free". |
| L75 | 6 Dec 2026 | An AI that reads large reference files and script source fills its context, and every later step gets slower. | The skill tells the AI what not to read and gives a command that prints only the rows needed. |
| L74 | 6 Dec 2026 | A chat app can load every file of a skill and still save nothing, if the last button is missed. | Install steps for chat apps end with the save button and a check that the skill is listed as installed. |
| L73 | 5 Dec 2026 | Text extraction that joins elements without a space can invent a problem (two language versions looked like one glued heading), and a platform feature (Cloudflare e-mail protection) can look like a broken link. | Keep element boundaries in extracted text where meaning changes (lang). Keep a short list of known platform patterns in the method, and check a High finding on the live page before reporting it. |
| L72 | 5 Dec 2026 | A safety check that cannot run is different from a check that fails. The install rule stopped in Antigravity because `gh` could not log in there, although nothing was wrong with the zip. | Every check in the install steps has three outcomes: passed, rejected (stop), could not run (go on only with a weaker check that passed, and say so). If unsure, stop. |
| L71 | 5 Dec 2026 | A fix can add a new fault: 1.11.2 parsed the start address for its scope check before the normal validation, so an unreadable address raised an error. Also: robots.txt rules belong to one exact origin, and a per-attempt timeout does not bound a request with several addresses. | Validate input before any new logic uses it; scope rules use the exact origin; one monotonic budget is recalculated before every attempt. Tests cover each case. |
| L70 | 5 Dec 2026 | A scope rule checked only on the first address does not cover redirects: the crawl, the site probes and the freshness check could contact an address outside the scope, then reject or report it. A promise such as "only official hosts are fetched" must hold for every hop. | `fetch(allow=...)` checks the scope before every request and every redirect hop; tests count the addresses actually contacted, not only the results accepted. |
| L69 | 5 Dec 2026 | A web search for the short code RM-OVA showed that the same letters name a common lab test (stool routine and microscopic examination plus ova). A short code was never checked for existing meanings. | The short code is dropped; the full name is used, and the user agent is the package name. `tests/test_full_name.py` keeps the old code out of every public file. Any new name or code is searched first. |
| L68 | 5 Dec 2026 | Before the first public edition, three reviews of the publishing plan (not independent) found that the public pages still described the private development setup, and that the install steps checked a download only after copying it. | The public pages were rewritten; a link check refuses links to files the public copy leaves out; the install steps check the zip before anything is unpacked. |
