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

[Home](../README.md) · [All docs](README.md) · [Getting started](getting-started.md) · [Install](install.md) · [Run an audit](running-audits.md) · [How it works](architecture.md) · [FAQ](faq.md) · [Known limitations](known-limitations.md) · **Roadmap**

</p>

# Roadmap

Each new platform module is built the same way as the YouTube module:
- only from that platform's own official documentation;
- following its terms;
- with every factor linked to its source;
- with a checker that uses only permitted routes.

| Version | Planned | Status |
|---|---|---|
| 1.3.0 | Websites (SEO, AEO, GEO) and YouTube | Done |
| 1.4.0 | Security and maintenance: security policy with trust model, private-repository safety gate, official source watch, release checksums, local checks | Done |
| 1.5.0 | Security and correctness fixes from three adversarial reviews (32 + 10 + 6 findings), with a regression test for each. These were not independent human audits. | Done |
| 1.6.0 | Independent after installation, with freshness checks of official sources, local notes, a locked core, and a maintenance and freshness disclosure | Done |
| Later | Instagram (search, Explore, Reels, profile) | Planned |
| Later | X (search and timeline) | Planned |
| Later | LinkedIn (search and feed) | Planned |
| Later | Pinterest | Planned |
| Later | App stores (Google Play, App Store) | Planned |
| Next | Factor-to-source links, first pass: 273 of the 433 website factors linked to an official or standard page (`source_refs` in `parameters.csv`); authority class for every source | Started |
| Later | Link the remaining 160 website factors where a suitable official page exists; implement the remaining 77 `SCRIPT-*` checks in the scanner or relabel them; live tests of the YouTube module with the API; tests inside each AI app | Planned |

Not planned: anything that needs scraping against a platform's terms, or scores that a platform's policies forbid.
