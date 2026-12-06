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

[Home](../README.md) · [All docs](README.md) · [Getting started](getting-started.md) · [Install](install.md) · [Run an audit](running-audits.md) · [How it works](architecture.md) · **FAQ** · [Known limitations](known-limitations.md) · [Roadmap](roadmap.md)

</p>

# Frequently asked questions

**Does it guarantee better rankings?**
No. Search engines and AI platforms decide rankings themselves. The skill finds problems and opportunities, with evidence, confidence and severity.

**Why no ranking "score" or factor weights?**
No search engine publishes weights. A made-up percentage would be false precision. For YouTube, the platform's Developer Policies also forbid creating new or derived metrics from YouTube data.

**What do SEO, AEO and GEO mean here?**
- **SEO:** visibility in web search results.
- **AEO:** visibility in direct answers.
- **GEO:** visibility in AI-generated answers, such as AI Overviews, ChatGPT search and Copilot.

The skill covers all three for websites. Note that these are industry terms, not official search-engine terms.

**Does it cover Instagram, X or LinkedIn?**
Not yet. This version covers websites and YouTube. The other platforms are reported as out of scope and are on the [roadmap](roadmap.md).

**Will it use my GitHub Actions minutes?**
No. The skill runs in your AI tool or on your computer, not on GitHub. This repository's own workflows (tests and releases) run on GitHub's standard runners, which are free for public repositories.

**Does it collect personal data?**
Not on purpose. The scanner masks email addresses, phone numbers and ID-like numbers, and stores no page text. Public names, page titles and channel handles are not masked, so outputs can contain a little public personal data. See [PRIVACY-DPDP.md](../shared/policies/PRIVACY-DPDP.md).

**Can I use it commercially?**
Yes, under the licences: Apache-2.0 for code and CC BY 4.0 for documents. If you share copies or adaptations of the skill, keep the attribution notices from the NOTICE file and mark your changes. The credit line in audit reports is the author's request, not a licence condition.

**How current is the guidance?**
The catalogue reflects official sources as of 1 December 2026. The method requires checking the live official pages for the guidance an audit relies on, and writing down the dates. If you agree, the skill can also check whether pages in its source list changed (a freshness check).

**Something is wrong. Where do I report it?**
The project takes no reports, requests or questions: it is provided as is. Use the latest release and check the download first. Security is maintained by automatic checks on every release (see [SECURITY.md](../SECURITY.md)).

## Does the installed skill need this repository or the author?

No. After installation it runs only on your own AI system and computer, at your own cost. It never contacts the author or this repository. It does not update itself. If you agree, it checks whether its official sources changed, and your AI may propose local notes, which are saved in its own `local/` folder only after you confirm them. Because it never contacts the author, check for newer versions yourself.

## Can a local note make the skill unsafe?

Local notes are locked:
- they are only structured notes in `local/`, taken from pages in the skill's own list that are on official hosts (`references/official-hosts.txt`);
- they are validated, treated as untrusted data, saved only after you confirm them, and can be withdrawn;
- no code is downloaded;
- the safety, privacy and security rules cannot be changed;
- the skill warns if its own core files change.

