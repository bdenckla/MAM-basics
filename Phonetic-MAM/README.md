# Phonetic MAM

This product represents the existing Phonetic MAM display as one public corpus.
It contains generic MAM Hebrew, the Sephardic and Ashkenazic transcriptions,
and only their displayed chapter, verse, row and reading structure. Each book is
stored in `data/` under the closed `phonetic-mam-public-v1` schema. The example
pages use a separate closed display-document format in `examples/display.json`.

The display does not contain source-quality annotations, source records,
source-position tables or an additional phonological verdict layer. A consumer
derives its needed working facts from the display; it does not receive a renamed
source intermediate. Phonetic MAM's complete output was compared with the pages
that phonetic-hbo published at the commit named below, and all artifacts were
assessed together; schema validation and rendered-page parity alone were not
enough. Those pages cannot be produced again, so the comparison cannot be
repeated for text that MAM has changed since. Until 2026-10-07 the suite compared
each rendered chapter whose MAM-parsed input was unchanged with the old pages'
frozen projection hashes; Ben retired that comparison that day, and a change to
the display now shows in the diff of the regenerated release and pages, which is
reviewed. `in/phonetic_mam_display_corrections.json` lists each chapter whose
display has been deliberately corrected, with the approval and the reason.

## How the Hebrew differs from MAM's text

The Hebrew here is generic, this repository's term for Hebrew without the
phonetic computation's annotations. It has neither U+05C8, which marks a vocal
shewa, nor U+05C9, which marks a dagesh ḥazaq, nor either retired annotation
pair, U+05B0 U+05AF or U+05BC U+05C4: a shewa here is U+05B0 and a dagesh
U+05BC. Generic Hebrew is still not MAM's text as `MAM-simple/` has it, and a
consumer joining Phonetic MAM to MAM must allow for these differences:

1. **Perpetual qere.** Where MAM has a perpetual qere, such as the
   Tetragrammaton, Phonetic MAM has only the qere, in the form that
   `py/phonetic_mam/core/qere_from_implicit_kq.py` derives from MAM's spelling;
   that module's docstring lists the kinds. At Genesis 2:4, for example,
   `MAM-simple/` has יְהֹוָ֥ה and Phonetic MAM has אֲדֹנָ֥י. Phonetic MAM has
   the qere in place of MAM's spelling at 7,710 of MAM's chanted words. One more
   is at Deuteronomy 32:6, where MAM has two chanted words, הַ with a large he
   and לְיְהֹוָה֙, and Phonetic MAM has one form for both, הַלְאֲדֹנָי֙.
2. **Extraordinary points.** Phonetic MAM has none of MAM's extraordinary
   points, the upper dot U+05C4 and the lower dot U+05C5. Phonetic MAM's validator,
   `py/phonetic_mam/display_schema.py`, refuses both.
3. **Stress helpers.** MAM's two stress-helper templates, `מ:דחי` and `מ:צינור`,
   give a chanted word in two forms, the second with the accent's stress helper.
   `MAM-simple/` has the first form and Phonetic MAM the second. At Psalms 2:6,
   for example, `MAM-simple/` has וַ֭אֲנִי and Phonetic MAM has וַ֭אֲנִ֭י.
4. **Varika.** Phonetic MAM keeps MAM's varika, U+FB1E, which `MAM-simple/`
   lacks.
5. **Rafe.** Phonetic MAM's book files have none of MAM's rafe, U+05BF, which
   `MAM-simple/` has.
6. **Ketiv and qere.** Where MAM has a ketiv and a qere, `MAM-simple/`'s `kq`,
   Phonetic MAM has only the qere. It has none of the 8 ketiv forms that are
   officially written but not read aloud, `MAM-simple/`'s `kq-k-velo-q`.
7. **Inverted nun marks.** Phonetic MAM has none of MAM's 9 inverted nun marks,
   `MAM-simple/`'s `spi-invnun`, though it keeps MAM's parashah breaks and
   narrow-sense paseq marks as rows of their own.
8. **Shirah spacing.** Phonetic MAM has the closed-parashah marker `ססס` at each
   of MAM's 328 uses of the template `מ:ששש`, the shirah (song) spacing that
   `MAM-simple/` writes as `shirah-space`. So Phonetic MAM has 758 `ססס` rows
   where MAM has 430 `ססס`. All 328 are in the eight passages that MAM lays out
   in song form:
   - Exodus 15
   - Deuteronomy 32
   - Joshua 12
   - Judges 5
   - 2 Samuel 22
   - Ecclesiastes 3
   - Esther 9
   - 1 Chronicles 16

The transcriptions have each acute or breve vowel decomposed, as a base letter
followed by U+0301 or U+0306, while their ḥ is the precomposed U+1E25. Elsewhere
the repository keeps Latin letters with diacritics in NFC; these are the bytes
of the previously published pages, which Ben's decision of 2026-10-03, recorded
in the [archived review](https://github.com/bdenckla/MAM-basics/blob/6d3426fda4176a9a69f948761490988d8ba43e25/doc/review-findings-2026-10-02.md)
and its [decision update](https://github.com/bdenckla/MAM-basics/blob/6d3426fda4176a9a69f948761490988d8ba43e25/doc/review-findings-2026-10-02-update.md#bens-close-out-decisions-2026-10-03), keeps.

## Silluq before a later meteg

The source template `מ:סילוק לפני געיה` supplies an explicit silluq position.
Phonetic MAM preserves both U+05BD marks in the Hebrew display and uses that
position to locate primary stress in the transcriptions. The position scaffold
is transient computation metadata; it is not additional Scripture text or a
new field in the public display schema. Calls without this annotation retain
the ordinary final-U+05BD interpretation.

## Change log

[Phonetic MAM's change log](https://bdenckla.github.io/MAM-basics/phonetic-mam/change-log/)
lists, release by release, each chanted word whose Hebrew or transcription
changed, with its cause: MAM's text, the
[sidecar](../Sheva-dagesh-sidecar/README.md), SDS's rules, or the code that makes
the display. A word that changed with MAM's text links to its card in
[MAM's change log](https://bdenckla.github.io/MAM-basics/MAM-with-doc/change-log/).
A change to SDS's marks that leaves the display unchanged has a section of its
own, and the reason that a record in the sidecar's `provenance/` gives for a
change stands beside it. Phonetic MAM's releases are MAM's releases, by the same
names. The log begins at 2026-12-12, when the Phonetic MAM exporter began taking
its marks from the sidecar, and its unpinned-latest page compares the latest
release's end with the current display and marks.
`in/phonetic-mam-historical/README.md` describes the stored release boundaries.

## Commands

Run the repository's `py/main_phonetic_mam.py` entry point from MAM-basics:

- `export` regenerates the public display books from MAM-parsed plus and the
  [source-shaped shewa and dagesh sidecar](../Sheva-dagesh-sidecar/README.md),
  from which SDS marks each verse in memory before the projection. It validates
  the tracked examples, and matches the sidecar's entries against MAM.
- `render` reads this public product, its stylesheet and script in
  `py/phonetic_mam/assets/`, the five example images in
  `in/phonetic-mam-images/`, and the site's Taamey D font in `gh-pages/woff2/`
  with its source support in `in/font-support/`; it writes
  `gh-pages/phonetic-mam/`, the font's notices beside it in `gh-pages/woff2/`
  and the shared font-source package in `gh-pages/font-sources/`. For
  **Pronunciation notes**, it reads selected reasons from the sidecar's
  provenance records and identifies their atoms in MAM-parsed plus.
- `change-log` writes the change log, `gh-pages/phonetic-mam/change-log/`, from
  the stored release boundaries in `in/phonetic-mam-historical/`, this product's
  display, MAM-parsed plus, the sidecar and its provenance records, and MAM's
  change log; `--check` checks the tracked pages without writing, and
  `--store "<name>"`, which `py/main_diff.py mpplus --pin` runs, stores HEAD as the
  end of the named release
- `check` validates all of Phonetic MAM and matches the source-shaped sidecar's
  entries against MAM without writing
- `export-examples` regenerates `examples/display.json` from the private test-page fixtures
- `compute` serves explicitly versioned, read-only computations over stdin/stdout;
  this local transport is not a Phonetic MAM data format and saves no inputs or results

The hand-run `export-examples` command uses the configured MAM-private checkout and its
corresponding interpreter. Export, validation, rendering and public analyses
use the inputs tracked in MAM-basics.

## Attribution and terms

MAM was prepared by Seth (Avi) Kadish from material developed at Hebrew Wikisource,
with major technical assistance from Erel Segal-Halevi and Benjamin Denckla.
Attribute the MAM Hebrew to
[Hebrew Wikisource](https://en.wikisource.org/wiki/User:Dovi/Miqra_according_to_the_Masorah#beginning).
MAM and its derivative display retain
[CC-BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
The existing Phonetic MAM source attribution also names
[Al-Hatorah Mikraot Gedolot](https://mg.alhatorah.org).
The transcriptions encode the shewa and dagesh distinctions, which are based on
Al-Hatorah Mikraot Gedolot.
With AlHatorah.org's written agreement, a work that uses the distinctions may
give its license notice as "[...] is an adaptation of Miqra according to the
Masorah and is licensed under CC BY-SA 4.0 (with sheva and dagesh distinctions
as a derivative work by AlHatorah.org)", with the work's name in place of
the [...].

Ben Denckla's implementation is covered by the repository's GPL-3.0 license.
Third-party examples, five Jacobson image crops and the Taamey D font have the
separate terms in [DATA-LICENSES.md](../DATA-LICENSES.md). No new rights over
third-party material are granted. The font is accompanied by its notices, full
GPL v2 text, embedding exception and corresponding-source support.

The historical display oracle is `bdenckla/phonetic-hbo` commit
`8da90513df1c759d8db34b135d007e79686715d3`. Its compact projection hashes were
tracked in MAM-basics, at `in/phonetic_mam_legacy_projection_sha256.json`, until
2026-10-07.
