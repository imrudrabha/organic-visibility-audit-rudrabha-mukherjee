<!-- SPDX-FileCopyrightText: 2026 Rudrabha Mukherjee -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->
# YouTube API notice and privacy policy (video platform module)

Version 1.1.0. Effective 2 December 2026.

This notice applies when you use `scripts/video_platform_check.py`, which uses the YouTube API Services.

## 1. YouTube's terms apply

By using this module you agree to be bound by the **YouTube Terms of Service**: https://www.youtube.com/t/terms

Google's handling of data is described in the **Google Privacy Policy**: https://policies.google.com/privacy

## 2. Your own API project and key

- You use **your own** Google Cloud project and YouTube Data API key. You must be old enough to form a binding contract, and you must follow the YouTube API Services Terms of Service and Developer Policies.
- Keep your key private. Set it only in the `YOUTUBE_API_KEY` environment variable on your own computer. Never put it in files, chats, reports or public repositories.
- The module uses an API key only. It never signs in to any Google account and never asks for account permissions. If you ever grant permissions to any app, you can remove them at https://security.google.com/settings/security/permissions

## 3. What data is used, and how

| Data | Used for | Kept |
|---|---|---|
| Public channel and video metadata from the YouTube Data API (titles, descriptions, tags, languages, durations, status flags) | Rule checks against YouTube's own published rules | The module keeps nothing itself: it shows the result on screen or writes one file you choose. That file stays until you delete or refresh it; nothing deletes it automatically. Deleting or refreshing it within 30 days is your duty as the operator, not a feature of the module. |
| Public statistics (views, likes, comments, subscribers) | Shown exactly as YouTube reports them. The module creates no new performance metrics (no scores, no like-to-view or similar ratios). Some rule checks apply simple tests to titles and descriptions (for example, whether a title is mostly capital letters) and report only the rule outcome. | Same as above |
| E-mail addresses and phone numbers found in descriptions | Not used; masked before output | Never kept |
| Comments, viewer data, private or owner-only data | Not collected | n/a |

- **No cookies, no tracking, no advertising.** The module sends data only to the YouTube API.
- **Retention:** delete or refresh any saved output within **30 days** (YouTube Developer Policies III.E.4).
- **Deletion request:** if a channel owner asks you to delete their data, delete it within 7 days (Developer Policies III.E.4.g).
- **If you offer this module to other people** (for example as a service), you need your own privacy policy that tells them how you use their data and links the Google Privacy Policy (Developer Policies III.A.2). This notice covers only your own use.

## 4. Attribution

Reports must state: "Data source: YouTube Data API v3 (YouTube). Not endorsed by YouTube or Google." YouTube logos are not used.

## 5. DPDP Act, 2023

Public channel data can relate to an identifiable person, such as an individual creator. The module keeps processing to what the audit needs: public metadata only, no comments, no viewers, masked contact details, and nothing stored. Use the results only for the audit you were asked to do.

## 6. Contact

Questions about this notice go to the owner, Rudrabha Mukherjee, through the contact page, https://rudrabha.com/contact/. The author does not run the module for you and holds no YouTube data from your use. Security reports: see `SECURITY.md`.
