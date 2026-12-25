# MAM's data and the Sheva-dagesh sidecar compared with three printed editions

The [published comparison](https://bdenckla.github.io/MAM-basics/sheva-dagesh-editions/) presents
the full check of 2026-12-16. Its files are tracked in
[`gh-pages/sheva-dagesh-editions/`](../gh-pages/sheva-dagesh-editions/). The check
compared the [Sheva-dagesh sidecar](../Sheva-dagesh-sidecar/) with Koren, the Simanim
Tanakh and the Simanim Tiqqun at 1,602 sites. A site is one letter of one of MAM's atoms,
in one edition. At each site, Codex found the edition's mark on its scan, without being told
the sidecar's. Of the 1,602, 1,521 stay in the comparison: a dot in a vav is not compared,
by Ben's decision 306-1 A, below. Ben added 6 Koren sites by hand, by his decision 319-2 A,
below, and by his decisions 320-3 A and 320-4 A, below, 1 row compares qamats size. Ben
also added 21 shewa sites in the eight analogues of Ezra 4:15. These make up the 1,549
sites in the original comparison. The sidecar's side is the
sidecar as it is now, by his decision 311-1 A, below. At Ezra 5:8 and at the 25 sites on
the resh of Darius, the outcome “Agree to Disagree” records a retained difference with the
Simanim Tanakh. At the 30 sites on the first of two adjacent kaf letters in a verb of the
root ברך, it records one with Koren.

The eight analogues come from [MAM-basics #398](https://github.com/bdenckla/MAM-basics/issues/398).
On 2026-12-21 Ben asked that the survey include them as follow-up research arising from
the sidecar's Ezra 4:15 entries. Koren and the Simanim Tanakh have a resting shewa after
the guttural at all eight. The Simanim Tiqqun has resting shewa at the five in its pointed
sections. The sidecar rules give resting shewa in both qamats variants of all eight.

After the 2026-12-21 Wikisource refresh, the sidecar rules give resting shewa in both
variants at Ezra 4:15 and in the name at Jeremiah 37:1. Koren and the Simanim Tanakh
agree with the sidecar at all four sites. MAM's documentation note accompanies the two
Ezra rows.

## Files

| File | What it is |
|---|---|
| [`index.html`](../gh-pages/sheva-dagesh-editions/index.html) | The comparison table puts all editions' observations at a MAM atom in one row and displays the rows in verse order. The URL records the active filters, search and image setting. The introduction lists the names and values, including the Pattern filters for the shewa on resh in Darius and the shewa on the first of two adjacent kaf letters in a verb of the root ברך. The introduction and site counts start closed. The Outcome column gives the Weinberg annotations and a disclosure for each relevant MAM documentation note. The page works on GitHub Pages or offline from a clone. |
| [`qamats-variants.html`](../gh-pages/sheva-dagesh-editions/qamats-variants.html) | Results for the letters where the two variants of MAM's qamats template differ in the compared shewa, grouped by the edition's pattern, and for the rows that compare both variants. Each row puts the edition's crop or observed points above the variants. |
| [`sites.json`](../gh-pages/sheva-dagesh-editions/sites.json) | The extract: one row for each site, with the sixteen later records that change the check applied. Its `description` and `vocabulary` say what each field holds. Its `sidecar_word` is the atom with the sidecar's distinctions, in the sidecar's own notation, for the letters that the page shows under each atom. Where MAM's data holds the atom in its qamats template, `qamats_variants` gives both variants, `qamats_atom` the variant or variants that the row compares, and `qamats_pattern` whether that is the edition's pattern. Some rows have `notes`, which say how the row is like others, what MAM's documentation note at its atom says, or why the sidecar retains a difference. `doc_note` gives MAM's documentation note at the row's atom where the thirteenth later record judges that it bears on the row's letter, on the shewa or the dagesh there, on the vowel before it or, at a row that compares a qamats, on that qamats. A row whose `mark` is `qamats` compares the size of a qamats, MAM's data's, in `sidecar_has`, against the edition's. `weinberg_1968` says what Werner Weinberg's article “The Qamāṣ Qāṭān Structures” (1968) says of the row's letter, with the article's section or note and printed page, where the fourteenth later record finds that the article bears on the letter and the row gives no documentation note that cites it. |
| [`img/`](../gh-pages/sheva-dagesh-editions/img/) | 469 crops of the scans, JPEG at quality 90. There is one at each site whose outcome is not agreement in the same notation, and at each site at the 12 letters where the qamats template's variants differ, where the atom and letter have been located. The export also keeps crops where the sidecar's shewa changed to resting before a dagesh qal for MAM-basics #400. A red bar marks the site's letter in checked crops. Koren's marginal qere crops are trimmed so they display at approximately the body type's size. |
| [`controls.js`](../gh-pages/sheva-dagesh-editions/controls.js), [`style.css`](../gh-pages/sheva-dagesh-editions/style.css) | The page's controls and stylesheet, authored by hand after `gh-pages/stress-helpers/`'s. |
| [`paired-scan-checks.json`](paired-scan-checks.json) | Counterpart marks inspected on the scans on 2026-12-21, including the 24 Koren Darius shewas outside the original selection. Each record identifies the full-check site and scan location. |

## Paired coverage

On 2026-12-21 Ben asked for Koren and the Simanim Tanakh to cover the same atoms, so that
a difference in one edition can be inspected alongside what the other prints. The page
groups Koren's two printed atoms at 1 Chronicles 7:18 under MAM's single atom address.
The Simanim Tiqqun appears at sites covered by its scans in the check.

The word locator found the atoms on the scans. The automatic mark reader (AMR) measured
the letters in the sidecar entries and at every varika site. The original comparison
selected every apparent difference, every unfamiliar or uncertain mark and every
site whose atom the locator did not place. It also selected every AMR agreement on a
dagesh qal in the Simanim Tiqqun because a small dagesh ḥazaq there can measure like
a dagesh qal. The check selected 600 other sites at random. Codex then checked the
selected marks on the scans without seeing the sidecar’s marks. The AMR measured only
shewa in Koren. Most AMR agreements stayed in the full-run records. All 25 Simanim Tanakh
Darius shewas were selected as differences, and Koren's one selected agreement was the
random sample's Ezra 5:6. The additional scan check found vocal shewa in Koren at the
other 24.

The export keeps the original comparison in `sites` and supplies missing edition
observations at its atoms in `paired_observations`. Each counterpart records either a
mark checked on the scan, a definite measurement from the full run, or the reason that a
comparison is unavailable. At the dagesh sites the paired check gives the presence of
the dot in Koren, which uses one size. At 2 Kings 4:16 and 4:23 the dot is in Koren's
pointed marginal qere. When a row meets a filter through one edition, the other
editions' observations stay visible. The menus count matching sites, and the summary
counts checked comparisons.

On 2026-12-21 Codex checked the qamats before the shewa at the eleven paired Simanim
Tanakh sites where MAM's two variants give different shewas. Each qamats has the same
short stem as the same-line control listed below. In Micah 2:12 the bet of בצרה has a
visibly longer stem, the edition's qamats qatan. The scan checks give the filename,
line and qamats letter number for each site. Codex checked the scans before consulting
the sidecar. All eleven sites compare the Sephardic variant under decision 307-5 C and
agree with its vocal shewa. In Psalms 30:4 and 38:21 the checked atom is the pointed qere
beside the shaded unpointed ketiv.

| Site | Qamats letter | Same-line qamats gadol control |
|---|---|---|
| E00285, Genesis 32:18 | Gimel of יפגשך | Tav of תשימו |
| E02799, 1 Samuel 13:21 | Dalet of הדרבן | He of והיה |
| E03744, 2 Kings 22:1 | Bet of מבצקת | Dalet of עדיה |
| E06043, Obadiah 1:11 | Mem of עמדך | Zayin of זרים |
| E06092, Micah 2:10 | Tet of טמאה | Alef of טמאה |
| E06093, Micah 2:12 | Dalet of הדברו | Resh of בצרה |
| E06436, Psalms 16:1 | Shin of שמרני | Ḥet of חסיתי |
| E06533, Psalms 30:4 | Yod of מירדי | Tav of העלית |
| E06618, Psalms 38:21 | Resh of רדפי | Bet of טובה |
| E06935, Psalms 86:2 | Shin of שמרה | Ḥet of חסיד |
| E08446, Ezra 4:10 | Alef of אסנפר | Bet of רבא |

With images hidden, the edition's observations stand above MAM's atom. The highlighted
letter carries the observed point where the edition has a vocal shewa, a dagesh ḥazaq,
a ḥataf or a qamats under comparison. The category beside the edition's name distinguishes a resting shewa, a dagesh
qal and an absent mark, which all leave the highlighted letter bare. The muted letters
come from MAM's atom for alignment. Editions share a line when the highlighted text,
compared mark and alignment coincide. The label names each edition
that shares the line. The outcome and scan location still belong to each edition
individually. At 1 Chronicles 7:18, the letters retain the space observed in Koren.
Show images replaces an edition observation wherever a crop is available. Crop labels
identify their editions, and editions without crops keep their observation text.

The comparison links related cases to their verse and atom. Following a case link
keeps the URL's controls and shows the destination row even if the filters exclude it.
The count still reflects matching sites. When the MAM-with-doc edition gives a relevant
note its own anchor, the outcome disclosure links directly to the note.

The Overlap menu selects the sites where Koren and the Simanim Tanakh both have the
outcome “Differs” at the same mark on the same letter of the same MAM atom and variant.
The count is by edition observation, so a match with one observation in each edition
counts as two sites with both editions visible. The Edition and Outcome filters can
narrow that view.

`DATA-LICENSES.md` gives the terms in its `gh-pages/sheva-dagesh-editions/` rows. The
crops remain each rights holder's. Koren's corrected crops at Leviticus 26:12, Daniel 3:5
and 1 Chronicles 7:18 and its marginal qere crops use boxes and letter positions checked
on the scans.

The published site has static pages of chosen sites of this comparison, in
`gh-pages/sheva-dagesh-subsets/`, for readers without a clone: each with one row for each
letter, in which every edition's crop stands above MAM's atom, shown once, with letters of
the same height, and only the atom's and the verse's columns, no controls, and copies of
its crops and of `style.css`. Its introduction says which marks the sidecar and the
editions have at its sites, and it raises at a site with an outcome note it would not
show. The first,
[`shewa-before-dagesh-qal.html`](https://bdenckla.github.io/MAM-basics/sheva-dagesh-subsets/shewa-before-dagesh-qal.html),
has the sites discussed in MAM-basics #400. `_SUBSETS` in
`py/sd_editions/comparison_page.py` lists them. `DATA-LICENSES.md` gives their terms in its
`gh-pages/sheva-dagesh-subsets/` rows.

## Making it

`py/main_sd_editions.py export-comparison` writes `sites.json`, `img/`, `index.html` and
`qamats-variants.html` in `gh-pages/sheva-dagesh-editions/`, and then the static pages in
`gh-pages/sheva-dagesh-subsets/`. It is run by
hand, from a full clone on a machine that has MAM-private and the scan archive:

```powershell
./.venv/Scripts/python.exe py/main_sd_editions.py export-comparison
```

It reads MAM-private's record of the check, `shadow/Sheva-dagesh-sidecar/full-check-2026-12-16/`,
the [Sheva-dagesh sidecar](../Sheva-dagesh-sidecar/) as it is now, and the scans.
`py/sd_editions/public_extract.py` writes the extract and the crops.
`py/sd_editions/comparison_page.py` renders the page, the results page and the static
pages. To resolve exact documentation-note links, it also reads the relevant
`gh-pages/MAM-with-doc/` big-doc pages. The
mega does not run it, as `NOT_IN_MEGA` in `py/tests/test_mega_coverage.py` records. Rerun
it after a change to the check's record, such as a decision about one of its sites, to the
sidecar, or to either module, and read the diff. A change to the sidecar at an atom that the
comparison keeps takes a line, with its decision, in the check's eleventh later record,
`sidecar-changes-311/outcomes.json`, in the same change as the sidecar's: the export checks
every row against the sidecar and fails at a change that the record does not list.

Both the full comparison and the subsets belong to the published site in
`py/product_scopes.py`. Ben authorized the move on 2026-12-21. The
`Deploy GitHub Pages` workflow publishes the files from `main`.

## Evidence for the comparison notes at 1 Chronicles 7:18 and 2 Kings 4:16 and 4:23

At 1 Chronicles 7:18, Koren p. 285, line 7, has a space after the shin and no vowel point
on the shin. MAM's data has a written shewa at the corresponding letter inside one atom,
and the sidecar marks it vocal. Koren's shin can be understood as closing a syllable with
an implicit resting shewa. The direct comparison of marks remains incomparable because
the atom boundaries differ.

At 2 Kings 4:16 and 4:23, Koren p. 246 prints the pointed qere in the outer margin. The
Simanim Tanakh pp. 618 and 619 prints a dagesh qal in the tav. The Simanim Tiqqun p. 261
prints the qere in type that has only one size of dagesh. In MAM's data the sidecar gives
the final tav a dagesh qal and a resting shewa at both sites.

The MAM census of 2026-12-21 used `source_sidecar.iter_marked_verses` across all 39 books
and 23,202 verses of MAM-parsed plus. In each verse `sds._source_atoms` supplied the same
atoms that the sidecar marks, including qere, the Scripture alternatives that the sidecar
supports, and atoms ending before maqaf. The census joined each atom's marked fragments
and checked its last Hebrew letter. It counted 308,884 atoms and found 7,740 final
shewas, all classified as resting. Of those 7,740, 267 also have a dagesh dot, all
classified as qal. The count includes 543 final shewas immediately before a written
maqaf in the same source string, nine of them with a dot. The rules alone would give
dagesh ḥazaq at 97 of the 267 dots. The sidecar's entries give qal in those cases.

The vocality count describes the sidecar and its rules. In particular, no final shewa
in the census has a varika, and the entries supply no vocal shewa at an atom's end.
The same projection has no final ḥataf. A separate check found neither shewa nor ḥataf
on the last letter of any of the 11 atoms in the pointed ketiv and ketiv-only parameters
omitted by the sidecar. The printed-edition evidence is limited to checked sites.

Yeivin, *Introduction to the Tiberian Masorah*, §378, gives resting shewa as the general
rule at the end of a word. He also reports disagreement among sources about the second
of two successive shewas at the end of a word. In §354 he describes a shewa on an
atom-final guttural before maqaf as closing the syllable.

## Ben's decisions

- 2026-12-17, session 287's decision 287-3, "287-3: A": a public extract and a searchable,
  filterable page of the check's sites, as the stress-helper study has. The message that
  raised it set the priority: "Right now the only goal is to get the comparison with other
  editions into git-tracked form".
- 2026-12-17, before anything was committed, Ben moved the page out of the published site:
  "I'm getting cold feet about putting it in gh-pages... somewhere else in MAM-basics might
  be okay". He then chose this folder, "289-5: A", with no link from the site's index.
- The same day, "289-1: A": no crop at the 71 sites where Codex could not find the letter,
  having found the software's placement wrong, since a crop there shows other words. After
  the fifth, sixth, seventh, ninth and tenth later records, below, no such site remains.
  Also
  "289-2: A" for the title and the folder's name, "289-3: A" for the Simanim Tiqqun's credit
  line, taken from its title page and copyright page, and "289-4: A" for the Outcome menu's
  labels.
- The same day, in that message to session 289: "Regarding "the 17 pages scanned upside down
  and then turned, where no agent has looked at the placement," why don't we go ahead and
  revisit those pages?", and "Regarding "Koren, printed page 206, line 27. 1 Kings 8:26, atom
  6, letter 3, resh.", you (Claude) and Codex need to learn to look for Koren's marginal
  pointed qere in such cases." Codex rechecked, blind, the 130 sites on those pages that no
  agent had confirmed and the 57 Koren sites that the check had recorded as the ketiv's
  letters, finding Koren's mark in the qere in its margin. That recheck is the fourth later
  record.
- The same day, "292-2: A": at 1 Samuel 28:14, where Codex found a dagesh qal in the Simanim
  Tanakh's tav on a turned scan, the extract records the edition's dagesh ḥazaq, agreeing
  with the sidecar, as decision 281-1 A did at three other sites, since the dot has that
  dagesh's size and square shape. And "292-3: A": the page and the extract drop the outcome
  for the ketiv's letters, which no site has after the recheck.
- The same day, Ben wrote to Claude's commander of 6 Koren sites among the 71 where Codex
  could not find the letter: "3 of those 6 problem-sites are likely due to the whole "Koren
  marginal qere" confusion". At those 3, Joshua 18:19, Ezekiel 25:9 and Psalms 74:11, Koren's
  text has the accented ketiv, where the software placed the atom, and the pointed qere
  stands in the page's outer margin beside the line. Codex checked the margins, blind, and
  found each site's mark there: a vocal shewa, as the sidecar has, at Joshua 18:19 and Psalms
  74:11, and a resting shewa at Ezekiel 25:9, where the sidecar has a vocal one. That check
  is the fifth later record. At Joshua 18:19, Koren's qere has a vav after the tav, a ḥolam
  male where MAM's atom has a ḥolam ḥaser, so the site's letter, the tsadi, is MAM's second
  and Koren's third; the row's note says so.
- 2026-12-18, answering session 301's decision page, "301-1 A; 301-2 A; 301-3 A;". By
  "301-2 A", the site's outcome at 1 Chronicles 7:18, one of the other 3 of those 6 Koren
  sites, carries Ben's verdict that Koren's text there cannot be compared with MAM's atom:
  Koren divides the atom into two atoms with a space. The extract gives the site a new
  outcome, incomparable, with that division as its reason, in `incomparable_because`.
  The sixth later record preserves that verdict. The comparison now includes a checked
  crop and an explanation of what Koren's pointing implies for pronunciation.
- The same day, by "301-1 A", Codex checked Koren, blind, at the last 2 of those 6 sites,
  Psalms 74:5 and Ezra 10:9. At each, the software's box was off the atom, and Ben's review
  of the 71 sites had found where the atom is. Codex was shown a tile of the atom there, with
  a bar over the site's letter, and found a vocal shewa at both, as the sidecar has, so both
  agree in the same notation. That check is the seventh later record. Each row's placement,
  "found by review", says how the atom was found. At Psalms 74:5 the atom is a line below
  the software's, so that row gives no line; at Ezra 10:9 it is on the software's line.
- The same day, in a message to Claude's commander, Ben set the page's layout: "For this
  document and indeed all future documents with some introductory material followed by a
  big table, make all that introductory material collapsible and collapsed by default. I.e.
  by default, take me to the table as early ("high") in the document as possible." And: "By
  default, hide the "edition" column and all after it: letter, sidecard, "edition has", and
  "outcome"." So the page's introduction and counts start closed, and its table starts
  with the atom and its verse alone. He also asked, "for MAM, show MAM's SD distinctions
  using "slash notation"", which shows "a vocal shewa via a kind of doubling of the shewa,
  i.e. by its appearance on the otherwise-unpointed version of the atom." His words cover a
  vocal shewa.
- The same day, answering session 304's decision page, he chose for the dagesh too: "304-1
  A: show both dagesh and shewa distinctions, not just shewa distinctions, in slash
  notation." So each atom is shown with its letters alone, with a shewa where the sidecar
  has a vocal shewa and a dagesh where it has a dagesh ḥazaq, and nothing else: a letter
  with a resting shewa, a dagesh qal, a shuruq dot or a mappiq stands bare there. A slash
  joined the two until his message about stacking them, below.
- In the same answer, "304-3 A": MAM-basics' tests check that SDS, the sidecar's decoder,
  gives a resting shewa on every letter after a qamats qatan, unless that letter has a
  dagesh ḥazaq (`py/tests/test_sds_qamats_qatan.py`). Ben had asked, in his message to
  Claude's commander that day, "I though we had a condition that by definition a qamats
  qatan is only on a closed syllable?" No such condition existed, but SDS's distinctions
  already meet it: on 2026-12-18, of 2,004 shewas on a letter after a qamats qatan, 6 were
  vocal, each on a letter with a dagesh ḥazaq. With 304-3 A he asked that his note on
  Jeremiah 37:1 be recorded: "In particular I think I was assuming that MAM had qamats qatan
  under the kaf, but it does not. So really this needs to form a different category of
  disagreement, since we should consider this a shewa quality difference flowing from a
  qamats size difference." For example, "in this case since the letter with the shewa (nun)
  has no dagxaz, the shewa must be resting if the qamats is qatan, in order to close the
  syllable."
- In the same answer, "304-4 C except flag it as s special kind of "shewa disagreement
  flowing from qamats disagreement" form of difference". Option C leaves the sidecar's entry
  for the atom at Jeremiah 37:1, which makes the nun's shewa vocal. Koren, printed page 422,
  and the Simanim Tanakh, printed page 806, have a resting shewa on the nun. Under the kaf,
  where MAM's data has a qamats gadol, each edition has the longer-stemmed qamats that it has
  where MAM's data has a qamats qatan, as at Jeremiah 22:24; session 304 saw it on the scans.
  The two rows keep the outcome "differs" and gain the reason in `differs_because`, with the
  adjustment `decision-304-4`, and the page listed them as "Differs, flowing from a qamats
  difference" in its Outcome menu and its summary table, until the rewording below. That
  flag is the eighth later record. Since the twelfth, each flagged row also names its
  decision in `flagged_by`.
- The same day, Ben wrote to Claude's commander: "there's no such thing as dagesh qal on a
  vav, because there's no such thing as a dagesh qal on a non BGDKFT letter!" The six
  letters are bet, gimel, dalet, kaf, pe and tav. A dot in a vav is a shuruq dot or a dagesh
  ḥazaq, as his message says: "there are two types of "mid dot" on vav, namely shuruq dot
  and dagesh xazaq". He answered session 306's decision page "306-1 A; 306-2 A; 306-3 A;
  306-4 A; 306-5 A; 306-6 A".
  - By "306-1 A", a dot in a vav is not compared. The extract drops its 81 sites at a dot in
    a vav, 42 in the Simanim Tanakh and 39 in the Simanim Tiqqun, and their 7 crops. Its 52
    dagesh sites are all in bet, dalet, pe or tav: in the Simanim Tanakh, 3 in bet and 5 in
    tav; in the Simanim Tiqqun, 5 in bet, 2 in dalet, 1 in pe and 36 in tav.
  - By "306-2 A", the Simanim Tiqqun's 2 dagesh sites in its qere font, the tav at 2 Kings
    4:16 and at 4:23, which decision 280-1 A had left undetermined, are incomparable, with
    the reason "the Simanim Tiqqun has the atom in its qere font, which has one size of
    dagesh" and no mark of the edition's. Each keeps its crop, which shows the atom in the
    qere font. Ben's message had asked of an atom in that font, at Genesis 33:4, whether
    "the comparison is not possible here"; that atom's site is a dot in a vav, which 306-1 A
    takes out.
  - By "306-4 A", the comparison's tools take a dot site only in the six letters, and the
    extract and its page raise on a dagesh site in any other letter.
  - By "306-6 A", Claude measured the shewas in Koren's marginal qere and found two sizes,
    so the 60 outcomes there stand.
  - By "306-3 A", these changes are the ninth later record, kept in MAM-private beside the
    others.
- The same day, answering the decisions page of his review of the 71 sites: "296-6 A,
  296-7 A. but also please do some historical research about how in the past we've used
  tesseract or other OCR to complement AI vision, and consider using it here, as a complement
  to the "weird but usually effective, but sometimes dramatically wrong" locator algorithm."
  By "296-6 A", the sites still open were looked at again; after "306-1 A" they were 58, 27
  in the Simanim Tanakh and 31 in the Simanim Tiqqun. Claude found each site's atom on the
  scan, at 38 by OCR checked by eye and at 20 by eye, and cut a tile of it there with a red
  bar over the site's letter. Codex, not told the sidecar's mark, found every tile on its atom
  and the sidecar's mark at every letter: a vocal shewa at the 55 shewa sites, and in the
  Simanim Tiqqun a dagesh ḥazaq at Genesis 15:2 and Deuteronomy 17:7 and a dagesh qal at
  Genesis 24:23. So the 55 agree in the same notation and the 3 dagesh sites agree, and none
  has a crop. That check is the tenth later record. Each row's placement is "found by
  review", its adjustment is `decision-296-6`, and it gives the software's line only where
  the atom is on that line: 25 rows keep their line and 33 give none. No site is left where
  Codex could not find the letter, and no site in the comparison is undetermined.
- The same day, answering session 308's decision page, "308-1 A": the outcome "undetermined",
  which no site has after the tenth later record, stays in the extract and on the page, with
  its count of 0. The question was whether to drop it, as "292-3: A" dropped the outcome for
  the ketiv's letters once no site had it.
- The same day, Ben asked Claude's commander for a session that "in
  MAM-basics/sheva-dagesh-editions/index.html, will show the two words of slash notation
  without a slash: rather, stacked". So each atom's letters with the sidecar's distinctions
  stand under the atom, with no slash, in the order that the slash had them, and the label
  MAM stands beside the two.
- The same day, after his decision 304-5 A had taken the sidecar's entry for the atom at
  Isaiah 53:12 out of the sidecar, Ben asked Claude's commander: "I thought initially I said
  just plan/queue the change, but I thought later I approved it. If so, why do I still see
  the difference in MAM-basics/sheva-dagesh-editions/index.html?" The extract had taken every
  row's sidecar side from the check's own record, and so had followed neither that change
  nor his 282-2 B of 2026-12-17 at Jeremiah 49:28. On 2026-12-20 he answered session 311's
  decision page, "311-1 A": the eleventh later record lists each change to the sidecar since
  the check at an atom that the comparison keeps, with the decision that made it, and the
  export checks every row against the sidecar. At those two atoms the entry's vocal shewa
  gave way to the rules' resting one, so the 3 sites there, Koren's and the Simanim Tanakh's
  at Isaiah 53:12 and Koren's at Jeremiah 49:28, agree with the editions in the same notation,
  lose their crops, and have notes naming his decisions.
- 2026-12-20, of the letters where the sidecar has a vocal shewa before a dagesh qal, the
  subject of session 315's decision 307-2, Ben asked: "Create some sort of a way to filter
  on these in file:///D:/GitRepos5/MAM-basics/sheva-dagesh-editions/index.html, where that
  filter can be "reproducibly invoked" via URL with a query-string". The Next letter menu
  picked those sites. Ben removed it after the work for MAM-basics #400. Older addresses
  that use `next` still apply their other settings and say that the filter has been retired.
- The same day, answering session 315's decision 315-1, which asked whether to file an issue
  pointing at that address, Ben wrote: "actually, github issues need to be readable without
  access to a clone, so please make the standalone page we discussed, and put it in
  gh-pages, and do a pages deploy so the read of the github page can see it. (I'm still not
  feeling ready to make the full comparison page served by github pages)". So the export
  also writes static pages of chosen sites to `gh-pages/sheva-dagesh-subsets/`, and this
  folder stays outside the published site. Later that day he asked, of the first one, to
  remove its Edition, Letter, Sidecar, Edition has and Outcome columns, and "please combine
  rows for multiple editions, showing mam only once". So a static page has one row for each
  letter, with the Atom and Verse columns only, and MAM's atom once, under the editions'
  crops, or, where the comparison compares the editions with different variants of MAM's
  qamats template, each crop above its own variant.
- The same day, Ben asked session 320 that the reason of decision 304-4 C's flag be
  reworded: "I think that qamats qatan reason should be stated as 'codetermined by' not
  'flowing from' so as not to imply a causality where one fixes the qamats size and lets
  shewa quality flow from it", and earlier, "really "codetermined by a qamat size
  difference", since there isn't really a causal flow". So the Outcome menu's entry and the
  summary table's row are "Differs, codetermined by a difference in qamats size", and the
  reason, in session 320's words, is: "the edition has a qamats qatan on the letter before,
  where MAM's data has a qamats gadol, and the shewa's letter has no dagesh ḥazaq. The
  edition's qamats qatan and its resting shewa go together, as MAM's qamats gadol and the
  sidecar's vocal shewa do."
- The same day, three answers of Ben's about the atoms that MAM's data holds in its qamats
  template, `{{מ:קמץ|ד=…|ס=…}}`, in a dalet variant, by the rules of grammar, with a qamats
  qatan, and a samekh variant, by the Sephardic system, with a qamats gadol on the same
  letter. At 12 letters the two variants differ in the shewa compared, resting in the dalet
  variant, by SDS's rules, and vocal in the samekh variant, by the sidecar's entry, and the
  check compared the samekh variant. Codex's blind check of qamats size, in MAM-private
  beside the others, found which qamats each edition has there. These answers are the
  twelfth later record.
  - His 307-5, relayed by session 307c: "307-5C: charitable. but a separate result somewhere
    (linked to from the general, git-tracked comparison page) should discuss cases where
    Koren and/or Simanim stray from the general "Koren=dalet, Simanim=samekh"
    pattern/trend. I.e. a separate result page should show the cases where we had to be
    charitable. Or perhaps that could just be a filter: "agrees" splits into "agrees AcP"
    (agrees according to [that editions' pattern]) and "agrees AgP" (agrees against that
    edition's pattern). Your choice of how to impelement it (separate page or filter on main
    page)". Later, in session 315: "btw I seem to recall asking for a filter (or a separate
    page) (now I'm thinking both is the best idea) regarding agrees according to
    expectations [for that edition] vs agrees against expectations [for that edition], i.e.
    agrees only via charity. did I also suggest a filter for this? (and am now asking for a
    filter plus a separate page)". So at each of the 12 letters a row compares the variant
    whose qamats the edition has, and `qamats_pattern` says whether that variant follows the
    edition's pattern, the dalet variant in Koren and the samekh variant in the Simanim
    Tanakh and the Simanim Tiqqun, or is against it. The filter is the Qamats pattern menu, beside the Outcome
    menu rather than a split of it; the separate page is `qamats-variants.html`. Koren's 6
    rows at those letters that compared the samekh variant compare the dalet variant and
    agree in the same notation; the Simanim Tanakh's row at Ezra 5:8 compares the samekh
    variant and still differs. The site carries an “Agree to disagree” note since Avi Kadish
    accepted both MAM variants. [Avi's judgment in MAM-basics #400](https://github.com/bdenckla/MAM-basics/issues/400#issuecomment-7904613406)
    Each such row keeps or gains a crop whatever its outcome, so
    that the results page can show the edition's qamats. At 1 Samuel 28:14, where both
    variants have the sidecar's dagesh ḥazaq, the Simanim Tanakh's row compares the samekh
    variant, its pattern, with no pattern recorded.
  - His 307-8, of a row where neither variant agrees with the edition: "when both of MAM's
    variants disagree, show both vs Koren (or vs. the edition in question, i.e. again, we're
    just using Koren as an example here)". At Ezra 4:15 both variants have a qamats gadol
    under the ḥet and the sidecar's vocal shewa on the resh, and Koren and the Simanim Tanakh
    have a qamats qatan and a resting shewa. So both rows show both variants, and, by 307-5
    C, they take Jeremiah 37:1's reason, with `flagged_by` naming the decision beside
    whatever adjustment the row has.
  - His 319-2: "319-2: make Koren's six samekh letters rows, with crops". At the other 6 of
    the 12 letters Koren has the samekh variant's qamats gadol, and the check chose no site.
    Each is a row now, with the adjustment `decision-319-2`, the mark that Codex found on its
    tile, a vocal shewa, agreeing in the same notation, and a crop that the export cuts from
    the check's own run, the box of Codex's tile. The summary table counts them apart.
- The same day, session 320 extended the twelfth later record by three more answers of
  Ben's. Codex's blind check of qamats size at the comparison's other "differs" rows, those
  where the sidecar has a vocal shewa after a qamats gadol in MAM's data and the edition a
  resting shewa, is in MAM-private beside the others, as `qamats-size-307-6/`.
  - His 307-6, A: "Regarding the question "307-6. Should a blind check say whether the qamats
    before the shewa is a qamats gadol or a qamats qatan at the comparison's other "differs"
    rows?", sure, let's do a blind check, with the codex prompt created in another session
    (following the theme of splitting this rather large set of questions each into their
    own session)". Codex found a qamats qatan at 8 such rows: Koren's and the Simanim
    Tanakh's at 1 Chronicles 23:6 and 24:3, and Koren's at 1 Chronicles 2:53 and 4:2, Isaiah
    38:14 and Psalms 9:14. They take Jeremiah 37:1's reason, with `flagged_by`
    `decision-307-6`.
  - His 320-2, of Koren's 3 rows where Codex found a pataḥ there instead, at Ezra 4:9,
    Nehemiah 12:22 and Daniel 6:29: "320-2: yes give a reason: good idea/good analogy with
    the qamats qatan reason (although as I mentioned I think that qamats qatan reason should
    be stated as 'codetermined by' not 'flowing from' so as not to imply a causality where
    one fixes the qamats size and lets shewa quality flow from it ) although ehre with patax
    we can view the vowel as fixed (since unlike qq vs qg, patax vs qamats is a manuscript
    distinction) and consider the shewa quality to flow from the patax vs qamats choice".
    So those rows have a reason of their own, with `flagged_by` `decision-320-2`, and the
    Outcome menu and the summary table list them as "Differs, following from a pataḥ where
    MAM's data has a qamats gadol". The reason, in session 320's words, is: "the edition has
    a pataḥ on the letter before, where MAM's data has a qamats gadol, and the shewa's letter
    has no dagesh ḥazaq. The edition's resting shewa follows from its pataḥ, as the
    sidecar's vocal shewa does from MAM's qamats gadol." At Daniel 6:29, in Koren's marginal
    qere, the flag stands beside the adjustment `marginal-qere`.
  - His question of the flagged rows: "could the differences, although recorded as
    shewa-difference-motivated (and hopefully as recorded as "flowing from a qamats qatan
    difference" (really "codetermined by a qamat size difference", since there isn't really
    a causal flow"), could they also give some other info as discovered here, e.g. the 1Chr
    2:53 row should reference the constrast with 2:54, the 1Chr 23:6 and 24:3 should point
    to each other since they are very similar (differening only in merkha vs munax?) and the
    1C4:2 and Isa 38:14 ones should note their relationship to the Ps 9:14 case? (and the Ps
    9:14 case should note its doc note, as should any row with a relevant doc-note)". So 9
    rows have `notes`, each one more paragraph under the outcome on the page, and Psalms
    9:14's 2 rows also have `doc_note`, MAM's documentation note at the atom, which the
    export takes from MAM's data and the page labels and shows right to left. The export
    checks each claim that a note makes of MAM's data or of another row, and fails if an
    atom that a note names changes.
- The same day, session 320 asked Ben, as its decision 320-5, which other rows give their
  atom's documentation note. Option B was "Only the rows whose note bears on the row's
  letter: on the shewa or the dagesh there, or on the vowel before it." He answered:
  "320-5: B, only the relevant doc-notes". Session 320 judged, at each compared letter whose
  atom has a documentation note in MAM's data, whether the note bears on the letter, and
  those judgments are the thirteenth later record, in MAM-private beside the others. The
  note bears on 317 of the 343 letters, and their 381 rows have `doc_note`, which the export
  takes from MAM's data, as it did Psalms 9:14's, one doc-part a line, and which the page
  shows with each doc-part on its own line. The export checks that each note still has
  the words that its judgment rests on, and fails if a compared atom gains a note or loses
  one, so that every note at a compared atom is judged.
- The same day Ben asked session 324b, of the question whether Werner Weinberg's article
  “The Qamāṣ Qāṭān Structures” (1968) bears on the qamats sessions' decisions: "please start
  a session that will annotate the rows of sheva-dagesh-editions/index.html to reflect where
  Weinberg is relevant (if Weinberg is not already mentioned in a relevant doc-note, since
  presumably that doc-note will now be added). we can't actually link to our weinberg
  adaptation because it is in mam-private but we can reference it". Session 326 read the
  article in its transcription in MAM-private, `masorah-books/books/weinberg1968/weinberg1968.md`,
  and checked every verse it names against the comparison's rows. MAM's documentation note
  cites the article at 9 rows, which need no annotation. Ben answered session 326's
  decisions "326-1 A", "326-2 A", "326-3 A", "326-4 A", "326-5 A" and "326-6 A":
  - 326-1 A: a row whose word, a proper name, the article names only at another verse gets
    an annotation, which says at which verse.
  - 326-2 A: a row whose word, a common word, the article names only at another verse, as an
    example of a pattern, gets none.
  - 326-3 A: 1 Samuel 28:14 gets one, since the article gives its atom a qamats qatan, which
    the row's qamats variants put before the reader, but Psalms 55:22 gets none, since the
    article speaks there of a letter after the row's.
  - 326-4 A: the annotation is a paragraph among the row's notes, and the Weinberg 1968 menu
    picks the annotated rows.
  - 326-5 A: the annotations are in the words that session 326 showed him.
  - 326-6 A: nothing is filed. Of his own words, he wrote: "by "presumably that doc-note will
    now be added" I didn't mean that presumably MAM will add a documentation note, I meant
    presumably if MAM already has a documentation note mentioning Weinberg, we need not add
    our (presumably redundant) weinberg mention".

  So 22 rows, at 19 letters, have `weinberg_1968`, from the check's fourteenth later record,
  in MAM-private beside the others. The export checks each place that an annotation cites
  against the transcription, that the transcription has it on that printed page with the
  citation that the record names there, and fails if a row with an annotation gives a
  documentation note that cites Weinberg.
- The same day, of the 6 rows that 319-2 added, Ben wrote to session 320: "This suggests
  that the scope of what can be a row should be expanded to any pointing (or I suppose
  spelling) that we want to highlight/study thathappens to have been turned up in the course
  of the SD research". Session 320 asked him, as its decisions 320-3 and 320-4, whether a row
  may compare such a difference, and whether Codex should check qamats size, blind, before
  the comparison's 21 agreeing sites whose shewa is on the first of two identical letters,
  where a qamats qatan in the edition would not show in the shewa. He answered:
  - "320-3 yes but we need to ignore meteg differences unless they are relevant to the shewa
    difference because that would turn up huge numbers of irreelvant differences, i.e. most
    meteg differences are expected (and we don't want to try to sort out which ones are
    unexpected)". Option A lets a row compare any mark or letter, MAM's data against the
    edition, at a letter that a check or a look has examined, and keeps a difference that
    explains a difference in the shewa as that row's reason. The page's title and
    introduction now speak of MAM's data, and the SD-Mark menu's "Qamats size" picks the rows
    that compare a qamats.
  - "320-4, sure, these codex checks are low-cost, let's do it". Codex placed all 41 tiles
    right, found every control's qamats as MAM's data has it, and found at every one of the
    21 sites the shewa that the comparison has, so no outcome changed. At Psalms 9:14 in the
    Simanim Tanakh it found a qamats qatan on the ḥet, where MAM's data has a qamats gadol.
    That row, with the adjustment `decision-320-4`, its crop and MAM's documentation note
    there, which says that a Simanim edition has a qamats qatan on the ḥet, is the check's
    fifteenth later record, in MAM-private beside the others; the thirteenth gained a line
    for its letter.
- 2026-12-25, of [MAM-basics #406](https://github.com/bdenckla/MAM-basics/issues/406), which
  asked Avi Kadish whether to mark the Simanim Tanakh's 25 differences on the resh of Darius
  “Agree to Disagree”, Ben asked Claude's commander: "Please start a session that will
  implement Avi's suggestion in
  https://github.com/bdenckla/MAM-basics/issues/406#issuecomment-8039499215, namely, mark as
  "agree to disgree" these MAM vs Simanim differences regarding the shewa vocality in Darius."
  The whole of
  [Avi's comment](https://github.com/bdenckla/MAM-basics/issues/406#issuecomment-8039499215)
  is: "This should remain as it is (שווא נע), not only following Koren, but also my edition
  of Simanim (which was printed in 2005). Maybe some kind of automation error crept into
  Simanim for this word. According to their own rules, it should be שווא נע." So those 25
  rows have the outcome “Agree to Disagree” and a note that quotes the comment. The sidecar
  keeps its vocal shewa there, and the rows still record the Simanim Tanakh's resting shewa.
- The same day, of [MAM-basics #405](https://github.com/bdenckla/MAM-basics/issues/405), which
  asked Avi whether to mark Koren's 30 differences on the first of two adjacent kaf letters in
  verbs of the root ברך “Agree to Disagree”, Ben asked Claude's commander: "Please start a
  session, analogous to the Darius session, acting upon
  https://github.com/bdenckla/MAM-basics/issues/405#issuecomment-8039198548, i.e. marking
  these differences (in these case they are Koren-MAM differences, not Simanim-MAM
  differences) as "agree to disagree"". The whole of
  [Avi's comment](https://github.com/bdenckla/MAM-basics/issues/405#issuecomment-8039198548)
  is: "I think we should leave them as they are." So those 30 rows have the outcome “Agree to
  Disagree” and a note that quotes the comment. The sidecar keeps its vocal shewa there, and
  the rows still record Koren's resting shewa.
