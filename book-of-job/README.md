# Book-of-Job review data in MAM-basics

This product directory holds the data and reading procedures for the BHQ Job review. The published site starts at [bdenckla.github.io/MAM-basics/book-of-job/](https://bdenckla.github.io/MAM-basics/book-of-job/); its main document and its per-record detail pages let a reader inspect the relevant manuscript image crops.

MAM-basics owns the generators. The published files are under [`../gh-pages/book-of-job/`](../gh-pages/book-of-job/), while this product directory holds:

- `out/` — review JSON, including `enriched-quirkrecs.json`, plus the hand-made Cambridge 1753 crop coordinates in `cam1753-crops.json`
- `doc/` — procedures for opening the published files and reading the MAM-simple input

The many image crops, the web fonts, and `out/cam1753-crops.json` are retained source data. Regeneration does not recreate those files.

## The character sets

Ben's rule “A transcription declares its character set”, a section of his common instruction body whose canonical copy is [`../dot-Codex/user-wide-AGENTS.md`](../dot-Codex/user-wide-AGENTS.md), asks each transcription of page images to declare the characters that each region of its pages may hold. [`character-sets.json`](character-sets.json) does so for the quirk records, in [`../py/author_boj_qr/`](../py/author_boj_qr/). It declares one region, the pointed forms that each record compares (`qr-lc-proposed`, `qr-ac-proposed`, `qr-bhq`, `qr-consensus`, `qr-consensus-ketiv` and `qr-intermediate`), whose set admits the 27 Hebrew letters and 39 other characters listed by code point and Unicode name, among them COMBINING GRAPHEME JOINER and ZERO WIDTH JOINER, which encode a mark's place as the SBL Hebrew Font User Manual describes on its page 13. The rest of a record, Ben's review prose and the records' locations, identifiers, links and display settings, is in no region. Ben approved the set on 2026-12-02, and the file records his answer.

[`../py/tests/test_transcription_character_sets.py`](../py/tests/test_transcription_character_sets.py), which [`../py/main_test.py`](../py/main_test.py) runs, fails on any character of those forms outside the set, and on any record key to which it gives neither the region nor none. A form that seems to need another character is either a misreading, to be fixed, or a character that Ben approves for the set; the file records each addition with his words.
