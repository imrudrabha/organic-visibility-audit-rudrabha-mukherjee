<!-- SPDX-FileCopyrightText: 2026 Rudrabha Mukherjee -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->
<p align="center">
  <a href="#the-quick-guide-your-first-audit-in-three-levels" title="Start the quick guide"><img alt="Rudrabha Mukherjee's Organic Visibility Audit, version 1.11.12: an open skill for websites and YouTube. SEO, AEO, GEO and YouTube. Evidence first. Created by Rudrabha Mukherjee, with his portrait. Works with AI assistants that support Agent Skills. Evidence-based advice." src="assets/hero-cover.png" width="100%"></a>
</p>

<h1 align="center">Rudrabha Mukherjee's Organic Visibility Audit</h1>

<p align="center">
  <b>An evidence-based organic visibility audit skill for AI assistants that support Agent Skills, the open skill format.</b><br>
  SEO, AEO and GEO for websites, plus YouTube channels and videos.
</p>

<p align="center">
  <a href="CHANGELOG.md" title="See what changed in each version"><img alt="Version" src="https://img.shields.io/badge/version-1.11.12-E0A458?style=for-the-badge&labelColor=0D1424"></a>
  <a href="LICENSES/Apache-2.0.txt" title="Read the Apache-2.0 licence"><img alt="Code licence Apache-2.0" src="https://img.shields.io/badge/code-Apache--2.0-334155?style=for-the-badge&labelColor=0D1424"></a>
  <a href="LICENSES/CC-BY-4.0.txt" title="Read the CC BY 4.0 licence"><img alt="Documents licence CC BY 4.0" src="https://img.shields.io/badge/docs-CC%20BY%204.0-334155?style=for-the-badge&labelColor=0D1424"></a>
  <a href="#check-a-download" title="How to check a download"><img alt="Releases with SHA-256 lists and signed build records" src="https://img.shields.io/badge/releases-checksums%20%2B%20attestations-5BD08F?style=for-the-badge&labelColor=0D1424"></a>
  <a href="REUSE.toml" title="Licence information for every file"><img alt="REUSE 3.3 compliant" src="https://img.shields.io/badge/REUSE-3.3%20compliant-334155?style=for-the-badge&labelColor=0D1424"></a>
</p>

<p align="center"><a href="#what-it-does" title="What is checked"><img alt="At a glance, version 1.11.12: 433 website factors (SEO, AEO and GEO), 41 field checks in the same catalogue, 66 YouTube factors through the official Data API, 311 source records of which 279 are official, up to 82 website factor IDs checked by plain scripts, and four skill packages for coding tools and chat apps." src="assets/guide/card-glance.png" width="100%"></a></p>

<table align="center">
<tr>
<th align="left">Start here</th>
<th align="left">Learn</th>
<th align="left">Reference</th>
</tr>
<tr>
<td valign="top"><a href="#the-quick-guide-your-first-audit-in-three-levels"><b>The quick guide</b></a><br><a href="#see-it-in-action"><b>See it in action</b></a><br><a href="#start-in-three-steps"><b>Start in three steps</b></a><br><a href="INSTALL-WITH-AI.md"><b>Install with your AI tool</b></a><br><a href="#check-a-download">Check a download</a></td>
<td valign="top"><a href="docs/getting-started.md">Getting started</a><br><a href="docs/running-audits.md">Run an audit</a><br><a href="docs/architecture.md">How it works</a><br><a href="docs/faq.md">FAQ</a></td>
<td valign="top"><a href="#the-skill-files"><b>Skill files</b></a><br><a href="docs/install.md">Install</a> · <a href="docs/known-limitations.md">Known limitations</a><br><a href="docs/roadmap.md">Roadmap</a><br><a href="CHANGELOG.md">Changelog</a></td>
</tr>
</table>


> [!NOTE]
> **Download:** the four skill zips (Claude, ChatGPT, Gemini, and the Gemini app edition) are attached to the **[latest release](https://github.com/imrudrabha/organic-visibility-audit-rudrabha-mukherjee/releases/latest)**, with a `SHA256SUMS.txt` list and signed build records. See [Check a download](#check-a-download).
> Audit sites you own or have permission to audit. Search engines decide rankings; the skill gives honest, evidence-based advice.

## The quick guide: your first audit in three levels

<p align="center"><a href="#start-in-three-steps" title="All install steps, tool by tool"><img alt="The quick guide, cover: Can Google find your website? And AI answers? This skill checks it for you, with evidence, for websites and YouTube, in simple steps. Three levels: 1 install, copy one line and paste it; 2 ask, one question starts the audit; 3 fix, clear findings with evidence." src="assets/guide/guide-0-cover.png" width="100%"></a></p>
<p align="center"><a href="#start-in-three-steps" title="All install steps, tool by tool"><img alt="Level 1" src="assets/guide/divider-level-1.png" width="100%"></a></p>
<p align="center"><a href="#start-in-three-steps" title="All install steps, tool by tool"><img alt="Level 1 of 3: Copy one line. Paste it, in your AI coding assistant. You: Install the Organic Visibility Audit skill from this repository: github.com/imrudrabha/organic-visibility-audit-rudrabha-mukherjee. Your AI: checksum OK, signed build record OK, version 1.11.12 installed. Chat app? Download one zip and upload it in the app's Skills settings." src="assets/guide/guide-1-install.png" width="100%"></a></p>
<p align="center"><a href="#start-in-three-steps" title="All install steps, tool by tool"><img alt="Level 2" src="assets/guide/divider-level-2.png" width="100%"></a></p>
<p align="center"><a href="#start-in-three-steps" title="All install steps, tool by tool"><img alt="Level 2 of 3: Ask one question. Scripts do the heavy checks first, so your AI reads only a short summary. You: Audit the organic visibility of https://example.com. Result: 17 PASS, 10 WARN, 0 FAIL, 32 INFO; the real result of a scripts-only pass on example.com, 6 December 2026, package 1.11.11." src="assets/guide/guide-2-ask.png" width="100%"></a></p>
<p align="center"><a href="#start-in-three-steps" title="All install steps, tool by tool"><img alt="Level 3" src="assets/guide/divider-level-3.png" width="100%"></a></p>
<p align="center"><a href="#start-in-three-steps" title="All install steps, tool by tool"><img alt="Level 3 of 3: Fix what it finds. Every finding names the factor. WARN no main heading, F039, the page has no H1 heading. WARN no meta description, F041, search engines pick their own snippet text. WARN sitemap not found, F107, sitemap.xml returns 404. Evidence for every finding. Real findings from example.com; every factor gets a clear status." src="assets/guide/guide-3-fix.png" width="100%"></a></p>
<p align="center"><a href="#start-in-three-steps" title="All install steps, tool by tool"><img alt="Mission complete" src="assets/guide/divider-complete.png" width="100%"></a></p>
<p align="center"><a href="#start-in-three-steps" title="All install steps, tool by tool"><img alt="Mission complete. Now audit any site you own. Three rules: audit sites you own or have permission to audit; honest advice, backed by sources; evidence for every finding." src="assets/guide/guide-4-done.png" width="100%"></a></p>

**Which way to install?** It really is this easy. In Claude Code (also the Code tab of the Claude desktop app), Codex, Gemini CLI or Antigravity, copy this one line with the copy button in the box's top-right corner, and paste it:

```text
Install the Organic Visibility Audit skill from this repository: https://github.com/imrudrabha/organic-visibility-audit-rudrabha-mukherjee. Follow its INSTALL-WITH-AI.md.
```

Then ask:

```text
Audit the organic visibility of https://example.org
```

**Your checklist**

- [ ] **Level 1, install:** paste the line above. Using a chat app? Upload one zip instead ([how](#start-in-three-steps)).
- [ ] **Level 2, ask:** name a site you own or are allowed to audit, saved HTML, or a YouTube channel.
- [ ] **Level 3, fix:** read the verified count first, then fix the findings, most severe first, and run the audit again.

> [!TIP]
> **Chat apps** (the Claude, ChatGPT and Gemini apps) cannot install anything from a link. Download one zip from the [latest release](https://github.com/imrudrabha/organic-visibility-audit-rudrabha-mukherjee/releases/latest) and upload it in the app's Skills settings ([how](#start-in-three-steps)). For the Gemini app use the **gemini-app** zip, and finish with the **Create** button, or nothing is saved. The Gemini app edition has no scripts, so it works from pages and files you give it.

## See it in action

Three short clips, no sound. Every command, number and output line comes from a real run of package 1.11.11 on 6 December 2026 against `example.com`, a domain reserved for examples. Long file names are shortened with "…".

<p align="center"><a href="assets/demo-1-check-install.gif" title="Open clip 1 on its own"><img alt="Clip 1, check the download, then install: sha256sum reports OK for all four zips, gh attestation verify succeeds for the claude zip and names the release workflow and tag, the zip is unpacked into ~/.claude/skills/, and the status check reports version 1.11.11 with core files matching their fingerprints." src="assets/demo-1-check-install.gif" width="880"></a></p>

<p align="center"><a href="assets/demo-2-scan.gif" title="Open clip 2 on its own"><img alt="Clip 2, ask for an audit: the request for example.com is typed, the coverage plan finds 203 runnable factors, and the scanner's results appear: F138, F151, F038 and F092 PASS; F039 (no H1), F041 (no meta description) and F107 (sitemap.xml returns 404) WARN. Totals PASS 17, WARN 10, FAIL 0, INFO 32; the scanner itself calls no AI model." src="assets/demo-2-scan.gif" width="880"></a></p>

<p align="center"><a href="assets/demo-3-coverage.gif" title="Open clip 3 on its own"><img alt="Clip 3, coverage is reported honestly: of 433 factors, 59 are labelled (13.6 percent), 27 auto-checked (6.2 percent) and 0 verified after a one-page, scripts-only pass. Verified needs a dated source, which the AI review adds; the 374 factors not yet assessed are listed, never hidden. Closing card with the project name and licences." src="assets/demo-3-coverage.gif" width="880"></a></p>

The demo clips are made by [tools/make_readme_media.py](tools/make_readme_media.py) and framed by [tools/frame_clips.py](tools/frame_clips.py); the title picture, guide pages and section cards by [tools/make_readme_pages.py](tools/make_readme_pages.py).

---

## Start in three steps

<p align="center"><a href="INSTALL-WITH-AI.md" title="How install by link works"><img alt="Two ways to install. AI coding tools: AI coding assistants that support Agent Skills install it from the repository link; paste the link, it checks every file, ask for an audit. Chat apps: AI chat apps with a Skills setting take a zip file instead; download the matching zip, check it, upload it in Skills." src="assets/guide/card-install-paths.png" width="100%"></a></p>

1. **Give your AI tool the link.** Paste the repository link and one sentence.
2. **It installs and checks itself.** One folder is copied, any older copy is backed up, and every file is verified.
3. **Ask for an audit.** For example: "Audit the organic visibility of https://example.org."

**Choose your tool.** Click a line to open it. Every grey box has a copy button in its top-right corner.

<details open>
<summary><b>Claude Code</b></summary>

**1. Install.** Paste this into Claude Code, with the repository link in place of `<link>`:

```text
Install the Organic Visibility Audit skill from this repository: <link>
Follow its INSTALL-WITH-AI.md exactly, verify the files, and tell me where it was installed.
```

It copies one folder into `~/.claude/skills/`, keeps a backup of any older copy, checks every file and reports back. It runs nothing else.

<p align="center"><a href="assets/install-claude-code.gif" title="Open the Claude Code install clip on its own"><img alt="Claude Code install clip, re-created screen: the one-line install request is typed; Claude Code reads INSTALL-WITH-AI.md, downloads the -claude- zip and SHA256SUMS.txt, sha256sum reports OK, gh attestation verify succeeds, the status check reports version 1.11.11 with core files matching their fingerprints, and the skill is installed in ~/.claude/skills/." src="assets/install-claude-code.gif" width="880"></a></p>

<sub>Re-created screen, not a screen recording; the real menu path or the source of the results is shown at the bottom of the clip. Menus can change: [docs/install.md](docs/install.md) has the current steps.</sub>

**2. Open a new session and ask:**

```text
Audit the organic visibility of https://example.org. Report the verified count first.
```

Claude Code starts the skill by itself when you ask for an audit.

The **Code** tab of the Claude desktop app is Claude Code: it uses the same `~/.claude/skills/` folder, so the same request works there.

</details>

<details>
<summary><b>Codex CLI</b></summary>

**1. Install.** Paste this into Codex CLI, with the repository link in place of `<link>`:

```text
Install the Organic Visibility Audit skill from this repository: <link>
Follow its INSTALL-WITH-AI.md exactly, verify the files, and tell me where it was installed.
```

It copies one folder into `~/.agents/skills/`, keeps a backup of any older copy, checks every file and reports back. It runs nothing else.

<p align="center"><a href="assets/install-codex-cli.gif" title="Open the Codex CLI install clip on its own"><img alt="Codex CLI install clip, re-created screen: the one-line install request is typed; Codex downloads the -chatgpt- zip, checks the checksum and the signed build record, runs the status check (version 1.11.11, core files match) and installs into ~/.agents/skills/; invoke with $organic-visibility-audit-rudrabha-mukherjee or /skills." src="assets/install-codex-cli.gif" width="880"></a></p>

<sub>Re-created screen, not a screen recording; the real menu path or the source of the results is shown at the bottom of the clip. Menus can change: [docs/install.md](docs/install.md) has the current steps.</sub>

**2. Open a new session and ask:**

```text
Audit the organic visibility of https://example.org. Report the verified count first.
```

In Codex you can also type `$organic-visibility-audit-rudrabha-mukherjee` or pick the skill from `/skills`.

**Codex app** (the ChatGPT desktop app for Windows and Mac): its **Customize > Skills > Add** button starts a "Skill Creator" chat and has no upload (checked 6 December 2026). The app uses the same `~/.agents/skills/` folder, so paste the install request above into a Codex chat instead.

</details>

<details>
<summary><b>Gemini CLI</b></summary>

> **Note (checked 6 December 2026 on geminicli.com and Google's Antigravity skills page):** Google says Gemini CLI is being replaced by Antigravity. For unpaid and Google One users it was replaced by Antigravity CLI on 18 June 2026. Antigravity CLI reads the shared Antigravity folder `~/.gemini/config/skills/` and also `~/.gemini/skills/`, so a copy installed by these steps is found there too. If you use Antigravity, follow the Antigravity steps instead.

**1. Install.** Paste this into Gemini CLI, with the repository link in place of `<link>`:

```text
Install the Organic Visibility Audit skill from this repository: <link>
Follow its INSTALL-WITH-AI.md exactly, verify the files, and tell me where it was installed.
```

It copies one folder into `~/.gemini/skills/`, keeps a backup of any older copy, checks every file and reports back. It runs nothing else.

<p align="center"><a href="assets/install-gemini-cli.gif" title="Open the Gemini CLI install clip on its own"><img alt="Gemini CLI install clip, re-created screen: the one-line install request is typed; Gemini CLI downloads the -gemini- zip, checks the checksum and the signed build record, runs the status check (version 1.11.11, core files match) and installs into ~/.gemini/skills/ (Antigravity uses ~/.gemini/config/skills/)." src="assets/install-gemini-cli.gif" width="880"></a></p>

<sub>Re-created screen, not a screen recording; the real menu path or the source of the results is shown at the bottom of the clip. Menus can change: [docs/install.md](docs/install.md) has the current steps.</sub>

**2. Open a new session and ask:**

```text
Audit the organic visibility of https://example.org. Report the verified count first.
```

Gemini CLI asks you to approve activation the first time.

</details>

<details>
<summary><b>ChatGPT</b> (upload a zip)</summary>

The ChatGPT app cannot write files by itself, so you upload one zip. Check the zip first ([Check a download](#check-a-download)).

1. Download the `-chatgpt-` zip from the [latest release](https://github.com/imrudrabha/organic-visibility-audit-rudrabha-mukherjee/releases/latest).
2. Click the **Customize** icon in the left bar, open **Skills**, then **Add > Upload from your computer**, and choose the zip.
3. Start a new chat and ask: "@organic-visibility-audit-rudrabha-mukherjee audit https://example.org"

<p align="center"><a href="assets/install-chatgpt.gif" title="Open the ChatGPT install clip on its own"><img alt="ChatGPT install clip, real screens from 6 December 2026: click the Customize icon in the left bar, open Skills, then Add, Upload from your computer; the installed skill Organic Visibility Audit opens with its files, Edit and Try in chat. Other skills, plugins and account details are blurred." src="assets/install-chatgpt.gif" width="880"></a></p>

<sub>Real screens from 6 December 2026 of ChatGPT web; the app screens belong to OpenAI (other skills, plugins, notebooks and account details are blurred). Menus can change: [docs/install.md](docs/install.md) has the current steps.</sub>

In Codex you can unzip the same zip into `~/.agents/skills/` instead (see Codex CLI above). Details and platform limits: [docs/install.md](docs/install.md).

</details>

<details>
<summary><b>Claude app</b> (upload a zip)</summary>

The Claude app cannot write files by itself, so you upload one zip. Check the zip first ([Check a download](#check-a-download)).

1. Download the `-claude-` zip from the [latest release](https://github.com/imrudrabha/organic-visibility-audit-rudrabha-mukherjee/releases/latest).
2. Open **Customize > Skills**, click **+**, then **Create skill > Upload a skill**, and choose the zip. Code execution must be on (Settings > Capabilities).
3. Start a new chat and ask: "Audit the organic visibility of https://example.org"

<p align="center"><a href="assets/install-claude-app.gif" title="Open the Claude app install clip on its own"><img alt="Claude app install clip, re-created screen: download the -claude- zip, open Customize, Skills, then + , Create skill, Upload a skill, choose the zip, see the skill switched on, then ask: Audit the organic visibility of https://example.org. Code execution must be on in Settings, Capabilities." src="assets/install-claude-app.gif" width="880"></a></p>

<sub>Re-created screen, not a screen recording; the real menu path or the source of the results is shown at the bottom of the clip. Menus can change: [docs/install.md](docs/install.md) has the current steps.</sub> This clip follows Anthropic's help page only: no 1.11.x package has been uploaded to the Claude app yet.

In Claude Code, unzip it into `~/.claude/skills/` instead (see Claude Code above). Details and platform limits: [docs/install.md](docs/install.md).

</details>

<details>
<summary><b>Gemini app</b> (upload a zip)</summary>

The Gemini app cannot write files by itself, so you upload one zip. Check the zip first ([Check a download](#check-a-download)).

1. Download the `-gemini-app-` zip from the [latest release](https://github.com/imrudrabha/organic-visibility-audit-rudrabha-mukherjee/releases/latest) (the full Gemini zip is refused by the app).
2. In the left bar click **More > Customise** (Customize in US English), open the **Skills** tab, then **Create > Upload**, and choose the zip (or the unzipped folder).
3. Wait until every file has loaded, then click **Create** at the top to save. Leaving the page throws it away.
4. Start a new chat and ask: "@organic-visibility-audit-rudrabha-mukherjee https://example.org"

<p align="center"><a href="assets/install-gemini-app.gif" title="Open the Gemini app install clip on its own"><img alt="Gemini app install clip, real screens from 6 December 2026: in the left bar More, Customise; the Skills tab; Create, Upload; the installed skill organic-visibility-audit-rudrabha-mukherjee version 1.11.11. Notebooks, other skills and account details are blurred." src="assets/install-gemini-app.gif" width="880"></a></p>

<sub>Real screens from 6 December 2026 of Gemini web; the app screens belong to Google (other skills, plugins, notebooks and account details are blurred). Menus can change: [docs/install.md](docs/install.md) has the current steps.</sub>

Details: [docs/install.md](docs/install.md#gemini).

</details>

<details>
<summary><b>More prompts to try</b></summary>

```text
Do a quick technical check of https://example.org only: crawling, indexing, robots.txt and sitemap. Scripts only, no freshness check.
```

```text
Audit this YouTube channel with the Organic Visibility Audit skill: @handle (I will give my own YouTube API key when asked).
```

```text
I saved the page as page.html. Audit the saved file; its original address is https://example.org/page.
```

</details>

<details>
<summary><b>Run the scripts yourself</b> (no AI tool needed)</summary>

```bash
python shared/scripts/seo_scan.py --url https://example.org --crawl 10 --out scan.json
python shared/scripts/coverage_check.py verify --scan scan.json --out coverage.json
python shared/scripts/video_platform_check.py --channel @handle --out yt.json   # needs your own YOUTUBE_API_KEY
```

Standard-library Python only, written for Python 3.8 and newer (tested on 3.12 and 3.14). No packages to install.

</details>


How install by link works, with its safety rules: [INSTALL-WITH-AI.md](INSTALL-WITH-AI.md). The same guide also exists as an offline page with a progress bar, [`docs/guide.html`](docs/guide.html). GitHub shows that file as code, so download it first and then open it in a browser.

---

## Check a download

Each release is built from its version tag by the [release workflow](.github/workflows/release.yml), on a fresh GitHub-hosted runner, with no files uploaded by hand. Two checks, before you unpack a zip:

1. **Checksum.** Compute the SHA-256 of the zip and compare it with its line in `SHA256SUMS.txt` from the same release. They must be equal.
   - Windows (PowerShell): `Get-FileHash <zip> -Algorithm SHA256`
   - macOS: `shasum -a 256 <zip>`; Linux: `sha256sum <zip>`
2. **Signed build record** (needs the [GitHub CLI](https://cli.github.com/)). Put the release's version in place of `<version>`, for example `v1.11.12`:

```text
gh attestation verify <zip> --repo imrudrabha/organic-visibility-audit-rudrabha-mukherjee --signer-workflow imrudrabha/organic-visibility-audit-rudrabha-mukherjee/.github/workflows/release.yml --source-ref refs/tags/<version> --deny-self-hosted-runners
```

What this proves: the zip is the one this repository's release workflow built from that tag. What it does not prove: that the content is safe or right for you. Read [SECURITY.md](SECURITY.md) and [known limitations](docs/known-limitations.md).

> [!TIP]
> Audit only sites you own or are allowed to audit. The skill asks before it checks official pages on the internet, and its advice is honest and evidence-based: search engines decide rankings.

---

## How an audit runs

<p align="center"><a href="docs/architecture.md" title="How it works"><img alt="How an audit runs, cheapest checks first: 1 you name it (a site, saved HTML or a YouTube channel); 2 scripts scan, plain read-only scripts with hard limits; 3 the AI reviews only what scripts cannot check, the main AI cost; 4 the coverage check gives every factor a status; 5 the report gives evidence, severity and fixes grouped by root cause." src="assets/guide/card-audit-flow.png" width="100%"></a></p>

1. **You name it:** a website address, saved HTML, or a YouTube channel.
2. **Scripts scan:** read-only checks with hard limits. The scripts call no AI model; your AI only starts them and reads a short result.
3. **The AI reviews** only what scripts cannot check, one category at a time.
4. **The coverage check** gives every factor a status, and counts verified, auto-checked and labelled factors separately.
5. **The report** gives evidence, severity and fixes, grouped by root cause.

Read-only requests. Private addresses and personal data stay protected, and every piece of advice is evidence-based. Details: [how it works](docs/architecture.md).

---

## What you get

<p align="center"><a href="docs/running-audits.md" title="Run an audit"><img alt="Your audit report, an illustration: three honest counts (verified, backed by a dated source; auto-checked, matched to script output; labelled, every factor has a status), then example findings with evidence: PASS robots.txt is reachable and allows the page, verified, high confidence; WARN sitemap lists pages that redirect, auto-checked, medium severity; FAIL hreflang uses a code search engines ignore, verified, fix first; INFO canonical not declared, confirm intent before acting, labelled, information only." src="assets/guide/card-report.png" width="100%"></a></p>

Every factor ends with a status: PASS, WARN, FAIL, INFO, NOT-VERIFIABLE or NOT-APPLICABLE. The report gives the verified count first, then findings grouped by root cause, each with its evidence, confidence and severity. The picture is an illustration, not a real audit.

## What it does

Give the skill a website address (or saved HTML, or a YouTube channel), and it audits how visible that site or channel is in **organic search** and **AI answers**:

| Area | What is checked | How many |
|---|---|---|
| Websites: web search (SEO) | Crawling, indexing, canonicals, redirects, sitemaps, robots.txt, structured data, page content, speed signals, international and local search, commerce, news | Catalogue of 433 factors + 41 field checks (each gets a status; not all are verified, see below) |
| Websites: AI answers (AEO, GEO) | AI crawler access, AI search controls, citations, content signals, llms.txt | included above |
| YouTube | Search, recommendations, Shorts, metadata, chapters, captions, channel setup, policies, Google Search, Ask YouTube | 66 factors |

<details>
<summary><b>Where the factors come from</b> (official documentation, 311 source records)</summary>

The factors were compiled mainly from **official documentation** (Google, Bing, Yandex, Brave, DuckDuckGo, Yahoo, YouTube and others) in the catalogue RM-SEO-001. The source register (`sources.csv`) has 311 records; 307 have a web address, all unique, and 4 are retired. Every row has an `authority` class: 279 official, 16 standard, 6 research, 4 secondary-vendor, 4 secondary-press and 2 community. Only official and standard pages may support a rule. Freshness checks and local notes use only pages on the official hosts list (`references/official-hosts.txt`).

**Factor-to-source links.** Each YouTube factor links to its own official page, and those pages are in the source register too. In the website catalogue, the `source_refs` column links **273 of the 433 factors** (314 of the 474 rows, counting field checks) to the official or standard page whose subject is that factor. This is a topic-level link: it shows where to check, not that the page states the factor's exact wording. The other 160 factors have no linked page yet, mostly judgement factors with no single official page. Their cell is left empty rather than guessed (see the roadmap).

</details>

---

## The skill files

The skill itself is in [`skills/`](skills/). There is one ready-to-use folder per platform. Each one has a `SKILL.md` (the instructions the assistant follows) and the same supporting files:

| Platform | Skill file | Download |
|---|---|---|
| Claude | [skills/claude/.../SKILL.md](skills/claude/organic-visibility-audit-rudrabha-mukherjee/SKILL.md) | [claude zip (latest release)](https://github.com/imrudrabha/organic-visibility-audit-rudrabha-mukherjee/releases/latest) |
| ChatGPT / Codex | [skills/chatgpt/.../SKILL.md](skills/chatgpt/organic-visibility-audit-rudrabha-mukherjee/SKILL.md) (+ [agents/openai.yaml](skills/chatgpt/organic-visibility-audit-rudrabha-mukherjee/agents/openai.yaml)) | [chatgpt zip (latest release)](https://github.com/imrudrabha/organic-visibility-audit-rudrabha-mukherjee/releases/latest) |
| Gemini (CLI, Antigravity) | [skills/gemini/.../SKILL.md](skills/gemini/organic-visibility-audit-rudrabha-mukherjee/SKILL.md) | [gemini zip (latest release)](https://github.com/imrudrabha/organic-visibility-audit-rudrabha-mukherjee/releases/latest) |
| Gemini app | [skills/gemini-app/.../SKILL.md](skills/gemini-app/organic-visibility-audit-rudrabha-mukherjee/SKILL.md) | [gemini-app zip (latest release)](https://github.com/imrudrabha/organic-visibility-audit-rudrabha-mukherjee/releases/latest) |

**Tested status (6 December 2026, package version 1.11.12):** package 1.11.12 changes only wording (the scripts are no longer called "zero-token": they call no AI model, but an audit still uses AI tokens). The app tests were run with 1.11.11, whose instructions differ only in that wording: the ChatGPT zip uploaded unchanged in the ChatGPT web app, and the Gemini app edition saved in the Gemini app; both answered a test question correctly. Installs from the one-line link passed in Claude Code, Codex, Antigravity (checksum only), Grok Build and Hermes Agent. No 1.11.x package has been uploaded to the Claude app yet.

<details>
<summary><b>Full test history</b></summary>

Package 1.11.11 adds a fourth zip, the **Gemini app edition** (`-gemini-app-`), and a silent walkthrough picture; the other three packages and the skill instructions are the same as 1.11.10 apart from the version number and the ChatGPT and Gemini platform notes. On 6 December 2026, from the verified 1.11.10 release zips: the **ChatGPT** zip uploaded unchanged in the ChatGPT web app on a personal paid account (Customize > Skills > Add > Upload from your computer) and answered a test question with the right version and first steps; in the **Gemini app** (web) a reduced package with the same files as the new Gemini app edition saved and answered the same test question, and the 1.11.11 Gemini app zip itself saved and reported its version and edition correctly. Gemini's answers varied: in 2 of 4 test chats it said it could not open the skill; asking again in a new chat worked. The Gemini app refused to save the full package: tests showed that the scripts, the JSON files and the long licence and policy texts each made the save fail, so the Gemini app edition leaves them out and points to them. Earlier that day the author installed package 1.11.7 from the verified release zips into the Claude Code, Codex (`.agents`), Hermes Agent, Antigravity and GitHub Copilot (`~/.copilot/skills`) skill folders; the built-in status check passed in each. Update and rollback between 1.11.5 and 1.11.6 passed for the Claude, ChatGPT and Gemini packages, and Hermes Agent ran a full audit with 1.11.6 by itself in 9 minutes 13 seconds. On 5 December 2026 the owner installed the skill from the one-line link and ran full audits: package **1.11.3** in **Codex** and **Claude Code**, and package **1.11.4** in **Antigravity** (a checksum-only install, because `gh` could not run there) and in **Grok Build** (every check passed, including the signed build record). On 6 December 2026 package **1.11.5** installed from the link in **Hermes Agent** with every check passed and ran an audit. The **Microsoft Copilot** app on a free personal plan has no skill upload (Microsoft 365 Copilot Chat skills need Microsoft Copilot Premium). The GitHub Copilot copy is installed but not yet run, because the Copilot CLI is not installed. No 1.11.x package has been uploaded to the Claude app yet; the last was **1.10.8** (4 December 2026). The fingerprint check that runs after an install shows only that the files are unchanged; it is not an app test. Details: [known limitations](docs/known-limitations.md).

</details>

<details>
<summary><b>What is inside every skill</b> (24 components; links go to the Claude copy, the Claude, ChatGPT and Gemini copies share the same files; the Gemini app edition leaves out the scripts, the JSON files and most policies)</summary>

| Component | File |
|---|---|
| Instructions, rules and the 8-step workflow | [SKILL.md](skills/claude/organic-visibility-audit-rudrabha-mukherjee/SKILL.md) |
| Method, evidence classes, token-saving rules | [references/methodology.md](skills/claude/organic-visibility-audit-rudrabha-mukherjee/references/methodology.md) |
| Fallback chain (the audit never stops) | [methodology.md section 5](skills/claude/organic-visibility-audit-rudrabha-mukherjee/references/methodology.md) and the fallback column in [parameters.csv](skills/claude/organic-visibility-audit-rudrabha-mukherjee/references/parameters.csv) |
| Blind-spot identifier and resolver | [references/blind-spots.md](skills/claude/organic-visibility-audit-rudrabha-mukherjee/references/blind-spots.md) and [methodology.md section 6](skills/claude/organic-visibility-audit-rudrabha-mukherjee/references/methodology.md) |
| Coverage proof (every factor gets a status) | [scripts/coverage_check.py](skills/claude/organic-visibility-audit-rudrabha-mukherjee/scripts/coverage_check.py) |
| Catalogue of 433 website factors + 41 field checks, with source links where justified | [references/parameters.csv](skills/claude/organic-visibility-audit-rudrabha-mukherjee/references/parameters.csv) |
| 311 source records (307 unique addresses), each with an authority class | [references/sources.csv](skills/claude/organic-visibility-audit-rudrabha-mukherjee/references/sources.csv) |
| Official source watch (which cited official pages changed) | [scripts/source_watch.py](skills/claude/organic-visibility-audit-rudrabha-mukherjee/scripts/source_watch.py), [references/sources-baseline.json](skills/claude/organic-visibility-audit-rudrabha-mukherjee/references/sources-baseline.json) |
| Website scanner (a plain script, no AI model) | [scripts/seo_scan.py](skills/claude/organic-visibility-audit-rudrabha-mukherjee/scripts/seo_scan.py) |
| YouTube module (66 factors) | [youtube.md](skills/claude/organic-visibility-audit-rudrabha-mukherjee/references/platforms/youtube.md), [youtube-factors.csv](skills/claude/organic-visibility-audit-rudrabha-mukherjee/references/platforms/youtube-factors.csv), [video_platform_check.py](skills/claude/organic-visibility-audit-rudrabha-mukherjee/scripts/video_platform_check.py) |
| Report template | [references/report-template.md](skills/claude/organic-visibility-audit-rudrabha-mukherjee/references/report-template.md) |
| Version history and changelog | [records/CHANGELOG.md](skills/claude/organic-visibility-audit-rudrabha-mukherjee/records/CHANGELOG.md) |
| Learnings log | [records/LEARNINGS-LOG.md](skills/claude/organic-visibility-audit-rudrabha-mukherjee/records/LEARNINGS-LOG.md) |
| Audit log | [records/AUDIT-LOG.md](skills/claude/organic-visibility-audit-rudrabha-mukherjee/records/AUDIT-LOG.md) |
| Notice and credit | [policies/NOTICE.md](skills/claude/organic-visibility-audit-rudrabha-mukherjee/policies/NOTICE.md) |
| Citation policy | [policies/CITATION-POLICY.md](skills/claude/organic-visibility-audit-rudrabha-mukherjee/policies/CITATION-POLICY.md) |
| Terms of use (good faith) | [policies/TERMS-OF-USE.md](skills/claude/organic-visibility-audit-rudrabha-mukherjee/policies/TERMS-OF-USE.md) |
| Security policy | [policies/SECURITY.md](skills/claude/organic-visibility-audit-rudrabha-mukherjee/policies/SECURITY.md) |
| Privacy and DPDP Act 2023 | [policies/PRIVACY-DPDP.md](skills/claude/organic-visibility-audit-rudrabha-mukherjee/policies/PRIVACY-DPDP.md) |
| Maintenance and freshness disclosure (independent after installation, freshness checks) | [policies/MAINTENANCE-AND-FRESHNESS.md](skills/claude/organic-visibility-audit-rudrabha-mukherjee/policies/MAINTENANCE-AND-FRESHNESS.md) |
| Freshness checks and local notes of an installed copy | [scripts/self_update.py](skills/claude/organic-visibility-audit-rudrabha-mukherjee/scripts/self_update.py) |
| Disclaimer | [policies/DISCLAIMER.md](skills/claude/organic-visibility-audit-rudrabha-mukherjee/policies/DISCLAIMER.md) |
| YouTube API notice | [policies/YOUTUBE-API-NOTICE.md](skills/claude/organic-visibility-audit-rudrabha-mukherjee/policies/YOUTUBE-API-NOTICE.md) |
| Licences (code Apache-2.0, documents CC BY 4.0) | [LICENSE-CODE.md](skills/claude/organic-visibility-audit-rudrabha-mukherjee/policies/LICENSE-CODE.md), [LICENSE-DOCS.md](skills/claude/organic-visibility-audit-rudrabha-mukherjee/policies/LICENSE-DOCS.md) |

</details>

The single source for all three is [`shared/`](shared/) plus [`tools/SKILL.template.md`](tools/SKILL.template.md). `tools/build_packages.py` builds `skills/` from them, and the release workflow builds the zips and attaches them to each release.

---

## After installation: independent, with freshness checks

- Once installed, the skill **does not need this repository**. Install it from the zip, or give this repository's link to your AI tool and ask it to install the skill; after that the repository is not used again.
- It runs **only inside your own AI system and computer**. All AI usage and costs are yours. It never contacts the author or any code repository, and never downloads code.
- **Where its requests go.** The scripts contact only: (1) the sites you audit; (2) if you agree, a small batch of official documentation pages from its source list, for freshness checks; (3) Google's YouTube Data API, if you use the YouTube module with your own key. Your AI platform also receives what the AI reads (scanner output, page extracts, findings), and the platform's own tools may contact other sites. Details: `PRIVACY-DPDP.md`.
- **Freshness checks, not self-updating.** The skill does not update itself. If you agree, it checks whether pages in its source list changed, and your AI may propose short, structured local notes. A note is saved only after you confirm it, and you can withdraw it. This works in Claude Code, Codex CLI and Gemini CLI with network access. It cannot work in the Gemini app, the Claude API sandbox or offline.
- It is **locked for safety**:
  - local notes go only into its `local/` folder and are treated as untrusted data;
  - only pages from its list on official hosts (`references/official-hosts.txt`) are used;
  - its own core files are compared with a fingerprint list shipped in the package; a version change is reported, never re-recorded silently;
  - no note can change its safety, privacy or security rules.
- **No update channel.** A fix cannot reach an installed copy by itself. Check for a newer version where you got the skill.

  See [`MAINTENANCE-AND-FRESHNESS.md`](skills/claude/organic-visibility-audit-rudrabha-mukherjee/policies/MAINTENANCE-AND-FRESHNESS.md).

---

## Why it is different

<p align="center"><a href="docs/known-limitations.md" title="What it cannot do yet"><img alt="Why it is different, six promises it keeps: evidence first, every finding backed by evidence and dated sources; lower AI cost, scripts do the heavy checks; open counts, labelled, auto-checked and verified counts shown separately; safe and private, read-only requests with private addresses and personal data protected; myth guards, advice checked against official sources; verified releases, checksums and signed build records for every zip." src="assets/guide/card-why.png" width="100%"></a></p>

- **Evidence first.** No invented findings, no fake ranking weights, no guaranteed rankings. Every finding has an evidence class, a confidence and a severity.
- **Lower AI cost, not zero.** The scanner and the YouTube checker are plain scripts that call no AI model. They can give a status to up to 82 website factor IDs and 22 YouTube factors (in live runs on 1 Dec 2026 the scanner labelled 60 to 64). Your AI still uses tokens: it starts the scripts, reads their short summary, reviews what scripts cannot check (the main cost) and writes the report. Freshness checks, if you allow them, add a few network requests and some AI reading. Note: 152 catalogue rows have a `SCRIPT-*` check method, but the scanner implements 75 of them so far; the other 77 are reviewed by the AI or marked not verifiable.
- **Nothing is skipped silently.** The coverage check reports two numbers: factors *labelled* (every factor has a status) and factors *verified* (PASS, WARN or FAIL backed by a dated https source or a named file and date, split into *official* and *observed*; the script checks the form of that evidence, not whether the page supports the finding), with factors only matched to scanner output counted separately as *auto-checked*. A blind-spot register lists what cannot be checked and how to fix that.
- **Safe and private.** Read-only requests. Private network addresses are refused. Hard time and size limits. Email addresses, phone numbers and ID numbers are masked; public names and page titles can remain. No personal data is collected on purpose (DPDP Act 2023 in mind).
- **Myth guards.** It refuses to recommend popular SEO and YouTube myths that official sources contradict.

## Repository layout

<details>
<summary><b>Show the folder tree</b></summary>

```
.
├── shared/                 Single source of truth (edit only here)
│   ├── references/         Method, 474 website parameters, sources, blind spots, report template
│   │   └── platforms/      YouTube module and its 66 factors
│   ├── scripts/            seo_scan.py, coverage_check.py, video_platform_check.py
│   ├── policies/           Notice, licences, citation, terms, security, privacy (DPDP), disclaimer, YouTube API notice
│   └── records/            Changelog, learnings log, audit log
├── tools/                  SKILL.md template and the package builder
├── skills/                 The three ready-to-use skills: claude/, chatgpt/, gemini/ (built, do not edit by hand)
├── tests/                  Test data
├── docs/                   User and maintainer documentation, and the offline guide page (guide.html)
├── assets/                 The author's portrait and the pictures used by these pages
└── .github/                Workflows: tests and releases, on GitHub-hosted runners only
```

</details>

## Scope (version 1.11.12)

Covered: **websites** in web search and AI answer engines, and **YouTube**. Not yet covered: Instagram, X, LinkedIn, Pinterest and app stores. These are reported as out of scope, never guessed. See the [roadmap](docs/roadmap.md).

## Contributions, support and security

- **No contributions, issues or support requests are accepted.** The project is provided as is ([CONTRIBUTING.md](CONTRIBUTING.md)). Issues are switched off.
- [SECURITY.md](SECURITY.md): how the skill keeps you safe, and how security is maintained.

---

## Licence

Open, **not** public domain. SPDX: `Apache-2.0 AND CC-BY-4.0`. Short overview: [LICENSE.md](LICENSE.md).

- **Code**: [Apache-2.0](LICENSES/Apache-2.0.txt). That is the scripts in `shared/scripts/` and `tools/` (and their copies in each package's `scripts/` folder), the tests (`tests/*.py`) and the workflows (`.github/workflows/`).
- **Documents, catalogues and pictures** (everything else): [CC BY 4.0](LICENSES/CC-BY-4.0.txt).
- Each file's own SPDX header (or `REUSE.toml`) is the exact record; the REUSE tool resolves every script to Apache-2.0 only.
- **The author's portrait** (`assets/rudrabha-mukherjee.png`) the project card that shows it (`assets/organic-visibility-audit-by-rudrabha-mukherjee.png`) and the documentation headers that show it (`assets/docs-header-dark.svg`, `assets/docs-header-light.svg`): **not** under these licences. All rights reserved; see [the portrait notice](LICENSES/LicenseRef-Portrait-All-Rights-Reserved.txt).
- When you share copies or adaptations, the licences require the attribution notices from [NOTICE](NOTICE), the licence (or a link to it) and a note on what you changed. Please also give a modified version a different name (a request, not a licence condition).

## How to cite

Use GitHub's **Cite this repository** button, or:

> Mukherjee, Rudrabha (2026). *Rudrabha Mukherjee's Organic Visibility Audit*, version 1.11.12. Code: Apache-2.0. Documents: CC BY 4.0.

## Disclaimer

No ranking guarantee. Not made, approved or endorsed by Google, Microsoft, YouTube, OpenAI, Anthropic or any other company named here. Their names describe compatibility and sources only. See [DISCLAIMER](shared/policies/DISCLAIMER.md).

---

<p align="center">Conceived, designed and owned by <b>Rudrabha Mukherjee</b>, and built with modern software tools and technologies.<br>Every claim is checked against the code, and every release is tested automatically and can be independently verified.</p>
