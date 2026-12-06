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

[Home](../README.md) · [All docs](README.md) · [Getting started](getting-started.md) · [Install](install.md) · [Run an audit](running-audits.md) · **How it works** · [FAQ](faq.md) · [Known limitations](known-limitations.md) · [Roadmap](roadmap.md)

</p>

# How it works

## One core, three skills

<p align="center">
  <a href="../tools/build_packages.py" title="The builder script">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="../assets/packages-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="../assets/packages-light.svg">
      <img alt="One core, three skills: the shared folder goes through the builder into the Claude, ChatGPT and Gemini skill folders, then into three zips with checksum lists" src="../assets/packages-light.svg" width="1000">
    </picture>
  </a>
</p>

The same in plain text:

```
shared/  ──>  tools/build_packages.py  ──>  skills/claude/   (SKILL.md + core)
              + tools/SKILL.template.md      skills/chatgpt/  (SKILL.md + core + agents/openai.yaml)
                                             skills/gemini/   (SKILL.md + core)   ──> dist/*.zip
                                             skills/gemini-app/ (SKILL.md + reduced core)
```

Since 1.11.11 there is a fourth package, the Gemini app edition. It is built from the same core but leaves out the scripts, the JSON files and the policies other than NOTICE.md, because the Gemini app refused to save them; its zip has `SKILL.md` in the main folder. The picture above shows the first three packages.

- `shared/` is the single source of truth.
- The builder:
  - copies the core into each package;
  - fills in the platform notes;
  - checks each package against the platform's rules (front-matter keys, name format, description length, file types, size);
  - zips the result.

## The audit pipeline

<p align="center">
  <a href="running-audits.md" title="Run an audit">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="../assets/pipeline-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="../assets/pipeline-light.svg">
      <img alt="The audit pipeline: scope, plan, collect with scripts, currency check on official pages, model review, optional checks, coverage proof, then the report" src="../assets/pipeline-light.svg" width="1000">
    </picture>
  </a>
</p>

| Step | What happens | AI tokens |
|---|---|---|
| 0. Scope | Page, site or full. Date in IST, market, tools available | Tiny |
| 1. Plan | `coverage_check.py plan` sorts the factors cheapest first and lists what is blocked | 0 |
| 2. Collect | `seo_scan.py`: HTTP, HTML, robots.txt, sitemaps, host variants, a soft-404 probe and a small crawl | 0 |
| 3. Currency | The official source for each guideline family is opened live and dated. Optional freshness check of the source list, only if the user agrees | Small |
| 4. Model review | Judgement factors are reviewed one category at a time, from short extracts | Main cost |
| 5. Optional | Browser rendering, dated live searches, field data, owner exports | Medium |
| 6. Coverage proof | `coverage_check.py verify`: every factor must have a status; blind spots are listed with resolvers | 0 |
| 7. Report | Root causes, severity and confidence, sources with dates, credit line | Small |

## Catalogues

- `shared/references/parameters.csv`: 433 website factors (17 categories, 22 disciplines) and 41 field checks. Each has a check method, token-cost tier, layer, myth-guard flag, fallback and `source_refs` (the `ref` numbers of linked pages in `sources.csv`; 314 of 474 rows linked, empty where no page could be linked with confidence). The check method is the intended method: 152 rows say `SCRIPT-*`, and the scanner implements 75 of them so far.
- `shared/references/sources.csv`: 311 source records; 307 have addresses, all unique; 4 are retired (their `note` says why). Columns: `ref`, `source`, `url`, `note`, `authority`. Authority classes: `official` (the search engine's, platform's or product owner's own page), `standard` (a standards body or published protocol specification), `research` (academic papers and research reports), `secondary-vendor`, `secondary-press` and `community` (an individual proposal or a project hosted on a shared site). Only `official` and `standard` rows may support a rule. Freshness checks use only pages on the hosts in `shared/references/official-hosts.txt`.
- `shared/references/platforms/youtube-factors.csv`: 66 YouTube factors, each with its official source URL.

## Safety design

- **Scanner:**
  - read-only (GET and HEAD) and polite (1-second delay, hard time and size limits, page limits);
  - refuses private, loopback, link-local and reserved addresses, at every redirect step;
  - respects robots.txt when crawling;
  - masks personal data in all output.
- **YouTube module:**
  - official API only, with your own key from an environment variable;
  - no new performance metrics (only rule outcomes) and no storage.
- **Page content is treated as data.** Hidden instructions found in pages are treated as untrusted data and reported as possible prompt injection. They may still influence how the model writes; the scripts enforce the important limits themselves (see [known limitations](known-limitations.md)).
- **Freshness checks are opt-in.** Network checks of the source list run only after the user agrees. Local notes are structured, validated, treated as untrusted data, saved only after the user confirms, and can be withdrawn.
- **No third-party packages.** Python standard library only.
