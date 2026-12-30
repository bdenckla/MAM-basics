# Aleppo Codex page-location data in MAM-basics

This directory holds data for locating Hebrew words on photographed pages of the Aleppo Codex. It is intentionally uneven: much of the codex is indexed at page level, while Job and a run of Deuteronomy pages also have line and column data.

One program maintains this directory: [`../py/main_ac_gen_index_flat_annotated.py`](../py/main_ac_gen_index_flat_annotated.py) writes `index-flat-annotated.json` from the hand-corrected index, and the mega runs it. The page scans and the programs that worked on them were retired on 2026-09-26 by [`../doc/PLAN-retire-codex-index-image-work.md`](../doc/PLAN-retire-codex-index-image-work.md), so the line, column and flat-stream data below are kept as they stand, and nothing regenerates them.

## Data

- `line-breaks/` holds line-break data annotated by Ben Denckla.
- [`jeremiah-148.json`](jeremiah-148.json) records line boundaries and damage on the
  two sides of the torn leaf in Jeremiah.
- `column-coordinates/` holds column geometry annotated by Ben Denckla.
- `ds-flat-stream/` holds per-page word streams without line markers, as the retired generator wrote them.
- [`check_line_breaks.html`](check_line_breaks.html) is the frozen report of the last line-break check; nothing regenerates it.
- [`aleppo-pages-provenance.md`](aleppo-pages-provenance.md) records where the retired page scans came from and the last commit that holds them.
- `aleppo-wiki/` holds J. David Stark's index material and two snapshots of the Wikisource page built by hand from it.
- `doc/` holds notes on the retained line-break data, on reading MAM-simple, on MAM-with-doc URLs, and on OCR of Aleppo Codex images with Kraken.

The published page on the codex's missing sections is under [`../gh-pages/aleppo/`](../gh-pages/aleppo/) and is served at [bdenckla.github.io/MAM-basics/aleppo/](https://bdenckla.github.io/MAM-basics/aleppo/). It links the two sections of the MAM introduction that list the missing sections, in `../gh-pages/mam-intro/`, and has this site's own notes on them.

## Consumer guide

`aleppo-wiki/index-flat-corrected.json` is the hand-corrected entry index, and
`index-flat-annotated.json` is its generated form with `de_start_whole` and
`de_end_whole` added, and with each verse that versification traditions number
differently given in each of them, as "Verse numbers" below says. Both have exactly
this top-level shape:

```json
{
  "header": {
    "description": "...",
    "consumer_notice": {"summary": "...", "critical_rules": ["..."], "documentation": "https://..."},
    "rows_sans_url": ["..."],
    "rows_with_gap": ["..."],
    "books": ["..."]
  },
  "body": ["...page records only..."]
}
```

The files are locator indexes, not transcriptions of the Aleppo Codex and not Bible
editions. A body record's `de_text_range` can begin or end mid-verse, and `de_gap`
records missing manuscript coverage rather than permission to fill the gap. The range
is locator evidence; it makes no general promise that any text field reproduces the
manuscript's pointing or mark order.

### Verse numbers

A `de_text_range` is two verses, the first and last that the page holds any of. The
corrected index gives each as `[book, chapter, verse]`, in no one versification
tradition: most of its numbers name the same verse in MAM as in BHS, but where the two
give a number to different verses, its number is MAM's at one page and BHS's at
another, as photographs of the codex show. The annotated index, in its body and in the
header's `rows_with_gap` and `rows_sans_url` alike, keeps the triple wherever MAM, BHS
and Sefaria, the three versification traditions in which MAM-simple publishes its
files, give its number to the same verse. Where they do not, it gives an object
instead, whose one key, `vtrads`, holds the verse's triple in each of the three, named
as MAM-simple names them, `vtmam`, `vtbhs` and `vtsef`:

```json
{"vtrads": {"vtmam": ["Jer", 31, 34], "vtbhs": ["Jer", 31, 35], "vtsef": ["Jer", 31, 35]}}
```

That is the first verse of page 148r, which MAM numbers Jeremiah 31:34 and BHS and
Sefaria 31:35; the corrected index gives BHS's number. The verse in which page 51r ends
and page 51v begins, which MAM numbers 1 Samuel 24:19 and BHS and Sefaria 24:20, takes
an object too; there the corrected index gives MAM's number. Read each verse by the
tradition in which you number verses; near-Aleppo reads MAM's. Each object names one
verse, the same text in each tradition. Which numbers take an object follows from
MAM-basics' versification tables, `py/py_misc/vtrad_data.py`, rather than from a list
kept by hand. Which verse the corrected index means by each such number is kept by
hand, in the generator, `py/main_ac_gen_index_flat_annotated.py`, and the generator
stops at a number that the tables make contentious and its list lacks, at one that its
list names and the tables do not make contentious, and at a verse that one tradition
splits into parts or leaves empty.

The subordinate `line-breaks/` files align a MAM word stream with manually annotated
page lines, and `column-coordinates/` records image geometry. The line-break stream is
not a diplomatic transcription, and the geometry does not establish textual content.
Neither subordinate format is part of the entry-index schema above.

### Line boundaries on the torn leaf in Jeremiah

[`jeremiah-148.json`](jeremiah-148.json) records pages 148r and 148v in reading order.
The columns and body lines are numbered from 1. Each line gives the inclusive `first`
and `last` aligned atoms as `[chapter, verse, ordinal, consonants]`, using MAM verse
numbers and the near-Aleppo atom projection. The consonants identify the MAM atom for
alignment. They do not transcribe the manuscript. A `partial` list names atoms on the
line with identifiable consonantal ink and actual loss. A null line is a preserved
blank line. An omitted line has no securely aligned text. The page's `notes` use
column and line numbers to locate inferences, uncertain traces and surviving marks.
The sources list gives the color photograph and 1976 facsimile for each page.

The [Job line-break data](doc/aleppo-line-breaks.md#job-page-table) already covers all
24 pages that contain Job, in the flat-stream format described there.

## Two leaves are in each other's place in the scan of the 1976 facsimile

The scan of the facsimile edition of 1976 at Wikimedia Commons,
[`2_File-Aleppo-fascimile_FULL.pdf`](https://commons.wikimedia.org/wiki/File:2_File-Aleppo-fascimile_FULL.pdf),
has leaves 184 and 189 in each other's place. The number that the facsimile has at the foot of each page
shows it:

| Page of the PDF | Printed number | Page ID | What the page has | Where it belongs |
| ---: | ---: | --- | --- | ---: |
| 371 | 377 | 189r | Ezekiel 46:24–47:22 | 381 |
| 372 | 378 | 189v | Ezekiel 47:22–48:20 | 382 |
| 381 | 367 | 184r | Ezekiel 39:15–40:7 | 371 |
| 382 | 368 | 184v | Ezekiel 40:8–40:33 | 372 |

A Claude session looked at the printed numbers of all 592 pages on 2026-12-30, and the others are in order. The
mistake is older than the file at Commons, since other copies of the same scan have it too:

1. [the copy at the Internet Archive](https://archive.org/details/Aleppo_Codex_fascimile_edition);
2. [`Aleppo-fascimile2b-Neviim-Aharonim.pdf`](https://commons.wikimedia.org/wiki/File:Aleppo-fascimile2b-Neviim-Aharonim.pdf)
   at Commons, the part from Isaiah to the Twelve. There, pages 159 and 160 should trade places with pages 169 and
   170. Only these four pages and the four next to them were looked at.

Ben decided on 2026-12-30 to put a corrected copy in place of the first file (decision 92-7 of that session). Once the
file's history at Commons has a second version, the table is out of date.

## Conventions

- A page ID is `{leaf_number}{r|v}`: for example, `270r` is leaf 270 recto.
- Column 1 is the right column, read first in Hebrew; column 2 is the left column.
- Every column has 28 lines.
