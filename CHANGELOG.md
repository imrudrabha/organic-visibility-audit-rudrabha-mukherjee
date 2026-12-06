<!-- SPDX-FileCopyrightText: 2026 Rudrabha Mukherjee -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->
# Changelog

All notable changes to Rudrabha Mukherjee's Organic Visibility Audit. The detailed record, with update rules, learnings and the audit log, is in [shared/records/](shared/records/CHANGELOG.md).

## 1.11.12 (6 December 2026)

- **Skill packages, wording only:** the skill instructions and the scripts' help text no longer call the scripts "zero-token". The scripts call no AI model, but an audit still uses AI tokens. Nothing else in the packages changed.

- **New title picture:** a still comic-cover picture (`assets/hero-cover.png`, made by `tools/make_readme_pages.py`) replaces the animated title picture at the top of the README, in the same style as the quick guide.

README pictures (published before this version, with no package change):

- **Documentation matches the app tests:** the known-limitations page now gives the dated app-test results (it still said ChatGPT and the Gemini app were untested), and the install guide and guide page say that the Gemini app edition has no scripts.
- **Cleaner title picture:** "Evidence first" appears once (the burst); the masthead reads "An open agent skill · Search and AI answers" and the stamps show SEO, AEO and GEO. YouTube coverage is described in the text below the picture.
- **One look from top to bottom:** the demo clips and the install clips sit in the same comic frame as the guide (`tools/frame_clips.py`; the screens inside are unchanged), and the report illustration is a comic card. A layout check (`tools/make_readme_pages.py --check`) confirms that all text stays inside its balloon, burst or panel.
- **Positive, tool-neutral wording:** the title picture, the guide and the cards speak of AI assistants that support Agent Skills, the open skill format, instead of naming single products; tool names stay in the install steps. Rules are stated positively ("audit sites you own or have permission to audit", "honest, evidence-based advice"); the disclaimer keeps its plain legal wording.

- **Title picture:** an animated title picture (`assets/hero.svg`) at the top of the README: an audit of example.com is typed and real scanner results appear, beside the author's portrait. People who ask their system for less motion see the finished picture.
- **Three short demo clips** replace the 42-second walkthrough: check and install, scan, and coverage. Each is about 12 seconds and under 100 KB, with large text, and every line comes from a real run of package 1.11.11 on example.com. Made by `tools/make_readme_media.py`, which replaces `tools/make_walkthrough_gif.py`.
- **Signed commits:** a maintainer tool, `tools/push_signed.py`, sends each update through GitHub's API so that GitHub signs the commits; the main branch now requires signed commits.
- **Honest wording about AI cost:** the README, the guide pictures, the cards, the demo clip, the title picture, the pipeline picture and the getting-started pages no longer say "zero AI tokens". The scanner and the YouTube checker are plain scripts that call no AI model, but your AI still uses tokens to start them, read their short summary, review what scripts cannot check (the main cost) and write the report. The skill packages keep their 1.11.11 text until the next package version.
- **The quick guide and the section cards are now still pictures in a bold comic-magazine style with large text:** ink outlines, speech balloons, caption boxes, speed lines and halftone dots, all drawn from scratch. A guide near the top of the README (a cover, then level 1 install, level 2 ask, level 3 fix and "mission complete", with a chapter divider between levels; chat lines and results come from the real 1.11.11 run on example.com), followed by the one line to copy, the first question and a checklist. The cards for key numbers, the two ways to install, how an audit runs and why it is different use the same design. All are PNG pictures made by `tools/make_readme_pages.py` from small HTML pages; they replace the earlier moving SVG cards, whose text was too small. Navigation is grouped into Start here, Learn and Reference, and the badges are larger.
- **Install clips for six tools:** each install section of the README (Claude Code, Codex CLI, Gemini CLI, ChatGPT, Claude app, Gemini app) now shows its own short clip at full width; the chat apps have one section each instead of a shared table. They are re-created screens, labelled as such in every clip; menu paths follow the apps' help pages and our tests, and the terminal commands and results come from a real install of package 1.11.11 (`assets/install-*.gif`, 65 to 440 KB each). The ChatGPT and Gemini app clips were then rebuilt from **real screens** of ChatGPT web and Gemini web (6 December 2026, other skills, plugins, notebooks and account details blurred), and their steps now follow the real menus: ChatGPT **Customize > Skills > Add > Upload from your computer**; Gemini **More > Customise > Skills > Create > Upload**. The README also notes that the Codex app (the ChatGPT desktop app) has no skill upload, and that the Code tab of the Claude desktop app is Claude Code.
- **Easier to scan:** the test history and the source details are folded into click-to-open sections, and a "See it in action" link is added at the top. The skill packages are unchanged.

## 1.11.11 (6 December 2026)

Gemini app edition and a walkthrough picture. The skill instructions are unchanged apart from the version number and the platform notes.

- **Gemini app edition:** a fourth zip (`-gemini-app-`) that the Gemini app accepts. Tests in the app showed that the scripts, the JSON files and the long licence and policy texts each made the save fail, so this edition leaves them out, keeps NOTICE.md, and points to the full policies. `SKILL.md` sits in the zip's main folder, as the app asks. Use the full `-gemini-` zip for the Gemini CLI and Antigravity.
- **ChatGPT:** the ChatGPT zip uploaded unchanged in the ChatGPT web app on a personal paid account and answered a test question correctly; the ChatGPT platform note now says so.
- **Walkthrough picture:** a silent, 42-second mock-up of one real session on example.com in the README ("See it in action"), made by `tools/make_walkthrough_gif.py` from real output.

## 1.11.10 (6 December 2026)

Safer secure connections. The skill instructions are unchanged apart from the version number.

- **TLS 1.2 or newer only:** the scanner's secure connections now refuse the old TLS 1.0 and 1.1 on every computer. Current Python already did this by default; the rule is now written in the code and checked by a new test. Found by automatic code scanning (CodeQL), which now runs on this repository.
- **Repository safety:** automatic code scanning and Dependabot security updates are now switched on.
- **No release 1.11.9:** a tag named v1.11.9 was placed on the 1.11.8 source by mistake. The release check refused it, so nothing was published under that name; the tag is kept because version tags cannot be deleted.

## 1.11.8 (6 December 2026)

Credit line and install notes. The scripts and skill instructions are unchanged apart from the version number.

- **Credit line at the end of the README:** "Conceived, designed and owned by Rudrabha Mukherjee, and built with modern software tools and technologies", followed by "Every claim is checked against the code, and every release is tested automatically and can be independently verified."
- **Tested status:** package 1.11.7 installed from the verified release zips into Claude Code, Codex, Hermes Agent, Antigravity and the GitHub Copilot personal skills folder (status check passed in each). The Gemini app (web) loads the package but does not save it; the Microsoft Copilot app needs a paid plan for skills.

## 1.11.7 (6 December 2026)

Formal look, security page and documents. The scripts and skill instructions are unchanged apart from the version number.

- **Project card at the top of the README:** the author's portrait, the title, "Free and open source audit skill for search and AI visibility", a QR code that opens this repository, and rudrabha.com. The card also has a full text description for screen readers and search engines.
- **Plainer, more formal pages:** the README and the docs use numbered lists and text in place of the earlier pictures; the documentation header shows the author's portrait.
- **Security page rewritten:** `SECURITY.md` now explains in plain terms how the project keeps you safe and that security is maintained by automatic checks on every release. The project has no reporting channel and takes no reports, questions or other messages. The package security policy and the other policies, README, NOTICE, CONTRIBUTING and FAQ say the same.
- **Licences:** the project card and the documentation headers show the portrait, so they are under the portrait notice (all rights reserved), like the portrait itself.
- **Install notes:** Gemini CLI note; tested status of 6 December 2026.
- **Plainer record wording.**

## 1.11.6 (6 December 2026)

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

## 1.11.5 (5 December 2026)

Fewer false alarms.

- **Two patterns are no longer mistaken for faults** (found in a test audit of 5 December 2026, checked on the live site):
  - **Cloudflare's e-mail protection link** (`/cdn-cgi/l/email-protection`) answers 404 to tools without JavaScript by design. The crawl no longer fetches it, and the scan says it is not a broken link.
  - **A heading or link with several language versions** in separate `lang` elements (a language switch shown with CSS). The scanner now keeps a space between the versions instead of gluing them together, lists the languages in F039, and says it is not hidden-text spam or a High finding on its own.
- **Method:** the blind-spot register (B20) names both patterns, so the model review does not over-rate them.
- **Tested status:** 1.11.4 installed from the link in Antigravity (checksum-only) and ran a full audit, and installed in Grok Build with every check passed.
- **5 new regression tests,** synthetic data only.

## 1.11.4 (5 December 2026)

Install by link: clearer rule and routes.

- **Install by link works when `gh` cannot run.** INSTALL-WITH-AI.md now tells the AI tool to tell apart a signed-build-record check that *rejected* the zip (stop, install nothing) from one that *could not run* (no `gh`, not logged in, or no signing service). In the second case it installs after the checksum passed and says plainly: "checksum-only install: the signed build record was not checked". If it cannot tell which case it is, it stops. Found when the 1.11.3 install by link stopped in Antigravity.
- **One clear "which way" note at the top of the README:** AI coding tools install from one pasted line; chat apps (Claude, ChatGPT and Gemini apps) cannot install from a link and need one zip upload.
- **Tested status updated with the owner's tests of 5 December 2026:** 1.11.3 installed by link and used in Codex and Claude Code; Antigravity stopped at the check; the Gemini app cannot install from a link.
- **3 new regression tests,** for the install rule and the README note.

## 1.11.3 (5 December 2026)

Readiness corrections.

- **Exact-origin scope.** The crawl, robots.txt, llms.txt, the sitemap and the missing-page probe stay on the exact origin (scheme, host and port) the start page ended on, and the crawl uses that origin's own robots.txt. The `www.` or `http` twin of a site is another origin and is no longer crawled. The start page may still redirect between the host and its `www.` twin; the host-variant check is the one documented exception.
- **One monotonic time budget.** Every deadline uses a monotonic clock. The remaining time is recalculated before each connection attempt, so a host with several slow addresses cannot run past the 30-second limit.
- **Unreadable start addresses refused safely.** A broken address (for example an unclosed IPv6 bracket or a wrong port) goes through the normal refusal path instead of stopping the scan with an error. This also fixes a case made worse in 1.11.2.
- **Saved YouTube answers validated before any finding.** A missing `items` field stops the module; an empty list is reported as an empty result. Only `youtube#video` and `youtube#channel` items with a valid ID and a snippet are checked; other items are listed as invalid, with no findings about them.
- **Precise documents.** SECURITY.md says what each time limit covers, including the YouTube module's socket timeout, and that the maintainers' standalone source watcher is not limited to official hosts. README, NOTICE and LICENSE.md name the same Apache-2.0 files (scripts, tests, workflows). The tested status names the package version: no 1.11.x package has been tested in a hosted app yet (the last test was 1.10.8 in the Claude app).
- **11 new regression tests,** synthetic data only.
- **Source:** the owner's readiness brief (5 December 2026) and a check of it against the code (not independent).

## 1.11.2 (5 December 2026)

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

## 1.11.1 (5 December 2026)

The first public edition.

- **Full name only.** The short code "RM-OVA" is no longer used: in Indian lab testing the same letters name a common stool test (routine and microscopic examination plus ova and cysts). The tool is called by its full name, Rudrabha Mukherjee's Organic Visibility Audit, and introduces itself to audited websites as `organic-visibility-audit-rudrabha-mukherjee/1.11.1`. A test keeps the old code out of every shipped file.
- **First public edition.** Version 1.11.0 was prepared as the first public edition but never published; 1.11.1 replaces it, with the same content apart from the name.

## 1.11.0 (5 December 2026)

Prepared 5 December 2026 as the first public edition; replaced by 1.11.1 before publication.

- **A fresh start.** This repository begins with one new first commit. The development history before this edition (versions 1.0.0 to 1.10.13, 1 to 4 December 2026) is kept privately; the summary below lists its user-facing changes.
- **Checkable releases.** The release zips are built from the version tag by a workflow on GitHub-hosted runners, listed in `SHA256SUMS.txt`, and carry signed build records (artifact attestations). Nothing is uploaded by hand. How to check a download: [README](README.md#check-a-download).
- **Safer install by link.** `INSTALL-WITH-AI.md` now uses the release zip by default and checks it (SHA-256, then the signed build record where the GitHub CLI is available) before anything is unpacked. The zip is unpacked into a temporary folder, its paths are checked, and the fingerprint check runs before the skill is copied into place.
- **Runner rule with a test.** `tools/check_hosted_only.py` refuses any self-hosted runner, unpinned action, pull-request trigger or wide default token in this repository's workflows; `tests/test_hosted_only.py` proves each refusal.
- **Clearer pages.** README, SECURITY, CONTRIBUTING, the docs and the offline guide describe this public repository. Security reports can also use GitHub's private vulnerability reporting. The safety claims in SECURITY.md are limited to this project's own scripts, packages and workflows. "How it works" no longer says hidden page instructions are "never obeyed": they are treated as untrusted data and may still influence the model.
- **Numbers and words agree.** The scanner implements 75 `SCRIPT-*` rows (one page said 74); the scanner "labels" 60 to 64 factors (one page said "verifies"); the FAQ no longer names an old version. The review-wording test also refuses "adversarial audit", "audit fixes" and "outside audit report" unless the same line says the review was not independent.
- **Licences.** `REUSE.toml` marks the scripts inside the packages as Apache-2.0 and the other package files as CC BY 4.0. `NOTICE` names the portrait exception, as `LICENSE.md` already did.

## Before 1.11.0 (summary of the private development history)

- **1.0.0 to 1.2.0 (1 December 2026):** first release: three platform packages (Claude, ChatGPT, Gemini) built from one shared core; named Rudrabha Mukherjee's Organic Visibility Audit, with a scope statement.
- **1.3.0:** YouTube module: 66 factors, a checker that uses only the official YouTube Data API with the user's own key, and a YouTube API notice.
- **1.4.0 and 1.4.1:** trust model, official source watch, release checksums; structured data found in microdata and RDFa as well as JSON-LD.
- **1.5.0 to 1.7.0:** fixes for findings of earlier reviews (not independent audits), each with a regression test: hard time and size limits in the scanner, and local notes that are validated and confirmed by the user.
- **1.6.0:** independent after installation, with opt-in freshness checks, a locked core and a maintenance disclosure.
- **1.8.0 to 1.10.7 (2 and 3 December 2026):** new front page and diagrams, install by link (`INSTALL-WITH-AI.md`), an offline guide, a short licensing page, Antigravity's own skills folder, and a factual check of llms.txt.
- **1.10.8 to 1.10.13 (4 December 2026):** stricter redirect checks in the scanner (scheme, host and secret-looking values); "verified" split into official and observed evidence; a SKILL.md header valid for strict YAML (fixes the ChatGPT upload); no false "changed" warning when an app re-quotes SKILL.md; accurate review wording, guarded by a test.
