# Updates to MAM for Sefaria's release of 2026-12-14: record

State: open, first entry 2026-12-17. Every entry here corrects or supplements
`doc/mam-for-sefaria-release-record-2026-12-14.md`, which is left as written but for the line
that points here.

## 2026-12-17: Sefaria updated Version Source and Version Notes by hand

Written by Claude (Opus 5.5) on 2026-12-17, New York time, in a session that session 284 of
Ben's commander's sequence started to draft Ben's reply to Sefaria.

### Authorization

On 2026-12-17 Sefaria wrote to Ben that it had uploaded the release and had then updated
Version Source and Version Notes by hand. Ben asked for a session to draft his reply and to
check those two details again, since the record had found them unchanged. The check found the
update. Asked "Should the release record get a dated update?", Ben answered "3A": write this
entry now.

### Passages of the record that no longer describe Sefaria

These passages were true at the record's check, from 04:10 to 04:19 UTC on 2026-12-17 (23:10 to
23:19 New York time on 2026-12-16). Since then Sefaria has given Version Source and Version
Notes the release's values, so they no longer hold:

1. The summary's "it keeps the Version Source and Version Notes of the 2025-03-15 release".
2. In the table under "Sefaria checked against the release", the row "Version Source, Version
   Notes", whose result is "The values of `v2025-03-15` in all 39 books", and the row "MAM's
   version record compared with 2026-12-13", whose result is "No field changed in any book".
3. The sentence "The unchanged record agrees with the runbook's reading of Sefaria's import".
   The record is no longer unchanged, but it still agrees with that reading, as the last
   section here says.

The rest of the record stands, including Sefaria's text: this entry's check requested no verse.

### Sefaria's version record on 2026-12-17

The check ran from 2026-12-17T14:49:26Z to 2026-12-17T14:51:03Z (09:49 to 09:51 New York
time). It first read `https://www.sefaria.org/robots.txt`, which is as it was at the record's
check: its one group, `*`, disallows only `/activity/`, `/login?next=*` and
`/register?next=*`, and sets no Crawl-delay. It then read each book's version list,
`/api/texts/versions/<Index Title>`, through MAM-basics' polite downloader,
`py/mb_cmn/polite_download.py`, with robots.txt obeyed and at least one second between
requests: 40 requests in all. Each detail of MAM's version record was compared, as a string,
with the release's header rows, read at the tag `mam-for-sefaria-2026-12-14`, and with those of
`v2025-03-15`.

| Check | Result |
| --- | --- |
| Index Title, Version Title, Language | Equal to the release's in all 39 books |
| Version Source, Version Notes | Equal to the release's in all 39 books |
| MAM's version record compared with the record's check | Version Source and Version Notes changed in all 39 books, and no other field in any book |
| Hebrew version notes (`versionNotesInHebrew`) | Empty in all 39 books |
| MAM's priority among each book's Hebrew versions | Strictly highest in all 39 books: 2, or 3 in Ecclesiastes, where the next highest is 1 |

Sefaria has offered to add Hebrew version notes, which it shows to readers of its Hebrew
interface. A later entry here will record them if they are added.

The responses, with a manifest giving each request's URL, time, size and SHA-256, are kept
outside the repository with the session's notes.

### What the change shows about Sefaria's import

Section 2 of the runbook, [Releasing MAM for Sefaria](mam-for-sefaria-release.md), reads
Sefaria's code as saying that the CSV import "takes Version Source and Version Notes from the
file only when it creates a version". The record found the release's text loaded with both
details unchanged, and Sefaria then changed them by hand. That is what the reading predicts:
uploading a release does not change these two details, so a release that changes them needs
Sefaria to change them by hand.
