# MAM for Sefaria's release of 2026-12-14: record

State: executed 2026-12-16; release published 2026-12-14, and Sefaria checked against it in full
Updates and later status: [mam-for-sefaria-release-record-2026-12-14-update.md](mam-for-sefaria-release-record-2026-12-14-update.md).

Written by Claude (Opus 5.5) on 2026-12-16, New York time, in session 284 of Ben's commander's
sequence, as section 6 of the runbook [Releasing MAM for Sefaria](mam-for-sefaria-release.md),
"Publish, announce and record", requires. The release's notes are
[mam-for-sefaria-release-notes-2026-12-14.md](mam-for-sefaria-release-notes-2026-12-14.md).

## Summary

Sefaria serves this release. On 2026-12-16 every verse of MAM that Sefaria serves, all 23,206
in the 39 books, equals the release's text, including the 274 verses that the release changes.
Sefaria's version record of MAM is as it was on 2026-12-13: its Index Title, Version Title and
Language equal the release's, it keeps the Version Source and Version Notes of the 2025-03-15
release, and MAM keeps the highest priority among each book's Hebrew versions.

## Authorization

1. **Route and runbook.** On 2026-12-08 Ben chose route A, "A release from MAM-basics", for
   MAM's next update to Sefaria ("1: A"), which approved the runbook. For the scroll-difference
   notes he chose "Remove them and say nothing more".
2. **The release.** On 2026-12-14 Ben asked for a session to "go ahead and make the sefaria
   release as planned". Answering decision 7 of that session, "May the release go ahead today
   without today's Wikisource refresh?", he wrote "7A". He announced the release to Sefaria
   himself, by email, on 2026-12-14.
3. **This check and this record.** Ben had not heard from Sefaria that the update was live.
   At 04:00 UTC on 2026-12-17 (23:00 New York time on 2026-12-16), Ben asked: "can you spawn a
   session now to do a quick check to see if sefaria has been updated? [...] if it has not be
   updated, can you schedule a check weekly?" The quick check found that Sefaria had loaded the
   release, so no weekly check was scheduled. Asked whether a session should now check Sefaria
   against the whole release and write this record, Ben answered: "I concur with your
   recommendation to do this now."

## The release

| Item | Value |
| --- | --- |
| Release | [MAM for Sefaria — 2026-12-14](https://github.com/bdenckla/MAM-basics/releases/tag/mam-for-sefaria-2026-12-14) |
| Release ID | 481923993 |
| Tag | `mam-for-sefaria-2026-12-14`, annotated |
| Tag object | `21df13d1ad423f5342a15f0d652b88e4a189b0e6` |
| Release commit | `f883a439325ababfbb2b5d7d5eaba317b8f0cecb` |
| Created | 2026-12-14T16:09:41Z |
| Published | 2026-12-14T16:10:13Z (11:10 New York time) |
| Attachment | `MAM-for-Sefaria.zip`, 1,576,095 bytes |
| Attachment SHA-256 | `dcf1129c3f77bbfdba02113e703f554e6526897617124762fab7c67bd8b00dbd` |
| Comparison anchor | [`v2025-03-15`](https://github.com/bdenckla/MAM-for-Sefaria/releases/tag/v2025-03-15) of `bdenckla/MAM-for-Sefaria`, the release Sefaria served before this one |

## Verification of the release

On 2026-12-14, before publication, the session that made the release verified the attachment
twice, once as built and once as downloaded again from the draft release. It has 40 entries:
the directory `csv/` and the 39 files `csv/<Book>.csv`. Each member equals its blob at the
release commit with every LF made CRLF, and equals the checked-out file. GitHub's digest of the
asset equals its SHA-256, and the release's description equals the committed notes.

On 2026-12-16 this session repeated the main checks on the published release:

- `gh release view` gives the tag, title, release ID and attachment above. The release is
  published and is not a prerelease, and GitHub's digest of the asset is the SHA-256 above.
- The remote tag `mam-for-sefaria-2026-12-14` is the tag object above, which peels to the
  release commit.
- The attachment, downloaded again, has the size and SHA-256 above. Its first entry is `csv/`,
  its 40 names are distinct, every CRC is correct, and each of the 39 members equals its blob at
  the release commit with every LF made CRLF.
- Compared with the CSVs of `v2025-03-15`, read through GitHub's API at that tag, the 39 files
  have the same verses in the same order. The release changes 274 of them, in 27 of the 39
  books, as the release notes say.

## Sefaria checked against the release

The check ran from 2026-12-17T04:10:35Z to 2026-12-17T04:19:03Z (23:10 to 23:19 New York time
on 2026-12-16). It first read `https://www.sefaria.org/robots.txt`, whose one group, `*`,
disallows only `/activity/`, `/login?next=*` and `/register?next=*` and sets no Crawl-delay.
It then made every request through MAM-basics' polite downloader, `py/mb_cmn/polite_download.py`,
with robots.txt obeyed and at least one second between requests. It made 353 requests:

1. robots.txt;
2. each book's version list, `/api/texts/versions/<Index Title>`, 39 requests;
3. each changed verse, `/api/v3/texts/<ref>?version=hebrew|Miqra according to the Masorah`,
   274 requests;
4. each whole book through the same API, 39 requests. Sefaria serves each book as a list of
   chapters of verses whose lengths equal the release's.

Each text that Sefaria serves was compared, as a string, with the release's text and with the
text of `v2025-03-15`.

| Check | Result |
| --- | --- |
| The 274 changed verses | All 274 equal the release |
| Every verse of the 39 books | All 23,206 equal the release |
| Index Title, Version Title, Language | Equal to the release's in all 39 books |
| Version Source, Version Notes | The values of `v2025-03-15` in all 39 books |
| MAM's version record compared with 2026-12-13 | No field changed in any book |
| MAM's priority among each book's Hebrew versions | Strictly highest in all 39 books: 2, or 3 in Ecclesiastes, where the next highest is 1 |

Either value of Version Source and Version Notes is correct: Ben told Sefaria that updating
them was optional. The unchanged record agrees with the runbook's reading of Sefaria's import,
which replaces a version's text in place, keeps its priority, and takes Version Source and
Version Notes from the file only when it creates a version.

The version record has no date of change, so this check does not say when Sefaria loaded the
release, only that Sefaria had loaded it by 23:04 New York time on 2026-12-16. At that time a
quick check of 13 of the changed verses, in 9 books, found each equal to the release.

The responses, with a manifest giving each request's URL, time, size and SHA-256, are kept
outside the repository with the session's notes.
