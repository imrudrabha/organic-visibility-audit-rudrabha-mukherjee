<!-- SPDX-FileCopyrightText: 2026 Rudrabha Mukherjee -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->
# Video platform module: YouTube

Module version 1.0.0 (skill version 1.11.11). Built on 1 December 2026 from official YouTube and Google pages only. Every factor in `youtube-factors.csv` has its official source URL, and each of those pages is also listed in `../sources.csv`.

## 1. What this module audits

The organic visibility of a YouTube **channel** or **video**:
- YouTube search;
- recommendations (Home, Suggested, Shorts feed);
- channel pages;
- appearance in Google Search;
- Ask YouTube.

There are 66 factors (Y001 to Y066):
- 22 checked by script;
- 17 that need the owner's YouTube Studio data;
- 13 for model review;
- 12 reference or myth-guard items;
- 2 checked on the owner's own website with `seo_scan.py`.

## 2. Rules this module must follow (non-negotiable)

| Rule | Source | What it means here |
|---|---|---|
| No scrapers or robots | YouTube Terms of Service (dated 5 Jan 2022) | Never load YouTube web pages with a script. Use only the YouTube Data API v3 or a saved API response. |
| Own API project and key; never share or publish keys | Developer Policies III.D.1.c-d | Each user creates their own Google Cloud project and key. The key is read only from the `YOUTUBE_API_KEY` environment variable. Never put it in a file, chat or report. |
| No new or derived scores or ratios from YouTube data | Developer Policies III.E.4.h | Show YouTube's statistics exactly as reported. Findings are rule checks against YouTube's own published rules (for example "more than 60 hashtags are ignored"), never a score. Do not compute like-to-view or similar ratios. |
| Keep YouTube data no more than 30 days | Developer Policies III.E.4 | The script stores nothing. Any saved output must be deleted or refreshed within 30 days. |
| Do not merge YouTube results with other sources into one ranking | Developer Policies III.C.5, III.E.2 | Report the YouTube module separately from the website audit. |
| Show that YouTube is the source | API Services Terms 10.3; Developer Policies III.F.2.a | Every report carries: "Data source: YouTube Data API v3 (YouTube). Not endorsed by YouTube or Google." |
| Never use "YouTube", "YT" or variants in a product name | YouTube Branding Guidelines (updated 20 Aug 2025) | The module is called "video platform module (for YouTube)". Describing the use ("for YouTube") is allowed. |
| A privacy policy and links to YouTube's Terms and Google's Privacy Policy | Developer Policies III.A; API Services Terms 7 | See `../../policies/YOUTUBE-API-NOTICE.md`. |
| Owner-only data needs the owner | Analytics and Reporting APIs need OAuth by the owner | Studio metrics come only as exports the owner gives you. This module never signs in. |

## 3. How to run it

1. **Video or channel link.** Ask the user for it.
2. **Key.** Ask the user to set their own key once, in their own terminal:
   - PowerShell: `$env:YOUTUBE_API_KEY = "..."`
   - Never ask them to paste the key into the chat.
3. **Run the check:**
   - `python scripts/video_platform_check.py --channel @handle --max-videos 10 --out yt.json`
   - or `python scripts/video_platform_check.py --video <link> --out yt.json`
4. **No network or no key** (for example in the Gemini app): use `--api-json <saved API response>`. Without either, the script-checked factors become NOT-VERIFIABLE with the resolver "provide an API key or a saved API response".
5. **Model review** of the factors marked `needs-model-review`, using titles, descriptions and thumbnails the owner shows you. Never load YouTube pages with tools to get them.
6. **Owner Studio data.** Ask the owner for YouTube Studio exports covering the `needs-owner-studio-data` factors: traffic sources, search terms, impressions and CTR, average view duration, retention. Accept aggregated exports only.
7. **Report.** Give the YouTube module its own section, with the attribution line, the 30-day retention note, and the policy note that no new performance metrics were created (only rule outcomes are reported).

## 4. Quota (as of 1 Dec 2026)

- The default is 10,000 units a day.
- `videos.list`, `channels.list` and `playlistItems.list` cost 1 unit each.
- A channel check with 10 videos uses about 3 units.
- The script never calls `search.list` and never reads comments.

## 5. Myth guards

Do not recommend changes based on these. YouTube itself says they do not work as believed:
- tags (Y019, a minimal role);
- upload time (Y060);
- breaks or one weak video (Y061);
- an "ideal length" (Y062);
- unlisted to public (Y063);
- mixing formats or monetisation (Y064);
- subscriber count as a measure of the audience (Y058).

## 6. Known gaps (from the official research, 1 Dec 2026)

- No official page explains Shorts-feed ranking beyond "personalised", or traffic from hashtag pages.
- No official claim that captions or location improve ranking. They are listed for reach only.
- A reported change on 24 Sep 2026 to Shorts with Content ID claims is unconfirmed. The current rule (blocked) is used.
- The oEmbed endpoint is not used, because no current official page documents its terms.
- Whether a custom thumbnail is set is visible only to the owner (`hasCustomThumbnail` is owner-only).
