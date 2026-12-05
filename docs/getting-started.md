<!-- SPDX-FileCopyrightText: 2026 Rudrabha Mukherjee -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->
<p align="center">
  <a href="../README.md" title="Back to the front page">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="../assets/docs-header-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="../assets/docs-header-light.svg">
      <img alt="Organic Visibility Audit: documentation" src="../assets/docs-header-light.svg" width="1200">
    </picture>
  </a>
</p>

<p align="center">

[Home](../README.md) · [All docs](README.md) · **Getting started** · [Install](install.md) · [Run an audit](running-audits.md) · [How it works](architecture.md) · [FAQ](faq.md) · [Known limitations](known-limitations.md) · [Roadmap](roadmap.md)

</p>

# Getting started

This page takes you from nothing to your first audit in about 10 minutes.

<p align="center">
  <a href="../README.md#start-in-three-steps" title="Start in three steps">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="../assets/steps-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="../assets/steps-light.svg">
      <img alt="Start in three steps: give your AI tool the link, it installs and checks itself, ask for an audit" src="../assets/steps-light.svg" width="1200">
    </picture>
  </a>
</p>

**Fastest way:** let your AI tool install the skill from the repository link. The prompts for each tool are in [Start in three steps](../README.md#start-in-three-steps).

## 1. Choose how you want to use it

| You want to... | Use |
|---|---|
| Ask an AI assistant to audit a site in a chat | The **skill** for Claude, ChatGPT or Gemini ([install](install.md)) |
| Start audits from GitHub with a button | The **audit workflow** in this repository ([running audits](running-audits.md)) |
| Run the checks yourself on your computer | The **scripts** in `shared/scripts/` (below) |

## 2. Your first audit in a chat

1. Install the skill for your assistant ([install guide](install.md)).
2. Ask: *"Audit the organic visibility of https://example.org"*.
3. The assistant:
   - runs the zero-token scanner;
   - checks the official guidance live, with dates;
   - reviews the content;
   - gives every one of the 433 factors a status (labelled), and reports separately how many are verified with evidence. Typically the scanner labels 60 to 64 with zero AI tokens; the rest come from AI review, owner data, or are marked not verifiable;
   - writes a report: summary, Critical and High findings, root causes, myths checked, blind spots, sources.
4. For a YouTube channel, ask: *"Audit the YouTube channel @handle"*. You will need your own free YouTube Data API key ([how](running-audits.md#youtube)).

## 3. Your first audit with the scripts

You need Python 3.8 or newer. Nothing else.

```bash
# Website evidence (zero AI tokens)
python shared/scripts/seo_scan.py --url https://example.org --crawl 10 --out scan.json

# Which factors can run with your tools, cheapest first
python shared/scripts/coverage_check.py plan --have network,search --out plan.json

# Prove coverage and list blind spots
python shared/scripts/coverage_check.py verify --scan scan.json --out coverage.json
```

No internet? Save the page as HTML and run:

```bash
python shared/scripts/seo_scan.py --html saved-page.html --base-url https://example.org/page --out scan.json
```

## 4. Read the results

- `scan.json`: one result per checked factor (PASS, WARN, FAIL, INFO or NOT-VERIFIABLE), with the evidence.
- `coverage.json`: how many of the 433 factors have a status (labelled), how many are verified with cited, dated evidence (the form is checked, not the content), and the exact steps to cover the rest. Read the verified number first.
- The full method behind every step: [shared/references/methodology.md](../shared/references/methodology.md).

## 5. Next steps

- [Run audits](running-audits.md) in your AI tool or on your computer, and set up the YouTube module.
- [How it works](architecture.md).
- [FAQ](faq.md).
