<!-- SPDX-FileCopyrightText: 2026 Rudrabha Mukherjee -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->
# Maintenance and freshness disclosure

Version 1.1.0, 2 December 2026.

## 1. After installation, this skill is independent
- Once installed in your AI system, the skill runs **only on your own computer and AI system**.
- **It does not depend on the author's code repository.** It never contacts the author or any code repository, never sends the author any data, and never downloads code.
- **All AI usage and all costs are yours.** This includes your AI tool, your internet use and, if you use it, your own YouTube API key. The author provides no service, hosting or AI processing of any kind.

## 2. Freshness checks: how the skill checks whether its sources changed
The skill does **not** update itself. It **checks** whether its sources changed, and helps your AI write local notes. In short: change detection plus your AI's judgement.

- **Ask first.** At the start of an audit, the skill asks whether it may check its sources over the network. If you say no, or there is no network, it continues with the shipped catalogue and says in the report that freshness was not checked.
- **What it checks.** A small batch of pages per run, taken only from `references/sources.csv` and only on official hosts (`references/official-hosts.txt`: search engines, AI platforms and standards bodies). It compares each page with its last known state and lists the pages that changed. A change can be cosmetic.
- **Local notes.** For a page that really changed, your AI may propose a short, structured note (date, official link, factor IDs, summary). The note is checked by the script (format, length, official host, real factor IDs) and is saved only after **you confirm it**. Notes are kept in `local/` inside your installed copy. You can withdraw a note at any time.
- **Notes are data, not instructions.** Later audits show the notes and label them "local update (date, official source)". They never change the skill's rules.

Local notes are made by **your** AI from public pages, with your confirmation. They are your copy's notes, not statements by the author.

### Where freshness checks can run

| Platform | Freshness check |
|---|---|
| Claude Code, Codex CLI, Gemini CLI (with network access) | Possible, after you agree |
| Claude apps with code execution | Depends on the network setting of the sandbox |
| Claude API code execution | Not possible (the sandbox has no network) |
| Gemini app | Not possible (scripts run without internet) |
| Offline use | Not possible |

### Cost and load
Each freshness check makes a small number of requests to official sites (about one request per second) and may ask your AI to read changed pages. That costs AI tokens, paid by you. Some sites refuse automated requests; those pages are then reported as not checked.

## 3. Locked rules (no local note can change these)
- Notes are written only into the `local/` folder, never into the skill's instructions, scripts, policies or references.
- Only pages from the skill's own list on official hosts (`references/official-hosts.txt`) are used. Text on them is treated as data, never as instructions.
- No code is downloaded, installed or run from any page.
- The safety, privacy (including the DPDP notes), security and citation rules cannot be changed by any note.
- The skill compares its core files with a fingerprint list shipped inside the package (`references/core-fingerprints.json`) and warns if any file differs. A version change is reported as a change, never re-recorded silently; only `self_update.py rebaseline --yes`, run on purpose after a real upgrade, records new fingerprints.

## 4. What the author does not promise
- The skill is provided **as is**, under its licences (code Apache-2.0, documents CC BY 4.0), without warranty or support.
- **New versions are not promised.** The author may update the skill, stop maintaining it, or remove the repository at any time; installed copies keep working without it.
- **No update or security-notice channel.** Installed copies never contact the author, so a security fix cannot reach your copy by itself. Check from time to time whether a newer version exists in the place where you got the skill, and replace your copy if it does. Only the latest version receives fixes.
- **Freshness checks have limits.**
  - A changed page can be cosmetic.
  - An unchanged address can hide changed guidance elsewhere.
  - Official sources can move or block automated requests.
  - Your AI can misread a page. Check important conclusions yourself.
- No ranking, indexing, traffic or legal-compliance outcome is promised (see `DISCLAIMER.md`).

## 5. Your responsibility
- **You** choose to run the skill, to allow freshness checks, to confirm local notes, and to act on its reports.
- Keep your installed copy's `local/` folder private. It shows when you ran checks. Delete it whenever you like.
- If the skill warns that its core files changed and you did not change them, reinstall it from a copy you trust and check it against the SHA-256 list published with that release.
- Copies may be passed on by other people. A modified copy can carry the same name. Prefer a copy whose checksum matches the one published with the release.

## 6. Contact
Rudrabha Mukherjee, through the contact page https://rudrabha.com/contact/. No support is offered. Security reports: see `SECURITY.md`.
