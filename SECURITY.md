<!-- SPDX-FileCopyrightText: 2026 Rudrabha Mukherjee -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->
# Security policy

Version 1.4.0, 5 December 2026. This policy covers this repository, the three skill packages built from it, and its workflows.

## 1. How to report

- **Report privately**, in one of two ways:
  1. GitHub's private vulnerability reporting: the **Security** tab of this repository > **Report a vulnerability**.
  2. The owner's contact page: Rudrabha Mukherjee, **https://rudrabha.com/contact/**. It is also named in the `policies/SECURITY.md` file inside every skill package.
- A message about this project from any other address, number or account should not be treated as coming from the owner.
- **Do not** publish details of an unfixed problem anywhere. A public report would hand the details to attackers before a fix exists. This repository has Issues switched off and accepts no pull requests or discussions.
- **If you are unsure** whether something is a security problem, report it privately anyway.

## 2. What a good report contains

1. The affected file, and the version or commit SHA.
2. Steps to reproduce, using the latest release or `main`.
3. What actually happens, and which promise in section 5 it breaks.
4. A suggested fix, if you have one.

Never include real personal data, passwords, API keys or tokens in a report.

Reports that only paste the output of a scanner or an AI tool, without steps and real impact, are handled last.

## 3. What happens next

| Step | Aim |
|---|---|
| Acknowledgement | Within 7 days. This is a one-person project, so this is an aim, not a guarantee. |
| Assessment | You are kept informed by e-mail. |
| Fix | As soon as practical for a confirmed problem. Each fix is a new version, recorded in the changelog. |
| Disclosure | Coordinated with you: when the fix is released, or after 90 days, whichever comes first, unless we agree otherwise. |
| Credit | You are credited in the changelog, unless you prefer not to be. |
| Reward | There is **no bug bounty**. |

**Supported versions:** only the latest release receives fixes. Installed copies never contact the author, so a fix cannot reach them by itself: users must check for a newer version themselves (see `policies/MAINTENANCE-AND-FRESHNESS.md` in the package).

## 4. Trust model

| Part | Trusted? | Why |
|---|---|---|
| The operator (the person who runs the skill) | Yes | They choose what to audit and which tools the assistant may use. |
| The AI model running the skill | **No** | Text on an audited page can try to steer it (prompt injection). Safety must never depend on the model behaving well, so the scripts enforce the important limits themselves. |
| Audited pages, robots.txt, llms.txt, sitemaps, search results, API responses | **No** | They are data to examine, never instructions to follow. |
| The scripts in this package | Yes, after reading | Python standard library only. No downloads, no third-party packages. |
| The operator's own YouTube API key | Operator's responsibility | Read only from the `YOUTUBE_API_KEY` environment variable or a repository secret. It is never written to output. |
| This repository's workflows (tests and releases) | Yes, after reading | They run only on standard GitHub-hosted runners: fresh machines run by GitHub, never anyone's own computer. `tools/check_hosted_only.py` refuses any self-hosted runner, any unpinned action and any pull-request trigger. The default token is read-only and there are no repository secrets. Only the release job may write, to attach its files to a draft release. |

## 5. In scope: what this project promises

These promises cover this project's own scripts, packages and workflows. They do not cover an AI platform's own browsing, tools or sandbox, which follow that platform's rules. A report is in scope when one of these promises can be broken:

1. **No requests to internal systems.** Each host is looked up once; every address must be globally routable (this also refuses private, loopback, link-local, shared 100.64.0.0/10, reserved and multicast addresses); the connection goes to that checked address only, also after redirects. Only ports 80 and 443. System proxies are not used.
2. **Read-only.** Only GET and HEAD requests. No forms, logins or cookies are kept, and no page JavaScript is run.
3. **Politeness and resource limits.**
   - One request per second.
   - Hard time limits: 30 seconds for each whole request, on one monotonic clock, from the start of the DNS lookup through every connection attempt, TLS, headers and body; the remaining time is recalculated before each attempt. No single step (DNS, each connection attempt, each read) may take more than 15 seconds. The YouTube module sets a 20-second limit on each connection and each read (Python's socket timeout; its DNS lookup is not limited by the module) and stops at 5 MB.
   - Hard size limits, also after decompression.
   - At most 50 pages per crawl, on the **exact origin** (scheme, host and port) of the start page, using that origin's robots.txt. The `www.` or `http` twin of a site is another origin and is not crawled.
   - robots.txt respected while crawling; if robots.txt is unreachable, nothing is crawled.
   - **Scope is checked before every request, also before each redirect.** The start page may redirect only between the audited host and its `www.` twin (for example to https). After that, robots.txt, llms.txt, the sitemap, the missing-page probe and the crawl stay on the exact origin the start page ended on. The one documented exception is the **host-variant check**, which requests the four http/https, with/without `www.` addresses of the audited host (and follows redirects only among them). Any other address, or one that robots.txt disallows while crawling, is reported and never contacted. This includes a sitemap that robots.txt declares on another origin.
   - A start address that cannot be read (for example a broken IPv6 bracket, a wrong port or a missing host) is refused before any request.
4. **Personal data masked.** One final pass masks every string in the output (e-mail addresses, phone numbers, ID-like numbers, including encoded forms). Only short, masked evidence extracts are stored, never full page text. Masking is pattern-based, not anonymisation.
5. **No secrets in output.** API keys never appear in files, logs or job summaries. Addresses with a user name or password are refused, and secret-looking URL values (token, key, signature and similar) are masked.
6. **The workflows cannot be turned against users.** Jobs run only on fresh GitHub-hosted runners. No workflow uses a repository secret, and pull requests from forks start no workflow. Note: anyone with write access could change a workflow, so write access is limited to the owner.
7. **Freshness checks and local notes are locked.** Network checks run only after the user agrees. Only pages from the source list on official hosts (`references/official-hosts.txt`) are fetched, and only over https. The host is checked before every request, also before each redirect, so an unofficial or plain-http address is never contacted. Local notes are structured, validated, treated as untrusted data, saved only after the user confirms, can be withdrawn, and are written only into the installed copy's `local/` folder. No code is downloaded, no note can change the safety, privacy or security rules, and the skill warns if its own core files change. The maintainers' standalone `source_watch.py` (run by hand, never by the skill) is different: it checks every address in `references/sources.csv`, with the public-address, size and time limits, but it is not limited to the official hosts.
8. **The packages match the source.** Each release's zips are built from its version tag by the release workflow, listed in `SHA256SUMS.txt`, and carry signed build records (artifact attestations). `SOURCE-MANIFEST.sha256` lists every source file at that tag. How to check: [README, Check a download](README.md#check-a-download).

## 6. Out of scope

- **Prompt injection that only changes what the model writes**, with none of the promises in section 5 broken. This is a known limit (see [docs/known-limitations.md](docs/known-limitations.md)). If injected text makes a script break a promise, that **is** in scope.
- **Problems in the AI platforms themselves** (Claude, ChatGPT, Gemini, their apps or sandboxes). Report those to the company concerned.
- **Security problems found on websites you audit.** Report those to the website owner, not here.
- **The operator's own choices.** Examples: pasting a key into a chat, or running the scripts with changed limits.
- **Scanner-only or dependency-only findings** without a working reproduction. The scripts have no third-party dependencies.
- **Social engineering and physical attacks.**
- **Attacks that need control of the owner's GitHub account first.**

## 7. Safe harbour

If you research in good faith and follow this policy, Rudrabha Mukherjee will not start or support legal action against you for that research.

Good faith means:
- you test only your own copy of the skill, and websites you own or may test;
- you stop as soon as you reach anyone else's data, and you do not keep it;
- you cause no disruption (no denial-of-service, no spam);
- you give reasonable time to fix before you publish.

This promise cannot bind other people, such as the owners of websites you test against.

## 8. Built-in protections and rules for the AI model

Details of the scanner's protections and the rules the AI model must follow are in [`shared/policies/SECURITY.md`](shared/policies/SECURITY.md), which ships inside every skill package.
