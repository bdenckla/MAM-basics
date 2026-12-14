# MAM for Sefaria — 2026-12-14

State: official notes for the mam-for-sefaria-2026-12-14 release

This release is the next update of Miqra according to the Masorah (MAM) for Sefaria. Its one attachment, `MAM-for-Sefaria.zip`, holds the 39 CSV files of `MAM-for-Sefaria/csv/` at the tag `mam-for-sefaria-2026-12-14`, one for each book, in the layout of the 2025-03-15 release's attachment. The files are made from MAM's text on Hebrew Wikisource as downloaded on 2026-12-07. The edits made there since then, through 2026-12-14, are all in MAM's documentation notes, which these files leave out.

The files of [the release of 2025-03-15](https://github.com/bdenckla/MAM-for-Sefaria/releases/tag/v2025-03-15) are the ones Sefaria serves, so this release is compared with them.

## What changed since the release of 2025-03-15

This release changes 274 verses in 27 of the 39 books:

| Change | Verses |
| --- | ---: |
| Marks change; letters unchanged | 198 |
| Letters change | 27 |
| The scroll-difference note is removed; nothing else changes | 31 |
| Markup only | 18 |
| Total, in 27 of the 39 books | 274 |

- **Scroll-difference notes.** The 31 scroll-difference notes of the 2025-03-15 release, in the Torah and Esther, are removed. The files now carry no notes.
- **Markup.** Of the 18 verses whose change is in markup only, 15 gain a span of class `mam-kq-trivial`, 2 gain the new `k-velo-q-maq` span shown below, and Job 16:14 has its small final tsadi in another atom: the 2025-03-15 release has it in the atom פֶ֭רֶץ, and this release has it in the atom פָ֑רֶץ, the last atom of the maqaf compound עַל־פְּנֵי־פָ֑רֶץ.
- **The `k-velo-q-maq` span.** The two ketiv-velo-qere atoms that need a maqaf after them have that maqaf in a span of its own, of class `k-velo-q-maq`:

| Verse | Encoding |
| --- | --- |
| II Kings 5:18 | `<span class="mam-kq-k">(נא)</span><span class="k-velo-q-maq">־</span>` |
| II Samuel 13:33 | `<span class="mam-kq-k">(אם)</span><span class="k-velo-q-maq">־</span>` |

The changed verses by book:

| Book | Verses |
| --- | ---: |
| Amos | 1 |
| Daniel | 1 |
| Deuteronomy | 17 |
| Esther | 3 |
| Exodus | 6 |
| Ezekiel | 20 |
| Ezra | 2 |
| Genesis | 7 |
| I Chronicles | 13 |
| I Kings | 9 |
| I Samuel | 10 |
| II Chronicles | 9 |
| II Kings | 9 |
| II Samuel | 13 |
| Isaiah | 8 |
| Jeremiah | 5 |
| Job | 13 |
| Joshua | 61 |
| Judges | 11 |
| Lamentations | 1 |
| Leviticus | 4 |
| Micah | 1 |
| Numbers | 9 |
| Proverbs | 9 |
| Psalms | 29 |
| Zechariah | 1 |
| Zephaniah | 2 |

## Version details

The first five rows of each file are its version details. Index Title, Version Title (Miqra according to the Masorah) and Language (`he`) are unchanged in every book. Version Source and Version Notes change only in their links, and each older link still works, redirecting to the newer one:

- **Version Source** links [MAM's main page on Hebrew Wikisource](<https://he.wikisource.org/wiki/%D7%9E%D7%A7%D7%A8%D7%90_%D7%A2%D7%9C_%D7%A4%D7%99_%D7%94%D7%9E%D7%A1%D7%95%D7%A8%D7%94>) in place of [its earlier page in Dovi's user space](<https://he.wikisource.org/wiki/%D7%9E%D7%A9%D7%AA%D7%9E%D7%A9:Dovi/%D7%9E%D7%A7%D7%A8%D7%90_%D7%A2%D7%9C_%D7%A4%D7%99_%D7%94%D7%9E%D7%A1%D7%95%D7%A8%D7%94>).
- **Version Notes** is unchanged word for word, but links [the current page of the edition's complete introduction](<https://he.wikisource.org/wiki/%D7%95%D7%99%D7%A7%D7%99%D7%98%D7%A7%D7%A1%D7%98:%D7%9E%D7%91%D7%95%D7%90_%D7%9C%D7%9E%D7%A7%D7%A8%D7%90_%D7%A2%D7%9C_%D7%A4%D7%99_%D7%94%D7%9E%D7%A1%D7%95%D7%A8%D7%94>) in place of [its earlier address](<https://he.wikisource.org/wiki/%D7%9E%D7%A9%D7%AA%D7%9E%D7%A9:Dovi/%D7%9E%D7%A7%D7%A8%D7%90_%D7%A2%D7%9C_%D7%A4%D7%99_%D7%94%D7%9E%D7%A1%D7%95%D7%A8%D7%94/%D7%9E%D7%99%D7%93%D7%A2_%D7%A2%D7%9C_%D7%9E%D7%94%D7%93%D7%95%D7%A8%D7%94_%D7%96%D7%95>), and [the documentation notes' current home](https://bdenckla.github.io/MAM-basics/MAM-with-doc/) in place of [their earlier one](https://bdenckla.github.io/MAM-with-doc/).

## Where this product lives

MAM-for-Sefaria moved into MAM-basics on 2026-09-06, and its releases are now made here, tagged `mam-for-sefaria-YYYY-MM-DD`. Its earlier releases were made in `bdenckla/MAM-for-Sefaria`: [2023-07-24](https://github.com/bdenckla/MAM-for-Sefaria/releases/tag/v2023-07-24), [2025-03-15](https://github.com/bdenckla/MAM-for-Sefaria/releases/tag/v2025-03-15) and [2025-03-19](https://github.com/bdenckla/MAM-for-Sefaria/releases/tag/v2025-03-19). The [encoding documentation](https://bdenckla.github.io/MAM-basics/MAM-for-Sefaria/) describes the files' markup.

## Release contents

`MAM-for-Sefaria.zip` holds a folder `csv/` with the 39 files `<Book>.csv`, in UTF-8 without a byte-order mark and with CRLF line endings, as in the attachment of the 2025-03-15 release. Each file's first five rows are its version details, and each later row is one verse. GitHub's "Source code" archives beside the attachment hold the whole of MAM-basics, not this release's files alone.
