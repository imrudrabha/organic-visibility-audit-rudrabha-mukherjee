<!-- SPDX-FileCopyrightText: 2026 Rudrabha Mukherjee -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->
# Document control, version history and changelog

| Field | Value |
|---|---|
| Title | Rudrabha Mukherjee's Organic Visibility Audit |
| Purpose | End-to-end, evidence-based organic visibility audit (SEO, AEO, GEO) of any website from a catalogue of 433 factors and 41 field checks, for Claude, ChatGPT and Gemini |
| Document ID | organic-visibility-audit-rudrabha-mukherjee |
| Current version | 1.11.12 |
| Status | v1.11.12 (6 December 2026): honest wording about AI cost. See AUDIT-LOG.md |
| Created | 1 December 2026 |
| Last updated | 6 December 2026 |
| Conceived, designed and owned by | Rudrabha Mukherjee |
| Copyright | Copyright 2026 Rudrabha Mukherjee. Documents CC BY 4.0; code Apache-2.0. See policies/NOTICE.md |
| Source catalogue | RM-SEO-001 v4.5.2, 1 December 2026 |

**UPDATE RULES (people and AI tools).** Every change is a new version, however small. Before saying "done": (1) update the version and "Last updated" (date in IST; no times) here and in SKILL.md `metadata.version`; (2) add a new top row to the version history below; (3) add a changelog entry; (4) add a row to LEARNINGS-LOG.md if anything was learned; (5) add a row to AUDIT-LOG.md for any test or review; (6) rebuild all four packages so they stay identical (the Gemini app edition is a reduced copy of the same core). Versioning: major = method or structure changed; minor = new content; patch = corrections.

## Version history (newest first)

| Version | Date (IST) | Summary |
|---|---|---|
| 1.11.12 | 6 Dec 2026 | Honest wording about AI cost: the scripts are no longer called "zero-token" |
| 1.11.11 | 6 Dec 2026 | Gemini app edition (fourth zip, accepted by the Gemini app); ChatGPT web app upload tested; silent walkthrough picture in the README |
| 1.11.10 | 6 Dec 2026 | Scanner refuses TLS 1.0 and 1.1 (code scanning finding), with a test; code scanning and Dependabot security updates switched on; no release under the mistaken v1.11.9 tag |
| 1.11.8 | 6 Dec 2026 | Credit line at the end of the README; tested status after installing 1.11.7 in five tools; Gemini app save limitation noted |
| 1.11.7 | 6 Dec 2026 | Formal project card (portrait, QR code, website) and plainer pages; portrait in the documentation header; security page without a reporting channel, security kept by automatic checks |
| 1.11.6 | 6 Dec 2026 | Gemini app install steps (finish with Create; zip or folder); speed rules and `coverage_check.py show`; Hermes Agent in the install guides |
| 1.11.5 | 5 Dec 2026 | Fewer false alarms: Cloudflare e-mail protection link not fetched or called broken; language versions in separate lang elements kept apart and explained in F039; blind-spot register B20 names both |
| 1.11.4 | 5 Dec 2026 | Install by link: a build-record check that cannot run is not a rejection (checksum-only install, said plainly); README note on coding tools vs chat apps; tested status from the owner's tests |
| 1.11.3 | 5 Dec 2026 | Readiness corrections: exact-origin scope for crawl and site files; one monotonic time budget; unreadable start addresses refused safely; saved YouTube answers validated; precise time-limit, licence and tested-status wording |
| 1.11.2 | 5 Dec 2026 | Review corrections: scope checked before every request and redirect; freshness check stays on official https hosts; DNS inside the time limit; safer YouTube input; clearer licence, install and retention wording |
| 1.11.1 | 5 Dec 2026 | Full name only: the short code RM-OVA is dropped (it names a lab test); user agent renamed; first public edition |
| 1.11.0 | 5 Dec 2026 | Prepared as the first public edition (replaced by 1.11.1 before publication): checkable releases (checksums and signed build records), safer install by link, runner rule with a test, pages written for the public repository |

Versions 1.0.0 to 1.10.13 (1 to 4 December 2026) are the development history before the first public edition. It is kept privately; its user-facing changes are summarised at the end of the changelog below.

## Changelog

### 1.11.12 (6 December 2026)

Wording only. No change to the method, the factors or what the scripts do.

- **No "zero-token" claims:** the skill description, step 3 of the method, the file table, the scanner's help text and the source watch note now say the scripts call no AI model. An audit still uses AI tokens: the AI starts the scripts, reads their summary, reviews what scripts cannot check (the main cost) and writes the report.

### 1.11.11 (6 December 2026)

Gemini app edition and a walkthrough picture. The skill instructions are unchanged apart from the version number and the platform notes.

- **Gemini app edition:** a fourth zip (`-gemini-app-`) that the Gemini app accepts. Tests in the app showed that the scripts, the JSON files and the long licence and policy texts each made the save fail, so this edition leaves them out, keeps NOTICE.md, and points to the full policies. `SKILL.md` sits in the zip's main folder, as the app asks. Use the full `-gemini-` zip for the Gemini CLI and Antigravity.
- **ChatGPT:** the ChatGPT zip uploaded unchanged in the ChatGPT web app on a personal paid account and answered a test question correctly; the ChatGPT platform note now says so.
- **Walkthrough picture:** a silent, 42-second mock-up of one real session on example.com in the README ("See it in action"), made by `tools/make_walkthrough_gif.py` from real output.

### 1.11.10 (6 December 2026)

Safer secure connections. The skill instructions are unchanged apart from the version number.

- **TLS 1.2 or newer only:** the scanner's secure connections now refuse the old TLS 1.0 and 1.1 on every computer. Current Python already did this by default; the rule is now written in the code and checked by a new test. Found by automatic code scanning (CodeQL), which now runs on this repository.
- **Repository safety:** automatic code scanning and Dependabot security updates are now switched on.
- **No release 1.11.9:** a tag named v1.11.9 was placed on the 1.11.8 source by mistake. The release check refused it, so nothing was published under that name; the tag is kept because version tags cannot be deleted.

### 1.11.8 (6 December 2026)

Credit line and install notes. The scripts and skill instructions are unchanged apart from the version number.

- **Credit line at the end of the README:** "Conceived, designed and owned by Rudrabha Mukherjee, and built with modern software tools and technologies", followed by "Every claim is checked against the code, and every release is tested automatically and can be independently verified."
- **Tested status:** package 1.11.7 installed from the verified release zips into Claude Code, Codex, Hermes Agent, Antigravity and the GitHub Copilot personal skills folder (status check passed in each). The Gemini app (web) loads the package but does not save it; the Microsoft Copilot app needs a paid plan for skills.

### 1.11.7 (6 December 2026)

Formal look, security page and documents. The scripts and skill instructions are unchanged apart from the version number.

- **Project card at the top of the README:** the author's portrait, the title, "Free and open source audit skill for search and AI visibility", a QR code that opens this repository, and rudrabha.com. The card also has a full text description for screen readers and search engines.
- **Plainer, more formal pages:** the README and the docs use numbered lists and text in place of the earlier pictures; the documentation header shows the author's portrait.
- **Security page rewritten:** `SECURITY.md` now explains in plain terms how the project keeps you safe and that security is maintained by automatic checks on every release. The project has no reporting channel and takes no reports, questions or other messages. The package security policy and the other policies, README, NOTICE, CONTRIBUTING and FAQ say the same.
- **Licences:** the project card and the documentation headers show the portrait, so they are under the portrait notice (all rights reserved), like the portrait itself.
- **Install notes:** Gemini CLI note; tested status of 6 December 2026.
- **Plainer record wording.**

### 1.11.6 (6 December 2026)

Gemini app install steps.

- **Gemini app install steps fixed** (after the owner's screen recording of 5 December 2026, and Google's help page checked on 6 December 2026):
  - The steps now end with the **Create** button. In the recording every file loaded, but leaving the page ("Leave without saving?") threw the skill away.
  - Choose the zip or the unzipped folder. The Gemini app on Windows offered only "files or a folder", so there the folder is the way.
  - The steps say to check that the skill appears under **Installed**.
- **Tested status:** the Gemini app install is still untested (the 1.11.4 upload was not saved).
- **Faster audits** (after an 11-minute run in Hermes Agent on 6 December 2026, where most of the time went to the AI reading large files): `SKILL.md` now has speed rules. Never open the scripts' source code; never read the factor and source lists in full; use the browser only for what the scan cannot cover; combine commands where safe.
- **New command `coverage_check.py show`:** prints only the factor rows needed now (by ID, check method or category), so the AI does not read the 474-row list.
- **Hermes Agent** added to the install guides (its own skills folder, by category). Tested status: 1.11.5 installed from the link in Hermes Agent with every check passed and ran an audit.
- **10 new regression tests.**

### 1.11.5 (5 December 2026)

Fewer false alarms.

- **Two patterns are no longer mistaken for faults** (found in a test audit of 5 December 2026, checked on the live site):
  - **Cloudflare's e-mail protection link** (`/cdn-cgi/l/email-protection`) answers 404 to tools without JavaScript by design. The crawl no longer fetches it, and the scan says it is not a broken link.
  - **A heading or link with several language versions** in separate `lang` elements (a language switch shown with CSS). The scanner now keeps a space between the versions instead of gluing them together, lists the languages in F039, and says it is not hidden-text spam or a High finding on its own.
- **Method:** the blind-spot register (B20) names both patterns, so the model review does not over-rate them.
- **Tested status:** 1.11.4 installed from the link in Antigravity (checksum-only) and ran a full audit, and installed in Grok Build with every check passed.
- **5 new regression tests,** synthetic data only.

### 1.11.4 (5 December 2026)

Install by link: clearer rule and routes.

- **Install by link works when `gh` cannot run.** INSTALL-WITH-AI.md now tells the AI tool to tell apart a signed-build-record check that *rejected* the zip (stop, install nothing) from one that *could not run* (no `gh`, not logged in, or no signing service). In the second case it installs after the checksum passed and says plainly: "checksum-only install: the signed build record was not checked". If it cannot tell which case it is, it stops. Found when the 1.11.3 install by link stopped in Antigravity.
- **One clear "which way" note at the top of the README:** AI coding tools install from one pasted line; chat apps (Claude, ChatGPT and Gemini apps) cannot install from a link and need one zip upload.
- **Tested status updated with the owner's tests of 5 December 2026:** 1.11.3 installed by link and used in Codex and Claude Code; Antigravity stopped at the check; the Gemini app cannot install from a link.
- **3 new regression tests,** for the install rule and the README note.

### 1.11.3 (5 December 2026)

Readiness corrections.

- **Exact-origin scope.** The crawl, robots.txt, llms.txt, the sitemap and the missing-page probe stay on the exact origin (scheme, host and port) the start page ended on, and the crawl uses that origin's own robots.txt. The `www.` or `http` twin of a site is another origin and is no longer crawled. The start page may still redirect between the host and its `www.` twin; the host-variant check is the one documented exception.
- **One monotonic time budget.** Every deadline uses a monotonic clock. The remaining time is recalculated before each connection attempt, so a host with several slow addresses cannot run past the 30-second limit.
- **Unreadable start addresses refused safely.** A broken address (for example an unclosed IPv6 bracket or a wrong port) goes through the normal refusal path instead of stopping the scan with an error. This also fixes a case made worse in 1.11.2.
- **Saved YouTube answers validated before any finding.** A missing `items` field stops the module; an empty list is reported as an empty result. Only `youtube#video` and `youtube#channel` items with a valid ID and a snippet are checked; other items are listed as invalid, with no findings about them.
- **Precise documents.** SECURITY.md says what each time limit covers, including the YouTube module's socket timeout, and that the maintainers' standalone source watcher is not limited to official hosts. README, NOTICE and LICENSE.md name the same Apache-2.0 files (scripts, tests, workflows). The tested status names the package version: no 1.11.x package has been tested in a hosted app yet (the last test was 1.10.8 in the Claude app).
- **11 new regression tests,** synthetic data only.
- **Source:** the owner's readiness brief (5 December 2026) and a check of it against the code (not independent).

### 1.11.2 (5 December 2026)

Corrections after a review of the first public edition.

- **Scope checked before every request.** The scanner now checks the audited site (and, while crawling, robots.txt) before every request and before each redirect. An address outside the scope is reported and never contacted: a start page that redirects to another site, a sitemap declared on another host, or a crawl redirect to a disallowed page. Before, the check ran only on the first address.
- **Freshness check contacts only official https hosts, also across redirects.** Before, an unofficial redirect target was fetched and then rejected.
- **DNS inside the time limit.** The DNS lookup now counts towards the hard 30-second limit for each request. SECURITY.md says exactly what each time limit covers.
- **Safer offline YouTube input.** A saved API file that is not valid JSON, or not shaped like a YouTube API answer, stops with a clear message; odd items are skipped and counted.
- **Clearer licences.** LICENSE.md names every Apache-2.0 group (scripts, tests, workflows); REUSE.toml comments explain which annotation applies. The licence of each file is unchanged.
- **Clearer install guide.** INSTALL-WITH-AI.md lists personal and one-project folders separately (Antigravity: `.agents/skills/` for one workspace) and uses the order verify, inspect, extract, check fingerprints, install. Checksum-only and clone-only installs are labelled as weaker.
- **Honest retention wording.** The YouTube and privacy notices no longer mention an audit workflow this repository does not have, and say that deleting saved reports within 30 days is the operator's duty.
- **Tested status next to the downloads.** The README says which app installs are tested (Claude) and which are not yet (ChatGPT, Gemini).
- **Source of these fixes:** a review (5 December 2026; not independent) of the public v1.11.1, checked claim by claim against the code before any change.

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
- **Numbers and words agree.** The scanner implements 75 `SCRIPT-*` rows (one page said 74); the scanner "labels" 60 to 64 factors (one page said "verifies"); the FAQ no longer names an old version. The review-wording test also refuses "adversarial audit", "audit fixes" and "outside audit report" unless the same line says the review was not independent.
- **Licences.** `REUSE.toml` marks the scripts inside the packages as Apache-2.0 and the other package files as CC BY 4.0. `NOTICE` names the portrait exception, as `LICENSE.md` already did.

### Before 1.11.0 (summary of the private development history)

- **1.0.0 to 1.2.0 (1 December 2026):** first release: three platform packages (Claude, ChatGPT, Gemini) built from one shared core; named Rudrabha Mukherjee's Organic Visibility Audit, with a scope statement.
- **1.3.0:** YouTube module: 66 factors, a checker that uses only the official YouTube Data API with the user's own key, and a YouTube API notice.
- **1.4.0 and 1.4.1:** trust model, official source watch, release checksums; structured data found in microdata and RDFa as well as JSON-LD.
- **1.5.0 to 1.7.0:** fixes for findings of earlier reviews (not independent audits), each with a regression test: hard time and size limits in the scanner, and local notes that are validated and confirmed by the user.
- **1.6.0:** independent after installation, with opt-in freshness checks, a locked core and a maintenance disclosure.
- **1.8.0 to 1.10.7 (2 and 3 December 2026):** new front page and diagrams, install by link (`INSTALL-WITH-AI.md`), an offline guide, a short licensing page, Antigravity's own skills folder, and a factual check of llms.txt.
- **1.10.8 to 1.10.13 (4 December 2026):** stricter redirect checks in the scanner (scheme, host and secret-looking values); "verified" split into official and observed evidence; a SKILL.md header valid for strict YAML (fixes the ChatGPT upload); no false "changed" warning when an app re-quotes SKILL.md; accurate review wording, guarded by a test.
