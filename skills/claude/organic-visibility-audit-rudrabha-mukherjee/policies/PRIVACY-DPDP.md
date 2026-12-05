<!-- SPDX-FileCopyrightText: 2026 Rudrabha Mukherjee -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->
# Privacy and data protection policy (DPDP Act 2023 and DPDP Rules 2025)

Version 1.3.0. Last reviewed 2 December 2026 (IST).

## 1. Goal: process as little personal data as possible

The best protection is to not process personal data at all. The skill is designed for that.

An SEO audit needs facts about **web pages** (titles, headings, links, status codes, markup). It does not need facts about **people**. So the skill:

- collects no personal data on purpose;
- masks e-mail addresses, phone numbers and ID-like numbers it meets by chance, before anything is written;
- stores only short, masked extracts needed as evidence (for example the title, the meta description and up to 5 headings), never the full page text, cookies or form data;
- does not log in, submit forms or track anyone;
- keeps no data after the audit, except the files the operator chooses to keep (see section 4).

**What masking does not cover.** Masking is pattern-based. Page titles, author names, channel names and handles of individual creators are not masked. So outputs can still contain some personal data, usually public data.

**Honest limit.** No tool can promise "100% compliance" in every situation. Compliance also depends on how the operator uses the tool. Following this policy keeps processing of personal data to a minimum. Note that fetching a page that contains personal data and then masking it is still processing in the ordinary sense. Whether the DPDP Act applies to a particular use is a legal question: get legal advice before relying on any conclusion.

## 2. The law in brief (check the current official text before relying on it)

- **Digital Personal Data Protection Act, 2023** ("the Act"): applies to digital personal data processed in India, and to processing outside India linked to offering goods or services in India.
- **Exclusion for public data:** section 3(c)(ii) excludes personal data that the person has made publicly available, or that someone is legally obliged to publish. This may cover names on public web pages, but **do not rely on it as a licence to collect**. This skill avoids collection instead.
- **DPDP Rules, 2025** (G.S.R. 846(E)). Secondary sources give the notification date as 13 November 2025. The Press Information Bureau says the Rules were notified on 14 November 2025. The exact Gazette publication date was not confirmed here: check the e-Gazette before relying on a date. The Rules start in phases, counted from the date of publication in the Official Gazette:
  - **On publication:** Rules 1, 2 and 17 to 21 (including the Data Protection Board).
  - **One year after publication** (13 or 14 November 2026): Rule 4 (consent managers).
  - **Eighteen months after publication** (13 or 14 May 2027): Rules 3, 5 to 16, 22 and 23 (notice, security safeguards, breach reporting, retention and erasure, children's data, Significant Data Fiduciary duties and others).
- **Penalties** under the Act's Schedule are high (up to INR 250 crore for failing to take reasonable security safeguards).
- **Sources** (read 2 December 2026): PIB backgrounder on the DPDP Rules, https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc20251117695301.pdf ; PwC India news alert, https://www.pwc.in/research-insights/news_alert/regulatory-insights/meity-notifies-digital-personal-data-protection-rules-2025.html (secondary). The MeitY data-protection page (https://www.meity.gov.in/data-protection-framework) refused automated access that day.

## 3. Rules for operators and the AI model

| Situation | Rule |
|---|---|
| Audited page shows names, e-mails or phone numbers | Do not copy them into notes or reports. Refer to them by type ("a staff e-mail address is shown in the footer"). The scanner masks e-mails and phone numbers automatically, but not names. |
| Screenshots | Blur or crop out personal data before saving or sharing. |
| Owner shares analytics or Search Console data | Accept aggregated reports only (pages, queries, counts). Refuse user-level exports. |
| Owner shares server logs | Ask them to remove or truncate IP addresses and user identifiers first, or to run the analysis locally and share only counts. |
| Personal data arrives anyway | Use it only for the audit, do not share it, delete it when the audit ends, and note this in the audit log. |
| Children's data or sensitive data | Never collect it. Stop and tell the owner if found exposed (it may be a site security issue, F400). |
| Auditing a site's own privacy notice | Out of scope for SEO. If asked, give only general observations and recommend a legal review. |

## 4. Data held by the skill

| Item | Personal data? | Kept for |
|---|---|---|
| `scan.json` (scanner output) | Minimal: may include public page titles or author names; contact details masked | The audit only; the operator decides whether to keep it |
| `findings.json`, `coverage.json` | Minimal: may quote public page titles; contact details masked | Same |
| Audit report | Minimal, if section 3 is followed | As long as the operator needs it |
| `yt.json` (YouTube module output) | Minimal: public channel and video facts, which can include a creator's name or handle; contact details masked | **At most 30 days**, then delete or refresh (YouTube API rules; see `YOUTUBE-API-NOTICE.md`) |
| `sources-baseline.json`, source-watch output | No (official page addresses, status codes, titles) | Until the next version |
| `local/` folder in an installed copy (freshness state, pending changes, local update notes, core-file fingerprints) | No personal data on purpose, but it records the dates and times of your freshness checks, so it shows when you used the skill | Until you delete it. Nothing deletes it automatically. Delete the whole `local/` folder whenever you like; the skill creates a new one on next use. Keep it private. |
| This project's GitHub workflows | No: they only test the code and build releases; they never audit a website | Not applicable |
| The YouTube API key | Not personal data, but a secret | Never stored by the skill; read from the environment for each run |

## 4A. What the skill never does, and who it contacts

- Never collects names, e-mail addresses, phone numbers or ID numbers on purpose, and masks e-mail addresses, phone numbers and ID-like numbers when met by chance.
- Never stores full page text, cookies, form data or screenshots; only short, masked evidence extracts.
- Never logs in, submits forms, runs page JavaScript or bypasses a CAPTCHA, paywall or bot protection.
- Never uses analytics, tracking or advertising.
- Never sells, shares or reuses audit data for another purpose.
- Never keeps YouTube data itself and never creates new performance metrics from it. A report file you save stays until you delete it: deleting or refreshing it within 30 days is the operator's duty (YouTube API rules), not something the skill does for you. Masking is pattern-based, so names and other personal data can remain in saved output.

**Who receives network requests or data.** The scripts make requests to these places only:

| Recipient | When | What they can see |
|---|---|---|
| The website you audit | Every live audit | Your network (IP) address, the pages requested, and the user agent `organic-visibility-audit-rudrabha-mukherjee/...`, which names this tool. |
| Official documentation pages from `references/sources.csv` (search engines, AI platforms, standards bodies) | Only when the freshness check runs. The skill asks you first; you can say no. | Your IP address, the user agent, and the fact that this tool checked their page. A small batch of pages per run. |
| Google (YouTube Data API) | Only when you use the YouTube module with your own key | The channels or videos you look up, linked to your own Google Cloud project. |
| GitHub | Only when the owner runs the workflows in his repository | Job summary, logs and result files (section 4). |

Two more points:
- **No proxy.** For safety, the scripts do not use system proxy settings. If you normally reach the internet through a proxy or VPN set as a system proxy, these requests go directly from your own network address.
- **Your AI platform.** The skill runs inside your AI system (Claude, ChatGPT, Gemini or another). That platform receives what the AI reads: scanner output, page extracts, findings and notes. Its own data rules apply. The AI platform's own tools (for example web search or a browser) may also contact other sites; that is outside the scripts' control.

## 5. Rights of people (data principals)

If a person asks what the skill holds about them: usually nothing, because it keeps no personal data on purpose. Check the saved outputs listed in section 4. If something was kept, delete it and confirm in writing.

## 6. Contact

Questions about this policy: Rudrabha Mukherjee, through the contact page https://rudrabha.com/contact/. The author does not receive or hold any data from installed copies.

## 7. Review

Review this policy when the Rules' later phases start (November 2026 and May 2027) and at every major version.
