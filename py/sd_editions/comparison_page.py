"""Render the comparison of MAM's data and the Sheva-dagesh sidecar with three printed editions.

The table in gh-pages/sheva-dagesh-editions/index.html groups the compared sites by atom
and edition. Each site gives the sidecar's mark or MAM's data's qamats, the edition's
mark and the outcome. The controls search and filter the rows and show the scan crops.
The page's address can set each control. Beside it,
qamats-variants.html shows the letters where the
variants of MAM's qamats template differ in the compared shewa (render_qamats_variants).  The
pages use the public extract beside them, sites.json, and the crops in img/, both of which
sd_editions.public_extract writes from MAM-private just before it calls render. The
comparison also resolves links to notes in the published MAM-with-doc.  controls.js
and style.css beside it are authored by hand. The pages take their shared stylesheets and
Taamey D from the site by relative paths that also work offline in a clone.

Ben chose the page on 2026-12-17, answering session 287's decision 287-3, "287-3: A": a
public extract and a page with search, filters and sorting, MAM's atom in Taamey D, and a
crop of the scan for each site that does not plainly agree, as the stress-helper study
(author_site.stress_helper_comparison) has.  The page presents the comparison as recorded
and judges no outcome.  Ben's message that raised it set the priority, "Right now the only
goal is to get the comparison with other editions into git-tracked form", and, as session
287 recorded it, questioned neither the varika rule nor the sidecar's data.  Later that day,
before anything was committed, he moved it out of the published site: "I'm getting cold feet
about putting it in gh-pages... somewhere else in MAM-basics might be okay", then "289-5: A",
a study folder of its own, with no link from the site's index.  His other answers that day,
"289-1: A" to "289-4: A", accepted the crops, the title, the Simanim Tiqqun's credit line and
the Outcome menu's labels that this module has.

Two paragraphs of Ben's message to session 289 that day led to the fourth later record that
sd_editions.public_extract applies, recheck-289/outcomes.json: "Regarding "the 17 pages
scanned upside down and then turned, where no agent has looked at the placement," why don't
we go ahead and revisit those pages?", and "Regarding "Koren, printed page 206, line 27. 1
Kings 8:26, atom 6, letter 3, resh.", you (Claude) and Codex need to learn to look for
Koren's marginal pointed qere in such cases."  So a row's note may say that Codex found the
mark on a turned scan in that recheck, or in the qere that Koren has, pointed, in its margin,
where the full check had recorded Koren's text as having the ketiv's letters.  No site
keeps that outcome, so by Ben's answer to session 292's successor that day, "292-3: A", the
page has none: a site with it would raise.  His "292-2: A" records one site of the recheck
as agreeing with the sidecar, as decision 281-1 A did at three others.

The fifth later record, koren-qere-293/outcomes.json, follows Ben's message to Claude's
commander that day about 6 Koren sites among the 71 where Codex could not find the letter:
"3 of those 6 problem-sites are likely due to the whole "Koren marginal qere" confusion".
At those 3, Koren's text has the accented ketiv and its outer margin the pointed qere, and a
row's note says that Codex found the mark in that qere, where the full check had recorded
the site as undetermined.

The sixth later record, koren-six-301/outcomes.json, carries Ben's verdict at 1 Chronicles
7:18, one of the other 3 of those 6 Koren sites, as he chose on 2026-12-18, answering
session 301's decision page, "301-1 A; 301-2 A; 301-3 A;".  By 301-2 A, the site has a new
outcome, "Incomparable": Koren divides MAM's atom into two atoms with a space, so its text
cannot be compared directly with MAM's atom. The row gives that reason, explains the
pronunciation implied by Koren's division, and shows both of Koren's atoms in a checked crop.

The seventh, koren-atoms-301/outcomes.json, follows his 301-1 A in the same message: at the
last 2 of those 6 Koren sites, Psalms 74:5 and Ezra 10:9, Codex found the mark, blind, on a
tile of the atom where his review of the 71 sites had found it, the software's box being off
the atom.  Each row's note says so; both agree with the sidecar, so neither has a crop.

The eighth, qamats-304/outcomes.json, carries Ben's decision 304-4 C at Jeremiah 37:1, from
his answer of 2026-12-18 to session 304's decision page: "304-4 C except flag it as s
special kind of "shewa disagreement flowing from qamats disagreement" form of difference".
Option C left the sidecar's entry for the atom, which makes the nun's shewa vocal, as it is.
At that nun Koren and the Simanim Tanakh have a resting shewa, and each has a qamats qatan
under the kaf, as session 304 saw on the scans, where MAM's data has a qamats gadol; the nun
has no dagesh ḥazaq.  The two rows keep the outcome "differs", and the extract's
differs_because gives that reason.  The page gives them an entry of their own in the Outcome
menu and in the summary table, so that Ben can see them alone, and the row's Outcome cell
says it with the reason.  His answer to 304-3 explained the entry's first name, "Differs,
flowing from a qamats difference": "So really this needs to form a different category of
disagreement, since we should consider this a shewa quality difference flowing from a qamats
size difference."  On 2026-12-20 he asked session 320 for "codetermined" instead: "I think
that qamats qatan reason should be stated as 'codetermined by' not 'flowing from' so as not
to imply a causality where one fixes the qamats size and lets shewa quality flow from it",
and earlier, "really "codetermined by a qamat size difference", since there isn't really a
causal flow".  So the entry is "Differs, codetermined by a difference in qamats size", and
the reason, in session 320's words, says that the edition's qamats qatan and its resting
shewa go together, as MAM's qamats gadol and the sidecar's vocal shewa do.

The ninth, bgdkft-306/outcomes.json, follows Ben's message to Claude's commander on
2026-12-18: "there's no such thing as dagesh qal on a vav, because there's no such thing as
a dagesh qal on a non BGDKFT letter!"  A dot in a vav is a shuruq dot or a dagesh ḥazaq, so
by his 306-1 A, answering session 306's decision page that day, no site at a dot in a vav is
compared, and the page has none; by his 306-4 A a dagesh site on any letter but bet, gimel,
dalet, kaf, pe and tav raises here.  The same message asked of an atom in the Simanim
Tiqqun's qere font whether "the comparison is not possible here", and by his 306-2 A the
qere font's 2 dagesh sites are "Incomparable": the qere font has one size of dagesh.  Each
row gives that reason and no mark of the edition's, and keeps its crop, which shows the atom
in the qere font.

The tenth, simanim-atoms-296g/outcomes.json, follows Ben's answer of 2026-12-18 to the
decisions page of his review of the 71 sites: "296-6 A, 296-7 A. but also please do some
historical research about how in the past we've used tesseract or other OCR to complement AI
vision, and consider using it here, as a complement to the "weird but usually effective, but
sometimes dramatically wrong" locator algorithm."  By 296-6 A the sites still open were looked
at again: Claude found each site's atom on the scan, by OCR checked by eye or by eye, and
Codex, not told the sidecar's mark, found the mark on a tile of the atom there.  At all 58
sites that the ninth record leaves, in the Simanim Tanakh and the Simanim Tiqqun, Codex found
the tile on its atom and the sidecar's mark at the letter, so each agrees and none has a crop.
Each row's note says so, and no site is left where Codex cannot find the letter.

The eleventh, sidecar-changes-311/outcomes.json, follows Ben's message to Claude's commander
on 2026-12-18, after his decision 304-5 A had taken the sidecar's entry for the atom at
Isaiah 53:12 out of the sidecar: "I thought initially I said just plan/queue the change, but
I thought later I approved it. If so, why do I still see the difference in
MAM-basics/sheva-dagesh-editions/index.html?"  The extract had taken every row's sidecar side
from the check's own record, so it had not followed that change, nor his 282-2 B at Jeremiah
49:28.  By his answer of 2026-12-20 to session 311's decision page, "311-1 A", the record
lists each change to the sidecar since the check at a compared atom, with the decision that
made it, and the export checks every row against the live sidecar.  So the sidecar's side
is the sidecar as it is now, and a row's note names the decision that changed it.

The twelfth, qamats-variants-319/outcomes.json, carries three answers of Ben's of 2026-12-20
about the atoms that MAM's data holds in its qamats template, {{מ:קמץ|ד=…|ס=…}}, in a dalet
variant, by the rules of grammar, with a qamats qatan, and a samekh variant, by the
Sephardic system, with a qamats gadol on the same letter.  At 12 letters the two variants
differ in the shewa that the comparison compares, resting in the dalet variant and vocal in
the samekh variant, and the full check compared the samekh variant.  His 307-5, relayed by
session 307c: "307-5C: charitable. but a separate result somewhere (linked to from the
general, git-tracked comparison page) should discuss cases where Koren and/or Simanim stray
from the general "Koren=dalet, Simanim=samekh" pattern/trend. I.e. a separate result page
should show the cases where we had to be charitable. Or perhaps that could just be a filter:
"agrees" splits into "agrees AcP" (agrees according to [that editions' pattern]) and "agrees
AgP" (agrees against that edition's pattern). Your choice of how to impelement it (separate
page or filter on main page)"; and later, in session 315: "btw I seem to recall asking for a
filter (or a separate page) (now I'm thinking both is the best idea) regarding agrees
according to expectations [for that edition] vs agrees against expectations [for that
edition], i.e. agrees only via charity. did I also suggest a filter for this? (and am now
asking for a filter plus a separate page)".  So at those letters a row compares the variant
whose qamats the edition has, as Codex found it, blind, on the scan; the Qamats pattern menu,
a filter of its own rather than a split of the Outcome menu, picks the rows that follow the
edition's pattern and those that agree only by charity, against it; and the results page,
qamats-variants.html, linked from the introduction and the controls, shows the 12 letters.
His 307-8, of the rows where neither variant agrees with the edition: "when both of MAM's
variants disagree, show both vs Koren (or vs. the edition in question, i.e. again, we're
just using Koren as an example here)".  So Ezra 4:15's two rows show both variants, each
with its label, and they take Jeremiah 37:1's reason.  And his 319-2: "319-2: make Koren's
six samekh letters rows, with crops".  So the 6 letters among the 12 where Koren has the
samekh variant's qamats gadol, where the full check chose no site, are rows, with crops, and
the summary table counts them apart.

Session 320 extended the twelfth record by three more answers of Ben's of 2026-12-20.  His
answer to 307-6, A: "Regarding the question "307-6. Should a blind check say whether the
qamats before the shewa is a qamats gadol or a qamats qatan at the comparison's other
"differs" rows?", sure, let's do a blind check, with the codex prompt created in another
session (following the theme of splitting this rather large set of questions each into
their own session)".  So Codex checked qamats size, blind, at the rows where the sidecar
has a vocal shewa after a qamats gadol in MAM's data and the edition a resting one, and the
8 rows where it found a qamats qatan take Jeremiah 37:1's reason.  At 3 Koren rows it found
a pataḥ there, and his answer to 320-2, A, gave them a reason of their own: "320-2: yes
give a reason: good idea/good analogy with the qamats qatan reason (although as I mentioned
I think that qamats qatan reason should be stated as 'codetermined by' not 'flowing from'
so as not to imply a causality where one fixes the qamats size and lets shewa quality flow
from it ) although ehre with patax we can view the vowel as fixed (since unlike qq vs qg,
patax vs qamats is a manuscript distinction) and consider the shewa quality to flow from
the patax vs qamats choice".  So those rows have an entry of their own in the Outcome menu and the
summary table, "Differs, following from a pataḥ where MAM's data has a qamats gadol", whose
reason says that the edition's resting shewa follows from its pataḥ.  And of the flagged
rows he asked: "could the differences, although recorded as shewa-difference-motivated (and
hopefully as recorded as "flowing from a qamats qatan difference" (really "codetermined by
a qamat size difference", since there isn't really a causal flow"), could they also give
some other info as discovered here, e.g. the 1Chr 2:53 row should reference the constrast
with 2:54, the 1Chr 23:6 and 24:3 should point to each other since they are very similar
(differening only in merkha vs munax?) and the 1C4:2 and Isa 38:14 ones should note their
relationship to the Ps 9:14 case? (and the Ps 9:14 case should note its doc note, as should
any row with a relevant doc-note)".  So 9 rows have notes from the extract, each one more
paragraph under the outcome, and Psalms 9:14's 2 rows also have MAM's documentation note at
the atom, labelled and right to left, with each word that has a point or an accent in
Taamey D and the others in the surrounding font.  Session 320 then asked him, as its
decision 320-5, which other rows give their atom's documentation note, and he answered:
"320-5: B, only the relevant doc-notes".  So a row gives MAM's documentation note at its
atom, shown as Psalms 9:14's is, with each doc-part on its own line, where the extract's
thirteenth later record judges that the note bears on the row's letter: on the shewa or the
dagesh there, or on the vowel before it.

Ben's message to Claude's commander on 2026-12-18 set the page's layout: "For this
document and indeed all future documents with some introductory material followed by a
big table, make all that introductory material collapsible and collapsed by default. I.e.
by default, take me to the table as early ("high") in the document as possible."  So the
introduction and the summary table are in a details element, closed at first.  "By
default, hide the "edition" column and all after it: letter, sidecard, "edition has", and
"outcome"."  So the table shows only the atom and its verse until "Show all columns".  And
"for MAM, show MAM's SD distinctions using "slash notation"", which shows "a vocal shewa via
a kind of doubling of the shewa, i.e. by its appearance on the otherwise-unpointed version
of the atom."  His words cover a vocal shewa.  For the dagesh he chose, answering session
304's decision page the same day: "304-1 A: show both dagesh and shewa distinctions, not
just shewa distinctions, in slash notation."  So MAM's atom is shown with its letters
alone, with a shewa where the sidecar has a vocal shewa and a dagesh where it has a dagesh
ḥazaq, from the extract's sidecar_word, and nothing else: a letter with a resting shewa, a
dagesh qal, a shuruq dot or a mappiq stands bare there.  Later that day he asked Claude's
commander to "show the two words of slash notation without a slash: rather, stacked".  So
the letters stand under the atom, in the order that the slash had them, with no slash and
with MAM's one label beside the two.

On 2026-12-20 Ben asked, of the letters where the sidecar has a vocal shewa before a dagesh
qal, the subject of session 315's decision 307-2: "Create some sort of a way to filter on
these in file:///D:/GitRepos5/MAM-basics/sheva-dagesh-editions/index.html, where that filter
can be "reproducibly invoked" via URL with a query-string". The Next letter menu picked
those sites. Ben removed the menu after the work for MAM-basics #400. The page's address
can still set its other controls, whose names and values the introduction lists.

The same day, answering session 315's decision 315-1, Ben asked for those sites on a page of
their own in the published site: "github issues need to be readable without access to a
clone, so please make the standalone page we discussed, and put it in gh-pages, and do a
pages deploy so the read of the github page can see it. (I'm still not feeling ready to make
the full comparison page served by github pages)".  So render_subsets writes static pages of
chosen sites, each in _SUBSETS, to gh-pages/sheva-dagesh-subsets/, with their crops and a
copy of this study's stylesheet: no controls, and each crop above MAM's atom, centred on one
line with it, with letters of the same height, as the hebrew-prose skill's rule for an image
above its Unicode text asks.  Its first page holds the shewa sites before a dagesh qal.  Of
that page Ben then asked, the same day, to remove its Edition, Letter, Sidecar, Edition has
and Outcome columns ("please remove columns ... from
sheva-dagesh-subsets/shewa-before-dagesh-qal.html") and: "please combine rows for multiple
editions, showing mam only once".  So a static page has one row
for each letter, with every edition's crop and MAM's atom once, and only the atom's and the
verse's columns; its introduction says in a sentence which marks its sites have, and it
raises at a site with a note that it would not show.

On 2026-12-20 Ben asked session 324b, of the question whether Werner Weinberg's article
"The Qamāṣ Qāṭān Structures" (1968) bears on the qamats sessions' decisions: "please start a
session that will annotate the rows of sheva-dagesh-editions/index.html to reflect where
Weinberg is relevant (if Weinberg is not already mentioned in a relevant doc-note, since
presumably that doc-note will now be added). we can't actually link to our weinberg
adaptation because it is in mam-private but we can reference it".  So a row whose letter
the article bears on, by the extract's fourteenth later record, gives an annotation under
its outcome, after its notes: the article's section or note and printed page, and in a few
words what the article says there.  A row that gives MAM's documentation note, where the
note cites the article, has none.  Session 326 asked him which rows those are and how the
page shows them, and he answered the same day "326-1 A", "326-2 A", "326-3 A", "326-4 A"
and "326-5 A".  So a row gets an annotation where the article names its word, a proper
name, only at another verse, and the annotation says at which verse (326-1 A); none where
the article names a common word only at another verse, as an example of a pattern
(326-2 A); and one at 1 Samuel 28:14, where the article speaks of the qamats of the atom
whose dagesh the row compares, but none at Psalms 55:22, where it speaks of a letter after
the row's (326-3 A).  The annotation is a paragraph among the row's notes, with a menu
(326-4 A), in the words that session 326 showed him (326-5 A).  With "326-6 A", that
nothing be filed, he said what his words had meant: "by "presumably that doc-note will now
be added" I didn't mean that presumably MAM will add a documentation note, I meant
presumably if MAM already has a documentation note mentioning Weinberg, we need not add our
(presumably redundant) weinberg mention".  The introduction names the article and its
transcription in MAM-private, with no link, and the Weinberg menu picks the annotated
rows.

Of the 6 rows that 319-2 added, Ben wrote to session 320 on 2026-12-20: "This suggests that
the scope of what can be a row should be expanded to any pointing (or I suppose spelling)
that we want to highlight/study thathappens to have been turned up in the course of the SD
research".  Session 320 asked him, as its decision 320-3, whether a row may compare such a
difference, and he answered the same day: "320-3 yes but we need to ignore meteg
differences unless they are relevant to the shewa difference because that would turn up
huge numbers of irreelvant differences, i.e. most meteg differences are expected (and we
don't want to try to sort out which ones are unexpected)".  Option A, which he chose, lets a
row compare any mark or letter, MAM's data against the edition, at a letter that a check or
a look has examined, keeps a difference that explains a difference in the shewa as that
row's reason, and has the page's title and introduction speak of MAM's data, not only the
sidecar, with a filter for what a row compares.  His answer to 320-4, "320-4, sure, these
codex checks are low-cost, let's do it", had Codex check qamats size, blind, before each site
where the shewa is on the first of two identical letters, after a qamats gadol in MAM's data,
and the edition agrees with the sidecar; at Psalms 9:14 it found a qamats qatan in the
Simanim Tanakh.  So the extract's fifteenth later record adds a row there that compares the
qamats: its Sidecar column gives MAM's data's qamats, which the sidecar does not change; the
SD-Mark menu's "Qamats size" picks it; the summary table counts it apart; and the page's title
names MAM's data.  The published static pages keep their own titles.

The extract holds only categorical marks, so it declares no character set: the edition's
mark is a category that Codex chose, and the only Hebrew is MAM's atoms.  Every value the
page shows is dispatched here, closed: an unknown edition, mark, outcome, reason, adjustment
or placement raises.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from html import escape
import json
from pathlib import Path
import re
import shutil
import unicodedata
from urllib.parse import quote

from lxml import html
from PIL import Image

from mb_cmn import bib_locales, hebrew_punctuation, uni_denorm
from mb_diff_mpu.describe_diff import letter_name, ordinal
from mb_misc.osis_book_abbrevs import BOOK_ABBREVS
from phonetic_mam import sds
from py_misc import mwd_utils
from sd_editions import paired_observations

DIRECTORY = "sheva-dagesh-editions"
SITES_FILE = "sites.json"
_FNAME = "index.html"
HREF = f"{DIRECTORY}/{_FNAME}"
TITLE = "Shewa and dagesh in MAM, Koren, and Simanim"
_DEFAULT_SIZE_PX = 45
# The comparison and subset pages are each one level below the site's root.
_SITE = ".."
_MAM_WITH_DOC = "MAM-with-doc"
_REPO_URL = "https://github.com/bdenckla/MAM-basics/tree/main"
_SIDECAR_URL = f"{_REPO_URL}/Sheva-dagesh-sidecar"
ISSUE_400 = "issue-400"
_STYLE = "style.css"
# The folder that holds the static pages of chosen sites.
SUBSETS_DIRECTORY = "sheva-dagesh-subsets"

# Each edition's name in prose, in its column, and its abbreviation beside a crop.
_EDITIONS = {
    "koren": ("Koren", "Koren", "Kor"),
    "simanim-tanakh": ("the Simanim Tanakh", "Simanim Tanakh", "SimTan"),
    "simanim-tiqqun": ("the Simanim Tiqqun", "Simanim Tiqqun", "SimTiq"),
}
# Each edition's credit line.  Koren's and the Simanim Tanakh's are the stress-helper
# study's (in/stress-helpers/koren.json and simanim-tanakh.json).
_CREDITS = {
    "koren": (
        "The Koren Classic Tanakh, Classic Edition, Large Size. Koren Publishers"
        " Jerusalem Ltd. © 1962, 2020 for font and text design."
    ),
    "simanim-tanakh": (
        "Torah Nevi’im Ketuvim Simanim, Elḥanan Yosef edition, Jerusalem 5775. © 5783"
        " Shmuel Meir Riachi and Feldheim Publishers."
    ),
    # From the scans of its title page and copyright page, B01 and B02, which name no
    # Feldheim.
    "simanim-tiqqun": (
        "Tiqqun Qorim Simanim, improved edition, Ashkenazi nusaḥ, Jerusalem 5779."
        " © 5779 Shmuel Meir Riachi."
    ),
}
# The marks that a row may compare: a shewa or a dagesh, the sidecar's against the edition's,
# or, by decision 320-3 A, a qamats, MAM's data's against the edition's, at a letter that a
# check looked at.
_MARKS = {"shewa": "shewa", "dagesh": "dagesh", "qamats": "qamats"}
_OVERLAP_EDITIONS = {"koren", "simanim-tanakh"}
_OVERLAP_CHOICE = ("koren-simanim-tanakh", "Kor and SimTan both differ")
# A mark, as the sidecar, MAM's data or the edition has it, in prose.
_MARK_NAMES = {
    "vocal": "vocal shewa",
    "resting": "resting shewa",
    "hataf patah": "ḥataf pataḥ",
    "hataf qamats": "ḥataf qamats",
    "no shewa": "no shewa",
    "hazaq": "dagesh ḥazaq",
    "qal": "dagesh qal",
    "dagesh": "dagesh (one size)",
    "no dagesh": "no dagesh",
    "qamats gadol": "qamats gadol",
    "qamats qatan": "qamats qatan",
}
# The marks of the sidecar's side, which at a qamats is MAM's data's, by its point; the
# sidecar does not change a qamats.
_SIDECAR_MARKS = {
    "shewa": ("vocal", "resting"),
    "dagesh": ("hazaq", "qal"),
    "qamats": ("qamats gadol", "qamats qatan"),
}
_EDITION_MARKS = {
    "shewa": ("vocal", "resting", "hataf patah", "hataf qamats", "no shewa"),
    "dagesh": ("hazaq", "qal", "no dagesh"),
    "qamats": ("qamats gadol", "qamats qatan"),
}
# The edition's recorded category on its one compared letter, in the study's SD notation.
_EDITION_SD_POINTS = {
    "vocal": sds.SHEVA,
    "resting": "",
    "hataf patah": "\N{HEBREW POINT HATAF PATAH}",
    "hataf qamats": "\N{HEBREW POINT HATAF QAMATS}",
    "no shewa": "",
    "hazaq": sds.DAGESH,
    "qal": "",
    "dagesh": sds.DAGESH,
    "no dagesh": "",
}
# The points of the two sizes of qamats, by which MAM's data has them.
_QAMATS_POINTS = {
    "qamats gadol": "\N{HEBREW POINT QAMATS}",
    "qamats qatan": "\N{HEBREW POINT QAMATS QATAN}",
}
# The adjustment of a row that compares a qamats: only decision 320-4 A's check adds one.
_QAMATS_BY = "decision-320-4"
# Each outcome: its key in the Outcome menu, its label there and in a row, and the marks
# it is recorded at.
_OUTCOMES = {
    "agrees, same notation": ("same", "Agrees, same notation", ("shewa",)),
    "agrees, different notation": (
        "different",
        "Agrees, different notation (a ḥataf)",
        ("shewa",),
    ),
    "agrees": ("same", "Agrees, same notation", ("dagesh",)),
    "differs": ("differs", "Differs", ("shewa", "dagesh", "qamats")),
    "agree to disagree": ("agree-to-disagree", "Agree to Disagree", ("shewa",)),
    "undetermined": ("undetermined", "Undetermined", ("shewa", "dagesh")),
    "incomparable": ("incomparable", "Incomparable", ("shewa", "dagesh")),
}
_UNDETERMINED_BECAUSE = {
    "Codex cannot find the letter": "Codex cannot find the letter on the scan.",
    "the scan was upside down": "The scan was upside down.",
    "in the qere font, which has one size of dagesh": (
        "The Simanim Tiqqun has this atom in its qere font, which has only one size of dagesh."
    ),
}
_INCOMPARABLE_BECAUSE = {
    "Koren divides MAM's atom into two atoms with a space": (
        "Koren divides MAM’s atom into two atoms with a space, so its text cannot be"
        " compared with MAM’s atom here."
    ),
    "the Simanim Tiqqun has the atom in its qere font, which has one size of dagesh": (
        "The Simanim Tiqqun has this atom in its qere font, which has only one size of"
        " dagesh, so its dagesh cannot be compared with the sidecar’s here."
    ),
}
# The adjustments of an incomparable site, whose notes say why it has no mark of the
# edition's.
_INCOMPARABLE_BY = ("decision-301-2", "decision-306-2")
# Each kind of difference that a later record flags, by the extract's differs_because: its
# key in the Outcome menu, its full label in the summary and in a row, and its note.
_DIFFERS_BECAUSE = {
    (
        "the edition has a qamats qatan on the letter before, where MAM's data has a qamats"
        " gadol, and the shewa's letter has no dagesh ḥazaq. The edition's qamats qatan and"
        " its resting shewa go together, as MAM's qamats gadol and the sidecar's vocal"
        " shewa do."
    ): (
        "differs-qamats",
        "Differs, codetermined by a difference in qamats size",
        "{edition} has a qamats qatan on the letter before this one, where MAM’s data has"
        " a qamats gadol, and this letter has no dagesh ḥazaq. {edition}’s qamats qatan"
        " and its resting shewa go together, as MAM’s qamats gadol and the sidecar’s vocal"
        " shewa do.",
    ),
    (
        "the edition has a pataḥ on the letter before, where MAM's data has a qamats gadol,"
        " and the shewa's letter has no dagesh ḥazaq. The edition's resting shewa follows"
        " from its pataḥ, as the sidecar's vocal shewa does from MAM's qamats gadol."
    ): (
        "differs-patah",
        "Differs, following from a pataḥ where MAM’s data has a qamats gadol",
        "{edition} has a pataḥ on the letter before this one, where MAM’s data has a"
        " qamats gadol, and this letter has no dagesh ḥazaq. {edition}’s resting shewa"
        " follows from its pataḥ, as the sidecar’s vocal shewa does from MAM’s qamats"
        " gadol.",
    ),
}
_OUTCOME_MENU_LABELS = {
    "different": "Agrees, different notation (ḥataf)",
    "differs-qamats": "Differs: codetermined by qamats",
    "differs-patah": "Differs: determined by pataḥ",
}
_GENERIC_KOREN_DAGESH = ("koren-generic-dagesh", "generic dagesh (Koren)")
_PAIRED_OUTCOMES = {
    paired_observations.SCAN: ("scan-observation", "Mark read, qamats size unchecked"),
    paired_observations.SOFTWARE: ("measured", "Agrees (but only via AMR)"),
    paired_observations.UNAVAILABLE: ("unavailable", "Comparison unavailable"),
}
# The decisions that give a row its differs_because, in the extract's flagged_by.  Decision
# 304-4 C's flag goes with its adjustment; those of decisions 307-5 C, 307-6 A and 320-2 A
# stand beside whatever adjustment the row has.
_FLAGGED_BY = ("decision-304-4", "decision-307-5", "decision-307-6", "decision-320-2")
# A run of Hebrew in a note, with the spaces inside it, and a word of Hebrew: letters,
# points and accents, and the punctuation among them.
_HEBREW = (
    "\N{HEBREW ACCENT ETNAHTA}-\N{HEBREW LETTER TAV}"
    "\N{HEBREW POINT JUDEO-SPANISH VARIKA}"
)
_HEBREW_RUN_RE = re.compile(f"[{_HEBREW}]+(?: [{_HEBREW}]+)*")
_HEBREW_WORD_RE = re.compile(f"[{_HEBREW}]+")
# An apostrophe between two Latin letters, as in "MAM's", which a note in the extract has in
# ASCII and the page sets as a right single quotation mark.
_APOSTROPHE_RE = re.compile("(?<=[A-Za-z])'(?=[A-Za-z])")
# The variants of MAM's qamats template that a row may compare, by the extract's
# qamats_atom: each one's label beside MAM's atom and its title there.
_QAMATS_ATOMS = {
    "dalet": (
        "MAM, dalet",
        "MAM’s dalet variant, by the rules of grammar, with a qamats qatan",
    ),
    "samekh": (
        "MAM, Sephardic",
        "MAM’s Sephardic variant, with a qamats gadol",
    ),
}
# Decision 307-5 C: each edition's pattern, the variant whose qamats it usually has.
EDITION_QAMATS_VARIANTS = {
    "koren": "dalet",
    "simanim-tanakh": "samekh",
    "simanim-tiqqun": "samekh",
}
VARIANT_OF_QAMATS = {"qamats qatan": "dalet", "qamats gadol": "samekh"}
# The Qamats pattern menu: each row's choice, by the extract's qamats_pattern, and its label;
# "elsewhere" is a row with no choice of variant to make.
_QAMATS_PATTERNS = {
    "follows": ("follows", "Follows the usual pattern"),
    "against": ("against", "Against the usual pattern"),
    "neither": ("neither", "Neither of MAM’s variants"),
    None: ("elsewhere", "No choice of variant"),
}
# The note under the outcome of a row that compares a variant of the qamats template, by
# its qamats_atom and its qamats_pattern.
_DIFFERING_VARIANT_MARKS = (
    "The sidecar gives the {letter} {dalet_mark} in the dalet variant and"
    " {samekh_mark} in the Sephardic variant. "
)
_QAMATS_NOTES = {
    ("dalet", "follows"): _DIFFERING_VARIANT_MARKS
    + (
        "{edition} has a qamats qatan, so the row compares the dalet variant"
        " (decision 307-5 C)."
    ),
    ("samekh", "follows"): _DIFFERING_VARIANT_MARKS
    + (
        "{edition} has the Sephardic variant’s qamats gadol, so the row compares that variant"
        " (decision 307-5 C)."
    ),
    ("samekh", "against"): _DIFFERING_VARIANT_MARKS
    + (
        "{edition} usually has the dalet variant’s qamats qatan. Here {edition} has a"
        " qamats gadol, so the row compares the Sephardic variant (decision 307-5 C)."
    ),
    ("dalet", "against"): _DIFFERING_VARIANT_MARKS
    + (
        "{edition} usually has the Sephardic variant’s qamats gadol. Here {edition} has a"
        " qamats qatan, so the row compares the dalet variant (decision 307-5 C)."
    ),
    ("both", "neither"): (
        "The sidecar gives the {letter} {dalet_mark} in both MAM variants."
        " {edition} differs from both, so the row shows both (decision 307-8)."
    ),
    ("dalet", None): (
        "The sidecar gives the {letter} {dalet_mark} in both MAM variants. The row"
        " shows the dalet variant because it follows {edition}’s pattern (decision 307-5 C)."
    ),
    ("samekh", None): (
        "The sidecar gives the {letter} {samekh_mark} in both MAM variants. The row"
        " shows the Sephardic variant because it follows {edition}’s pattern"
        " (decision 307-5 C)."
    ),
}
# MAM's qamats template, as its wikitext has it.
_TEMPLATE = "{{מ:קמץ|ד=…|ס=…}}"
# The results page of the letters where the qamats template's variants differ.
_VARIANTS_FNAME = "qamats-variants.html"
_VARIANTS_TITLE = (
    "Where the variants of MAM’s qamats template differ, in the comparison of the"
    " Sheva-dagesh sidecar with printed editions"
)
# A later record's change, said under the outcome.  None where the reason above says it.
_ADJUSTMENTS = {
    "qamats-refresh": (
        "A Wikisource revision gave the preceding vowel a qamats qatan."
        " The sidecar’s rules now give a resting shewa."
    ),
    "ezra-4-15-analogue": (
        "An analogue of Ezra 4:15. The shewa is resting in both qamats variants under the"
        " sidecar rules. The row shows MAM’s dalet variant."
    ),
    "turned-confirmed": (
        "The scan was upside down; Codex found the mark on the scan turned right side up."
    ),
    "turned-unconfirmed": (
        "Turned right side up, the software agrees with the sidecar here, but no agent has"
        " confirmed it."
    ),
    "decision-281-1": "The scan shows {edition}’s square dagesh ḥazaq at the letter.",
    "smaller-type": (
        "The atom’s type is smaller than the page’s; Codex found the same mark again."
    ),
    "qere-font": None,
    "turned-rechecked": (
        "The scan was upside down; Codex found the mark on the scan turned right side up,"
        " in a later check."
    ),
    "marginal-qere": None,
    "decision-292-2": (
        "The scan was upside down. Turned right side up, Codex found a dagesh qal here in a"
        " later check, but the scan shows {edition}’s square dagesh ḥazaq at the letter."
    ),
    "marginal-qere-found": None,
    "marginal-qere-found-holam-male": (
        "Koren’s qere has a vav after its first letter, a ḥolam male where MAM’s atom has"
        " a ḥolam ḥaser, so the letter is one place later in Koren’s qere."
    ),
    "decision-301-2": None,
    "review-found": None,
    "decision-304-4": (
        "The sidecar’s vocal shewa here is from its entry for this atom, which stays;"
        " sans the entry, the sidecar’s rules give a resting shewa."
    ),
    "decision-306-2": None,
    "decision-296-6": None,
    "decision-282-2": ("The sidecar’s rules give a resting shewa here."),
    "decision-304-5": ("The sidecar’s rules give a resting shewa here."),
    ISSUE_400: (
        "The sidecar has a resting shewa here before a dagesh qal. Koren and the"
        " Simanim Tanakh also have a resting shewa at this letter."
    ),
    "decision-319-2": (
        "The check chose no site here. Codex found {edition}’s marks on a tile of the"
        " atom in a later check of qamats size conducted blind to the sidecar’s marks, and Ben"
        " added the site by hand (decision 319-2 A)."
    ),
    "decision-320-4": (
        "This row compares the size of a qamats in MAM’s data with its size in {edition}."
        " The Sidecar column gives the qamats directly from MAM’s data. Codex found"
        " {edition}’s qamats on a tile of the atom, blind to MAM’s qamats, in a later check"
        " of qamats size before a shewa on the first of two identical letters (decisions"
        " 320-4 A and 320-3 A)."
    ),
}
# Codex's verdict on the software's placement of the letter, said under the outcome of a
# site with a crop.
_CROP_NOTES = {
    "right": None,
    "corrected crop": None,
    "wrong": (
        "Codex found the software’s placement of the letter wrong, so this crop is wider"
        " and has no bar."
    ),
    "unsure": (
        "Codex was unsure of the software’s placement of the letter, so this crop is wider"
        " and has no bar."
    ),
    "unconfirmed": (
        "No agent has looked at the software’s placement of the letter, so this crop is"
        " wider and has no bar."
    ),
    "marginal qere": "Koren’s pointed marginal qere is enlarged to approximate the body type.",
}
# The same, at a site whose outcome would have a crop but which has none: one the software
# did not place, and one where Codex could not find the letter, having found the
# placement wrong, since that crop can show other words only.
_NO_CROP_NOTES = {
    "not placed": (
        "The software did not place the atom, so there is no crop; Codex found it on the"
        " scan."
    ),
    "wrong": (
        "Codex found the software’s placement of the letter wrong, so there is no crop."
    ),
}
# A site whose atom a review found off the software's box, which has no crop since its
# outcome is agreement in the same notation; another outcome would raise.  The
# adjustments whose notes say how the review found it.
_BY_REVIEW = "found by review"
_REVIEW_FOUND_BY = ("review-found", "decision-296-6", "ezra-4-15-analogue")
_PLACEMENTS = {*_CROP_NOTES, *_NO_CROP_NOTES, _BY_REVIEW}
# The outcomes whose sites have no crop: agreement in the same notation.
_NO_CROP = ("agrees, same notation", "agrees")
_CANNOT_FIND = "Codex cannot find the letter"
_VARIKA = {
    True: ("with", "with varika"),
    False: ("without", "sans varika"),
}
# The Weinberg menu filters by whether the site has an annotation of Weinberg's article.
_WEINBERG = {
    True: ("with", "with Weinberg"),
    False: ("without", "sans Weinberg"),
}
_WEINBERG_CITED = "Weinberg 1968, "
_WEINBERG_PATH = "masorah-books/books/weinberg1968/weinberg1968.md"
# Each static page's title, description of its sites, and predicate for choosing them.
_SUBSETS = {
    "shewa-before-dagesh-qal": (
        "Shewa sites before a dagesh qal, in the comparison of the Sheva-dagesh sidecar"
        " with printed editions",
        "the letter has a shewa and the next letter has a dagesh qal, as the sidecar"
        " has it",
        lambda s: s["mark"] == "shewa" and _next_has_dagesh_qal(s),
    ),
}
# How high an edition's letters stand in its crops, in the crops' pixels: the median over
# the 28 crops of the first static page, from the letter finder that session 307d wrote for
# its figures, measured on 2026-12-20 (Koren 73 to 77, the Simanim Tanakh 65 to 68).  A
# static page scales each crop so that its letters stand _LETTER_PX CSS pixels high, and sets
# MAM's atom at _FONT_PX, at which Taamey D's letters, 1128 units of its 2048-unit em, stand
# as high: Ben's rule for an image above its Unicode text, in the hebrew-prose skill.
_CROP_LETTER_PX = {"koren": 75, "simanim-tanakh": 66}
_KOREN_MARGIN_LETTER_PX = 68
_LETTER_PX = 30
_FONT_PX = round(_LETTER_PX * 2048 / 1128, 1)
# The static pages' figures: each crop above MAM's atom, each beside its label.
_FIG_STYLE = f"""<style>
.fig {{ display: grid; grid-template-columns: auto auto; align-items: center; column-gap: .8rem; row-gap: .3rem; }}
.fig .label {{ font-size: .85rem; justify-self: end; color: light-dark(#4b5762, #bcc8d0); }}
.fig .it {{ justify-self: center; text-align: center; }}
.fig img {{ display: block; }}
.fig .hebrew {{ font-size: {_FONT_PX}px; font-weight: 400; font-synthesis: none; line-height: 1.3; white-space: nowrap; }}
.fig .hebrew .line {{ display: block; }}
</style>"""
# The settings of the page's address that are not menus: each one's value, which
# controls.js knows, and what it does.
_SWITCHES = {"images": ("show", "shows the crops, as Show images does")}
_LETTERS_RE = re.compile("[\N{HEBREW LETTER ALEF}-\N{HEBREW LETTER TAV}]")
_NON_FINAL_LETTERS = str.maketrans("ךםןףץ", "כמנפצ")
_ORDINAL_WORDS = ("first", "second", "third", "fourth", "fifth", "sixth")


def _check(site, output_dir):
    key = f"{site['id']} {site['edition']} letter {site['letter_number']}"
    mark = site["mark"]
    if site["edition"] not in _EDITIONS or mark not in _MARKS:
        raise ValueError(f"Unknown edition or mark: {key}")
    if site["edition"] == "koren" and mark != "shewa":
        raise ValueError(f"Koren was compared at shewa marks only: {key}")
    if site["outcome"] not in _OUTCOMES or mark not in _OUTCOMES[site["outcome"]][2]:
        raise ValueError(f"Unknown outcome for a {mark}: {key}")
    if site["sidecar_has"] not in _SIDECAR_MARKS[mark]:
        raise ValueError(f"Unknown sidecar mark: {key}")
    undetermined = site["outcome"] == "undetermined"
    incomparable = site["outcome"] == "incomparable"
    if (undetermined or incomparable) != (site["edition_has"] is None):
        raise ValueError(f"A site has a mark it should not, or lacks one: {key}")
    if (
        site["edition_has"] is not None
        and site["edition_has"] not in _EDITION_MARKS[mark]
    ):
        raise ValueError(f"Unknown edition mark: {key}")
    if undetermined != (site["undetermined_because"] in _UNDETERMINED_BECAUSE):
        raise ValueError(f"Unknown or misplaced reason: {key}")
    if incomparable != (site["incomparable_because"] in _INCOMPARABLE_BECAUSE):
        raise ValueError(f"Unknown or misplaced reason it is incomparable: {key}")
    if site["adjustment"] is not None and site["adjustment"] not in _ADJUSTMENTS:
        raise ValueError(f"Unknown adjustment: {key}")
    # The adjustment's note says that a row compares a qamats, and what its Sidecar column
    # gives there.
    if (mark == "qamats") != (site["adjustment"] == _QAMATS_BY):
        raise ValueError(
            f"A qamats compared by no known decision, or the reverse: {key}"
        )
    # The adjustment's note says why an incomparable site has no mark.
    if incomparable != (site["adjustment"] in _INCOMPARABLE_BY):
        raise ValueError(
            f"An incomparable site by no known decision, or the reverse: {key}"
        )
    flagged = site["differs_because"] is not None
    if flagged and site["differs_because"] not in _DIFFERS_BECAUSE:
        raise ValueError(f"Unknown reason it differs: {key}")
    if flagged != (site["flagged_by"] in _FLAGGED_BY):
        raise ValueError(
            f"A reason it differs by no known decision, or the reverse: {key}"
        )
    if site["flagged_by"] is not None and site["flagged_by"] not in _FLAGGED_BY:
        raise ValueError(f"Unknown decision that flags a site: {key}")
    if (site["flagged_by"] == "decision-304-4") != (
        site["adjustment"] == "decision-304-4"
    ):
        raise ValueError(f"Decision 304-4 C's flag without its adjustment: {key}")
    # The reason's wording says that the edition's shewa is resting and the sidecar's not.
    if flagged and (
        site["outcome"] != "differs"
        or mark != "shewa"
        or (site["sidecar_has"], site["edition_has"]) != ("vocal", "resting")
    ):
        raise ValueError(f"A reason it differs where no shewa differs so: {key}")
    # A row's notes are a list of texts, and MAM's documentation note, where a row has one,
    # is a text in MAM-normal mark order, one doc-part a line, with no empty doc-part.
    notes, doc_note = site["notes"], site["doc_note"]
    if notes is not None and (
        not isinstance(notes, list)
        or not notes
        or not all(isinstance(note, str) and note for note in notes)
    ):
        raise ValueError(f"Notes that are not a list of texts: {key}")
    for note in notes or ():
        _note_html(note)
    # An annotation of Weinberg 1968's is a text that cites the article first.
    annotation = site["weinberg_1968"]
    if annotation is not None:
        if not isinstance(annotation, str) or not annotation.startswith(
            _WEINBERG_CITED
        ):
            raise ValueError(f"An annotation that does not cite Weinberg 1968: {key}")
        _note_html(annotation)
    if doc_note is not None and (
        not isinstance(doc_note, str)
        or not all(part.strip() for part in doc_note.split("\n"))
        or not uni_denorm.has_std_mark_order(doc_note)
    ):
        raise ValueError(
            f"A documentation note that is not a text, or out of order: {key}"
        )
    if site["placement"] not in _PLACEMENTS or not isinstance(site["varika"], bool):
        raise ValueError(f"Unknown placement or varika: {key}")
    by_review = site["placement"] == _BY_REVIEW
    if by_review != (site["adjustment"] in _REVIEW_FOUND_BY):
        raise ValueError(f"A site found by review with no note, or the reverse: {key}")
    if by_review and site["outcome"] not in _NO_CROP:
        raise ValueError(f"A site found by review that would want a crop: {key}")
    if not site["word"] or not uni_denorm.has_std_mark_order(site["word"]):
        raise ValueError(f"Missing or out-of-order atom: {key}")
    _check_sidecar_word(site, key)
    _check_qamats(site, key)
    cannot_find = site["undetermined_because"] == _CANNOT_FIND
    if cannot_find and site["placement"] != "wrong":
        raise ValueError(f"Codex cannot find a letter it found well placed: {key}")
    # A row at a letter on the qamats results page or the #400 subset page keeps its crop.
    if site["outcome"] in _NO_CROP and not crop_on_agreement(site):
        wants_crop = False
    else:
        wants_crop = not (cannot_find or site["placement"] == "not placed")
    if wants_crop != (site["crop"] is not None):
        raise ValueError(f"A crop where none belongs, or none where one does: {key}")
    if site["crop"] is not None:
        crop = Path(site["crop"])
        if len(crop.parts) != 2 or crop.parts[0] != "img":
            raise ValueError(f"Unexpected crop path: {key}")
        if not (output_dir / crop).is_file():
            raise FileNotFoundError(output_dir / crop)


def _check_qamats(site, key):
    """A row's qamats fields: either all null, or MAM's two variants, each folding from its
    marked atom, the variant or variants that the row compares, whose marks at the site's
    letter are the sidecar's mark there where the row compares both, and the edition's
    pattern, which agrees with the edition and the variant compared."""
    atom, variants, pattern = (
        site["qamats_atom"],
        site["qamats_variants"],
        site["qamats_pattern"],
    )
    # Decision 319-2 A added Koren's rows at the samekh variant's letters.
    if (site["adjustment"] == "decision-319-2") != (
        site["edition"] == "koren" and pattern == "against"
    ):
        raise ValueError(
            f"A row of decision 319-2 A that follows Koren's pattern: {key}"
        )
    if atom is None:
        if variants is not None or pattern is not None:
            raise ValueError(f"Qamats fields with no qamats_atom: {key}")
        return
    if (atom, pattern) not in _QAMATS_NOTES or set(variants) != set(_QAMATS_ATOMS):
        raise ValueError(f"Unknown qamats_atom or qamats_pattern: {key}")
    marks = {}
    for name, variant in variants.items():
        word, marked = variant["word"], variant["sidecar_word"]
        if sds.fold(marked) != word or not uni_denorm.has_std_mark_order(word):
            raise ValueError(f"MAM's {name} variant is not its marked atom: {key}")
        marks[name] = _sidecar_has(marked, site, key)
    if variants["dalet"]["word"] == variants["samekh"]["word"]:
        raise ValueError(f"Two variants that do not differ: {key}")
    shown = variants["dalet" if atom == "both" else atom]
    if (site["word"], site["sidecar_word"]) != (shown["word"], shown["sidecar_word"]):
        raise ValueError(f"The row's atom is not the variant it compares: {key}")
    # The variants differ at the site's letter exactly where the row has a pattern that a
    # variant follows or is against.
    if (marks["dalet"] != marks["samekh"]) != (pattern in ("follows", "against")):
        raise ValueError(f"A pattern where the variants agree, or the reverse: {key}")
    if pattern in ("follows", "against"):
        follows = atom == EDITION_QAMATS_VARIANTS[site["edition"]]
        if follows != (pattern == "follows"):
            raise ValueError(f"The edition's pattern is not {pattern}: {key}")
    elif pattern == "neither":
        if site["outcome"] != "differs":
            raise ValueError(f"Neither variant, but the row does not differ: {key}")
    elif atom != EDITION_QAMATS_VARIANTS[site["edition"]]:
        raise ValueError(f"Not the edition's pattern, with no reason: {key}")


def _sidecar_has(marked, site, key):
    """The sidecar's mark at the site's letter in marked, an atom with the sidecar's
    distinctions.  A dagesh site's letter is bet, gimel, dalet, kaf, pe or tav, the only
    letters where a dagesh qal stands; a dagesh site on any other letter raises (Ben's
    decision 306-4 A).  At a row that compares a qamats, the mark is MAM's data's qamats
    there, by its point."""
    cluster = _letter_clusters(marked)[site["letter_number"] - 1]
    if site["mark"] == "shewa":
        return "vocal" if sds.SHEVA_NA in cluster else "resting"
    if site["mark"] == "qamats":
        sizes = [size for size, point in _QAMATS_POINTS.items() if point in cluster]
        if len(sizes) != 1:
            raise ValueError(f"Not one qamats at the site's letter: {key}")
        return sizes[0]
    if site["mark"] != "dagesh":
        raise ValueError(f"Unknown mark: {key}")
    if cluster[0] in sds.BGDKPT:
        return "hazaq" if sds.DAGESH_XAZAQ in cluster else "qal"
    raise ValueError(f"A dagesh site outside bet, gimel, dalet, kaf, pe and tav: {key}")


def _letter_clusters(word):
    clusters = sds.clusters(word)
    if not all(sds.is_letter(cluster[0]) for cluster in clusters):
        raise ValueError(f"An atom with a mark before its first letter: {word!r}")
    return clusters


def _check_sidecar_word(site, key):
    """The atom with the sidecar's distinctions must be the atom, folded, and must have
    the sidecar's mark at the site's letter (``_sidecar_has``)."""
    marked = site["sidecar_word"]
    if sds.fold(marked) != site["word"]:
        raise ValueError(f"The sidecar's atom is not MAM's: {key}")
    if _sidecar_has(marked, site, key) != site["sidecar_has"]:
        raise ValueError(f"The sidecar's atom does not have its mark: {key}")
    if not uni_denorm.has_std_mark_order(_distinctions(marked)):
        raise ValueError(f"Out-of-order distinctions under the atom: {key}")


def _distinctions(marked):
    """Display the sidecar's dagesh ḥazaq and vocal shewa in MAM-normal order.

    A masorah circle makes each displayed dagesh easier to see.
    """
    letters = []
    for cluster in _letter_clusters(marked):
        has_dagesh = sds.DAGESH_XAZAQ in cluster
        letters.append(
            cluster[0]
            + (sds.DAGESH if has_dagesh else "")
            + (sds.SHEVA if sds.SHEVA_NA in cluster else "")
            + (hebrew_punctuation.MCIRC if has_dagesh else "")
        )
    return "".join(letters)


def _abbr(text, title):
    return f'<abbr title="{escape(title, quote=True)}">{escape(text)}</abbr>'


def _reference(site):
    return f'{BOOK_ABBREVS[site["book"]]} {site["chapter"]}:{site["verse"]}'


def _verse_href(site, site_root):
    return (
        f"{site_root}/{_MAM_WITH_DOC}/{mwd_utils.href_for_bkid(site['book'])}"
        f"#{_verse_anchor(site['book'], site['chapter'], site['verse'])}"
    )


def _verse_anchor(book, chapter, verse):
    return mwd_utils.mk_chapnver_id_from_bcvt(
        bib_locales.mk_bcvtmam(book, chapter, verse)
    )


def _row_anchor(address):
    book, chapter, verse, atom = address
    return f"{bib_locales.ordered_short(book)}-{_verse_anchor(book, chapter, verse)}-a{atom}"


# The addresses identify the particular atoms discussed in the outcome notes.
_RELATED_ROWS = {
    "Isaiah 38:14": ("Isaiah", 38, 14, 11),
    "Psalms 9:14": ("Psalms", 9, 14, 1),
    "1 Chronicles 2:53": ("1Chronicles", 2, 53, 10),
    "1 Chronicles 4:2": ("1Chronicles", 4, 2, 15),
    "1 Chronicles 23:6": ("1Chronicles", 23, 6, 1),
    "1 Chronicles 24:3": ("1Chronicles", 24, 3, 1),
}
_RELATED_RE = re.compile(r"\b(?:" + "|".join(map(re.escape, _RELATED_ROWS)) + r")\b")


def _related_note_html(note):
    return _RELATED_RE.sub(
        lambda m: f'<a href="#{_row_anchor(_RELATED_ROWS[m[0]])}">{m[0]}</a>',
        _note_html(note),
    )


_NOTE_QUOTES = str.maketrans(
    {
        "\N{HEBREW PUNCTUATION GERSHAYIM}": '"',
        "\N{HEBREW PUNCTUATION GERESH}": "'",
    }
)


def _note_parts(parts):
    # MAM-with-doc applies Hebrew punctuation and wraps the text across lines.
    return tuple(" ".join(part.translate(_NOTE_QUOTES).split()) for part in parts)


def _doc_note_links(sites, folder):
    """Find unique exact matches to anchored notes in the rendered per-book big-doc files."""
    needed = defaultdict(set)
    for site in sites:
        if site["doc_note"] is not None:
            needed[site["book"]].add(
                _verse_anchor(site["book"], site["chapter"], site["verse"])
            )
    links = defaultdict(list)
    for book, verses in needed.items():
        name = mwd_utils.filename_for_bkid_for_bido(book)
        path = folder / name
        if not path.is_file():
            continue  # Books whose notes all fit in the verse table have no big-doc page.
        doc = html.fromstring(path.read_text(encoding="utf-8"))
        for first in doc.find_class("mam-doc-part-0"):
            anchor = first.attrib["id"]
            verse = anchor.partition("doc")[0]
            if verse not in verses:
                continue
            rest = first.getnext()
            parts = [first.text_content()]
            if rest is not None and "mam-doc-parts" in rest.classes:
                parts.extend(li.text_content() for li in rest.findall("li"))
            links[book, verse, _note_parts(parts)].append(
                f"{_SITE}/{_MAM_WITH_DOC}/{quote(name)}#{anchor}"
            )
    return {key: hrefs[0] for key, hrefs in links.items() if len(hrefs) == 1}


def _doc_note_href(site, links):
    if site.get("doc_note") is None:
        return None
    book = site["book"]
    verse = _verse_anchor(book, site["chapter"], site["verse"])
    return links.get((book, verse, _note_parts(site["doc_note"].splitlines())))


def _location(site):
    """The scan, page and line, under the verse."""
    if site["scan"] is None:
        return ""
    scan = escape(site["scan"], quote=True)
    if site["printed_page"] is not None:
        where = f"p. {site['printed_page']}"
    else:
        where = f"scan {escape(Path(site['scan']).stem)}"
    if site["line"] is not None:
        where += f", line {site['line']}"
    return f'<span class="source" title="{scan}">{where}</span>'


def _outcome(site):
    """The site's key in the Outcome menu and its full label in the row."""
    if site["outcome"] is None:
        evidence = site["evidence"]
        if evidence == paired_observations.SCAN and site["edition_has"] == "dagesh":
            return _GENERIC_KOREN_DAGESH
        return _PAIRED_OUTCOMES[evidence]
    if site["differs_because"] is not None:
        key, label, _ = _DIFFERS_BECAUSE[site["differs_because"]]
    else:
        key, label, _ = _OUTCOMES[site["outcome"]]
    return key, label


def _letter_locator(site):
    """Name the letter in MAM's atom, using its final position or occurrence if repeated."""
    letters = _letters(site["word"]).translate(_NON_FINAL_LETTERS)
    number = site["letter_number"]
    letter = letters[number - 1]
    name = letter_name(letter)
    if letters.count(letter) == 1:
        return name
    if number == len(letters):
        return f"the final {name}"
    occurrence = letters[:number].count(letter)
    order = (
        _ORDINAL_WORDS[occurrence - 1]
        if occurrence <= len(_ORDINAL_WORDS)
        else ordinal(occurrence)
    )
    return f"the {order} {name}"


def _observation_detail(site, locator):
    sidecar_has = escape(_MARK_NAMES[site["sidecar_has"]], quote=True)
    detail = (
        f'<br><span title="MAM and sidecar: {sidecar_has}">{escape(locator)}</span>'
    )
    if site["edition_has"] is not None:
        detail += f'<br>{escape(_MARK_NAMES[site["edition_has"]])}'
    if site["placement"] == "marginal qere":
        detail += "<br>Marginal qere"
    if site["adjustment"] == "marginal-qere-found-holam-male":
        detail += f"<br>Qere letter {site['letter_number'] + 1}"
    return detail


def _edition_site(site, index, locator, detail):
    _, column, short = _EDITIONS[site["edition"]]
    sidecar_has = escape(_MARK_NAMES[site["sidecar_has"]], quote=True)
    crop = ""
    if site["crop"]:
        src = escape(site["crop"], quote=True)
        alt = f"{column} scan crop for {_reference(site)}, {locator}"
        if site["placement"] == "marginal qere":
            alt += " in the marginal qere"
        if site["adjustment"] == "marginal-qere-found-holam-male":
            alt += f" (letter {site['letter_number'] + 1})"
        if site["adjustment"] == "decision-301-2":
            alt += " at the end of the first atom"
        crop = (
            f'<div class="item scan" hidden><span class="edition" dir="ltr">'
            f'{_abbr(short, column)}{detail}</span><a href="{src}">'
            f'<img src="{src}" alt="{escape(alt, quote=True)}"'
            ' loading="lazy" decoding="async"></a></div>'
        )
    attrs = " ".join(
        f'data-{name}="{escape(value, quote=True)}"'
        for name, _, _, _, field in _menu_specs()
        if (value := field(site)) is not None
    )
    address = escape(f"letter {site['letter_number']}, {site['letter']}", quote=True)
    return (
        f'<div class="site" data-site="{index}" {attrs} '
        f'data-letter-address="{address}" '
        f'data-edition-name="{escape(column, quote=True)}" '
        f'data-sidecar-has="{sidecar_has}">{crop}</div>'
    )


def _observation_content(site):
    if site["adjustment"] == "decision-301-2":
        letters = _letters(site["word"])
        end = site["letter_number"]
        return (
            f'<bdi class="hebrew" dir="rtl" lang="hbo">{escape(letters[:end - 1])}'
            f"<mark>{escape(letters[end - 1])}</mark> {escape(letters[end:])}</bdi>"
        )
    return _observed_atom(site) if site["edition_has"] is not None else ""


def _edition_stack(group):
    observations = defaultdict(list)
    for index, site in enumerate(group):
        locator = _letter_locator(site)
        detail = _observation_detail(site, locator)
        content = _observation_content(site)
        # The same drawn letter can stand for different marks or alignments.
        # The outcome column records the evidence for each edition separately.
        key = (
            content,
            detail,
            site["mark"],
            site["letter_number"],
            site["word"],
            site["qamats_atom"],
            site.get("paired_variant_unknown", False),
            None if content else index,
        )
        observations[key].append((index, site, locator))
    items = []
    for (content, detail, *_), members in observations.items():
        editions = []
        sites = []
        for index, site, locator in members:
            sites.append(_edition_site(site, index, locator, detail))
            _, column, short = _EDITIONS[site["edition"]]
            editions.append(
                f'<span class="observation-edition" data-observation-site="{index}">'
                f"{_abbr(short, column)}</span>"
            )
        items.append(
            f'<div class="evidence">{"".join(sites)}<div class="item observation">'
            f'<span class="edition" dir="ltr">{"".join(editions)}'
            f'<span class="observation-detail">{detail}</span></span> {content}</div></div>'
        )
    return "".join(items)


def _observed_atom(site):
    # The letters and their numbers come from MAM, including where Koren's qere
    # has a vav that shifts the observed letter's place in that edition.
    letters = list(_letters(site["word"]))
    index = site["letter_number"] - 1
    points = _QAMATS_POINTS if site["mark"] == "qamats" else _EDITION_SD_POINTS
    letters[index] += points[site["edition_has"]]
    if qamats := site.get("preceding_qamats"):
        letters[index - 1] += _QAMATS_POINTS[qamats["edition_has"]]
    letters = [escape(letter) for letter in letters]
    letters[index] = f"<mark>{letters[index]}</mark>"
    return f'<span class="hebrew" dir="rtl" lang="hbo">{"".join(letters)}</span>'


def _mam_atoms(site):
    """MAM's atom or atoms that the row compares, each with its label: "MAM", or, where
    the row compares a variant of the qamats template, the variant's label, and both
    variants where it compares both (decision 307-8)."""
    return [
        ("MAM" if name is None else _abbr(*_QAMATS_ATOMS[name]), atom)
        for name, atom in compared_atoms(site)
    ]


def compared_atoms(site):
    """The compared qamats variants and their data, or the site's atom on its own."""
    if site["qamats_atom"] is None:
        return [(None, site)]
    return [(name, site["qamats_variants"][name]) for name in _compared_variants(site)]


def display_key(site, name, atom):
    return (
        site["book"],
        site["chapter"],
        site["verse"],
        site["atom"],
        name,
        atom["word"],
    )


def _with_overlap(sites):
    """Tag each edition's observation once when both differ at the same mark."""
    by_mark = defaultdict(list)
    for index, site in enumerate(sites):
        if site["edition"] not in _OVERLAP_EDITIONS or site["outcome"] != "differs":
            continue
        for name, atom in compared_atoms(site):
            key = (
                display_key(site, name, atom),
                site["letter_number"],
                site["letter"],
                site["mark"],
                site["sidecar_has"],
            )
            by_mark[key].append(index)
    overlapping = {
        index
        for indices in by_mark.values()
        if {sites[i]["edition"] for i in indices} == _OVERLAP_EDITIONS
        for index in indices
    }
    return [
        {**site, "overlap": _OVERLAP_CHOICE[0]} if index in overlapping else site
        for index, site in enumerate(sites)
    ]


def _mam_display(group, accented):
    """Show the shared MAM atom once, with separate lines for its source alternatives."""
    displays = {}
    for site in group:
        for name, atom in compared_atoms(site):
            key = display_key(site, name, atom)
            displays[key, atom["sidecar_word"]] = name
    items = []
    for (key, marked), name in displays.items():
        label = "MAM" if name is None else _abbr(*_QAMATS_ATOMS[name])
        lines = "".join(
            f'<span class="line">{escape(text)}'
            + (f' <bdi class="accent-source">{escape(branch)}</bdi>' if branch else "")
            + "</span> "
            for branch, text in accented[key]
        )
        lines += f'<span class="line">{escape(_distinctions(marked))}</span>'
        items.append(
            f'<div class="item mam"><span class="edition" dir="ltr">{label}</span>'
            f'<span class="hebrew" dir="rtl" lang="hbo">{lines}</span></div>'
        )
    return "".join(items)


def _mam_word(atom):
    """MAM's atom, and under it its letters with the sidecar's distinctions, from atom's
    word and sidecar_word.  The space between the two lines, which the stylesheet does not
    draw, keeps the search box from matching letters across them, as the slash once did.
    """
    return (
        f'<span class="line">{escape(atom["word"])}</span> '
        f'<span class="line">{escape(_distinctions(atom["sidecar_word"]))}</span>'
    )


def _qamats_note(site, edition):
    marks = {
        name: _with_article(_sidecar_has(variant["sidecar_word"], site, site["id"]))
        for name, variant in site["qamats_variants"].items()
    }
    return _QAMATS_NOTES[site["qamats_atom"], site["qamats_pattern"]].format(
        letter=site["letter"],
        edition=edition,
        dalet_mark=marks["dalet"],
        samekh_mark=marks["samekh"],
    )


def _site_outcome(site, *, variant_page=False, doc_href=None):
    """The outcome, remarks and annotations for an individual site."""
    _, outcome_label = _outcome(site)
    evidence = site.get("evidence")
    if evidence is not None:
        note = site.get("reason")
        if site.get("preceding_qamats"):
            note = _qamats_note(site, _EDITIONS[site["edition"]][2])
        elif evidence == paired_observations.SCAN and site["outcome"] is not None:
            note = "Checked on the scan in the paired comparison."
        elif (
            evidence == paired_observations.SOFTWARE and site["paired_variant_unknown"]
        ):
            note = "The edition’s qamats size has yet to be checked."
        return f"<strong>{escape(outcome_label)}</strong>" + (
            f"<p>{escape(note)}</p>" if note else ""
        )
    _, column, short = _EDITIONS[site["edition"]]
    note_edition = column if site["edition"] == "koren" else short
    if site["crop"] is not None:
        placement = _CROP_NOTES[site["placement"]]
    elif site["outcome"] in _NO_CROP:
        placement = None
    else:
        placement = _NO_CROP_NOTES[site["placement"]]
    differs = _DIFFERS_BECAUSE.get(site["differs_because"])
    adjustment = _ADJUSTMENTS.get(site["adjustment"])
    # An updated atom can also have a site at a different shewa.
    if site["adjustment"] == ISSUE_400 and not (
        site["sidecar_has"] == site["edition_has"] == "resting"
        and _next_has_dagesh_qal(site)
    ):
        adjustment = None
    notes = [
        _UNDETERMINED_BECAUSE.get(site["undetermined_because"]),
        _INCOMPARABLE_BECAUSE.get(site["incomparable_because"]),
        _qamats_note(site, short) if site["qamats_atom"] is not None else None,
        differs[2].format(edition=note_edition) if differs else None,
        adjustment.format(edition=note_edition) if adjustment else None,
        placement,
    ]
    paragraphs = [f"<p>{escape(note)}</p>" for note in notes if note]
    # The extract's notes of the row, and MAM's documentation note at its atom, labelled
    # and right to left, as Ben asked of session 320 (the module docstring quotes him).
    note_html = _note_html if variant_page else _related_note_html
    paragraphs += [f"<p>{note_html(note)}</p>" for note in site["notes"] or ()]
    if site["weinberg_1968"] is not None:
        paragraphs.append(f"<p>{_note_html(site['weinberg_1968'])}</p>")
    if site["doc_note"] is not None:
        note = f'<p dir="rtl">{_doc_note_html(site["doc_note"])}</p>'
        if variant_page:
            paragraphs += ["<p>MAM’s documentation note:</p>", note]
        else:
            link = (
                f'<p class="doc-note-link"><a href="{escape(doc_href, quote=True)}">'
                "Open this note in MAM with doc</a></p>"
                if doc_href
                else ""
            )
            paragraphs.append(
                '<details class="doc-note"><summary>MAM documentation note</summary>'
                f"{note}{link}</details>"
            )
    return f"<strong>{escape(outcome_label)}</strong>" + "".join(paragraphs)


def _verse_link(site):
    return (
        f'<a href="{escape(_verse_href(site, _SITE), quote=True)}">'
        f"{escape(_reference(site))}</a><br><small>atom {site['atom']}</small>"
    )


def _verse_cell(group):
    site = group[0]
    reference = _verse_link(site)
    if any(member.get("id") == "E06676" for member in group):
        reference += (
            '<br><a id="psalm-49-15-shewa" href="psalm-49-15-shewa.html">'
            "Research on the shewa</a>"
        )
    return f'<th scope="row"><div class="reference">{reference}</div></th>'


def _variant_details(site):
    """The details beside a single site on the qamats variants page."""
    _, edition, _ = _EDITIONS[site["edition"]]
    letter = escape(_letter_locator(site))
    if site["varika"]:
        letter += "<br><small>MAM has a varika</small>"
    sidecar_has = escape(_MARK_NAMES[site["sidecar_has"]])
    has = site["edition_has"]
    edition_has = escape(_MARK_NAMES[has]) if has else "—"
    outcome = _site_outcome(site, variant_page=True)
    return (
        f'<th scope="row">{_verse_link(site)}<br>{_location(site)}</th>'
        f"<td>{escape(edition)}</td><td>{letter}</td><td>{sidecar_has}</td>"
        f'<td>{edition_has}</td><td class="outcome">{outcome}</td>'
    )


def _pointed(text):
    """Whether Hebrew text has a point or an accent."""
    return any(unicodedata.category(char) == "Mn" for char in text)


def _note_html(note):
    """A note of the extract's, in English, with each run of Hebrew isolated for direction,
    in Taamey D where it is pointed and in the surrounding font where it is not (the
    hebrew-prose skill's rule 9).  An apostrophe between Latin letters is set as a right
    single quotation mark; any other ASCII quotation mark raises, since no note has one.
    """
    text = _APOSTROPHE_RE.sub("\N{RIGHT SINGLE QUOTATION MARK}", note)
    if "'" in text or '"' in text:
        raise ValueError(f"An ASCII quotation mark in a note: {note!r}")
    out, end = [], 0
    for match in _HEBREW_RUN_RE.finditer(text):
        lang = ' lang="hbo"' if _pointed(match.group(0)) else ""
        out += [
            escape(text[end : match.start()]),
            f"<bdi{lang}>{escape(match.group(0))}</bdi>",
        ]
        end = match.end()
    out.append(escape(text[end:]))
    return "".join(out)


def _doc_note_html(note):
    """MAM's documentation note, which is in Hebrew, for a paragraph that runs right to
    left: each doc-part, a line of the extract's doc_note, on its own line, and each word
    with a point or an accent in Taamey D, and the others in the surrounding font (the
    hebrew-prose skill's rule 9)."""
    lines = []
    for part in note.split("\n"):
        out, end = [], 0
        for match in _HEBREW_WORD_RE.finditer(part):
            if _pointed(match.group(0)):
                out += [
                    escape(part[end : match.start()]),
                    f'<span lang="hbo">{escape(match.group(0))}</span>',
                ]
                end = match.end()
        out.append(escape(part[end:]))
        lines.append("".join(out))
    return "<br>".join(lines)


def _letters(word):
    return "".join(_LETTERS_RE.findall(word))


def _darius_shewa(site):
    """The shewa on the resh of Darius, including atoms with a prefix."""
    letters = _letters(site["word"])
    name = "דריוש"
    return (
        site["mark"] == "shewa"
        and letters in (name, "ל" + name, "ו" + name)
        and site["letter_number"] == len(letters) - len(name) + 2
        and (site["book"], site["chapter"], site["verse"]) != ("Ezra", 10, 16)
    )


def _barakh_shewa(site):
    """The root kaf before the kaf of the masculine singular object suffix."""
    letters = _letters(site["word"])
    if site["mark"] != "shewa" or not re.fullmatch(r"ו?[איתנ]?ברכ(?:ך|כה)", letters):
        return False
    kaf_index = letters.index("כ")
    resh = _letter_clusters(site["word"])[kaf_index - 1]
    return site["letter_number"] == kaf_index + 1 and any(
        vowel in resh for vowel in ("\N{HEBREW POINT SEGOL}", "\N{HEBREW POINT PATAH}")
    )


def _atom_pattern(site):
    if _darius_shewa(site):
        return "darius"
    if _barakh_shewa(site):
        return "barakh"
    return ""


def _next_has_dagesh_qal(site):
    """Whether the letter after the site's, in the sidecar's atom, is bet, gimel, dalet,
    kaf, pe or tav with a dagesh that is not the sidecar's dagesh ḥazaq.  The site's letter
    may be the atom's last, with no letter after it."""
    clusters = _letter_clusters(site["sidecar_word"])
    if site["letter_number"] == len(clusters):
        return False
    cluster = clusters[site["letter_number"]]
    return (
        cluster[0] in sds.BGDKPT
        and sds.DAGESH in cluster
        and sds.DAGESH_XAZAQ not in cluster
    )


def crop_on_agreement(site):
    """Keep crops for the qamats results and the #400 shewa subset after agreement."""
    return site["qamats_pattern"] in ("follows", "against") or (
        site["adjustment"] == ISSUE_400 and _SUBSETS["shewa-before-dagesh-qal"][2](site)
    )


def _row(address, group, accented, doc_links):
    outcomes = []
    for index, s in enumerate(group):
        locator = _letter_locator(s)
        edition = _EDITIONS[s["edition"]][1]
        label = (
            f'<small class="letter-label">{escape(edition)}, {escape(locator)}</small>'
        )
        location = _location(s)
        location = f"<div>{location}</div>" if location else ""
        outcome = _site_outcome(s, doc_href=_doc_note_href(s, doc_links))
        outcomes.append(f'<div data-site="{index}">{label}{outcome}{location}</div>')
    mam = _mam_display(
        [s for s in group if "evidence" not in s or s.get("preceding_qamats")], accented
    )
    return (
        f'<tr id="{_row_anchor(address)}">'
        f'<td class="stacked" dir="rtl">{_edition_stack(group)}{mam}</td>'
        f'{_verse_cell(group)}<td class="outcome">{"".join(outcomes)}</td></tr>'
    )


def _option(value, label, count):
    """A menu choice with a site count that controls.js updates from data-label."""
    label = escape(label)
    return f'<option value="{value}" data-label="{label}">{label} ({count})</option>'


def _menu(name, label, all_label, choices, sites, field):
    options = [("", all_label), *choices]
    counts = Counter(field(site) for site in sites)
    counts[""] = len(sites)
    content = "".join(_option(value, text, counts[value]) for value, text in options)
    if name in ("edition", "varika", "weinberg"):
        return f'<select id="{name}" aria-label="{label}">{content}</select>'
    return f'<label>{label} <select id="{name}">{content}</select></label>'


def _outcome_choices(show_unchecked):
    """The Outcome menu's choices: each outcome, and after "Differs" each kind of
    difference that a later record flags."""
    choices = []
    for key, label, _ in _OUTCOMES.values():
        label = _OUTCOME_MENU_LABELS.get(key, label)
        if (key, label) in choices:
            continue
        choices.append((key, label))
        if key == "differs":
            choices.extend(
                (kind, _OUTCOME_MENU_LABELS[kind])
                for kind, _, _ in _DIFFERS_BECAUSE.values()
            )
    return (
        choices
        + [_GENERIC_KOREN_DAGESH]
        + [
            choice
            for evidence, choice in _PAIRED_OUTCOMES.items()
            if evidence != paired_observations.SCAN or show_unchecked
        ]
    )


def _menu_specs(show_unchecked=False):
    """Each filter menu: its name, which is also its name in the page's address and the
    data attribute of a site that controls.js filters on, its label, its label for every
    choice, its choices, and a site's choice."""
    return (
        (
            "edition",
            "Edition",
            "All editions",
            [(key, column) for key, (_, column, _) in _EDITIONS.items()],
            lambda s: s["edition"],
        ),
        (
            "outcome",
            "Outcome",
            "All outcomes",
            _outcome_choices(show_unchecked),
            lambda s: _outcome(s)[0],
        ),
        (
            "overlap",
            "Overlap",
            "All sites",
            [_OVERLAP_CHOICE],
            lambda s: s.get("overlap"),
        ),
        (
            "mark",
            "SD-Mark",
            "All marks",
            [("shewa", "Shewa"), ("dagesh", "Dagesh"), ("qamats", "Qamats size")],
            lambda s: s["mark"],
        ),
        (
            "varika",
            "MAM varika",
            "wos varika",
            list(_VARIKA.values()),
            lambda s: _VARIKA[s["varika"]][0],
        ),
        (
            "pattern",
            "Qamats pattern",
            "All sites",
            list(_QAMATS_PATTERNS.values()),
            lambda s: (
                None
                if s.get("paired_variant_unknown")
                else _QAMATS_PATTERNS[s["qamats_pattern"]][0]
            ),
        ),
        (
            "atom-pattern",
            "Pattern",
            "All patterns",
            [
                ("darius", "Darius, shewa on resh"),
                ("barakh", "Shewa on first kaf in ברך"),
            ],
            _atom_pattern,
        ),
        (
            "weinberg",
            "Weinberg",
            "wos Weinberg",
            list(_WEINBERG.values()),
            lambda s: _WEINBERG[s["weinberg_1968"] is not None][0],
        ),
    )


def _controls(sites, show_unchecked):
    menus = tuple(
        _menu(name, label, all_label, choices, sites, field)
        for name, label, all_label, choices, field in _menu_specs(show_unchecked)
    )
    return f"""<div class="controls">
<label>Search <input id="find" type="search" placeholder="Verse or Hebrew"></label>
{chr(10).join(menus)}
<button id="reset-filters" type="button">Reset filters</button>
<button id="toggle-images" type="button" aria-controls="observations" aria-expanded="false">Show images</button>
<a href="{_VARIANTS_FNAME}">Results page: the qamats template’s variants</a>
<output id="visible" aria-live="polite"></output>
</div>"""


# The summary table's rows: a label, and which sites it counts.
_SUMMARY = (
    (
        "Shewa: agrees, same notation",
        lambda s: s["mark"] == "shewa"
        and s["outcome"] == "agrees, same notation"
        and s["adjustment"] not in ("decision-319-2", "ezra-4-15-analogue"),
    ),
    (
        "Shewa: agrees, same notation, at a site added by hand (decision 319-2 A)",
        lambda s: s["outcome"] == "agrees, same notation"
        and s["adjustment"] == "decision-319-2",
    ),
    (
        "Shewa: agrees, same notation, at an analogue of Ezra 4:15",
        lambda s: s["outcome"] == "agrees, same notation"
        and s["adjustment"] == "ezra-4-15-analogue",
    ),
    (
        "Shewa: agrees, different notation (a ḥataf)",
        lambda s: s["outcome"] == "agrees, different notation",
    ),
    (
        "Shewa: differs, MAM has no varika on the letter",
        lambda s: s["mark"] == "shewa"
        and s["outcome"] == "differs"
        and s["differs_because"] is None
        and not s["varika"],
    ),
    (
        "Shewa: differs, MAM has a varika on the letter",
        lambda s: s["mark"] == "shewa"
        and s["outcome"] == "differs"
        and s["differs_because"] is None
        and s["varika"],
    ),
    *(
        (
            f"Shewa: {label[0].lower()}{label[1:]}",
            lambda s, why=why: s["differs_because"] == why,
        )
        for why, (_, label, _) in _DIFFERS_BECAUSE.items()
    ),
    (
        "Shewa: Agree to Disagree",
        lambda s: s["outcome"] == "agree to disagree",
    ),
    (
        "Shewa: undetermined",
        lambda s: s["mark"] == "shewa" and s["outcome"] == "undetermined",
    ),
    (
        "Shewa: incomparable",
        lambda s: s["mark"] == "shewa" and s["outcome"] == "incomparable",
    ),
    ("Dagesh: agrees, same notation", lambda s: s["outcome"] == "agrees"),
    (
        "Dagesh: differs",
        lambda s: s["mark"] == "dagesh" and s["outcome"] == "differs",
    ),
    (
        "Dagesh: undetermined",
        lambda s: s["mark"] == "dagesh" and s["outcome"] == "undetermined",
    ),
    (
        "Dagesh: incomparable",
        lambda s: s["mark"] == "dagesh" and s["outcome"] == "incomparable",
    ),
    (
        "Qamats size: differs",
        lambda s: s["mark"] == "qamats" and s["outcome"] == "differs",
    ),
)


def _summary(sites):
    """The count of sites for each outcome and edition; a dash where an edition was not
    compared: Koren, at a dagesh."""
    head = "".join(
        f'<th scope="col" class="num">{escape(column)}</th>'
        for _, column, _ in _EDITIONS.values()
    )
    rows = []
    for label, counted in _SUMMARY:
        cells = []
        for edition in _EDITIONS:
            if edition == "koren" and label.startswith("Dagesh"):
                cells.append('<td class="num">–</td>')
                continue
            n = sum(1 for s in sites if s["edition"] == edition and counted(s))
            cells.append(f'<td class="num">{n:,}</td>')
        total = sum(1 for s in sites if counted(s))
        rows.append(
            f'<tr><th scope="row">{escape(label)}</th>{"".join(cells)}'
            f'<td class="num">{total:,}</td></tr>'
        )
    if sum(1 for s in sites for _, counted in _SUMMARY if counted(s)) != len(sites):
        raise ValueError("The summary's rows do not count each site once")
    totals = "".join(
        f'<th class="num">{sum(1 for s in sites if s["edition"] == e):,}</th>'
        for e in _EDITIONS
    )
    rows.append(
        f'<tr><th scope="row">All</th>{totals}<th class="num">{len(sites):,}</th></tr>'
    )
    return (
        '<table class="summary"><thead><tr><th scope="col">Outcome</th>'
        f'{head}<th scope="col" class="num">All</th></tr></thead>'
        f'<tbody>{"".join(rows)}</tbody></table>'
    )


def _variant_letters(sites):
    """The letters where the qamats template's variants differ in the compared mark: each
    one's (book, chapter, verse, atom, letter number), from the rows whose pattern a
    variant follows or is against."""
    return {
        (s["book"], s["chapter"], s["verse"], s["atom"], s["letter_number"])
        for s in sites
        if s["qamats_pattern"] in ("follows", "against")
    }


def _intro(sites, companions, crops, show_unchecked):
    sidecar = f'<a href="{_SIDECAR_URL}">Sheva-dagesh sidecar</a>'
    letters = len(_variant_letters(sites))
    noted = sum(1 for s in sites if s["notes"] is not None)
    documented = sum(1 for s in sites if s["doc_note"] is not None)
    annotated = sum(1 for s in sites if s["weinberg_1968"] is not None)
    # The introduction names the rows that compare a qamats, and says that MAM's data has a
    # qamats gadol at each and the edition a qamats qatan.
    qamats_rows = [s for s in sites if s["mark"] == "qamats"]
    if not qamats_rows or any(
        (s["sidecar_has"], s["edition_has"]) != ("qamats gadol", "qamats qatan")
        for s in qamats_rows
    ):
        raise ValueError(
            "A row that compares a qamats as the introduction does not say"
        )
    qamats = _and_list(
        [f"{_reference(s)} in {_EDITIONS[s['edition']][0]}" for s in qamats_rows]
    )
    status = Counter(s["evidence"] for s in companions)
    if any(
        s["evidence"] == paired_observations.SOFTWARE
        and s["edition_has"] != s["sidecar_has"]
        for s in companions
    ):
        raise ValueError("An AMR reading differs from the sidecar mark shown")
    amr_outcome = escape(_PAIRED_OUTCOMES[paired_observations.SOFTWARE][1])
    generic_dagesh = escape(_GENERIC_KOREN_DAGESH[1])
    unchecked = ""
    if show_unchecked:
        label = escape(_PAIRED_OUTCOMES[paired_observations.SCAN][1])
        unchecked = (
            f" “{label}” means the mark was checked on the scan. The comparison still"
            " needs the printed qamats size to choose the matching MAM variant."
        )
    return f"""<p>The {sidecar} records which shewa marks of MAM’s text are vocal and which
dagesh marks are dagesh ḥazaq, based on Al-Hatorah Mikraot Gedolot. Three printed editions
distinguish them too. Koren, the Simanim Tanakh and the Simanim Tiqqun have a larger mark for
a vocal shewa than for a resting one, and the two Simanim editions have a larger dagesh for a
dagesh ḥazaq than for a dagesh qal. Each row brings the printed editions together at one
MAM atom. Koren and the Simanim Tanakh cover the same rows, and the Simanim Tiqqun appears
at sites covered by its scans in the check. A site is one letter and mark in one edition. Menu
counts are by site. A row appears when a site in it meets all the selected filters,
and the other editions’ observations stay visible for comparison.
The table shows each atom with its points and accents, and under it
the atom’s letters alone,
with a shewa only where the sidecar has a vocal shewa and a dagesh only where it has a
dagesh ḥazaq. So in that lower line a letter with a resting shewa or a dagesh qal stands
bare. A masorah circle above a letter makes its dagesh easier to see.
Each observation identifies the printed source, the compared letter and its mark.</p>
<p>The original comparison has {len(sites):,} sites checked on the scans. The paired
comparison adds {status[paired_observations.SCAN]:,} scan-confirmed observations and
{status[paired_observations.SOFTWARE]:,} observations from the automatic mark reader (AMR).
“{amr_outcome}” means the AMR measured the same mark as the sidecar. Agreement and
difference in the summary count checked comparisons. An unavailable counterpart gives
the reason the mark could not be compared.</p>
<p>“{generic_dagesh}” confirms the dot in Koren, which prints one size for both kinds
of dagesh.{unchecked}</p>
<p>The Overlap menu can select sites where Koren and the Simanim Tanakh both differ from
MAM at the same mark on the same letter of the same atom and variant. Each edition’s
observation counts as one site. Under “All editions”, a pair contributes two sites.</p>
<p>In the observation line, muted letters from MAM’s atom provide alignment. The highlighted
letter carries the observed mark. A vocal shewa, a dagesh ḥazaq or a ḥataf appears
as its point. A resting shewa, a dagesh qal or an absent mark leaves the letter bare, with
the category beside the source name. At a qamats site, the highlighted letter carries
the observed qamats. Edition names share a line when they have the same highlighted
observation for the same letter, mark and alignment. The line uses MAM’s letters and
represents the compared mark. The Outcome column gives each edition’s evidence separately.</p>
<p>The MAM varika menu filters by whether MAM’s data has a varika on the compared letter.
The varika is the small mark above that letter in the MAM line. It marks the shewa as vocal.</p>
<p>A printed ḥataf and a vocal shewa in the sidecar agree in a different notation.
The comparison of dagesh covers bet, gimel, dalet, kaf, pe and tav. “Incomparable”
marks the shewa site where Koren divides MAM’s atom into two atoms and the dagesh
sites where the Simanim Tiqqun’s qere font uses one dagesh size.</p>
<p>In the Outcome menu, “{escape(_OUTCOME_MENU_LABELS["differs-qamats"])}” picks sites where
a printed qamats qatan and a resting shewa go together, as MAM’s qamats gadol and the
sidecar’s vocal shewa do. “{escape(_OUTCOME_MENU_LABELS["differs-patah"])}” picks sites where
a printed pataḥ corresponds to a qamats gadol in MAM. The resting shewa
follows from that pataḥ. At both kinds of site, the letter with the shewa has no dagesh
ḥazaq.</p>
<p>“Agree to Disagree” marks a difference where the sidecar deliberately retains its mark.
The sidecar’s side is the sidecar as it is now. A note under an outcome says where a later
check, or a later change to the sidecar, changed it. At {noted} sites a further note
discusses related sites, MAM’s documentation note, or why the sidecar retains a distinction. At
{documented} sites the outcome has a disclosure for MAM’s documentation note, where the
note bears on the site’s shewa or dagesh, the vowel before it, or the qamats being compared.</p>
<p>MAM’s data has some atoms in its qamats template, <bdi>{escape(_TEMPLATE)}</bdi>, in two
variants: a dalet variant, by the rules of grammar, with a qamats qatan, and a samekh
variant, by the Sephardic system, with a qamats gadol on the same letter. Koren usually has
the dalet variant’s qamats, and the Simanim Tanakh and the Simanim Tiqqun the samekh
variant’s: that is each edition’s pattern. At {letters} letters the two variants differ in the shewa compared here,
resting in the dalet variant and vocal in the samekh variant. There a row compares the
variant with the qamats confirmed on the scan, and the
label beside MAM’s atom names that variant. The Qamats pattern menu picks the rows where that
variant follows the usual pattern for the printed source and those where it goes against
that pattern. Where a row goes against the usual pattern and agrees with the sidecar,
the agreement is only by charity. Where both variants have the sidecar’s mark and the
printed mark differs from both, the row shows both. The
<a href="{_VARIANTS_FNAME}">results page of the qamats template’s variants</a> shows the
{letters} letters.</p>
<p>The comparison also includes the eight analogues of Ezra 4:15 from
<a href="https://github.com/bdenckla/MAM-basics/issues/398">MAM-basics #398</a>. They add
21 observations of the shewa after the guttural. Koren and the Simanim Tanakh have resting
shewa at all eight. The Simanim Tiqqun has resting shewa at all five in its pointed sections.</p>
<p>In the Pattern menu, “Darius, shewa on resh” selects comparisons of the shewa on the
resh in <bdi>דריוש</bdi>, <bdi>לדריוש</bdi> and <bdi>ודריוש</bdi>.
“Shewa on first kaf in <bdi>ברך</bdi>” selects the shewa on the first of two adjacent kaf
letters in verbs of that root with a masculine singular object suffix, after a resh with
segol or pataḥ.</p>
<p>“Qamats size” in the SD-Mark menu selects the qamats comparisons at {qamats}.
The printed qamats is qatan and MAM’s qamats is gadol.</p>
<p>Show images replaces each edition’s observation with a scan crop where available
({crops:,} sites). Each crop keeps its edition label.
A red bar above a crop marks the site’s letter. Koren’s marginal qere crops are trimmed
and enlarged to approximate the body type.</p>
<p>The <a href="{_SITE}/{SUBSETS_DIRECTORY}/shewa-before-dagesh-qal.html">static page of
shewa sites before a dagesh qal</a> shows the sites discussed in MAM-basics #400.</p>
<p>“with Weinberg” selects the {annotated} sites that cite Werner Weinberg’s “The Qamāṣ
Qāṭān Structures”, <i>Journal of Biblical Literature</i> 87 (1968), pp. 151–165, where MAM’s
documentation note at the atom does not cite it. The transcription is in MAM-private,
<code>{_WEINBERG_PATH}</code>.</p>
{_address(show_unchecked)}"""


def _address(show_unchecked):
    """The page's address can set each control: the names and values it takes."""

    def setting(name, label, choices):
        if name == "overlap":
            listed = (
                f"<code>{_OVERLAP_CHOICE[0]}</code> for sites where "
                "Koren and the Simanim Tanakh both differ"
            )
        else:
            listed = "; ".join(
                f"<code>{value}</code> for “{escape(text)}”" for value, text in choices
            )
        return f"<li><code>{name}</code>, {label} menu: {listed}</li>"

    items = [
        setting(name, label, choices)
        for name, label, _, choices, _ in _menu_specs(show_unchecked)
    ]
    items.append("<li><code>find</code>, the search box: any text</li>")
    items += [
        f"<li><code>{name}</code>: <code>{value}</code>, which {escape(what)}</li>"
        for name, (value, what) in _SWITCHES.items()
    ]
    example = "?mark=shewa&images=show"
    return f"""<p>Copy the page’s address to share your filters, search and image setting.
For example, <a href="{escape(example, quote=True)}">{escape(example)}</a>
shows the shewa sites with their crops. An unrecognized name or value shows an error in
place of the count of sites.</p>
<ul>
{chr(10).join(items)}
</ul>
<p>Older links with <code>outcome=agrees</code> select “Agrees, same notation” for dagesh.
Links with <code>columns=all</code> show the current table with all three columns. Links
that used the Next letter filter still apply their other settings. Links with a saved
sort order show rows in verse order.</p>"""


def _credits(site_root, editions):
    """The credit line of each edition in editions, in _CREDITS's order, and MAM's."""
    lines = "\n".join(
        f'<p class="credit">{escape(credit)}</p>'
        for edition, credit in _CREDITS.items()
        if edition in editions
    )
    mam_href = f"{site_root}/MAM-with-doc/index.html"
    return f"""{lines}
<p class="credit">The crops show the editions at the sites compared in the table.</p>
<p class="credit">MAM text from <a href="{mam_href}">MAM-with-doc</a>, based on
Miqra according to the Masorah at Hebrew Wikisource, <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>.</p>"""


def _paired_qamats_site(site, anchor):
    """Compare the shewa in the variant whose preceding qamats is on the scan."""
    qamats = site["preceding_qamats"]
    key = paired_observations.mark_address(site), site["edition"]
    if (
        site["evidence"] != paired_observations.SCAN
        or site["mark"] != "shewa"
        or anchor["qamats_pattern"] not in ("follows", "against")
        or qamats["letter_number"] != site["letter_number"] - 1
        or qamats["letter_number"] < 1
    ):
        raise ValueError(f"Unexpected preceding qamats observation at {key}")
    variants = anchor["qamats_variants"]
    vowel_site = {"mark": "qamats", "letter_number": qamats["letter_number"]}
    if {
        _sidecar_has(atom["word"], vowel_site, key): name
        for name, atom in variants.items()
    } != VARIANT_OF_QAMATS:
        raise ValueError(f"Qamats sizes do not identify the two variants at {key}")
    variant, pattern = qamats_variant(site["edition"], qamats["edition_has"])
    shown = variants[variant]
    return (
        site
        | shown
        | {
            "id": anchor["id"],
            "qamats_atom": variant,
            "qamats_pattern": pattern,
            "qamats_variants": variants,
            "sidecar_has": _sidecar_has(shown["sidecar_word"], site, key),
            "paired_variant_unknown": False,
        }
    )


def qamats_variant(edition, size):
    """The matching variant and its relation to the edition's pattern (307-5 C)."""
    variant = VARIANT_OF_QAMATS[size]
    return variant, (
        "follows" if variant == EDITION_QAMATS_VARIANTS[edition] else "against"
    )


def _paired_sites(sites, companions):
    anchors = {}
    for site in sites:
        anchors.setdefault(paired_observations.mark_address(site), site)
    seen = {(paired_observations.mark_address(s), s["edition"]) for s in sites}
    pairs = []
    for companion in companions:
        key = paired_observations.mark_address(companion)
        address = key, companion["edition"]
        if address in seen:
            raise ValueError(f"Repeated paired observation at {address}")
        seen.add(address)
        anchor = anchors[key]
        paired = {
            "adjustment": None,
            "crop": None,
            "differs_because": None,
            "edition_has": None,
            "line": None,
            "outcome": None,
            "paired_variant_unknown": anchor["qamats_atom"] is not None,
            "placement": None,
            "printed_page": None,
            "qamats_atom": None,
            "qamats_pattern": None,
            "scan": None,
            "weinberg_1968": None,
            **{
                name: anchor[name]
                for name in ("letter", "sidecar_has", "varika", "word")
            },
            **companion,
        }
        if paired.get("preceding_qamats"):
            paired = _paired_qamats_site(paired, anchor)
        if (
            paired["evidence"] == paired_observations.SCAN
            and not paired["paired_variant_unknown"]
            and paired["edition_has"] != "dagesh"
        ):
            if paired["edition_has"] != paired["sidecar_has"]:
                paired["outcome"] = "differs"
            elif paired["mark"] == "dagesh":
                paired["outcome"] = "agrees"
            else:
                paired["outcome"] = "agrees, same notation"
        pairs.append(paired)
    for key in anchors:
        if any((key, edition) not in seen for edition in paired_observations.EDITIONS):
            raise ValueError(f"Missing paired observation at {key}")
    return pairs


def _paired_order(site):
    return site["letter_number"], site["mark"], tuple(_EDITIONS).index(site["edition"])


def _document(sites, companions, accented, doc_links, generated_comment):
    paired = _paired_sites(sites, companions)
    show_unchecked = any(
        _outcome(s) == _PAIRED_OUTCOMES[paired_observations.SCAN] for s in paired
    )
    checked = sites + [s for s in paired if s["outcome"] is not None]
    observations = _with_overlap(sites + paired)
    crops = sum(1 for s in sites if s["crop"])
    groups = defaultdict(list)
    for site in observations:
        key = paired_observations.atom_address(site)
        groups[key].append(site)
    for reference, target in _RELATED_ROWS.items():
        if target not in groups:
            raise ValueError(f"No comparison row for {reference}, atom {target[3]}")
    body = "\n".join(
        _row(address, sorted(group, key=_paired_order), accented, doc_links)
        for address, group in groups.items()
    )
    return f"""<!doctype html>
<!-- {escape(generated_comment)} -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(TITLE)}</title>
<link rel="stylesheet" href="{_SITE}/document.css">
<link rel="stylesheet" href="{_SITE}/wlc/style.css">
<link rel="stylesheet" href="style.css">
<style>
:root {{ --hebrew-size: {_DEFAULT_SIZE_PX}px; }}
details.intro > summary {{
    inline-size: fit-content;
    display: inline list-item;
    padding-block: .125em;
}}
.item.scan img {{ zoom: 0.7; }}
.observation .hebrew {{ color: light-dark(#626c75, #aeb8c2); }}
.observation mark {{
    background: light-dark(#ffe5a0, #6c5122);
    color: CanvasText;
    font-weight: normal;
}}
.accent-source {{
    color: light-dark(#4b5762, #bcc8c2);
    font: 400 .85rem system-ui, sans-serif;
    margin-inline-start: .5rem;
}}
.letter-label {{ display: block; font-weight: normal; }}
#observations td > [data-site] + [data-site] {{ margin-top: .55rem; }}
.evidence {{ display: grid; gap: .3rem; }}
.evidence .site {{ display: contents; }}
.evidence + .evidence, .evidence + .mam {{ margin-top: .3rem; }}
.observation-edition:not([hidden]) ~ .observation-edition:not([hidden])::before {{
    content: " / ";
}}
.outcome {{ max-width: 38rem; }}
.doc-note {{ margin-top: .25rem; font-size: .9rem; }}
.doc-note summary {{ cursor: pointer; }}
</style>
<script src="controls.js" defer></script>
</head>
<body>
<main>
<h1>{escape(TITLE)}</h1>
<details class="intro">
<summary>About this comparison, with its counts</summary>
{_intro(sites, paired, crops, show_unchecked)}
{_summary(checked)}
</details>
{_controls(observations, show_unchecked)}
<div class="comparison-table">
<table id="observations">
<thead><tr><th scope="col">Atom</th><th scope="col">Verse</th><th scope="col">Outcome</th></tr></thead>
<tbody>
{body}
</tbody>
</table>
</div>
{_credits(_SITE, _EDITIONS)}
</main>
</body>
</html>
"""


def _crop_item(site, folder):
    """The site's crop with its label, the edition's abbreviation: the crop scaled so that
    its letters stand _LETTER_PX high."""
    _, column, short = _EDITIONS[site["edition"]]
    if site["edition"] not in _CROP_LETTER_PX:
        raise ValueError(f"No measured letter height for {site['edition']}'s crops")
    letter_px = (
        _KOREN_MARGIN_LETTER_PX
        if site["placement"] == "marginal qere"
        else _CROP_LETTER_PX[site["edition"]]
    )
    scale = _LETTER_PX / letter_px
    with Image.open(folder / site["crop"]) as crop:
        width, height = crop.size
    src = escape(site["crop"], quote=True)
    alt = escape(f"{column} scan crop for {_reference(site)}", quote=True)
    return (
        _abbr(short, column),
        f'<a href="{src}"><img src="{src}" alt="{alt}"'
        f' width="{round(width * scale)}" height="{round(height * scale)}"></a>',
    )


def _atom_items(atoms):
    """Each of MAM's atoms, from ``_mam_atoms`` or the like, with its label, set in Taamey
    D at the size at which its letters stand _LETTER_PX high."""
    return [
        (label, f'<span class="hebrew" dir="rtl" lang="hbo">{_mam_word(atom)}</span>')
        for label, atom in atoms
    ]


def _fig_cell(items):
    """A figure's cell: each item beside its label, all centred on one vertical line."""
    cells = "".join(
        f'<span class="label" dir="ltr">{label}</span><span class="it">{item}</span>'
        for label, item in items
    )
    return f'<td class="figure"><div class="fig">{cells}</div></td>'


def _subset_atom_cell(site, folder, atoms=None):
    """The crop, if the site has one, above MAM's atom or atoms (by default those that the
    row compares, ``_mam_atoms``), each beside its label: the crop scaled so that its
    letters stand _LETTER_PX high, and each atom set in Taamey D at the size at which its
    letters do, all centred on one vertical line."""
    items = [_crop_item(site, folder)] if site["crop"] else []
    if site.get("preceding_qamats"):
        _, edition, short = _EDITIONS[site["edition"]]
        items.append((_abbr(short, edition), _observed_atom(site)))
    items += _atom_items(_mam_atoms(site) if atoms is None else atoms)
    return _fig_cell(items)


# A static page raises when a site has any of these fields.
_SUBSET_UNSHOWN = (
    "doc_note",
    "weinberg_1968",
    "differs_because",
    "undetermined_because",
    "incomparable_because",
    "varika",
)


def _letter_key(site):
    return (
        site["book"],
        site["chapter"],
        site["verse"],
        site["atom"],
        site["letter_number"],
    )


def _subset_groups(sites):
    """The sites by letter, in the extract's order: a static page's rows, one for each
    letter, each with every edition's site there.  Raises at a site with something that a
    static page does not show."""
    groups = {}
    for site in sites:
        for field in _SUBSET_UNSHOWN:
            if site[field]:
                raise ValueError(
                    f"{site['id']}: a static page does not show its {field}"
                )
        if site["adjustment"] not in (None, ISSUE_400):
            raise ValueError(
                f"{site['id']}: a static page has no note for its adjustment"
            )
        if site["crop"] is None or site["edition_has"] is None:
            raise ValueError(f"{site['id']}: a static page shows only cropped sites")
        groups.setdefault(_letter_key(site), []).append(site)
    return list(groups.values())


def _letter_cell(group, folder):
    """Each edition's crop, labelled with the edition and the scan's page and line, and
    MAM's atom once: under the crops where every edition is compared with the same atom,
    or else each crop above the atom that its edition is compared with (Ben, 2026-12-20:
    "please combine rows for multiple editions, showing mam only once")."""
    crops = []
    for site in group:
        label, image = _crop_item(site, folder)
        crops.append((f"{label}<br>{_location(site)}", image))
    atoms = [_mam_atoms(site) for site in group]
    keys = [
        [(label, atom["word"], atom["sidecar_word"]) for label, atom in pairs]
        for pairs in atoms
    ]
    if all(key == keys[0] for key in keys):
        return _fig_cell(crops + _atom_items(atoms[0]))
    items = []
    for crop, pairs in zip(crops, atoms):
        items += [crop, *_atom_items(pairs)]
    return _fig_cell(items)


def _letter_verse(group, site_root):
    """The verse, atom number, crop remarks and site notes."""
    site = group[0]
    notes = "".join(
        f'<p class="crop-note">{escape(_EDITIONS[s["edition"]][0])}’s crop: '
        f'{escape(_CROP_NOTES[s["placement"]])}</p>'
        for s in group
        if _CROP_NOTES[s["placement"]] is not None
    )
    notes += "".join(
        f'<p class="crop-note">{escape(_EDITIONS[s["edition"]][1])}. {_note_html(note)}</p>'
        for s in group
        for note in s["notes"] or ()
    )
    return (
        f'<th scope="row"><a href="{escape(_verse_href(site, site_root), quote=True)}">'
        f"{escape(_reference(site))}</a><br><small>atom {site['atom']}</small>{notes}</th>"
    )


def _with_article(mark):
    name = _MARK_NAMES[mark]
    return name if name.startswith("no ") else f"a {name}"


def _and_list(items):
    if len(items) < 3:
        return " and ".join(items)
    return ", ".join(items[:-1]) + " and " + items[-1]


def _subset_marks(sites):
    """A sentence saying which marks the sidecar and the edition have at the page's sites,
    naming the sites of any pair of marks that only three or fewer have."""
    counts = Counter((s["sidecar_has"], s["edition_has"]) for s in sites)
    parts = []
    for (sidecar, edition), count in counts.most_common():
        at = f"at {count} {'site' if count == 1 else 'sites'}"
        if count <= 3:
            named = [
                f"{_EDITIONS[s['edition']][0]}’s at {_reference(s)}"
                for s in sites
                if (s["sidecar_has"], s["edition_has"]) == (sidecar, edition)
            ]
            at += f", {_and_list(named)},"
        if sidecar == edition:
            parts.append(f"{at} both have {_with_article(sidecar)}")
        else:
            parts.append(
                f"{at} the sidecar has {_with_article(sidecar)} and the edition"
                f" {_with_article(edition)}"
            )
    text = "; ".join(parts)
    return escape(text[0].upper() + text[1:] + ".")


def _subset_qamats(sites):
    """A sentence on the atoms that MAM's data has in two variants, if the page has any."""
    references = list(
        dict.fromkeys(_reference(s) for s in sites if s["qamats_atom"] is not None)
    )
    if not references:
        return ""
    return escape(
        f" At {_and_list(references)} MAM’s data has the atom in two variants, with its"
        " qamats template, and the comparison compares each edition with one of them,"
        " which the row shows under that edition’s crop, with the variant’s label."
    )


def _subset_document(subset, sites, folder, generated_comment):
    full_title, which, _ = subset
    groups = _subset_groups(sites)
    body = "\n".join(
        f"<tr>{_letter_cell(group, folder)}{_letter_verse(group, _SITE)}</tr>"
        for group in groups
    )
    editions = {s["edition"] for s in sites}
    bar = "A red bar above a crop marks the site’s letter"
    if any(_CROP_NOTES[s["placement"]] is not None for s in sites):
        bar += ", except where a note under the verse says otherwise"
    comparison = f"{_SITE}/{DIRECTORY}/{_FNAME}"
    return f"""<!doctype html>
<!-- {escape(generated_comment)} -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(full_title)}</title>
<link rel="stylesheet" href="{_SITE}/document.css">
<link rel="stylesheet" href="{_SITE}/wlc/style.css">
<link rel="stylesheet" href="style.css">
{_FIG_STYLE}
<style>
.fig .label .source {{ font-size: .8rem; }}
.crop-note {{ white-space: normal; font-weight: normal; font-size: .85rem; max-width: 16rem; margin: .4rem 0 0; }}
</style>
</head>
<body>
<main>
<h1>{escape(full_title)}</h1>
<details class="intro">
<summary>About this page</summary>
<p>This page shows the {len(groups)} letters of the comparison of the
<a href="{_SIDECAR_URL}">Sheva-dagesh sidecar</a> with printed editions where
{escape(which)}, one row for each letter. The comparison counts {len(sites)} sites at them,
since a site is one letter of one of MAM’s atoms, in one edition. Each row shows each
edition’s crop of its scan, labelled with the edition and the scan’s page and line, above
MAM’s atom, scaled so that their letters stand as high as each other’s, and under the atom
its letters alone, with a shewa only where the sidecar has a vocal shewa and a dagesh only
where it has a dagesh ḥazaq. {escape(bar)}.{_subset_qamats(sites)} {_subset_marks(sites)}
See the <a href="{comparison}">full printed-edition comparison</a>.</p>
</details>
<div class="comparison-table">
<table id="observations">
<thead><tr><th scope="col">Atom</th><th scope="col">Verse</th></tr></thead>
<tbody>
{body}
</tbody>
</table>
</div>
{_credits(_SITE, editions)}
</main>
</body>
</html>
"""


def render_subsets(folder, target, *, generated_comment):
    """Write each static page of _SUBSETS into target, a folder of the published site,
    from the extract and the crops in folder: the page, its crops in img/, and a copy of the
    study's stylesheet.  Remove any other file there."""
    sites = load_sites(folder)
    for site in sites:
        _check(site, folder)
    pages = {}
    crops = set()
    for stem, subset in _SUBSETS.items():
        chosen = [site for site in sites if subset[2](site)]
        if not chosen:
            raise ValueError(f"The static page {stem} has no site")
        pages[f"{stem}.html"] = _subset_document(
            subset, chosen, folder, generated_comment
        )
        crops |= {site["crop"] for site in chosen if site["crop"]}
    (target / "img").mkdir(parents=True, exist_ok=True)
    wanted = {*pages, _STYLE, *crops}
    for path in target.rglob("*"):
        if path.is_file() and path.relative_to(target).as_posix() not in wanted:
            path.unlink()
    for name, text in pages.items():
        (target / name).write_text(text, encoding="utf-8", newline="\n")
    for name in (_STYLE, *sorted(crops)):
        shutil.copyfile(folder / name, target / name)
    return [str(target / name) for name in pages]


# The results page's sections, by the rows' qamats_pattern: each one's heading and what it
# shows.
_VARIANT_SECTIONS = {
    "against": (
        "Against the edition’s pattern",
        "Each row compares the variant whose qamats the edition has. Where the edition"
        " agrees with that variant, the agreement is by charity. Ben added the Koren rows"
        " by hand (decision 319-2 A).",
    ),
    "follows": (
        "Following the edition’s pattern",
        "At these letters the edition has the qamats of its pattern’s variant, and the row"
        " compares that variant: the dalet variant in Koren, and the samekh variant in the"
        " Simanim Tanakh.",
    ),
    "neither": (
        "Neither of MAM’s variants",
        "Both variants have the sidecar’s mark at the row’s letter, and the edition differs"
        " from both, so the row compares both (decision 307-8).",
    ),
}
# What each section's wording says of its rows: their editions, and the variant that the
# rows of each edition compare.
_VARIANT_SECTION_ROWS = {
    "against": {"koren": "samekh"},
    "follows": {"koren": "dalet", "simanim-tanakh": "samekh"},
    "neither": {"koren": "both", "simanim-tanakh": "both", "simanim-tiqqun": "both"},
}


def _check_variant_row(site):
    """Check the scan evidence and the compared variants.

    Where the variants differ, the dalet variant has a resting shewa by rule and the
    samekh variant has a vocal shewa by entry. The rules give it resting there too.
    """
    key = f"{site['id']} {site['edition']} letter {site['letter_number']}"
    wanted = _VARIANT_SECTION_ROWS[site["qamats_pattern"]].get(site["edition"])
    if site.get("preceding_qamats"):
        _check_sidecar_word(site, key)
    elif wanted != site["qamats_atom"] or site["crop"] is None:
        raise ValueError(f"A row that its section does not describe: {key}")
    if site["qamats_pattern"] == "neither":
        return
    dalet, samekh = (site["qamats_variants"][name] for name in ("dalet", "samekh"))
    if (
        site["mark"] != "shewa"
        or dalet["sidecar_word"] != sds.apply_rules(dalet["word"])
        or _sidecar_has(dalet["sidecar_word"], site, key) != "resting"
        or _sidecar_has(samekh["sidecar_word"], site, key) != "vocal"
        or _sidecar_has(sds.apply_rules(samekh["word"]), site, key) != "resting"
    ):
        raise ValueError(f"Not a resting shewa by rule and a vocal one by entry: {key}")


def _compared_variants(site):
    """The variants of the qamats template that the row compares."""
    if site["qamats_atom"] == "both":
        return ["dalet", "samekh"]
    return [site["qamats_atom"]]


def _variant_atoms(site):
    """MAM's two variants for the results page's figure, each with its label: those that
    the row compares first, under the crop, and then any it does not compare."""
    compared = _compared_variants(site)
    others = [name for name in _QAMATS_ATOMS if name not in compared]
    return [
        (_abbr(*_QAMATS_ATOMS[name]), site["qamats_variants"][name])
        for name in compared
    ] + [
        (
            f"{_abbr(*_QAMATS_ATOMS[name])}, not compared",
            site["qamats_variants"][name],
        )
        for name in others
    ]


def _variants_intro(sites, letters, others):
    by_edition = Counter(s["edition"] for s in sites)
    editions = ", ".join(
        f"{by_edition[e]} in {_EDITIONS[e][0]}" for e in _EDITIONS if by_edition[e]
    )
    both_variants = (
        ", and those that compare both variants"
        if any(s["qamats_atom"] == "both" for s in sites)
        else ""
    )
    where = "; ".join(
        f"{_reference(s)}, {escape(_EDITIONS[s['edition']][0])}" for s in others
    )
    if len(others) == 1:
        other = f"""<p>The comparison’s row at {where}, which this page leaves out, is at an atom that the
template holds, where both variants have the sidecar’s mark at the row’s letter and the
edition agrees with it, so that the choice of variant changes nothing; the row compares the
variant of its edition’s pattern.</p>"""
    elif others:
        other = f"""<p>The comparison’s rows at {where}, which this page leaves out, are at atoms that the
template holds, where both variants have the sidecar’s mark at the row’s letter and the
edition agrees with it, so that the choice of variant changes nothing; each row compares the
variant of its edition’s pattern.</p>"""
    else:
        other = ""
    return f"""<p>MAM’s data has some atoms in its qamats template, <bdi>{escape(_TEMPLATE)}</bdi>,
in two variants: a dalet variant, by the rules of grammar, with a qamats qatan, and a samekh
variant, by the Sephardic system, with a qamats gadol on the same letter. In the
<a href="{_FNAME}">comparison of the Sheva-dagesh sidecar with three printed editions</a>,
the two variants differ at {letters} letters in the shewa compared, resting in the dalet
variant, by SDS’s rules, and vocal in the samekh variant, by the sidecar’s entry. The check
took its sites from the sidecar’s entries, so it compared every edition there with the
samekh variant. At every other letter of the template’s atoms the two variants have the same
shewa and the same dagesh, as the sidecar has them, and the comparison compares no qamats, so
there it cannot tell which variant an edition has.</p>
<p>Ben decided on 2026-12-20 that the comparison be charitable: at each of those letters a
row compares the variant whose qamats the edition has, as Codex, an AI agent, found it on the
scan, blind to the sidecar’s marks (decision 307-5 C). Koren usually has the dalet
variant’s qamats and the Simanim Tanakh and the Simanim Tiqqun the samekh variant’s: that is
each edition’s pattern. For the rows where an edition strays from its pattern, and agrees only by charity,
he asked for “a filter plus a separate page”. This is the page; the filter is the
comparison’s Qamats pattern menu, as in
<a href="{_FNAME}?pattern=against&amp;images=show&amp;columns=all">against the pattern</a>
and <a href="{_FNAME}?pattern=follows&amp;images=show&amp;columns=all">following it</a>.
Where both variants have the sidecar’s mark at the row’s letter and the edition differs from
both, a row compares both (decision 307-8).</p>
<p>This page shows {len(sites)} rows, {editions}: those at the {letters} letters{both_variants}.
Each row shows the edition above the variant or variants it compares. Where a scan crop is
available, the crop and the Hebrew text have the same letter height. For a scan-checked
counterpart, the edition line gives the observed qamats and shewa on letters from MAM.
Beneath each MAM atom are its letters with a shewa only where the sidecar has a
vocal shewa and a dagesh only where it has a dagesh ḥazaq. Below those stands the other
variant where the comparison uses one. A red bar above a crop marks the row’s letter.
Koren’s marginal qere crops are trimmed and enlarged.
The other
columns give the verse, the edition, the row’s letter, the sidecar’s mark, the edition’s
mark and the outcome.</p>
{other}"""


def _variants_document(sites, others, folder, generated_comment):
    letters = len(_variant_letters(sites))
    head = (
        '<thead><tr><th scope="col">Atom</th><th scope="col">Verse</th>'
        '<th scope="col">Edition</th><th scope="col">Letter</th>'
        '<th scope="col">Sidecar</th><th scope="col">Edition has</th>'
        '<th scope="col">Outcome</th></tr></thead>'
    )
    sections = []
    for pattern, (heading, which) in _VARIANT_SECTIONS.items():
        chosen = [s for s in sites if s["qamats_pattern"] == pattern]
        if not chosen:
            continue
        body = "\n".join(
            f"<tr>{_subset_atom_cell(s, folder, _variant_atoms(s))}"
            f"{_variant_details(s)}</tr>"
            for s in chosen
        )
        sections.append(f"""<section>
<h2>{escape(heading)}, {len(chosen)} rows</h2>
<p>{escape(which)}</p>
<div class="comparison-table">
<table>
{head}
<tbody>
{body}
</tbody>
</table>
</div>
</section>""")
    editions = {s["edition"] for s in sites}
    return f"""<!doctype html>
<!-- {escape(generated_comment)} -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(_VARIANTS_TITLE)}</title>
<link rel="stylesheet" href="{_SITE}/document.css">
<link rel="stylesheet" href="{_SITE}/wlc/style.css">
<link rel="stylesheet" href="style.css">
{_FIG_STYLE}
</head>
<body>
<main>
<h1>{escape(_VARIANTS_TITLE)}</h1>
<details class="intro">
<summary>About this page</summary>
{_variants_intro(sites, letters, others)}
</details>
{chr(10).join(sections)}
{_credits(_SITE, editions)}
</main>
</body>
</html>
"""


def render_qamats_variants(folder, *, generated_comment):
    """Write the results page of the letters where the variants of MAM's qamats template
    differ, qamats-variants.html, from the extract and the crops in folder, beside the
    comparison's page: Ben's 307-5 C asked for "a separate result page" of "the cases where
    we had to be charitable", and his message to session 315 for "a filter plus a separate
    page"."""
    doc = json.loads((folder / SITES_FILE).read_text(encoding="utf-8"))
    sites = doc["sites"]
    for site in sites:
        _check(site, folder)
    chosen = [s for s in sites if s["qamats_pattern"] in _VARIANT_SECTIONS]
    chosen += [
        s
        for s in _paired_sites(sites, doc["paired_observations"])
        if s.get("preceding_qamats")
    ]
    chosen.sort(
        key=lambda s: (
            bib_locales.get_bknu(s["book"]),
            s["chapter"],
            s["verse"],
            s["atom"],
            _paired_order(s),
        )
    )
    others = [
        s
        for s in sites
        if s["qamats_atom"] is not None and s["qamats_pattern"] not in _VARIANT_SECTIONS
    ]
    for site in chosen:
        _check_variant_row(site)
    # The page says of the other rows that the edition agrees with the sidecar.
    for site in others:
        if site["qamats_pattern"] is not None or site["outcome"] not in _NO_CROP:
            raise ValueError(
                f"A row at the template's atoms that does not agree: {site['id']}"
            )
    target = folder / _VARIANTS_FNAME
    target.write_text(
        _variants_document(chosen, others, folder, generated_comment),
        encoding="utf-8",
        newline="\n",
    )
    return str(target)


def load_sites(folder):
    """The extract's sites, in its order: by verse, atom, letter and edition."""
    doc = json.loads((folder / SITES_FILE).read_text(encoding="utf-8"))
    return doc["sites"]


def render(folder, accented, *, generated_comment):
    """Write the page from the extract, the source text and the crops already in folder."""
    doc = json.loads((folder / SITES_FILE).read_text(encoding="utf-8"))
    sites = doc["sites"]
    for site in sites:
        _check(site, folder)
    crops = {s["crop"] for s in sites if s["crop"]}
    present = {f"img/{p.name}" for p in (folder / "img").iterdir()}
    if present != crops:
        raise ValueError(f"Crops not in the extract: {sorted(present - crops)[:5]}")
    target = folder / _FNAME
    doc_links = _doc_note_links(sites, folder.parent / _MAM_WITH_DOC)
    target.write_text(
        _document(
            sites, doc["paired_observations"], accented, doc_links, generated_comment
        ),
        encoding="utf-8",
        newline="\n",
    )
    return str(target)
