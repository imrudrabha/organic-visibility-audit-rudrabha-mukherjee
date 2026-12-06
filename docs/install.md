<!-- SPDX-FileCopyrightText: 2026 Rudrabha Mukherjee -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->
<p align="center">
  <a href="../README.md" title="Back to the front page">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="../assets/docs-header-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="../assets/docs-header-light.svg">
      <img alt="Rudrabha Mukherjee's Organic Visibility Audit: documentation. Portrait of Rudrabha Mukherjee." src="../assets/docs-header-light.svg" width="1200">
    </picture>
  </a>
</p>

<p align="center">

[Home](../README.md) · [All docs](README.md) · [Getting started](getting-started.md) · **Install** · [Run an audit](running-audits.md) · [How it works](architecture.md) · [FAQ](faq.md) · [Known limitations](known-limitations.md) · [Roadmap](roadmap.md)

</p>

# Install the skill

**Quickest way:** let your AI tool install it from the repository link: see [INSTALL-WITH-AI.md](../INSTALL-WITH-AI.md). The step-by-step guide is in the [README](../README.md#start-in-three-steps).

The unpacked skills are in `skills/claude/`, `skills/chatgpt/`, `skills/gemini/` and `skills/gemini-app/`. There is also one zip per platform, attached to each release (check it first: [README, Check a download](../README.md#check-a-download)):

| File | Platform |
|---|---|
| `organic-visibility-audit-rudrabha-mukherjee-claude-v1.11.12.zip` | Claude |
| `organic-visibility-audit-rudrabha-mukherjee-chatgpt-v1.11.12.zip` | ChatGPT and Codex (includes `agents/openai.yaml`) |
| `organic-visibility-audit-rudrabha-mukherjee-gemini-v1.11.12.zip` | Gemini CLI and Antigravity |
| `organic-visibility-audit-rudrabha-mukherjee-gemini-app-v1.11.12.zip` | Gemini app (web, Mac, mobile) |

The first three share the same core; only the platform notes in `SKILL.md` differ. The Gemini app edition has `SKILL.md` in the zip's main folder and leaves out the scripts, the JSON files and the policies other than NOTICE.md, because the Gemini app refused to save them (tested 6 December 2026); its `policies/GEMINI-APP-EDITION.md` says where to read them.

Platform facts below were checked on official pages on 1 December 2026; the Gemini app's `@`, Antigravity, Grok Build and Perplexity Computer on 3 December 2026; the Gemini app's upload steps on 6 December 2026. They change often, so check the platform's own help pages if something differs.

**Tested status (6 December 2026, package version 1.11.12):** package 1.11.12 changes only wording (the scripts are no longer called "zero-token": they call no AI model, but an audit still uses AI tokens). The app tests were run with 1.11.11, whose instructions differ only in that wording: package 1.11.11 adds a fourth zip, the **Gemini app edition** (`-gemini-app-`), and a silent walkthrough picture; the other three packages and the skill instructions are the same as 1.11.10 apart from the version number and the ChatGPT and Gemini platform notes. On 6 December 2026, from the verified 1.11.10 release zips: the **ChatGPT** zip uploaded unchanged in the ChatGPT web app on a personal paid account (Customize > Skills > Add > Upload from your computer) and answered a test question with the right version and first steps; in the **Gemini app** (web) a reduced package with the same files as the new Gemini app edition saved and answered the same test question, and the 1.11.11 Gemini app zip itself saved and reported its version and edition correctly. Gemini's answers varied: in 2 of 4 test chats it said it could not open the skill; asking again in a new chat worked. The Gemini app refused to save the full package: tests showed that the scripts, the JSON files and the long licence and policy texts each made the save fail, so the Gemini app edition leaves them out and points to them. Earlier that day the author installed package 1.11.7 from the verified release zips into the Claude Code, Codex (`.agents`), Hermes Agent, Antigravity and GitHub Copilot (`~/.copilot/skills`) skill folders; the built-in status check passed in each. Update and rollback between 1.11.5 and 1.11.6 passed for the Claude, ChatGPT and Gemini packages, and Hermes Agent ran a full audit with 1.11.6 by itself in 9 minutes 13 seconds. On 5 December 2026 the owner installed the skill from the one-line link and ran full audits: package **1.11.3** in **Codex** and **Claude Code**, and package **1.11.4** in **Antigravity** (a checksum-only install, because `gh` could not run there) and in **Grok Build** (every check passed, including the signed build record). On 6 December 2026 package **1.11.5** installed from the link in **Hermes Agent** with every check passed and ran an audit. The **Microsoft Copilot** app on a free personal plan has no skill upload (Microsoft 365 Copilot Chat skills need Microsoft Copilot Premium). The GitHub Copilot copy is installed but not yet run, because the Copilot CLI is not installed. No 1.11.x package has been uploaded to the Claude app yet; the last was **1.10.8** (4 December 2026). The fingerprint check that runs after an install shows only that the files are unchanged; it is not an app test. Details: [known limitations](known-limitations.md).

## Claude

- **Claude apps** (claude.ai, desktop, mobile):
  1. Open **Customize > Skills** and upload the Claude zip.
  2. Code execution must be on.
  3. Skills are available on the Free, Pro, Max, Ultra, Team and Enterprise plans.
- **Claude Code** (also the **Code** tab of the Claude desktop app, which uses the same folders): unzip into `~/.claude/skills/` (personal) or `.claude/skills/` (one project).
- **Claude API:** upload through the Skills API and use the code execution tool. Its sandbox has no network, so give the scanner saved HTML (`--html`).

## ChatGPT and Codex

- **ChatGPT:** Business, Enterprise, Healthcare and Edu workspaces where skills are enabled.
  1. Click the **Customize** icon in the left bar, open **Skills**, then **Add > Upload from your computer**, and choose the ChatGPT zip (ChatGPT web, checked 6 December 2026).
  2. Invoke it with `@organic-visibility-audit-rudrabha-mukherjee`.
- **Codex CLI or IDE:**
  1. Unzip into `.agents/skills/` (repository) or `~/.agents/skills/` (personal).
  2. Invoke it with `$organic-visibility-audit-rudrabha-mukherjee`, or pick it from `/skills`.
- **Codex app** (the ChatGPT desktop app): **Customize > Skills > Add** starts a "Skill Creator" chat and has no upload (checked 6 December 2026). The app reads the same `~/.agents/skills/` folder: unzip there, or paste the install request from the README into a Codex chat.

## Gemini

- **Gemini app** (Google lists web, Mac and mobile; upload is not offered in the mobile app; personal accounts, 18+):
  1. Download the `-gemini-app-` zip and check it ([Check a download](../README.md#check-a-download)). The full `-gemini-` zip is refused by the app.
  2. In the left bar click **More > Customise** (Customize in US English), open the **Skills** tab, click **Create**, then **Upload** (Gemini web, checked 6 December 2026).
  3. Choose the zip, or unzip it first and choose the folder `organic-visibility-audit-rudrabha-mukherjee` (the folder that holds `SKILL.md`). Google's help page accepts a `SKILL.md` file, a folder or a zip (checked 6 December 2026). The Gemini app on Windows offered only "files or a folder" on 5 December 2026: there, upload the unzipped folder.
  4. Wait until every file has loaded. Then click **Create** at the top to save. Leaving the page, or the back arrow, throws the upload away ("Leave without saving?").
  5. Check that the skill now appears under **Installed** on the Skills page.
  6. Invoke it with `@` and the skill name.
  7. This edition has **no scripts**: paste or upload the page source and response headers, and the skill reports those checks as labelled, not auto-checked. For the scripts, use Gemini CLI or Antigravity.
- **Gemini CLI:** unzip into `.gemini/skills/` or `.agents/skills/` (workspace), or `~/.gemini/skills/` (user). Approve activation when asked. Google says Gemini CLI is being replaced by Antigravity; for unpaid and Google One users it was replaced by Antigravity CLI on 18 June 2026 (geminicli.com, read 6 December 2026). Antigravity CLI also reads `~/.gemini/skills/`.
- **Antigravity** (app, CLI and IDE): unzip into `.agents/skills/` (one workspace) or `~/.gemini/config/skills/` (all workspaces); not `.gemini/skills/`. Re-checked on Google's Antigravity skills page on 5 December 2026. Tried by the author with 1.11.3 on 5 December 2026: the install by link stopped at the signed-build-record check because `gh` could not log in from Antigravity; from 1.11.4 that case gives a checksum-only install with a clear note; 1.11.4 then installed and ran a full audit there (5 December 2026).

## Other tools that read the same format

These tools load the open Agent Skills format (`SKILL.md`) according to their own help pages. The author has **not tested** the skill in them.

- **Hermes Agent** (Nous Research): Hermes keeps skills in its own folder, by category: `~/.hermes/skills/<category>/<name>/` (checked on the Hermes skills page on 6 December 2026; on Windows its home can be `%LOCALAPPDATA%\hermes`). Unzip the ChatGPT zip into `skills/research/`, or paste the one-line install message. A project folder `.hermes/skills/` is read only after `hermes skills trust`. Each skill becomes a slash command: `/organic-visibility-audit-rudrabha-mukherjee`. Tried by the author with 1.11.5 on 6 December 2026: installed from the link with every check passed, and ran an audit (about 11 minutes with Hermes's free model, which hit its rate limit).
- **Grok Build** (the new name of Cursor since 30 November 2026): unzip the ChatGPT zip into `.agents/skills/` (one project) or `~/.agents/skills/` (personal). Invoke it by typing `/` in Agent chat.
- **Perplexity Computer:**
  1. Perplexity needs `SKILL.md` at the top level of the zip. The zips here hold one folder, so unzip one, open the folder and zip its contents again.
  2. Open **Plugins**, select **Add custom**, then **Upload plugin or skill**.
  3. Perplexity's limits are 100 files and 20 MB; the skill is well inside both.

## Freshness checks by platform

The optional freshness check (it asks before using the network) can run in Claude Code, Codex CLI and Gemini CLI when they have network access. It cannot run in the Gemini app, in the Claude API sandbox or offline; the skill then says that freshness was not checked. See `policies/MAINTENANCE-AND-FRESHNESS.md`.

## Check it works

Ask the assistant: *"Which skill audits organic visibility, and what is its version?"* It should name **organic-visibility-audit-rudrabha-mukherjee**, version **1.11.12**.

## Build the zips yourself

```bash
python tools/build_packages.py
```

This rebuilds all three packages from `shared/` and `tools/SKILL.template.md`, checks them against each platform's rules, and writes them to `skills/` (folders) and `dist/` (zips, not kept in the repository; the release workflow builds the released ones).
