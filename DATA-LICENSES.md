# Data licenses

MAM-basics holds code and data under different terms, so it takes two license declarations.

**The code is GPL-3.0**, declared in [`LICENSE`](LICENSE) at the repository root. That is the
license of MAM-basics' work in code and prose: everything under `py/` and `js/` except the adaptation and
remark modules of `py/yeivin_itm/content/` and Taamey D's build, `py/main_taamey_d_build.py` and
`py/taamey_d_build/`, the Pages workflow under `.github/`, the plans and notes
under `doc/` — the page crops in `doc/meteg-after-silluq-snips/` and `doc/lam-2-3-akhla-snips/`,
the crops in `doc/pen-stroke-snips/` with the stroke-SVGs and overlay page traced from them,
the detail image in `doc/concrete-transcription-2026-11-03/download-image/` with the
production images traced from it in `doc/concrete-transcription-2026-11-03/production/`,
the copy of the Taamey D 0.921 font embedded as a data URL in `doc/yod-holam-review-20261007.html`,
the capture and translation of a Hebrew Wikisource Village Pump discussion,
`doc/wikisource-dagesh-discussion-2026-10-01.mediawiki` and
`doc/wikisource-dagesh-discussion-translation.md`, and the patch to OpenScriptorium's importer,
`doc/mam-morphhb-pull-requests/oshb_features_importer.rb.diff`, excepted, since the table below
covers them — and the generated indexes and reports under `out/` that carry no corpus text.
The SDS client files `py/phonetic_mam/sds.py` and `js/sds.mjs`, and the golden-case checker
`js/check-sds-golden.mjs`, are GPL-3.0-only, as their SPDX lines say.
The additional SDS clients under `java/`, `c/`, `ruby/`, `lua/` and `haskell/`, their
build/check infrastructure under `native/sds/`, and the TypeScript declarations and
consumer are also GPL-3.0-only. yyjson is an external MIT-licensed dependency, with
its upstream notice retained in `c/LICENSE-yyjson.txt`. Vendored Lunajson and Lua
headers retain their MIT licenses and upstream notices; Gson retains Apache-2.0,
with its license under `java/`. [The client documentation](doc/sds-language-ports.md)
identifies these dependencies and the separately acquired Haskell/Ruby packages. Their terms are not
replaced by the SDS code's license.

**Most of the data is not MAM-basics' to license.** Nearly every corpus here was prepared
elsewhere and is reproduced under the terms its preparers set. This file states those terms; over
that material it grants no additional rights.

**The exception is Ben Denckla's data, which this file does dedicate, under CC0 1.0** — the
accent-grammar analyses, the hand transcriptions of printed editions, the generated pages under
`gh-pages/wlc/`, and the other paths the table marks CC0. That is not a new grant. Those files
were published under a repository-wide CC0 `LICENSE` in `bdenckla/wlc-utils` until they were
copied into MAM-basics on 2026-08-12, and restating the dedication path by path is what stops the
move from silently withdrawing it. The full text is at the end of this file, after the MAM
statement.

**Three things about the shape of these two declarations are recorded so they are not tidied
away:**

1. The root [`LICENSE`](LICENSE) holds the GPL-3.0 text itself and must not be replaced by a
   pointer to this file. GitHub reads only a root `LICENSE`, `LICENSE.md` or `COPYING` when it
   reports a repository's license, so a pointer there would leave MAM-basics reading as
   unlicensed.
2. This file is named `DATA-LICENSES.md` rather than `LICENSE-DATA.md`. GitHub's detector also
   matches root filenames beginning `LICENSE-`, and would then find two license files and report
   the repository's license ambiguously.
3. **No CC0 `LICENSE` file sits in any subtree**, though Phase 4 of
   `doc/PLAN-evacuate-the-rest-of-wlc-utils.md` (deleted 2026-09-03 by `80c9ad85`; in git history)
   expected one at `gh-pages/wlc/` and one over the wlc portions of `in/` and `out/`. Measured on
   2026-08-12, when those trees arrived, none of the three holds only Ben Denckla's work: 125 of
   the 284 files under `gh-pages/wlc/` are scan crops and a third-party font, `in/` is mostly
   tanach.us and J. Alan Groves Center material, and `out/` carries the Westminster Leningrad
   Codex text. A `LICENSE` file at a directory root reads as covering everything below it, so
   placing one in any of those trees would claim for CC0 exactly what the table below withholds.
   The dedication is made in the table instead, path by path, with the CC0 text repeated verbatim
   at the end of this file.

## Which terms cover which paths

| Path | Content | Terms |
|---|---|---|
| `Sheva-dagesh-sidecar/` | MAM atom forms recording shewa and dagesh distinctions based on Al-Hatorah Mikraot Gedolot | The MAM text retains MAM's CC-BY-SA 4.0 terms and Hebrew Wikisource attribution below. Credit Al-Hatorah Mikraot Gedolot for the distinctions. With AlHatorah.org's written agreement, a work that uses the distinctions may give its license notice as "[...] is an adaptation of Miqra according to the Masorah and is licensed under CC BY-SA 4.0 (with sheva and dagesh distinctions as a derivative work by AlHatorah.org)", with the work's name in place of the [...]. |
| `Yeivin-ITM/meteg-claims.json` | Ben-added claim populations, exact fractions and public-analysis input identity | Ben Denckla's analysis; no new dedication or additional grant is made by this migration. This aggregate data product contains no additional transcription of Yeivin's works |
| `Yeivin-ITM/README.md`, `Yeivin-ITM/LICENSE.md`, `Yeivin-ITM/schema/` | the product's README, with the adaptation's permission notice and bibliographic scope, its licence statement, and the closed JSON Schema of its claim data | MAM-basics' own work, so GPL-3.0. The adaptation the README describes keeps the terms of the `py/yeivin_itm/content/` row below |
| `Yeivin-ITM/character-sets.json` | the declared character sets of the adaptation's English text and Hebrew forms, with Ben Denckla's approval in his words | MAM-basics' own work, so GPL-3.0. It names characters and quotes no text of Yeivin's or Revell's |
| `gh-pages/yeivin-itm/`, except `style.css` | Seventeen rendered pages of the selected adaptation, with approved reproducible Ben-added claims | The same adaptation-by-permission terms as `py/yeivin_itm/content/` below; no GPL sublicense or further rights over Yeivin/Revell material are granted. The source copyright and permission notice remains on the eleven section pages, whose names end in a section range, such as `yeivin_itm-207_285.html`; the landing page `yeivin_itm.html` and the five footnote pages `yeivin_itm-huge-ftnt-*.html` do not carry it |
| `gh-pages/yeivin-itm/style.css` | Generated copy of Ben Denckla's maintained stylesheet | GPL-3.0 for this authored implementation; the font and its source/license support retain their separately stated upstream terms |
| `Phonetic-MAM/data/`, `gh-pages/phonetic-mam/tnkh/` | Generic MAM Hebrew and the existing public Sephardic and Ashkenazic transcriptions, represented as display rows | MAM's CC-BY-SA 4.0 terms and Hebrew Wikisource attribution below apply to the MAM text and its derivative display. The transcriptions encode the shewa and dagesh distinctions, which are based on Al-Hatorah Mikraot Gedolot. With AlHatorah.org's written agreement, a work that uses the distinctions may give its license notice as "[...] is an adaptation of Miqra according to the Masorah and is licensed under CC BY-SA 4.0 (with sheva and dagesh distinctions as a derivative work by AlHatorah.org)", with the work's name in place of the [...]. Ben Denckla's implementation is GPL-3.0. This migration makes no new grant over other source material; see `Phonetic-MAM/README.md` |
| `Phonetic-MAM/examples/display.json`, `gh-pages/phonetic-mam/testsuite*.html` | The existing published example tables and commentary, including the same small Jacobson excerpts | Ben Denckla's commentary retains its existing terms; Jacobson's quoted material remains its rights holder's. The pointed Hebrew forms the tables quote are MAM's text and keep MAM's CC-BY-SA 4.0 terms above. No additional rights over third-party material are granted or implied by the move. The scope is the five previously published pages, without new excerpts |
| `Phonetic-MAM/README.md`, `Phonetic-MAM/LICENSE.md`, `Phonetic-MAM/schema/` | the product's README, its licence statement, and the closed JSON Schema of its display data | MAM-basics' own work, so GPL-3.0, apart from the MAM statement that `LICENSE.md` repeats verbatim |
| `in/phonetic-mam-images/`, `gh-pages/phonetic-mam/img/` | Five unchanged small crops from Joshua Jacobson, pages 243, 273 and 275, identified by filename and the example notes displaying them | Reproduced at Ben Denckla's direction on his stated fair-use basis, recorded 2026-10-01. This is not a permission grant, a new license, or a general fair-use determination. No larger or additional crop is covered |
| `gh-pages/phonetic-mam/`, except the text, example and image paths above | Generated navigation and the maintained stylesheet and script | The authored interface is GPL-3.0 |
| `gh-pages/font-sources/taamey-d-1.24/` | the font's complete same-host support files: a byte-for-byte copy of the same-named package in `in/font-support/`, without its `README.md` and `PRODUCT-WOFF2-SOURCE.txt`, which the Phonetic MAM and Yeivin ITM publishers write through `py/py_html/taamey_d_assets.py` | The same terms as their sources in the `in/font-support/taamey-d-1.24/` row below; no GPL v3 or CC0 grant is made over font material |
| `gh-pages/woff2/`, except `Taamey_D.woff2` | beside the font, byte-for-byte copies of `FONT-NOTICE.txt` and `GPL-2.0.txt` from `in/font-support/taamey-d-1.24/`, and of its `PRODUCT-WOFF2-SOURCE.txt` as `SOURCE.txt`, which the Phonetic MAM and Yeivin ITM publishers write through `py/py_html/taamey_d_assets.py` | The same terms as their sources in the `in/font-support/taamey-d-1.24/` row below |
| `in/font-support/taamey-d-1.24/` | The Taamey D 1.24 release's source archive, copyright/embedding-exception notice, GPL v2 text, and source provenance for the site's font | The font's source bytes retain the GNU GPL version 2 terms and font-embedding exception, reproduced in `FONT-NOTICE.txt`; the complete GPL v2 text is in `GPL-2.0.txt`. No GPL v3 or CC0 grant is made over that material. The repository's explanatory prose retains its own terms. [`README.md`](in/font-support/taamey-d-1.24/README.md) gives the required same-host publication mapping, which the Phonetic MAM and Yeivin ITM publishers apply through `py/py_html/taamey_d_assets.py`, and `BUILD.txt` the rebuild check, which reproduced the font in one stated environment |
| `py/yeivin_itm/content/`, except the six rendering-helper modules in the next row | Ben Denckla's editable adaptation of selected excerpts from Israel Yeivin's *Introduction to the Tiberian Masorah*, translated and edited by E. J. Revell, with adaptation remarks and the separately identified small 1968 Aleppo-study comment passage | Adapted by permission. The 1980 work is copyright © 1980 by the Society of Biblical Literature. Ben's 2026-09-19 decision treats the existing publication permission as extending to this editable adaptation, including the separately identified small comment passage; it does not establish a GPL sublicense or grant further rights. That permission's stated object is the 1980 book. The comment passage comes from Yeivin's separate 1968 Hebrew study, for which the repository records no permission and no rights holder, and no grant is made or implied here over it. See [`Yeivin-ITM/README.md`](Yeivin-ITM/README.md). These modules are excluded from the blanket `py/` GPL statement |
| `py/yeivin_itm/content/my_yeivin_amisc_helpers_for_bibrefs.py`, `my_yeivin_amisc_helpers_for_locales.py`, `my_yeivin_amisc_helpers_private.py`, `my_yeivin_amisc_tocsec_metadata.py`, `my_yeivin_amisc_traverse.py` and `my_yeivin_amisc_typed_table.py` | Ben Denckla's rendering helpers for the adaptation: page traversal, biblical-reference parsing and lists, footnote and section-heading markup, section-to-page metadata and a table helper. They hold no Yeivin or Revell prose, and the renderer and its helpers import five of them | MAM-basics' own work, so GPL-3.0, like the renderer under `py/yeivin_itm/` that uses them |
| `in/mam-ws/` | MAM wikitext, downloaded from Hebrew Wikisource | CC-BY-SA 4.0 — the statement below |
| `in/mam-ws-special/` | byte-verbatim wikitext for MAM's 36 declared Decalogue, song-form, and corresponding chapter pages, downloaded from Hebrew Wikisource | CC-BY-SA 4.0 — the statement below. `manifest.json` records the requested and resolved title, exact revision, byte size, and SHA-256 for each mirrored page |
| `in/mam-ws-intro/` | the MAM introduction's thirteen pages, downloaded from Hebrew Wikisource | CC-BY-SA 4.0 — the statement below. This is the same publication as `in/mam-ws/`, which is why it takes the same terms: the introduction is what the Wikisource edition says about itself, and `manifest.json` beside the pages records the revision of each one mirrored |
| `in/mam-ws-intro-en/` | the partial English translation of the MAM introduction, downloaded from English Wikisource: byte-verbatim wikitext of the eight pages under `User:Dovi/Miqra according to the Masorah/Introduction`, seven with text and one redirect | CC-BY-SA 4.0, English Wikisource's terms for its text. The translator's note on the root page also releases the English under the CC BY-SA license. Each page's history on English Wikisource names its contributors. `manifest.json` beside the pages records the revision of each one mirrored, and `README.md` there names the translator |
| `in/mam-intro-edition/` | the text of the English edition of the MAM introduction: under `english/`, an English translation, which records under each heading the Hebrew revision that it follows, and under `hebrew-followed/`, the Hebrew that the English follows, copied from `in/mam-ws-intro/` | CC BY-SA 4.0 for the Hebrew and the English translation, with the Hebrew Wikisource attribution of the statement below. Avi Kadish wrote the Hebrew. `README.md` there says who drafted the English. That README is MAM-basics' own work, so GPL-3.0 |
| `MAM-doc-notes-en/` and `out/doc-notes-en-behind.json` | the English of MAM's documentation notes, each part beside the Hebrew that it translates, the tables of what its terms and sigla stand for, its README, and the list of the parts that have no English or whose Hebrew has changed since | CC BY-SA 4.0 for all of it, the Hebrew, the English translation, the tables and the README, with the Hebrew Wikisource attribution of the statement below, as `MAM-doc-notes-en/LICENSE.md` states. Avi Kadish wrote the Hebrew. Claude drafted the English, and it awaits human review |
| `gh-pages/mam-intro/`, except `style.css` and `he_en_view.js` | the page of each chapter of the English edition of the MAM introduction, the current Hebrew of `in/mam-ws-intro/` facing the English of `in/mam-intro-edition/`, `index.html`, which lists the chapters by their titles in both languages, and `abstract.html`, Avi Kadish's own Hebrew and English abstracts, from `in/mam-ws-intro/` and `in/mam-ws-intro-en/` | CC BY-SA 4.0 for the Hebrew and the English, with Hebrew Wikisource attribution and revision links on the page. The Python implementation under `py/mam_intro/` is GPL-3.0 |
| `gh-pages/mam-intro/style.css` and `gh-pages/mam-intro/he_en_view.js` | the pages' stylesheet and view-control script, copied from `py/mam_intro/chapter_page.css` and `py/mb_misc/he_en_view.js` | MAM-basics' own work, so GPL-3.0 |
| `in/mam-ws-intro-en-section-map.json` | the section map of the English introduction: the headings of the sections of `in/mam-ws-intro-en/` and `in/mam-ws-intro/`, copied from them, with each English section's Hebrew counterparts, its coverage of them and notes | The headings keep their sources' terms, CC-BY-SA 4.0, as the rows for those two directories give them. The pairings, coverage and notes are MAM-basics' own work, so GPL-3.0, like the code that reads them |
| `in/mam-from-Sefaria-2021-11-23/` | MAM, downloaded from Sefaria | CC-BY-SA 4.0 — the statement below |
| `in/mam-ws-bot-edits/` | edits this repository's bot makes to MAM on Hebrew Wikisource | CC-BY-SA 4.0 — the statement below |
| `in/mam-change-log-credits.json` | the credits that the MAM change logs show for changes reported or suggested by contributors other than Ben Denckla and Avi Kadish, recorded by hand on Ben Denckla's word: each contributor's name and Hebrew Wikisource user name, the change credited, and its evidence | CC0 1.0 — the dedication at the end of this file, by Ben Denckla's decision of 2026-11-19 (`doc/PLAN-change-log-credits.md`, decision 2). The Hebrew forms the records quote are MAM's text and keep MAM's CC-BY-SA 4.0 terms |
| `in/mam-go-changes-tab/` | the changes tab of MAM's old Google Sheet, `changes.csv`, captured byte for byte through its published CSV on 2026-11-19, and `manifest.json`, which records the capture's URL, time, size and SHA-256 | CC-BY-SA 4.0 — the statement below, the terms the deleted `in/mam-go/` row gave the Sheet's book tabs, by Ben Denckla's decision of 2026-11-19 (`doc/PLAN-change-log-credits.md`, decision 2) |
| `out/mam-ws-parsed-fmt-2/`, `out/mam-ws-bot/`, `out/tmpl-survey-plus/` | derived from the MAM inputs above | CC-BY-SA 4.0, inherited: the license is share-alike, so what is derived from MAM carries MAM's terms |
| `in/chabad-ctr/` | sample verses of the Complete Tanach with Rashi, from chabad.org | chabad.org's; **no grant is made or implied here.** Reproduced for textual comparison, with the source URL of every chapter recorded in the files themselves |
| `in/Psalms 120-134 -- wlcubs420.txt` | a Westminster Leningrad Codex sample | tanach.us's terms: the biblical Hebrew text may be copied without restriction, and citation of the site and version number is requested |
| `in/osisCore.2.1.1-cw6.xsd` | the OSIS 2.1.1 schema | the Bible Technologies Group's: "freely available for all purposes", with acknowledgement requested. The full notice is in the file's own opening annotation |
| `in/xml.xsd` | the W3C's schema for the XML namespace — the declarations of `xml:lang`, `xml:space` and `xml:base` | the W3C's. Vendored because the row above imports it from `www.w3.org` by absolute URL, which made OSIS validation require live HTTP access to w3.org; `osis/osis_runner.py` now answers that import from this copy. It is the revision the W3C undertakes to keep at `http://www.w3.org/2001/03/xml.xsd`, which its own annotation states, so it is checkable against that URL |
| `in/scan-pages/` | page-level indexes of printed editions | MAM-basics' work, so GPL-3.0. These record where a book begins and ends on a scanned page; they carry no text from the editions they index |
| `in/Tanach-26.0--UXLC-1.0--2020-04-01/` | the tanach.us UXLC 1.0 snapshot: 46 XML files under `Books/` — 39 books, five Documentary-Hypothesis variants, and the header and index — plus the site's publisher page and images | tanach.us's, stated in [`License.html`](in/Tanach-26.0--UXLC-1.0--2020-04-01/License.html) inside the tree — the biblical Hebrew text "may be viewed or copied without restriction", citation of the site and its version number appreciated, but "All other files and the look-and-feel of the site are copyrighted by the publisher and require written permission for any purpose", which is what covers `Images/` and `Pages/` here. © 2004 Christopher V. Kimball |
| `in/UXLC-39/` | the UXLC book XMLs, downloaded from hcanat.us, as `_provenance.md` says. The 39 in the folder's name is a number of books, not a version: the folder holds one file for each book of the 39-book division of the Hebrew Bible, as opposed to the 24-book division. There is no UXLC 3.9; each file's header gives its version in the `<version>` element | tanach.us's, as above. The change descriptions embedded in these files are Chris Kimball's and Moshe Greenberg's own words |
| `in/UXLC-misc/` | `all_changes.json`, Kimball's cumulative list of UXLC changes | tanach.us's, as above. The descriptions are Kimball's and Greenberg's own words, kept verbatim — which is also why the NFC lint excludes this path |
| `in/wlc420/`, `in/wlc422/` | the Westminster Leningrad Codex 4.20 and 4.22 as tanach.us distributes them: the WLC text in Michigan-Claremont transliteration (`wlc420_ps.txt`, `wlc422_ps.txt`), the manuals (`WLCmanual420.pdf`, `WLC_Manual422.pdf`, `michigan.man`, `supplmt.wts`) and seven release-notes pages, no two of them the same | **the WLC text is in the public domain; the manuals and release notes are not MAM-basics' to grant.** The two `_ps.txt` files carry the J. Alan Groves Center's own headers, which say otherwise: "This file may be redistributed only with permission." in 4.20, and "All Rights Reserved. Redistribution of this file without permission is prohibited." in 4.22. Those notices are mistaken. Stephen Salisbury, who is in charge of the WLC at the Groves Center, told Ben Denckla that the WLC is and always has been in the public domain (Ben, 2026-11-15), and the Groves Center's home page says, as of 2026-11-15, that "The Westminster Leningrad Codex is in the public domain, and thus is not copyrighted nor are permissions needed for its use." Ben suspects that the notices were copied in error from the files of the Westminster Hebrew Morphology, which is licensed. The files keep their headers as published. The manuals and release notes fall under tanach.us's "all other files ... copyrighted by the publisher". `michigan.man` is H. Van Dyke Parunak's 1982 code manual for the Michigan Old Testament; `supplmt.wts` is the Groves Center's supplement to it |
| `in/wlc412/`, `in/wlc414/`, `in/wlc416/`, `in/wlc418/` | the Westminster Leningrad Codex 4.12, 4.14, 4.16 and 4.18: the WLC text in Michigan-Claremont transliteration, one file each, and the manuals (`WLC_Manual416.pdf`, `WLC_Manual418.pdf`) and release notes (`WLC_ReleaseNotes416.html`, `WLC_ReleaseNotes418.html`) of 4.16 and 4.18. Stephen Salisbury of the J. Alan Groves Center sent the four files of WLC text to Ben Denckla on 2026-12-26, and the manuals and release notes were added on 2026-12-27, as each folder's `_provenance.md` says | **the WLC text is in the public domain; the manuals and release notes are not MAM-basics' to grant.** The ground for the WLC text is the one that the row above gives for that of 4.20 and 4.22. The header of each file of WLC text says "This file may be redistributed only with permission.", as 4.20's does, and that notice is mistaken here too. The files keep their headers as published. The manuals and release notes are the Groves Center's, and have no notice about copying |
| `in/accgram/edition_transcriptions/` | Ben Denckla's hand transcriptions of the accentuation of printed Decalogue editions | CC0 1.0 — the dedication at the end of this file |
| `in/accgram/edition_transcriptions_character_sets.json` | the declared character set of the accents typed in the exports of `in/accgram/edition_transcriptions/`, with Ben Denckla's approval in his words | MAM-basics' own work, so GPL-3.0. It names characters and quotes no transcription or edition |
| `in/accgram/ctr_decalogue.json` | the Decalogue of the Complete Tanach with Rashi, from chabad.org | chabad.org's; **no grant is made or implied here** — the same terms as `in/chabad-ctr/` above |
| `in/accgram/uxlc_accent_changes.json` | the accent-affecting subset of `in/UXLC-misc/all_changes.json` | tanach.us's, inherited. It carries Kimball's and Greenberg's descriptions verbatim, which is why the NFC lint excludes this file by name |
| `in/lci_recs.json` | a table of Leningrad Codex folio locations, compiled by Ben Denckla from tanach.us's `LCIndex.xml`, which is itself derived from the West Semitic Research Project's index at the University of Southern California. The file's own header records that chain | CC0 1.0 for the compilation — the dedication at the end of this file |
| `out/wlc420/`, `out/wlc420-kq/`, `out/wlc420-u/`, `out/wlc420-kq-u/` and their four `wlc422` counterparts; `out/diff_mm_wlc420_wlc422.json`, `out/diff_mx_wlc420_uxlc.json` | the WLC text of `in/wlc420/` and `in/wlc422/` restructured as JSON, with and without ketiv/qere resolution and conversion to Unicode, plus two difference reports | **the WLC's, inherited: public domain** — these carry the Groves Center's text, and with it the mistaken headers that the `in/wlc420/`, `in/wlc422/` row describes. Ben Denckla's structuring of that text is CC0 1.0 |
| `out/accgram/`, except `post-stress-meteg.json` and `meteg-before-stress.json` | the accent-grammar analyses: the prose and poetic scanner runs, the dual-cantillation and printed-Decalogue outputs, and the run records under `goerwitz-stderr/` — where all 37 captured stderr files are empty, so the C checker's words are not among them | CC0 1.0 for the analysis — the dedication at the end of this file. The biblical Hebrew each file quotes keeps the terms of its source above: the WLC's and the UXLC's, or, where a file quotes MAM, as the printed-Decalogue outputs do, MAM's CC-BY-SA 4.0 |
| `out/accgram/post-stress-meteg.json` | the post-stress-meteg analysis, including generic public forms from Phonetic MAM and MAM-simple | CC0 1.0 for Ben Denckla's analysis — the dedication at the end of this file. MAM's Hebrew text retains the CC-BY-SA 4.0 terms above |
| `out/accgram/meteg-before-stress.json` | The independently generated pre-stress-meteg cases and counts | Ben Denckla's analysis; no new dedication or additional grant is made by this migration. MAM's generic Hebrew text retains its CC-BY-SA 4.0 terms. This analysis did not arrive from the former CC0 wlc-utils corpus |
| `gh-pages/index.html` | the site's landing page: links to editions and datasets of MAM, together with related studies, excerpts, reviews, and technical resources. (A manifest section of what this repository publishes existed for under an hour on 2026-08-31 — added when the page became generated, deleted by Ben the same afternoon — and this row described it until 2026-09-01.) Generated by `py/author_site/site_index.py` from `py/author_site/site_data.py` | MAM-basics' own work, so GPL-3.0. It is not one of the `gh-pages/wlc/` pages the row below dedicates to CC0 — it was written here on 2026-08-13, holds no corpus text, and was never in `bdenckla/wlc-utils`. It was a hand-written list of one item pointing at `wlc/` until 2026-08-31, when it became generated and took over `bdenckla/document-index`'s README |
| `gh-pages/unicode-proposals.html` | Ben's Unicode and ISO proposals, generated by `py/author_site/unicode_proposals.py`. Arrived 2026-08-31 from `document-index/Unicode-and-ISO-Proposals.md`, which was itself ported from a Google Doc in 2026-05 | MAM-basics' own work, so GPL-3.0, on the same footing as the landing page above. It holds no corpus text: the proposals are named and linked, not reproduced |
| `gh-pages/document.css`, `gh-pages/report.css`, `gh-pages/style.css`, `gh-pages/favicon.svg` | the site's shared stylesheets, for English prose, for reports and for the root pages, and its icon | MAM-basics' own work, so GPL-3.0. They hold no corpus text |
| `gh-pages/post-stress-meteg/`, `gh-pages/post-stress-meteg.html`, `gh-pages/post-stress-meteg-post-silluq-1s17v5.html` | the sixteen generated post-stress-meteg pages, which present Ben Denckla's analysis and display MAM text, and the two generated stubs at the addresses that the main page and the 1 Samuel 17:5 case page had before 2026-11-11, which forward a reader to those pages in their folder | GPL-3.0 for the analysis, the page prose and the stubs. MAM's Hebrew text retains the CC-BY-SA 4.0 terms above; the manuscript crops the pages display are covered by the `gh-pages/img/` row below |
| `in/stress-helpers/`, `gh-pages/stress-helpers/` except `img/` | inputs, generated pages, stylesheet and controls for the MAM comparisons with Koren Classic Tanakh and Feldheim Simanim Tanakh | GPL-3.0 for the authored analysis, prose, stylesheet and controls. MAM's Hebrew text retains its CC BY-SA 4.0 terms. The Hebrew transcribed from the printed editions retains the terms of its sources |
| `gh-pages/stress-helpers/img/` | small crops from *The Koren Classic Tanakh*, Classic Edition, Large Size (Koren Publishers Jerusalem Ltd.), and *Torah Nevi’im Ketuvim Simanim*, Elḥanan Yosef edition (Shmuel Meir Riachi and Feldheim Publishers) | **Each rights holder's. No grant is made or implied here.** The crops document the specific printed readings shown in the comparison tables |
| `gh-pages/img/` | thirty-six crops from photographic facsimiles of the Aleppo and Leningrad codices, Cairo CoTP, Cambridge Add. 1753, Codex Sassoon 1053, and St. Petersburg Evr. II B 55, plus one crop from the 2005 revised edition of *The Torah: A Modern Commentary*; the crops show 1 Samuel 17:5, 1 Kings 7:37, 1 Kings 14:14, 2 Chronicles 8:11, Numbers 23:26, Psalms 60:10, Psalms 70:2, Psalms 72:15, and Job 4:12; [individual provenance inventory](doc/post-stress-meteg-image-provenance.md) | **each rights holder's; no grant is made or implied here.** Reproduced at crop size as evidence for the post-stress-meteg pages; each crop is identified by its filename and the page that displays it. The CSIC source record lists CC BY-NC-SA 4.0 for its Cairo CoTP digital copy |
| `gh-pages/wlc/`, except the three `img/` directories | the 154 generated pages, the stylesheet, three scripts, and Ben Denckla's 37 UXLC change proposals in `wlc-a-notes/all_uxlc_change_proposals.xml` | CC0 1.0 — the dedication at the end of this file. The biblical Hebrew the pages display keeps the terms of its source above: the WLC's and the UXLC's, or, where a page quotes MAM, as the printed-Decalogue pages do, MAM's CC-BY-SA 4.0 |
| `gh-pages/wlc/accgram/img/`, `gh-pages/wlc/420422/img/`, `gh-pages/wlc/wlc-a-notes/img/` | 124 crops from photographic facsimiles of manuscripts — the Leningrad and Aleppo codices among them — and from printed editions: Koren, Ginsburg, Heidenheim, Hahn, Da'at Miqra and others, each named in its own filename | **each rights holder's; no grant is made or implied here.** Reproduced at crop size for textual comparison, cited by the page that displays each one. These are the reason no CC0 file sits at `gh-pages/wlc/` |
| `gh-pages/woff2/Taamey_D.woff2`, the shared site font, separate from the documentation webfont pin | the Taamey D 1.24 Hebrew font, which renders the pointed and accented text on the pages | GNU GPL version 2, with the font-embedding exception stated in the font's OpenType name table and transcribed in [`FONT-NOTICE.txt`](in/font-support/taamey-d-1.24/FONT-NOTICE.txt). Copyright © 2021 Ben Denckla; Hebrew glyphs © 2009–2010 Yoram Gnat; Latin glyphs © 1999 (URW)++ Design & Development. The file, SHA-256 `36bf444599abbcef7234735228509ef9e23faf19f5774cd52ba918084feee983`, is the `Taamey_D/Taamey_D.woff2` member of `Taamey_D.zip` in the Taamey D release snapshot [`1.24-MAM-basics-e3cbbd96ae99`](gh-pages/taamey-d/downloads/snapshots/1.24-MAM-basics-e3cbbd96ae99/provenance.json), whose `Taamey_D-sources.zip` holds its build inputs. This repository holds the notice, the [GPL v2 text](in/font-support/taamey-d-1.24/GPL-2.0.txt) and that source archive in [`in/font-support/taamey-d-1.24/`](in/font-support/taamey-d-1.24/README.md), and the site publishes the same package from [`gh-pages/font-sources/taamey-d-1.24/`](gh-pages/font-sources/taamey-d-1.24/SOURCE.txt). `FONT-NOTICE.txt`, `GPL-2.0.txt` and a [`SOURCE.txt`](gh-pages/woff2/SOURCE.txt) pointing to that package stand beside the font in `gh-pages/woff2/`, and the Phonetic MAM and Yeivin ITM landing pages link that `SOURCE.txt`. The exception in that notice says that embedding the font in a document does not by itself cause the document to be covered by the GPL. MAM-basics makes no additional grant over the font |
| `gh-pages/taamey-d/webfont/1.23/` | the documentation's unmodified Taamey D 1.23 WOFF2 (SHA-256 `a0c5acd0ec272984de91e30e00564a12c36de8ddf76ef8d6ffef136eec9573d2`), extracted from release `1.23-MAM-basics-c8bf5ab67dc0`, with the font's copyright/exception notice, GPL v2 text and `SOURCE.txt` linking that release's corresponding source | The font's GNU GPL version 2 terms with its font-embedding exception, preserved in the adjacent `FONT-NOTICE.txt` and `GPL-2.0.txt`. The corresponding source remains in the immutable same-host release snapshot; no GPL v3 or CC0 grant is made over font material. The explanatory source pointer is MAM-basics' own prose. |
| `gh-pages/taamey-d/webfont/1.24/` | the documentation's unmodified Taamey D 1.24 WOFF2 (SHA-256 `36bf444599abbcef7234735228509ef9e23faf19f5774cd52ba918084feee983`), extracted from release `1.24-MAM-basics-e3cbbd96ae99`, with the font's copyright and embedding-exception notice, GPL v2 text and `SOURCE.txt` linking that release's corresponding source | The adjacent `FONT-NOTICE.txt` and `GPL-2.0.txt` give the font's GNU GPL version 2 terms with its font-embedding exception. The immutable same-host release snapshot holds the corresponding source. The explanatory source pointer is MAM-basics' own prose. |
| `Taamey-D/font-m-TaD/` | the Taamey D font's sources, its FontForge script, and the files its build generates from them: the filled templates, the final SFD, and the TTF, WOFF and WOFF2 binaries | The font's GNU GPL version 2 terms with its font-embedding exception, as the `in/font-support/taamey-d-1.24/` row above states: [`FONT-NOTICE.txt`](in/font-support/taamey-d-1.24/FONT-NOTICE.txt) transcribes the notice, and [`GPL-2.0.txt`](in/font-support/taamey-d-1.24/GPL-2.0.txt) holds the complete GPL v2 text. The FontForge script, `ffscript_generate_sfd_n_ttf.py`, is GPL-2.0-or-later. No GPL v3 or CC0 grant is made over the font material |
| `Taamey-D/qa-in/` | the corpus of Taamey D's shaping checks: 15 `*.testcases.json` files holding 120,437 test cases, each a word with its provenance and its expected Taamey D output, and `bible_words.cfg.json`, the shaping direction and collision setting that every test-case file names | The words keep their sources' terms: MAM's CC-BY-SA 4.0 for the words from MAM, from MAM's documentation notes and from the near-Aleppo dataset's ketiv; tanach.us's terms, as the `in/UXLC-39/` row above states, for the words from the UXLC; and, for the two words that `bhla.testcases.json` quotes from Appendix A of the *Biblia Hebraica Leningradensia*, **each rights holder's terms; no grant is made or implied here.** The test structure and the expected outputs are MAM-basics' own work, so GPL-3.0 |
| `Taamey-D/qa-out/` | the shaping checks' reports on the font in `Taamey-D/font-m-TaD/`: HTML reports of the collision and regression checks with a collision summary, a placement table, and, for three of the checks and each test-case file, the cases that failed it | MAM-basics' own work, so GPL-3.0. While every check passes, as on 2026-10-29, the reports carry no corpus text; a failing case is written into a report, and words quoted that way keep the terms of the `Taamey-D/qa-in/` row above |
| `py/main_taamey_d_build.py`, `py/taamey_d_build/` | Taamey D's build, which fills the font's templates and runs FontForge, and which the font's source archives ship | GPL-2.0-or-later: the GNU General Public License, version 2 or (at your option) any later version. This is the exception to the GPL-3.0 of the rest of `py/` that the opening paragraph names; the build imports only itself and the Python standard library |
| `Taamey-D/README.md`, `Taamey-D/LICENSE.md` | Taamey D's README, and its licence statement, which gives the terms of Taamey D's files path by path | MAM-basics' own work, so GPL-3.0 |
| `gh-pages/taamey-d/index.html`, `gh-pages/taamey-d/Taamey_D.html`, `gh-pages/taamey-d/Xolam_xaser_for_alef.html`, `gh-pages/taamey-d/Taamey-doc-styles.css` | the Taamey D landing page, the two pages that `py/main_taamey_d.py doc` generates, and their stylesheet | GPL-3.0 for the three pages and their stylesheet. The Hebrew they quote keeps its source's terms, as in the `gh-pages/post-stress-meteg/` row above. The `gh-pages/taamey-d/webfont/1.24/` row gives the terms of the font the documentation pages load. |
| `gh-pages/taamey-d/img/comparison/` | 102 images of Hebrew text set in Taamey Frank CLM, SBL Hebrew and Ezra SIL, rendered once on 2026-10-28 for the comparisons in `gh-pages/taamey-d/Taamey_D.html`, and their `PROVENANCE.json` | **No grant is made or implied over the fonts**, whose terms remain their makers', as each font's name table states and `PROVENANCE.json` records. The texts keep their sources' terms |
| `gh-pages/taamey-d/downloads/` | Taamey D's published releases, which `py/main_taamey_d.py release-publish` writes: one immutable directory per release under `snapshots/`, each with the binary archive `Taamey_D.zip`, the corresponding-source archive `Taamey_D-sources.zip`, `SHA256SUMS.txt` and `provenance.json`; `latest/`, a byte-identical copy of one of them; and the index, which also links the releases published from hbofonts | The archives hold the font and its sources under the font's GNU GPL version 2 terms with its font-embedding exception, as the `in/font-support/taamey-d-1.24/` row above states, and the build's scripts, its entry point and package, `py/main_taamey_d_build.py` and `py/taamey_d_build/`, and the FontForge script, `ffscript_generate_sfd_n_ttf.py`, under GPL-2.0-or-later. No GPL v3 or CC0 grant is made over that material. The index, checksum files and provenance manifests, which the release tool generates, are GPL-3.0, as the other Taamey D pages and reports are (Ben's confirmation, 2026-10-29: "GPL-3.0 is fine"); the release notes that the index shows keep the terms of `Taamey-D/font-m-TaD/` |
| `MAM-simple/` | MAM-simple's JSON exports, documentation, license, and example programs | MAM's CC-BY-SA 4.0, as `MAM-simple/LICENSE.md` states. The product moved here from its source repository on 2026-09-06 |
| `gh-pages/MAM-simple/` | MAM-simple's generated index, HTML documentation, and stylesheet | MAM's CC-BY-SA 4.0, inherited from the MAM-simple product |
| `MAM-for-Sefaria/` | MAM-for-Sefaria's standard and AJF CSV exports, Unicode-name listings, license, README, and source metadata | MAM's CC-BY-SA 4.0, as `MAM-for-Sefaria/LICENSE.md` states. The product moved here from its source repository on 2026-09-06 |
| `gh-pages/MAM-for-Sefaria/` | MAM-for-Sefaria's three generated documentation pages, `index.html`, `unicode-names/index.html` and `ajf/index.html`, and their stylesheet | MAM's CC-BY-SA 4.0, inherited from the MAM-for-Sefaria product |
| `MAM-parsed/` | MAM-parsed's plus JSON, historical release snapshots, documentation, license, and example program | MAM's CC-BY-SA 4.0, as `MAM-parsed/LICENSE.md` states. The product moved here from its source repository on 2026-09-06 |
| `Torah-breaks/` | Torah scroll column and line breaks in MAM coordinates, with three layouts of Leviticus 7:22 and 7:28 (Sephardic and Ashkenazic, Yemenite, and MAM's, with a petuḥah before each verse), two choices for the last line of the Song of the Sea (tikkun.io's and MAM's alternate), and, with each anchor, the letters of the MAM token at which it starts | The [sidecar attribution](Torah-breaks/LICENSE.md) credits tikkun.io and includes Akiva Gordon's MIT notice. Scripture supplied by MAM retains its Hebrew Wikisource attribution and CC BY-SA 4.0 terms |
| `gh-pages/MAM-parsed/` | MAM-parsed's generated documentation, call graphs, and stylesheet | MAM's CC-BY-SA 4.0, inherited from the MAM-parsed product |
| `MAM-with-doc/` | the MAM-with-doc product README, license, repository attributes, and ignore rules | MAM's CC-BY-SA 4.0, as `MAM-with-doc/LICENSE.md` states. The product moved here from its source repository on 2026-09-06 |
| `gh-pages/MAM-with-doc/`, except `misc/img/` | MAM-with-doc's generated edition and documentation pages, stylesheets, scripts, and release-difference reports | MAM's CC-BY-SA 4.0, inherited from the MAM-with-doc product |
| `gh-pages/MAM-with-engdoc/`, except `style.css` | the edition of MAM-with-doc whose documentation notes are in English: a page for each book, and `index.html` | CC BY-SA 4.0 for MAM's text and for the English translation of its notes, which `MAM-doc-notes-en/` holds. The Python implementation under `py/doc_notes_en/` is GPL-3.0 |
| `gh-pages/MAM-with-engdoc/style.css` | the edition's stylesheet, copied from `py/doc_notes_en/edition.css` | MAM-basics' own work, so GPL-3.0 |
| `gh-pages/MAM-with-doc/misc/img/` | crops from manuscript facsimiles and printed editions, including the Aleppo and Leningrad codices, BHS, BHQ, the Sassoon manuscripts, and Judaica Press | **each rights holder's; no grant is made or implied here.** The crops are reproduced as evidence for the corresponding documentation pages |
| `MAM-OSIS/`, except `MAPM-orig/` and `MAPM-orig-24/` | current OSIS book and combined exports, header, SWORD configuration and command example, README, license, product attributes and ignore rules | MAM's CC-BY-SA 4.0, as `MAM-OSIS/LICENSE.md` states. The product landed here from its source repository on 2026-09-10 |
| `MAM-OSIS/MAPM-orig/` and `MAM-OSIS/MAPM-orig-24/` | the historical `MAPM.xml` snapshot, its provenance and readme, and its split book files; `MAPM-orig/provenance.txt` names openscriptures/morphhb as the source | CC-BY-SA **3.0 Unported**, as the preserved `MAM-OSIS/MAPM-orig/readme.txt`, dated 2014-02-19, states. These historical files retain their separate source terms; the current product's CC-BY-SA 4.0 statement does not replace that notice |
| `gh-pages/MAM-OSIS/` | the generated MAM OSIS documentation page, stylesheet, and PNG screen captures | MAM's CC-BY-SA 4.0, inherited from the current MAM-OSIS product |
| `MAM-morphhb/` | the OSIS export `MAPM.xml`, in the form of the 2014 `MAPM.xml` in openscriptures/morphhb, its hand-written header, README, license, product attributes and ignore rules | MAM's CC-BY-SA 4.0, as `MAM-morphhb/LICENSE.md` states. The product was first generated on 2026-11-03 |
| `out/near-aleppo/` | the near-Aleppo dataset: 24 book files in MAM-parsed-plus's layout, with its README and licence statement | MAM's CC-BY-SA 4.0, as `out/near-aleppo/LICENSE.md` states: the dataset is derived from MAM |
| `gh-pages/near-aleppo/`, except `img/` | the near-Aleppo example edition and its documentation pages, with their stylesheet and script | MAM's CC-BY-SA 4.0, inherited from the near-Aleppo dataset. The coverage figures on `coverage-and-status.html` come from J. David Stark's Aleppo Codex index, whose terms the `aleppo/aleppo-wiki/` row below gives |
| `gh-pages/near-aleppo/img/`, `in/near-aleppo/img/` | four crops, each in both directories: three labelled as Aleppo Codex crops, of 2 Samuel 5:2, Ezekiel 42:9 and Job 38:12, and one from page 442v of the Leningrad Codex, at Daniel 5:21 | **each rights holder's; no grant is made or implied here.** The crops are reproduced as evidence for the documentation pages that display them |
| `in/near-aleppo/`, except `img/` and `character-sets.json` | the near-Aleppo build's inputs and the records it keeps, among them the note-review ledger, which quotes MAM's note bodies, and the population file | MAM's CC-BY-SA 4.0, like the dataset built from them. The ledger's coverage fields come from J. David Stark's Aleppo Codex index, whose terms the `aleppo/aleppo-wiki/` row below gives |
| `in/near-aleppo/character-sets.json` | the declared character sets of the qere-without-ketiv readings' body text and marginal qere notes, with Ben Denckla's approval in his words | MAM-basics' own work, so GPL-3.0. It names characters and quotes no reading, manuscript or MAM text |
| `gh-pages/aleppo/` | a Ben-written page about the Aleppo Codex's missing sections, with four short Hebrew phrases from the mgketer site, and two pages that only forward to `gh-pages/mam-intro/` | Ben Denckla's; **no grant is made or implied here.** The Hebrew text retains the terms of its source |
| `aleppo/aleppo-pages/`, removed on 2026-09-26 and kept in Git history | 37 Aleppo Codex page scans, downloaded from the Internet Archive's `aleppo-codex` item; `aleppo/aleppo-pages-provenance.md` records the source, the download method, and the last commit that holds them | **the Internet Archive item's current terms; no grant is made or implied here.** The scans were reproduced for the page and line-break work, not as material MAM-basics may license, and their copies in Git history keep the same terms |
| `aleppo/aleppo-wiki/` | J. David Stark's Aleppo Codex index in its tracked source forms, and Ben Denckla's hand corrections | CC-BY 4.0, as `aleppo/aleppo-wiki/LICENSE.txt` states |
| `aleppo/`, except `aleppo/aleppo-wiki/` | line and column data annotated by Ben Denckla, derived reports, notes, and provenance records | Ben Denckla's compilation and analysis; **no grant is made or implied here.** The data cites and compares manuscript material without acquiring a blanket GPL-3.0 grant from its new location |
| `cam1753/cam1753-spreads/`, removed on 2026-09-26 and kept in Git history, and the untracked `cam1753/cam1753-pages/` split from it, removed the same day | fourteen two-page scans of Cambridge University Library MS Add. 1753, downloaded from the Internet Archive's `ketuvim-cambridge-ms-add-1753-images` item, and the 28 single-page derivatives; `cam1753/cam1753-spreads-provenance.md` records the last commit that holds the scans | the Cambridge University Library and the Ktiv Project's terms, recorded in `cam1753/cam1753-spreads-provenance.md`: use is for educational and research purposes, source attribution is required, and commercial use is prohibited. **No grant is made or implied here**, for the removed files or for their copies in Git history. |
| `cam1753/` | line and column data annotated by Ben Denckla, derived reports, notes, provenance records, and the Book-of-Job test-data extract | Ben Denckla's compilation and analysis; **no grant is made or implied here.** The data cites and compares manuscript material without acquiring a blanket GPL-3.0 grant from its new location |
| `evr-ii-b-55/` | a partial page index of National Library of Russia Evr. II B 55, read from the National Library of Israel's images of the codex by Claude sessions for Ben Denckla, with a table of the NLI's file ids for images 1–495 of the record's volume 2, the README and the images' provenance record. No image is tracked | Ben Denckla's compilation; **no grant is made or implied here.** The index cites and locates manuscript material without acquiring a blanket GPL-3.0 grant from its location |
| `hbce-psalms/in/transcriptions/` | 35 TEI transcriptions of Aleppo Codex and Leningrad Codex pages, Psalms 1–51, by the Critical Edition of the Hebrew Psalter project, byte for byte as the INTF's Virtual Manuscript Room served them on 2026-09-26. `hbce-psalms/README.md` records how they were obtained, and why no more may be obtained that way | CC BY 4.0, as each file's header states beside "(C) 2026 Institut für Neutestamentliche Textforschung". Attribution: the Critical Edition of the Hebrew Psalter project, co-directed by Brent Strawn and Drew Longacre at Duke University, and the INTF. The files are unchanged |
| `hbce-psalms/in/metadata/` | the Virtual Manuscript Room's catalogue responses for those documents, and the site's robots.txt | the INTF's; **no grant is made or implied here.** Neither the responses nor robots.txt states terms |
| `hbce-psalms/out/` | script-regenerable comparisons of those transcriptions with MAM, and the research queue built from them | MAM's CC-BY-SA 4.0, inherited: the outputs quote MAM's text and doc-notes. The forms they quote from HBCE's transcriptions keep CC BY 4.0, with the attribution above; the outputs change those forms only by joining each form that ends in a maqaf to the form after it, so that each form they quote is a chanted word, by replacing U+05BA HEBREW POINT HOLAM HASER FOR VAV with U+05B9 HEBREW POINT HOLAM, by inserting a space before a U+05C0 HEBREW PUNCTUATION PASEQ that ends one of HBCE's `<w>` elements, and, in the research queue, by putting their marks in MAM-normal order |
| `hbce-psalms/README.md` | the directory's provenance, license and file map, Claude-written | MAM-basics' own work, so GPL-3.0 |
| `gh-pages/sheva-dagesh-editions/`, except `img/` | the public extract of the full check of 2026-12-16, which compared the Sheva-dagesh sidecar with Koren, the Simanim Tanakh and the Simanim Tiqqun, the generated pages that present it, the comparison page and its results page of the qamats template's variants, their stylesheet and controls | GPL-3.0 for the authored analysis, prose, stylesheet and controls. MAM's Hebrew text retains its CC BY-SA 4.0 terms. The sidecar's marks are the shewa and dagesh distinctions based on Al-Hatorah Mikraot Gedolot, with the credit and notice of the `Sheva-dagesh-sidecar/` row above. The editions' marks are recorded as categories; no text of the editions is transcribed |
| `gh-pages/sheva-dagesh-subsets/`, except `img/` | static pages of chosen sites of the comparison in `gh-pages/sheva-dagesh-editions/`, generated from its public extract, and a copy of its stylesheet | GPL-3.0 for the authored analysis, prose and stylesheet. MAM's Hebrew text retains its CC BY-SA 4.0 terms. The sidecar's marks are the shewa and dagesh distinctions based on Al-Hatorah Mikraot Gedolot, with the credit and notice of the `Sheva-dagesh-sidecar/` row above. The editions' marks are recorded as categories; no text of the editions is transcribed |
| `gh-pages/sheva-dagesh-subsets/img/` | copies of crops in `gh-pages/sheva-dagesh-editions/img/`, from *The Koren Classic Tanakh*, Classic Edition, Large Size (Koren Publishers Jerusalem Ltd.), and *Torah Nevi’im Ketuvim Simanim*, Elḥanan Yosef edition (Shmuel Meir Riachi and Feldheim Publishers) | **Each rights holder's. No grant is made or implied here.** The crops show the editions' marks at the sites the pages show |
| `gh-pages/sheva-dagesh-editions/img/` | small crops from *The Koren Classic Tanakh*, Classic Edition, Large Size (Koren Publishers Jerusalem Ltd.), *Torah Nevi’im Ketuvim Simanim*, Elḥanan Yosef edition (Shmuel Meir Riachi and Feldheim Publishers), and *Tiqqun Qorim Simanim*, improved edition (Shmuel Meir Riachi, Jerusalem) | **Each rights holder's. No grant is made or implied here.** The crops show the editions' marks at the sites of the comparison table |
| `doc/meteg-after-silluq-snips/` and `doc/lam-2-3-akhla-snips/` | the unpublished Second Rabbinic Bible crop and its source notes for the meteg-after-silluq work, plus crops from the Leningrad Codex, Cambridge Add. 1753 and Codex Sassoon 1053 for the Lamentations work; the published post-stress-meteg crops are under `gh-pages/img/` | **each rights holder's; no grant is made or implied here.** The crops are reproduced as evidence for the facts about each manuscript and edition documented beside them |
| `doc/pen-stroke-snips/`, except its `README.md` | six crops of the Leningrad Codex from Sefaria's images of the West Semitic Research Project's photographs, the stroke-SVGs whose outlines are traced from them, and the overlay page that draws both | **each rights holder's; no grant is made or implied here.** The crops are reproduced as the exemplars of the pen-stroke representation documented beside them |
| `doc/pen-stroke-snips/README.md` | the crops' provenance and notes, Claude-written | MAM-basics' own work, so GPL-3.0 |
| `doc/concrete-transcription-2026-11-03/download-image/112-Detail.jpg` | the detail image of UXLC change 2023.03.25-112, part of page F392B of the Leningrad Codex, fetched from tanach.us on 2026-11-03, whose change page credits it to Sefaria | **each rights holder's; no grant is made or implied here.** The image is reproduced as the one input of the concrete transcription trial documented beside it |
| `doc/concrete-transcription-2026-11-03/production/` | the concrete transcription trial's two production images, SVG files of draft 3's outlines, traced from that detail image and drawn in its ink and vellum colours, with the stray stroke and without it | **each rights holder's; no grant is made or implied here.** The images are derived from that detail image as the production version of the trial documented beside them |
| the data URL in `doc/yod-holam-review-20261007.html` | a base64 copy of the Taamey D 0.921 font, 21,148 bytes, SHA-256 `5cc8df8ae3311b91e506edbb294561f6f0e39ebe4260bdb972c90902186c2474`, which this dated review record embeds so that it renders on its own | GNU GPL version 2, with the font-embedding exception stated in that font's OpenType name table. The copyright and license text there is the same as 1.24's, which [`in/font-support/taamey-d-1.24/FONT-NOTICE.txt`](in/font-support/taamey-d-1.24/FONT-NOTICE.txt) transcribes. The same binary and its source tree are in the [pinned upstream repository](https://github.com/bdenckla/Taamey_D/tree/40115a364a4e05f610cbd4e6a0abb76fd72b7dab). Under that exception the rest of the page keeps the `doc/` terms above. MAM-basics makes no additional grant over the font |
| `doc/wikisource-dagesh-discussion-2026-10-01.mediawiki` | the byte-verbatim wikitext of one section of the Hebrew Wikisource Village Pump, ויקיטקסט:מזנון, as page revision 3086254 held it on 2026-10-01: ten signed comments by four Wikisource users | CC BY-SA 4.0, the terms that `doc/wikisource-dagesh-discussion-translation.md`, "Source and attribution", records for this source, with its four authors and a link to the page history, which supplies contribution attribution |
| `doc/wikisource-dagesh-discussion-translation.md` | the English translation of that section, with its source record and the translator's notes | CC BY-SA 4.0, as the file's "Source and attribution" section states for the source and for this English adaptation |
| `doc/mam-morphhb-pull-requests/oshb_features_importer.rb.diff` | a patch, drafted for a pull request to OpenScriptorium/OpenScriptorium, to its `app/services/importers/oshb_features_importer.rb` as Git blob `5a6c6b519e3794a9392ed5d2adede1e303fe94a5`; `doc/mam-morphhb-pull-requests.md` says why | The context and removed lines are OpenScriptorium's code, under its ISC License, "Copyright (c) 2026 Seth Kushniryk", which permits copies that keep its copyright and permission notice; the patch's header reproduces the licence in full. The header's first paragraph and the added lines are MAM-basics' own work, so GPL-3.0 |
| `in/diffable-pointed-hebrew-short-name-overrides.json` | the former diffable-pointed-hebrew product's nine short Unicode-name assignments, made by Ben Denckla | CC0 1.0 — the dedication at the end of this file. Until 2026-09-13 the file sat in `diffable-pointed-hebrew/` under that product's MIT `LICENSE`. The MAM-basics entry point under `py/` remains under this repository's GPL-3.0 license. |
| `gh-pages/book-of-job/`, except its two image directories | Ben Denckla's review of *Biblia Hebraica Quinta* Job: the generated HTML reports, stylesheets, and page scripts | Ben Denckla's; **no grant is made or implied here.** The former `bdenckla/book-of-job` repository had no blanket licence, so moving the review pages into this repository does not silently place them under MAM-basics' GPL-3.0 licence |
| `gh-pages/book-of-job/jobn/img/`, `gh-pages/book-of-job/jobn/img-orphans/` | crops from photographic facsimiles of the Aleppo, Leningrad, Cambridge 1753, and Sassoon 1053 manuscripts, and from the Jerusalem Crown edition | **each rights holder's; no grant is made or implied here.** The crops are reproduced as evidence for the corresponding Job review pages, not as material MAM-basics may license |
| `book-of-job/out/` | the generated enriched quirk records and reports, plus Cambridge 1753 crop coordinates recorded by Ben Denckla | Ben Denckla's compilation and analysis; **no grant is made or implied here.** The JSON records quote and describe manuscript and printed-edition evidence, so they do not acquire a blanket GPL-3.0 grant from their new location |
| `book-of-job/doc/` | procedures for reading the Job review and its MAM-simple snapshot | Ben Denckla's; **no grant is made or implied here.** The procedures arrived from the unlicensed source repository and are distinct from MAM-basics' own `doc/` prose |
| `book-of-job/character-sets.json` | the declared character set of the quirk records' forms, with Ben Denckla's approval in his words | MAM-basics' own work, so GPL-3.0. It names characters and quotes no manuscript or edition |
| `gh-pages/israel-bible-review/`, except `img/` | Ben Denckla's review of *The Israel Bible*, `index.html`, which `py/author_misc/israel_bible_review_index.py` generates from `in/israel-bible-review/`, and its stylesheet. Until 2026-11-11 the page was `gh-pages/MAM-with-doc/misc/review_of_israel_bible.html`, under the `gh-pages/MAM-with-doc/` row above by its place alone | GPL-3.0 for the page and its stylesheet, as for the pages in the `gh-pages/post-stress-meteg/` row above: Ben Denckla's decision of 2026-11-11, which `in/israel-bible-review/README.md`, "Open decisions", records. The Hebrew forms the page quotes keep the terms of their sources |
| `gh-pages/israel-bible-review/img/` | one crop, of Deuteronomy 3:22's atom from page 457 of the PDF of *The Israel Bible* | **the rights holder's; no grant is made or implied here.** The crop is reproduced as evidence for the review that displays it |
| `in/israel-bible-review/` | the review's inputs: its text in Markdown, `review.md`, with its footnotes and two tables of forms; `forms.json`, the forms of the tour's other rows; and the folder's README | GPL-3.0, by the same decision of Ben Denckla's, as for the page these files generate. The Hebrew forms the files quote keep the terms of their sources |
| `gh-pages/morphhb-corrections/` | the page "Where morphhb defies or resolves WLC", `index.html`, and its stylesheet, `style.css`, both of which `py/author_misc/morphhb_corrections_index.py` generates, the page from `in/morphhb-verdicts-2026-11-16/` and `in/morphhb-corrections-2026-11-13/`. It presents Claude's verdicts of 2026-11-16 and a report of Claude's analysis, dated 2026-11-13, and is not listed in the site index | GPL-3.0 for the page, by Ben Denckla's decision of 2026-11-15. The forms it quotes, morphhb's lemmas and morphs, and the commit messages, issues and comments it quotes keep the terms that the `in/morphhb-corrections-2026-11-13/` row below gives them |
| `in/morphhb-corrections-2026-11-13/` | 29 of the 387 files of a report of Claude's analysis, dated 2026-11-13, of which of WLC's readings morphhb corrects, copied byte for byte on 2026-11-15: its README, the 27 `out/` files that `gh-pages/morphhb-corrections/index.html` read when they were copied, and its fetch log; and `what-is-left-out.md`, which lists the report's other files | GPL-3.0, by Ben Denckla's decision of 2026-11-15, as for the review's inputs in the `in/israel-bible-review/` row above. The forms the files quote keep their sources' terms: WLC's are in the public domain, as the `in/wlc420/`, `in/wlc422/` row above states; MAM's are under CC-BY-SA 4.0; the UXLC's keep tanach.us's terms, as the `in/UXLC-39/` row above states; and the review's keep the terms of the `gh-pages/israel-bible-review/` row above. morphhb's lemmas and morphs are the Open Scriptures Hebrew Bible's, under CC BY 4.0, as each of its book files states, and the commit messages, issues and comments that the files quote keep their authors' terms |
| `in/morphhb-verdicts-2026-11-16/` | `verdicts.json`, Claude's verdicts of 2026-11-16 on the words of morphhb that the report in the row above judged or listed: each word's forms, morphhb's lemma and morph, the report's verdict, the verdict by the definitions of `gh-pages/morphhb-corrections/index.html`, which takes every list and count of words from the file, and its reason | GPL-3.0, on the terms of the `gh-pages/morphhb-corrections/` row above. The forms and analyses the file quotes keep their sources' terms, as the `in/morphhb-corrections-2026-11-13/` row above gives them |
| `bhsa-corrections/in/etcbc-bhsa-README.md`, `bhsa-corrections/in/etcbc-bhsa-tf-listing.json`, `bhsa-corrections/in/etcbc-bhsa-tf2021-listing.json` | the README of the ETCBC's repository ETCBC/bhsa at its commit `4db00e21`, and the GitHub API's listings of that repository's `tf/` and `tf/2021/` folders at the same commit, which give each data file's size and Git blob SHA-1; byte for byte as a Claude session fetched them on 2026-11-13 | The README is the ETCBC's, under the CC BY-NC 4.0 that it states for the data. The listings are GitHub's responses describing that repository, and state no terms. **No grant is made or implied here** |
| `bhsa-corrections/out/` | 80 of the 82 output files of Claude's study, dated 2026-11-13, of where the ETCBC's analysis in the BHSA, version 2021, departs from the BHSA's own written text, copied byte for byte on 2026-11-17: the study's cases, tables, scan summaries, checks and fetch log, the reviews that its sub-agents wrote, and, under `out/docs/`, the text of twelve pages of the ETCBC's documentation of the BHSA. `bhsa-corrections/ON-ICE.md` lists what was left out | Wherever a file quotes or derives from the BHSA or its documentation, the ETCBC's, under CC BY-NC 4.0: the BHSA's README, `bhsa-corrections/in/etcbc-bhsa-README.md`, and the documentation's home page, whose text is `bhsa-corrections/out/docs/index.txt`, state that licence, and ask that the data be cited by its persistent identifier, DOI 10.17026/dans-z6y-skyh, and not be used commercially without consent. GitHub's licence field for ETCBC/bhsa says MIT; this row follows the README. **No grant is made or implied here** over that material. The prose of the sub-agents' reviews and the study's own records, such as its fetch log, are MAM-basics' own work, so GPL-3.0. The forms the files quote from other texts keep their sources' terms: WLC's are in the public domain, as the `in/wlc420/`, `in/wlc422/` row above states; MAM's are under CC-BY-SA 4.0; the UXLC's keep tanach.us's terms, as the `in/UXLC-39/` row above states; and the forms of Ben Denckla's review of *The Israel Bible* keep the terms of the `gh-pages/israel-bible-review/` row above |
| `bhsa-corrections/README.md`, `bhsa-corrections/ON-ICE.md`, `bhsa-corrections/scripts.zip`, `bhsa-corrections/in/fetch_log.jsonl` | the study's report, Claude-written, byte for byte as of 2026-11-13; the note on what the directory holds and leaves out and how to return to the work, Claude-written; the archive of the study's 49 scripts and its README template; and a copy of the study's fetch log | MAM-basics' own work, so GPL-3.0. What the report and the README template quote from the BHSA keeps CC BY-NC 4.0, as the `bhsa-corrections/out/` row above gives it, and the forms they quote from other texts keep the terms that row gives them |
| `gh-pages/holman/`, except its three image directories | generated reports presenting Daniel Holman's ketiv/qere review and his suggested corrections to the UXLC and MAM | Holman's; **no grant is made or implied here.** The reports reproduce the review data and the address-free email derivatives under `holman/` below rather than placing either body of work under MAM-basics' GPL-3.0 license |
| `gh-pages/holman/img/`, `gh-pages/holman/uxlc_img/`, `gh-pages/holman/mam_img/` | 154 images extracted from Holman's ketiv/qere review, the images attached to his UXLC-correction emails, and the 34 crops attached to his MAM-suggestion emails | **each rights holder's; no grant is made or implied here.** The review images and the email attachments are reproduced as evidence for the corresponding reports, not as material MAM-basics may license |
| `holman/docs-not-served/`, `holman/emails/` | the extracted 77-row ketiv/qere review data, Holman's MAM-suggestion extract, the address-free derivatives of his UXLC-correction emails, and the reports' supporting source data | Holman's; **no grant is made or implied here.** The raw `.eml` files are deliberately untracked because their headers contain correspondents' addresses; the stricter MAM-suggestion extraction tracks no message body at all |
| `holman/data/` | atom locations and canonical forms derived from the UXLC | tanach.us's, inherited from the UXLC data that supplies them; **no grant is made or implied here** |
| `holman/out/` | phenomenon-search reports over MAM and UXLC data | MAM's CC-BY-SA 4.0 and tanach.us's terms, inherited from the data the reports analyze; **no grant is made or implied here** |
| `holman/assets/`, `holman/doc/` | authored report stylesheets and scripts, and documentation of the Holman work | MAM-basics' own work, so GPL-3.0 |
| `holman/io/table_row_github_issues.json` | cached state and labels from the `bdenckla/holman-ketiv-qere` issue tracker | the issue tracker records are data about that tracker; **no grant is made or implied here** |
| `gh-pages/clc/` | the generated CLC pages, their index and their notes JSON, which moved here from `gh-pages/uxlc/clc/` on 2026-10-08 | Ben Denckla's; **no grant is made or implied here.** The pages came from the former `bdenckla/UXLC-utils` repository, which had no blanket licence, and moving them within this repository does not silently place them under MAM-basics' GPL-3.0 licence. The UXLC text they display keeps tanach.us's terms below |
| `gh-pages/uxlc/`, except `img/` and `amb-early-mtg/img/` | the generated features-of-interest catalog and ambiguous-early-meteg survey, with their stylesheets and scripts, among them the stylesheet that the CLC pages in `gh-pages/clc/` load, and the seven generated stubs left at the addresses the CLC pages had before 2026-10-08 | Ben Denckla's; **no grant is made or implied here.** The former `bdenckla/UXLC-utils` repository had no blanket licence, so moving these pages does not silently place them under MAM-basics' GPL-3.0 licence. The UXLC text they display keeps tanach.us's terms below |
| `gh-pages/uxlc/img/`, `gh-pages/uxlc/amb-early-mtg/img/` | crops from the Leningrad Codex and other manuscripts, plus printed editions including BHS and Sassoon 1053 | **each rights holder's; no grant is made or implied here.** The crops are reproduced as evidence for the corresponding UXLC and CLC pages, not as material MAM-basics may license |
| `uxlc/in/`, except `uxlc/in/UXLC-misc/2026.04.01-map-to-book-of-job.json` | UXLC XML, related Tanach XML, the tanach.us note pages, change records and hand-corrected overrides | tanach.us's terms, inherited from the UXLC material. The existing `in/UXLC-39/` and `in/UXLC-misc/` rows state the relevant source terms; **no grant is made or implied here** |
| `uxlc/in/UXLC-misc/2026.04.01-map-to-book-of-job.json`, `uxlc/out/`, `uxlc/data/lci_augrecs.json` | derived UXLC lookup tables, change reports, word lists and the Job-change mapping. Most files are script-regenerable. `uxlc/out/Possible false early meteg marks.code-search` and its CSV result are Ben-written saved-search records; `map-changes-to-book-of-job.md` was deleted on 2026-09-04 after its substance moved into `py/main_map_changes_to_book_of_job.py`'s docstring | tanach.us's terms for material derived from the UXLC; Ben Denckla's terms for the compilation. **No grant is made or implied here** |
| `uxlc/doc/` | the CLC design document and skeleton plan | Ben Denckla's; **no grant is made or implied here.** The documents arrived from the former unlicensed source repository and are distinct from MAM-basics' own `doc/` prose |

Whole scans of printed editions are still not in this repository, and the indexes under
`in/scan-pages/` are not a substitute for them. See [`doc/scan-pages.md`](doc/scan-pages.md). The
124 crops under the three `gh-pages/wlc/*/img/` directories are the exception: each shows a few
words or a few lines. This paragraph opened "Scans of printed editions are **not** in this
repository" until 2026-08-12, and the arrival of those 124 crops that day is what made the
sentence false.

## The MAM statement, repeated verbatim

What follows is the license and attribution statement from the former MAM Google spreadsheet, which
became a frozen historical archive on September 12, 2026. The statement is copied without change.
Here it applies to the MAM paths named in the table above, not to everything in MAM-basics; in it,
ignore the references to "in this spreadsheet" (English) and שבגליון הנתונים הזה (Hebrew). Each of
the landed `MAM-parsed/`, `MAM-simple/`, `MAM-with-doc/`, `MAM-for-Sefaria/`, `MAM-OSIS/` and
`Phonetic-MAM/` product directories, and `MAM-morphhb/`, holds a `LICENSE.md` that repeats the
statement after a short
preface saying that it applies equally to the data in that directory, or, for `MAM-with-doc/`, the
edition MAM-basics publishes from `gh-pages/MAM-with-doc/`, or, for `Phonetic-MAM/`, the MAM text
and its derivative display in `Phonetic-MAM/data/` and the MAM Hebrew that
`Phonetic-MAM/examples/display.json` quotes. The preface in `MAM-OSIS/LICENSE.md` excepts the
historical `MAM-OSIS/MAPM-orig/` and `MAM-OSIS/MAPM-orig-24/` files, which retain the separate
CC-BY-SA 3.0 notice recorded above. The preface in `MAM-with-doc/LICENSE.md` excepts the crops under
`gh-pages/MAM-with-doc/misc/img/`, which keep the terms the table records for them. `Yeivin-ITM/LICENSE.md` does not repeat the statement,
because that product holds no MAM text; it restates what the table records for its files.

----
License:

"Miqra according to the Masorah" as found in this spreadsheet was prepared by Seth (Avi) Kadish
from materials that he originally developed at Hebrew Wikisource,
with major technical assistance from Erel Segal-Halevi and Benjamin Denckla.
All of the material is available under the CC-BY-SA 4.0 license, which is found at the following link:

[CC-BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

Attribution:

Attribution in English and all languages other than Hebrew shall be to "Hebrew Wikisource" (or an equivalent translation) with a direct link to the following page:

[Miqra according to the Masorah](https://en.wikisource.org/wiki/User:Dovi/Miqra_according_to_the_Masorah#beginning)

<!-- No non-Dovi equivalent currently exists for this page on en.wikisource.org. -->

----
רשיון:

"מקרא על פי המסורה" שבגליון הנתונים הזה הוכן ע"י אבי קדיש, על בסיס חומר קיים מהפרויקט שכבר הכין באתר ויקיטקסט, ובעזרת תמיכה טכנית מכרעת מאת אראל סגל-הלוי ובנימין דנקלה. כל החומר מוגש תחת הרשיון Creative Commons ייחוס-שיתוף זהה 4.0, שנמצא בקישור הבא:

[ייחוס-שיתוף זהה 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.he)

ייחוס:

הייחוס בעברית יהיה ל"ויקיטקסט" ביחד עם קישור ישיר לדף שבקישור הבא:

[מקרא על פי המסורה](https://he.wikisource.org/wiki/%D7%9E%D7%A7%D7%A8%D7%90_%D7%A2%D7%9C_%D7%A4%D7%99_%D7%94%D7%9E%D7%A1%D7%95%D7%A8%D7%94#%D7%A8%D7%90%D7%A9)

## The CC0 1.0 dedication, repeated verbatim

What follows is the CC0 1.0 Universal legal code, copied without change from the root `LICENSE`
of `bdenckla/wlc-utils`, where it stood over that repository's whole corpus until 620 of its files
were copied into MAM-basics on 2026-08-12. It is fenced because its indentation carries meaning.
**It dedicates the paths the table above marks CC0, and no others** — in particular it reaches
none of the vendored material, and its own clause 4(c) says as much: the affirmer "disclaims
responsibility for clearing rights of other persons that may apply to the Work".

```
Creative Commons Legal Code

CC0 1.0 Universal

    CREATIVE COMMONS CORPORATION IS NOT A LAW FIRM AND DOES NOT PROVIDE
    LEGAL SERVICES. DISTRIBUTION OF THIS DOCUMENT DOES NOT CREATE AN
    ATTORNEY-CLIENT RELATIONSHIP. CREATIVE COMMONS PROVIDES THIS
    INFORMATION ON AN "AS-IS" BASIS. CREATIVE COMMONS MAKES NO WARRANTIES
    REGARDING THE USE OF THIS DOCUMENT OR THE INFORMATION OR WORKS
    PROVIDED HEREUNDER, AND DISCLAIMS LIABILITY FOR DAMAGES RESULTING FROM
    THE USE OF THIS DOCUMENT OR THE INFORMATION OR WORKS PROVIDED
    HEREUNDER.

Statement of Purpose

The laws of most jurisdictions throughout the world automatically confer
exclusive Copyright and Related Rights (defined below) upon the creator
and subsequent owner(s) (each and all, an "owner") of an original work of
authorship and/or a database (each, a "Work").

Certain owners wish to permanently relinquish those rights to a Work for
the purpose of contributing to a commons of creative, cultural and
scientific works ("Commons") that the public can reliably and without fear
of later claims of infringement build upon, modify, incorporate in other
works, reuse and redistribute as freely as possible in any form whatsoever
and for any purposes, including without limitation commercial purposes.
These owners may contribute to the Commons to promote the ideal of a free
culture and the further production of creative, cultural and scientific
works, or to gain reputation or greater distribution for their Work in
part through the use and efforts of others.

For these and/or other purposes and motivations, and without any
expectation of additional consideration or compensation, the person
associating CC0 with a Work (the "Affirmer"), to the extent that he or she
is an owner of Copyright and Related Rights in the Work, voluntarily
elects to apply CC0 to the Work and publicly distribute the Work under its
terms, with knowledge of his or her Copyright and Related Rights in the
Work and the meaning and intended legal effect of CC0 on those rights.

1. Copyright and Related Rights. A Work made available under CC0 may be
protected by copyright and related or neighboring rights ("Copyright and
Related Rights"). Copyright and Related Rights include, but are not
limited to, the following:

  i. the right to reproduce, adapt, distribute, perform, display,
     communicate, and translate a Work;
 ii. moral rights retained by the original author(s) and/or performer(s);
iii. publicity and privacy rights pertaining to a person's image or
     likeness depicted in a Work;
 iv. rights protecting against unfair competition in regards to a Work,
     subject to the limitations in paragraph 4(a), below;
  v. rights protecting the extraction, dissemination, use and reuse of data
     in a Work;
 vi. database rights (such as those arising under Directive 96/9/EC of the
     European Parliament and of the Council of 11 March 1996 on the legal
     protection of databases, and under any national implementation
     thereof, including any amended or successor version of such
     directive); and
vii. other similar, equivalent or corresponding rights throughout the
     world based on applicable law or treaty, and any national
     implementations thereof.

2. Waiver. To the greatest extent permitted by, but not in contravention
of, applicable law, Affirmer hereby overtly, fully, permanently,
irrevocably and unconditionally waives, abandons, and surrenders all of
Affirmer's Copyright and Related Rights and associated claims and causes
of action, whether now known or unknown (including existing as well as
future claims and causes of action), in the Work (i) in all territories
worldwide, (ii) for the maximum duration provided by applicable law or
treaty (including future time extensions), (iii) in any current or future
medium and for any number of copies, and (iv) for any purpose whatsoever,
including without limitation commercial, advertising or promotional
purposes (the "Waiver"). Affirmer makes the Waiver for the benefit of each
member of the public at large and to the detriment of Affirmer's heirs and
successors, fully intending that such Waiver shall not be subject to
revocation, rescission, cancellation, termination, or any other legal or
equitable action to disrupt the quiet enjoyment of the Work by the public
as contemplated by Affirmer's express Statement of Purpose.

3. Public License Fallback. Should any part of the Waiver for any reason
be judged legally invalid or ineffective under applicable law, then the
Waiver shall be preserved to the maximum extent permitted taking into
account Affirmer's express Statement of Purpose. In addition, to the
extent the Waiver is so judged Affirmer hereby grants to each affected
person a royalty-free, non transferable, non sublicensable, non exclusive,
irrevocable and unconditional license to exercise Affirmer's Copyright and
Related Rights in the Work (i) in all territories worldwide, (ii) for the
maximum duration provided by applicable law or treaty (including future
time extensions), (iii) in any current or future medium and for any number
of copies, and (iv) for any purpose whatsoever, including without
limitation commercial, advertising or promotional purposes (the
"License"). The License shall be deemed effective as of the date CC0 was
applied by Affirmer to the Work. Should any part of the License for any
reason be judged legally invalid or ineffective under applicable law, such
partial invalidity or ineffectiveness shall not invalidate the remainder
of the License, and in such case Affirmer hereby affirms that he or she
will not (i) exercise any of his or her remaining Copyright and Related
Rights in the Work or (ii) assert any associated claims and causes of
action with respect to the Work, in either case contrary to Affirmer's
express Statement of Purpose.

4. Limitations and Disclaimers.

 a. No trademark or patent rights held by Affirmer are waived, abandoned,
    surrendered, licensed or otherwise affected by this document.
 b. Affirmer offers the Work as-is and makes no representations or
    warranties of any kind concerning the Work, express, implied,
    statutory or otherwise, including without limitation warranties of
    title, merchantability, fitness for a particular purpose, non
    infringement, or the absence of latent or other defects, accuracy, or
    the present or absence of errors, whether or not discoverable, all to
    the greatest extent permissible under applicable law.
 c. Affirmer disclaims responsibility for clearing rights of other persons
    that may apply to the Work or any use thereof, including without
    limitation any person's Copyright and Related Rights in the Work.
    Further, Affirmer disclaims responsibility for obtaining any necessary
    consents, permissions or other rights required for any use of the
    Work.
 d. Affirmer understands and acknowledges that Creative Commons is not a
    party to this document and has no duty or obligation with respect to
    this CC0 or use of the Work.
```
