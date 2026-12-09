# Updates to the meteg-after-silluq documentation search

State: open, first entry 2026-09-12.

This file corrects `doc/meteg-after-silluq-search-in-mam-documentation.md`, a finished report
that is left exactly as written.

## 1 Kings 7:37: Simanim means the Simanim Tanakh

Recorded by Codex on 2026-09-12. This entry corrects two passages: the 1 Kings 7:37 row of
finding 1 and the paragraph immediately after that table. Both passages say that MAM's note
identifies the Simanim Tiqqun. At both passages, “the Simanim Tiqqun” should read “the Simanim
Tanakh.”

The mirrored public introduction at `in/mam-ws-intro/appendices.mediawiki` defines `סימנים`,
under the list of editions based on the Aleppo Codex, as `תנ"ך סימנים (פלדהיים תשס"ח)`. The
introduction therefore identifies the edition directly; no inference about the Simanim Tiqqun's
haftarot is needed.

Product axis: this correction changes documentation only and reaches no generator or product.
Act axis: this update file preserves the finished report rather than rewriting it; no
outward-facing act, destructive local act, external configuration write or receipt rewrite
occurred.

## CoS print citation for 1 Kings 7:37

Recorded from Ben's citation style on 2026-09-21. The source passage beginning “Ben cites the
passage as chapter 8 section 47, page 355, print footnote 54” and its recapitulation beginning
“Breuer's print page and footnote numbers. Ben's citation is chapter 8 section 47, page 355,
footnote 54” should read: “Breuer, CoS, ch. 8 §47, footnote 54 (p. 355 in the Wengrov English
translation).” The chapter, section and footnote
numbers precede the parenthesized page number because only the page number belongs specifically
to the Wengrov English translation.

## CoS print citation for 1 Kings 7:37: section 46, not section 47

Recorded by Claude on 2026-12-09. This entry corrects the section number in the 2026-09-21 entry
“CoS print citation for 1 Kings 7:37”. The 2026-09-21 entry's reading, “Breuer, CoS, ch. 8 §47,
footnote 54 (p. 355 in the Wengrov English translation),” should read “Breuer, CoS, ch. 8 §46,
footnote 54 (p. 355 in the Wengrov English translation).” That §46 form is the cumulative
corrected reading of both finished-report passages that the 2026-09-21 entry corrects: the
passage beginning “Ben cites the passage as chapter 8 section 47” and its recapitulation
beginning “Breuer's print page and footnote numbers.” The footnote number and the page number
stand.

The scans of pages 354 and 355 of the Wengrov English translation, `C354-P1-C8-Ga-aya.jpg` and
`C355-P1-C8-Ga-aya.jpg` in the scan archive's folder `The Cantillation of Scripture - English/`,
were checked on 2026-12-09. Section 46 begins on page 354, and section 47 begins on page 355
directly below the paragraph that ends with the marker of footnote 54, so the marker is in
section 46. The running head of page 355 reads “8. 47”, for the section that begins on that
page, although the page opens in section 46. The finished report's OCR evidence agrees: its item
beginning “Breuer's print page and footnote numbers” says that the OCR attaches the note, as
[^81], to section 46's closing sentence.

Ben chose this correction on 2026-12-09. The same correction was made in the `hebrew-prose`
skill's references `rendered-prose.md` and `sources-and-corpora.md`, in
`py/author_site/post_stress_meteg_post_silluq_page.py` and the page it generates,
`gh-pages/post-stress-meteg/post-stress-meteg-post-silluq.html`, and in the maintained report
`doc/meteg-after-silluq-psalms-72-15.md`.

## 1 Kings 7:37: MAM's apparatus and body text

Recorded by Codex on 2026-09-21 from MAM's tracked source for 1 Kings 7:37 and the general
editorial policy in chapter 5 of MAM's introduction.

**Apparatus evidence.** MAM's note reports both manuscript readings. The Aleppo Codex has two
strokes, the silluq and a later meteg; the Leningrad Codex has the silluq alone.

**Body text.** MAM has the complete form **לְכֻלָּֽהְנָֽה׃** in its body text and therefore
follows the Aleppo Codex here.

**Editorial inference.** MAM's general policy is to follow the Aleppo Codex. MAM diverges when a
specific editorial policy requires a form contrary to the Aleppo Codex or, in a rare case, when
the Aleppo Codex is fairly clearly erroneous or fairly clearly outside the manuscript tradition
of which the Aleppo Codex is generally the greatest example. Because meteg after silluq is so
rare, such a judgment is difficult here. MAM therefore retains its default and follows the
Aleppo Codex.

## 1 Kings 7:37: the Simanim Tanakh's silent sheva and wide he

Ben reported on 2026-09-23 that in the Simanim Tanakh (page 573) at 1 Kings 7:37,
**לְכֻלָּֽהְנָֽה**, the simple sheva under the medial he is silent and the he has its wide form.
Ben's interpretation is that the wide he identifies the letter as consonantal where confusion
might otherwise arise. In that respect the wide form functions somewhat like a mappiq without
the edition adding a literal mappiq. Ben further suggested that avoidance of a literal mappiq
may reflect reluctance to depart too far from the Masoretic or manuscript tradition. The
functional comparison and the reason for avoiding mappiq are recorded as Ben's interpretation,
not as a published Simanim editorial rule.

## Finding 11.5: narrative romanizations should use `pataḥ`, `ḥataf` and `deḥi`

Recorded by Codex on 2026-09-13. A fresh census of the finished search report found 1 `patax`
site, 2 `patah` sites, 6 `xataf` sites, 3 `hataf` sites and 4 `dexi` sites. The corrected
readings are:

1. In finding 1's Deuteronomy 5:6 Classification cell, “the עליון's patah and revia” should read
   “the עליון's pataḥ and revia.”
2. In finding 2's category label “31: a hataf against a sheva after a meteg,” `hataf` should read
   `ḥataf`.
3. In the paragraph beginning “`.novc/mas_a_stress_after_census.py` counts,” `xataf` should read
   `ḥataf`, `patax` should read `pataḥ`, and both `dexi` sites should read `deḥi`.
4. In items 7 and 8 of the twelve-item list that follows that paragraph, `dexi` should read
   `deḥi` in each item.
5. In the paragraph beginning “So, relative to Phonetic MAM,” both `xataf` sites should read
   `ḥataf`.
6. In the table that follows that paragraph, the Genesis 6:20, Genesis 10:22 and Genesis 11:6
   cells saying “a xataf syllable” should say “a ḥataf syllable”; the Psalms 12:6 cell should say
   “the furtive pataḥ”; and the Psalms 27:11 and Psalms 60:9 cells should each say “before the
   ḥataf.”

The finished search report's substantive bytes match historical blob
`5c4aaf4c61d8f66f95caf65c48a37a9c1d735fba`; its only additional line is the authorized update
pointer.

## Finding 1 Classification cells should name the two codices

Recorded by Codex on 2026-09-12. This entry corrects 23 bare codex abbreviations in 22 of
finding 1's 31 Classification cells. Each Classification cell was checked individually against
its Reference, Template, Target and Note fields. In every listed cell, `L` means the LC and `A`
means the Aleppo Codex. The remaining nine Classification cells contain neither abbreviation.

The corrected readings are:

| Reference | Original Classification cell | Corrected reading |
|---|---|---|
| Genesis 32:24 | “different: L lacks the silluq (one U+05BD at issue)” | “different: the LC lacks the silluq (one U+05BD at issue)” |
| Exodus 32:17 | “different: L lacks the silluq; the target's other U+05BD is a meteg before the stress” | “different: the LC lacks the silluq; the target's other U+05BD is a meteg before the stress” |
| Leviticus 26:28 | “different: L and B lack the silluq; ש has a meteg before the stress and the silluq” | “different: the LC and B lack the silluq; ש has a meteg before the stress and the silluq” |
| Numbers 27:9 | “different: L lacks the silluq” | “different: the LC lacks the silluq” |
| Deuteronomy 5:16, `תִּֿרְצָ֖ח` | “different: dual cantillation, tipcha and silluq on one letter; L has one stroke for both” | “different: dual cantillation, tipcha and silluq on one letter; the LC has one stroke for both” |
| Deuteronomy 5:16, `תִּֿנְאָ֑ף` | “different: dual cantillation, atnach and silluq on one letter, L in the reverse order” | “different: dual cantillation, atnach and silluq on one letter, the LC in the reverse order” |
| Deuteronomy 10:15 | “different: L lacks the silluq” | “different: the LC lacks the silluq” |
| Deuteronomy 12:2 | “different: L lacks the silluq” | “different: the LC lacks the silluq” |
| Deuteronomy 23:12 | “different: L lacks the silluq; the target's other U+05BD is a meteg before the stress” | “different: the LC lacks the silluq; the target's other U+05BD is a meteg before the stress” |
| Deuteronomy 23:18 | “different: L lacks the silluq” | “different: the LC lacks the silluq” |
| 1 Kings 7:37 | “THE PHENOMENON: A has two strokes, silluq then ga'ya; L, the printed editions, Koren, the Simanim Tiqqun and Mechon Mamre have the silluq alone” | “THE PHENOMENON: the Aleppo Codex has two strokes, silluq then meteg; the LC, the printed editions, Koren, the Simanim Tanakh and Mechon Mamre have the silluq alone” |
| Jeremiah 48:22 | “unrelated: a spot beside A's silluq makes it look like tevir” | “unrelated: a spot beside the Aleppo Codex's silluq makes it look like tevir” |
| Obadiah 1:16 | “different: L has its one U+05BD on another syllable (silluq position)” | “different: the LC has its one U+05BD on another syllable (silluq position)” |
| Obadiah 1:17 | “different: L lacks the silluq; the target's other U+05BD is a meteg before the stress” | “different: the LC lacks the silluq; the target's other U+05BD is a meteg before the stress” |
| Psalms 15:2 | “different: L has its one U+05BD on another syllable (silluq position)” | “different: the LC has its one U+05BD on another syllable (silluq position)” |
| Psalms 15:3 | “different: L has its one U+05BD on another syllable (silluq position)” | “different: the LC has its one U+05BD on another syllable (silluq position)” |
| Psalms 17:14 | “different: L has its one U+05BD on another syllable; the manuscript MAM's sigla call גסטר1 has a meteg before the stress and the silluq” | “different: the LC has its one U+05BD on another syllable; the manuscript MAM's sigla call גסטר1 has a meteg before the stress and the silluq” |
| Psalms 18:10 | “unrelated: L has its silluq to the right of the vowel (glyph placement)” | “unrelated: the LC has its silluq to the right of the vowel (glyph placement)” |
| Psalms 19:7 | “different: L has one U+05BD on the first syllable, read either as the silluq misplaced or as a meteg with the silluq lacking” | “different: the LC has one U+05BD on the first syllable, read either as the silluq misplaced or as a meteg with the silluq lacking” |
| Psalms 25:22 | “different: L has a meteg and lacks the silluq” | “different: the LC has a meteg and lacks the silluq” |
| Psalms 98:8 | “different: A has its one U+05BD on another syllable (silluq position)” | “different: the Aleppo Codex has its one U+05BD on another syllable (silluq position)” |
| Proverbs 6:16 | “unrelated: a spot beside A's silluq” | “unrelated: a spot beside the Aleppo Codex's silluq” |

The 1 Kings 7:37 corrected reading carries forward this file's earlier correction from “the
Simanim Tiqqun” to “the Simanim Tanakh”; this entry also expands `A` and `L` and corrects analytic
`ga'ya` to `meteg`. The Reference, Template, Target and Note columns remain as written source
material. Finding 11.2's category label and later prose are outside this subunit and remain
uncorrected.

The classification reads “silluq then meteg”; this is analytic prose, not a quotation retaining
`ga'ya`.

Product axis: this correction changes documentation only and reaches no generator or product.
Act axis: this update file preserves the finished report rather than rewriting it; no
outward-facing act, destructive local act, external configuration write or receipt rewrite
occurred.

## Analytic `ga'ya` terminology should read `meteg`

Recorded by Codex on 2026-09-12. This entry corrects six passages in the finished report's
analytic voice. The six corrected readings are:

1. The finding 2 category label “23: L has a ga'ya to the right of its vowel (glyph placement)”
   should read “23: L has a meteg to the right of its vowel (glyph placement).”
2. The finding 2 category label “16: a maqaf compound with a ga'ya against an accented atom”
   should read “16: a maqaf compound with a meteg against an accented atom.”
3. The finding 2 category label “12: a ga'ya present or absent, or its letter, in one manuscript”
   should read “12: a meteg present or absent, or its letter, in one manuscript.”
4. The finding 2 category label “6: two ga'yot before the stress in one manuscript or printing”
   should read “6: two metegs before the stress in one manuscript or printing.”
5. The finding 4 statement beginning “Every other roster chanted word that MAM has with the
   ga'ya after the accent” should read “Every other roster chanted word that MAM has with the
   meteg after the accent.”
6. The fifth item under “What could not be verified,” beginning “a passage that describes a
   silluq with a ga'ya after it,” should read “a passage that describes a silluq with a meteg
   after it.”

These six passages use the report's analytic voice, for which the report's opening vocabulary
note declares “meteg.” The passages that report MAM's introduction, Yeivin's `gaʿya`, or
Breuer's `ga'aya` remain unchanged. All twelve `ga'ya` sites in
`doc/foi-mtgmtg-empty-cell.md` also remain unchanged because each reports Yeivin or his
categories. Finding 11.5's choice was recorded on 2026-09-13 in
[review-findings-2026-09-10-update.md](https://github.com/bdenckla/MAM-basics/blob/6d3426fda4176a9a69f948761490988d8ba43e25/doc/review-findings-2026-09-10-update.md): use `ḥataf` in narrative Unicode prose and `xataf` in
ASCII-oriented contexts.

Product axis: this correction changes documentation only and reaches no generator or product.
Act axis: this update file preserves the finished report rather than rewriting it; no
outward-facing act, destructive local act, external configuration write or receipt rewrite
occurred.

## Finding 2's 23-call category label should name the LC

Recorded by Codex on 2026-09-12. This entry corrects the finding 2 category label “23: L has a
ga'ya to the right of its vowel (glyph placement).” The label is the report's analytic voice,
and `L` in this label means the LC. Carrying forward the earlier correction from `ga'ya` to
`meteg`, the cumulative corrected reading is “23: the LC has a meteg to the right of its vowel
(glyph placement).”

This correction applies only to that category label. Finding 11.2's later prose remains
uncorrected. The finished source report's substantive bytes match historical blob
`5c4aaf4c61d8f66f95caf65c48a37a9c1d735fba`; its only additional line is the authorized update
pointer.

Product axis: this correction changes documentation only and reaches no generator or product.
Act axis: this update file preserves the finished report rather than rewriting it; no
outward-facing act, destructive local act, external configuration write or receipt rewrite
occurred.

## Finding 2 parse-failure Judgment cells should name the two codices

Recorded by Codex on 2026-09-12. This entry corrects seven bare codex abbreviations in seven
Judgment cells of finding 2's 26-row parse-failure table. Each Judgment cell was checked
individually against its Reference, String and Why the parse failed fields. In every listed cell,
`L` means the LC and `A` means the Aleppo Codex. The remaining 19 Judgment cells contain neither
abbreviation.

The corrected readings are:

| Reference | Original Judgment cell | Corrected reading |
|---|---|---|
| Genesis 2:6 | “L's four-atom compound; the silluq is on the last atom's final syllable and the metegs stand two or more syllables before it” | “the LC's four-atom compound; the silluq is on the last atom's final syllable and the metegs stand two or more syllables before it” |
| Numbers 31:32 | “L's compound; metegs on the first atom and on the last atom's stressed final syllable” | “the LC's compound; metegs on the first atom and on the last atom's stressed final syllable” |
| Deuteronomy 33:28 | “L's compound; metegs on the first atom and on the last atom's one syllable” | “the LC's compound; metegs on the first atom and on the last atom's one syllable” |
| Job 23:5 | “A's compound; metegs on the middle atom and on the last atom's one syllable” | “the Aleppo Codex's compound; metegs on the middle atom and on the last atom's one syllable” |
| Esther 9:22 | “L's plene form; metegs on the first and the stressed final syllable, not adjacent” | “the LC's plene form; metegs on the first and the stressed final syllable, not adjacent” |
| Ezra 8:36 | “L's compound; metegs on the middle atom and on the last atom's stressed final syllable” | “the LC's compound; metegs on the middle atom and on the last atom's stressed final syllable” |
| Nehemiah 11:30 | “L's compound; metegs on the middle atom and on the last atom's stressed final syllable” | “the LC's compound; metegs on the middle atom and on the last atom's stressed final syllable” |

This correction applies only to the Judgment column of the 26-row parse-failure table. The
Reference, String and Why the parse failed columns remain as written, and finding 11.2's prose
after that table remains uncorrected. The finished source report's substantive bytes match
historical blob `5c4aaf4c61d8f66f95caf65c48a37a9c1d735fba`; its only additional line is the
authorized update pointer.

Product axis: this correction changes documentation only and reaches no generator or product.
Act axis: this update file preserves the finished report rather than rewriting it; no
outward-facing act, destructive local act, external configuration write or receipt rewrite
occurred.

## Finding 11.2: the prose after finding 2 should name the LC

Recorded by Codex on 2026-09-12. This entry completes finding 11.2. It corrects the final five
bare codex abbreviations among the 36 sites that finding 11.2 enumerates: the prose immediately
after finding 2's 26-row parse-failure table and items 3, 5 and 6 of finding 3. Each passage was
checked individually against the report's context and the cited MAM-introduction passage. In all
five uses, `L` means the LC.

The corrected readings are:

1. The paragraph beginning “The 52 NON-verse-final template calls” should end “Breuer's ‘doubts
   with no decision’, the hitpael forms of Yeivin's section 356, the LC's double ga'yot on maqaf
   compounds.”
2. Finding 3's item beginning “`ch2.mediawiki` line 515, in a footnote: Psalms 18:46” should read
   “Psalms 18:46, where the LC has מִֽמִּסְגְּרֽוֹתֵיהֶֽם with three strokes.”
3. Finding 3's item beginning “`ch3.mediawiki` line 1365: MAM's editorial rule” should begin
   “MAM's editorial rule that where the LC has two or more ga'yot in one atom, or in maqaf-joined
   atoms, MAM has one” and should end “the authority there is the Aleppo Codex, not the LC.”
4. Finding 3's item beginning “`ch4.mediawiki` line 518: Psalms 19:7” should read “Psalms 19:7,
   where the LC's one stroke sits on the first syllable.”

Together with the 23 Classification-cell abbreviations, the one category-label abbreviation and
the seven Judgment-cell abbreviations corrected by the earlier entries in this file, these five
uses account for all 36 sites named by finding 11.2. The finished source report's substantive bytes
match historical blob `5c4aaf4c61d8f66f95caf65c48a37a9c1d735fba`; its only additional line is the
authorized update pointer.

Product axis: this correction changes documentation only and reaches no generator or product.
Act axis: this update file preserves the finished report rather than rewriting it; no
outward-facing act, destructive local act, external configuration write or receipt rewrite
occurred.

## Finding 7.2: category totals remain historical results

Ben's decision, 2026-09-13: preserve and explain. This entry corrects the final paragraph
beginning “Re-measure rather than trust.” For finding 2's category partition, the corrected
reading is:

> The totals for the ten ordered predicate categories and the `other` fallback are historical
> results of the 2026-09-09 run. The predicates and their precedence were implemented only in
> `.novc/mas_a_write_doc.py` and were not preserved. The category partition therefore cannot now
> be remeasured exactly from tracked source. This limitation does not declare the totals false.
> The instruction to remeasure continues to apply to figures whose methods remain preserved.

No predicate has been reconstructed and no tracked script has been added. The finished report's
substantive bytes match historical blob `5c4aaf4c61d8f66f95caf65c48a37a9c1d735fba`; its only
additional line is the authorized update pointer.

Product axis: this correction changes documentation only and reaches no generator or product.
Act axis: this update file preserves the finished report rather than rewriting it; no
outward-facing act, destructive local act, external configuration write or receipt rewrite
occurred.

## Historical review family, 2026-11-06

Recorded by Codex at Ben's request. The complete cited family remains in Git history:

- [review-findings-2026-09-10-update.md](https://github.com/bdenckla/MAM-basics/blob/6d3426fda4176a9a69f948761490988d8ba43e25/doc/review-findings-2026-09-10-update.md)
- [review-findings-2026-09-10.md](https://github.com/bdenckla/MAM-basics/blob/6d3426fda4176a9a69f948761490988d8ba43e25/doc/review-findings-2026-09-10.md)
