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

[Home](../README.md) · [All docs](README.md) · [Getting started](getting-started.md) · [Install](install.md) · **Run an audit** · [How it works](architecture.md) · [FAQ](faq.md) · [Known limitations](known-limitations.md) · [Roadmap](roadmap.md)

</p>

# Running audits

## Where audits run

Audits run where you are: in your AI tool (Claude, ChatGPT, Gemini and others) or with the scripts on your own computer. This repository's GitHub workflows only test the code and build releases; they do not audit websites.

## YouTube

The YouTube module uses only the official **YouTube Data API v3**, with **your own** key. It never loads YouTube pages; YouTube's Terms forbid scrapers.

1. **Create a key** in your own Google Cloud project:
   - enable **YouTube Data API v3**;
   - create an **API key**;
   - restrict it to that API.
2. **On your computer:** set the environment variable `YOUTUBE_API_KEY`. Never put the key in files, chats or a code repository.
3. **Run:** `python shared/scripts/video_platform_check.py --channel @handle --max-videos 10 --out yt.json`

Rules the module follows:
- statistics are shown exactly as YouTube reports them; no new performance metrics are created (rule checks report only their outcome);
- nothing is stored;
- saved output must be deleted within 30 days.

See [shared/policies/YOUTUBE-API-NOTICE.md](../shared/policies/YOUTUBE-API-NOTICE.md).

## Locally

See [getting started](getting-started.md#3-your-first-audit-with-the-scripts).
