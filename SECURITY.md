<!-- SPDX-FileCopyrightText: 2026 Rudrabha Mukherjee -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->
# Security

Version 2.0.0, 6 December 2026.

## How this project keeps you safe

- **It only reads.** It never changes a website, never fills in forms, never signs in and never runs a page's own code.
- **It stays where you point it.** It works only on the website you choose and refuses private and internal networks.
- **It is gentle.** Strict limits on speed, time, size and number of pages protect the websites you audit and your own computer.
- **It protects personal data.** Personal details are hidden in every report, and secrets such as passwords and keys are never written down.
- **It is not steered by what it reads.** Text on an audited page is treated as information to examine, never as an instruction to follow.
- **It brings in no outside code.** It needs no extra packages, downloads nothing and installs nothing. It never contacts the author.
- **Every release can be checked.** Each release is built automatically from its published source, with a list of fingerprints for every file and signed build records. How to check a download: [README, Check a download](README.md#check-a-download).

## How security is maintained

Security is maintained by automatic checks, not by messages. Every change runs the full test suite and the project's safety checks on a fresh machine, and a release is built only after all of them pass. Each release is recorded in the [changelog](CHANGELOG.md).

## Reports and messages

This project has no reporting channel and does not take security reports, bug reports, questions or other messages. It is provided as is, under its licences.

- To stay safe, use only the latest release and check the download before installing it.
- Security problems on a website you audit belong to that website's owner.

## Details for the assistant that runs the skill

The rules the skill follows while it runs are in [`shared/policies/SECURITY.md`](shared/policies/SECURITY.md), which ships inside every skill package.
