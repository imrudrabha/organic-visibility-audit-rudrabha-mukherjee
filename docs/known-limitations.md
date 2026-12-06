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

[Home](../README.md) · [All docs](README.md) · [Getting started](getting-started.md) · [Install](install.md) · [Run an audit](running-audits.md) · [How it works](architecture.md) · [FAQ](faq.md) · **Known limitations** · [Roadmap](roadmap.md)

</p>

# Known limitations

This page says what the skill **cannot** do or promise. The audit-time list of blind spots, with how to resolve each one, is in [`shared/references/blind-spots.md`](../shared/references/blind-spots.md).

## What an audit can and cannot prove

| Limit | What it means | What the skill does about it |
|---|---|---|
| Scripts check only part of the catalogue | The scanner can give a status to at most 82 website factor IDs (60 to 64 in live runs on 1 Dec 2026). 152 catalogue rows have a `SCRIPT-*` check method, but only 75 of those are implemented in the scanner so far; the check method shows the intended method, not proof that a script exists. The rest need the AI model's review, a browser, live search or the site owner's data. | `coverage_check.py verify` reports factors **labelled** (has a status) and **verified** (PASS, WARN or FAIL with evidence) separately, and lists every open factor. A status alone is not proof that a factor was checked. |
| No ranking promise | No official source publishes ranking weights. | The skill uses severity and confidence, never scores or guarantees. |
| Pages that need JavaScript | The scanner does not run page JavaScript (by design, for safety). | RENDER factors need a browser tool. Without one they are marked Not verifiable, with the resolver. |
| Install tested in only some apps | Package 1.11.3 was installed by link and used in Codex and Claude Code on 5 December 2026; in Antigravity the 1.11.3 install stopped at the signed-build-record check (`gh` could not run); package 1.11.4 then installed there (checksum-only) and ran a full audit. Package 1.11.4 also installed by link in Grok Build with every check passed, including the signed build record. Package 1.11.5 installed by link in Hermes Agent (6 December 2026) with every check passed and ran an audit. Package 1.11.6 was installed from the verified release zips in Claude Code, Codex and Hermes Agent folders (6 December 2026); update and rollback between 1.11.5 and 1.11.6 passed for all three packages, and Hermes Agent ran a full 1.11.6 audit. Chat apps cannot install from a link. No 1.11.x package has been uploaded to a hosted chat app yet. On 4 December 2026 package 1.10.8 was installed and used in the Claude app (zip upload). ChatGPT refused 1.10.8 (invalid YAML header); 1.10.9 fixed the header, but a new ChatGPT install has not been recorded yet. No install has been tested in the Gemini app yet. | Treat ChatGPT and the Gemini app as untested until an install by zip upload is tried and recorded. |
| Gemini app has no internet for scripts | Inside the Gemini app, the scripts cannot fetch pages. | The skill asks for a saved copy of the page and runs `--html`. HTTP status, robots.txt and sitemap checks then need the CLI. |
| Official guidance changes | Search engines change their documentation often. | `source_watch.py` (and, in an installed copy, the optional freshness check) flag pages that broke, moved, changed title or changed their visible text (a text fingerprint). A text change can be cosmetic, so it means "re-read", not "the rule changed". This repository has no scheduled source watch; run `source_watch.py` yourself when you want a check. |
| YouTube | Only public data through the official API, and only with the operator's own key. No Studio analytics, no derived metrics. | The owner's Studio factors are listed for the owner to check. |
| Other platforms | Instagram, X, LinkedIn, Pinterest and app stores are not covered. | Reported as out of scope, never guessed. |

## Security limits

| Limit | What it means | What protects you |
|---|---|---|
| **Prompt injection** | An audited page can contain text aimed at the AI model. A model may still be influenced in how it writes the report. | The scripts, not the model, enforce the important limits: no internal addresses, read-only requests, masking and politeness limits. The model is told to report such text as finding F398. Read reports critically. |
| **The AI platform** | The skill runs inside Claude, ChatGPT or Gemini, with their own sandboxes and data rules. | Those are outside this project. Check each platform's own data settings. |
| **A signed build is not a safety proof** | Each release zip carries a signed build record (artifact attestation) and a SHA-256 line. They prove which workflow built the file from which tag, not that its content is safe or right for you. A modified copy can carry the same name. | Check a download before you unpack it ([README, Check a download](../README.md#check-a-download)). Read what a script does before you run it. The NOTICE asks that modified versions use a different name (a request, not a licence condition). |
| **No update channel for installed copies** | Installed copies never contact the author, so a security fix cannot reach them. | Users must check for a newer version themselves (see `MAINTENANCE-AND-FRESHNESS.md`). |

## Repository controls

| Limit | What it means |
|---|---|
| **Workflows run on GitHub's own runners only** | Tests and releases run on fresh, standard GitHub-hosted runners, never on anyone's own computer. `tools/check_hosted_only.py` refuses a self-hosted runner, an unpinned action, a pull-request trigger and a wide default token. |
| **Write access is the real boundary** | Anyone with write access could change a workflow. Write access is limited to the owner. |
| **One maintainer** | Changes reach the default branch through the owner's own pull request, with the test workflow required to pass. There is no second human reviewer. |
| **Older development history is not public** | This repository starts from a fresh first commit. Development history before the first public edition is kept privately; the changelog summarises the user-facing changes. |

## Network and data limits

| Limit | What it means |
|---|---|
| **GET is not always harmless** | Read-only requests can still trigger actions on badly built sites (for example a link that deletes something). The scanner follows only links found on the site, never forms, but audit only sites you own or may audit. |
| **Masking is pattern-based** | It catches e-mail addresses, phone numbers, Indian ID-like numbers and secret-looking URL values, including encoded forms. It is not anonymisation: unusual personal data can still pass. |
| **Audited sites see the request** | They see the auditor's network address and the user agent `organic-visibility-audit-rudrabha-mukherjee/...`. The tool does not hide who is auditing. System proxies are not used, so requests leave directly from your own network address. The same applies to official sites during an optional freshness check. |

## Honest wording

The skill can reduce mistakes and missed checks. It cannot replace the judgement of a qualified person, and it cannot guarantee legal compliance (for example under the DPDP Act) in every situation. See [`shared/policies/DISCLAIMER.md`](../shared/policies/DISCLAIMER.md).
