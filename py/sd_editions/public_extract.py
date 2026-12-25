"""Export the full check's comparison, with its later changes, as a public extract and crops.

The full check compared the Sheva-dagesh sidecar with Koren, the Simanim Tanakh and the
Simanim Tiqqun at 1,602 chosen sites, and Codex confirmed each site, blind, on its scan. Its
record is in MAM-private, ``shadow/Sheva-dagesh-sidecar/full-check-2026-12-16/``:
``analysis.json`` holds the comparison as first recorded, and sixteen later records change it,
each kept apart from ``analysis.json``:

* ``turned-17/outcomes.json``: 17 pages had been scanned upside down. Turned, they were read
  again, and Codex confirmed 9 sites there (decision 277-2 A). At the other 130 sites on
  those pages the tools now agree with the sidecar, but no agent had confirmed them, so
  this record leaves them undetermined.
* ``reread-simanim-dots-2026-12-16/comparison.json``: decision 281-1 A records 3 Simanim
  Tanakh dagesh sites as agreeing with the sidecar, since the scan has the edition's
  dagesh ḥazaq square at the site's letter.
* ``type-scale-280-1/``: decision 280-1 A. Codex confirmed again 4 Simanim Tanakh shewa
  sites in smaller type, with no outcome changed (``outcomes.json``), and 2 Simanim Tiqqun
  dots in its qere font, which has one size of dagesh, are undetermined
  (``qere-font-outcomes.json``).
* ``recheck-289/``: Codex's blind recheck of session 289's plan, after Ben's message to
  session 289 on 2026-12-17 (``comparison_page`` gives his words), in ``outcomes.json``.
  Part A: the 130 sites on the turned pages that ``turned-17/outcomes.json`` leaves
  undetermined, which Codex has now confirmed on the turned scans. Part B: the 57 Koren
  sites that ``analysis.json`` records as the ketiv's letters, since the full check looked
  only at Koren's text there. Koren has each such qere, pointed, in its margin beside the
  line, and Codex found the site's mark in it. Then decision 292-2 A
  (``decision-292-2.json``) records 1 Part A Simanim Tanakh dagesh site as agreeing with
  the sidecar, as 281-1 A did, since the scan has the edition's dagesh ḥazaq square at
  the site's letter. No site keeps the outcome for the ketiv's letters, so by Ben's
  "292-3: A" the extract has no such outcome.
* ``koren-qere-293/outcomes.json``: Codex's blind check of Koren's marginal qere at 3 of the
  71 sites where it could not find the letter in the full check, after Ben's message to
  Claude's commander on 2026-12-17 (``comparison_page`` gives his words). At each, Koren's
  text has the accented ketiv, where the locator placed the atom, and the full check showed
  Codex only the text; Koren has the qere, pointed, in its outer margin beside the line, and
  Codex found the site's mark there. At Joshua 18:19 Koren's qere has a vav after the tav, a
  ḥolam male where MAM's atom has a ḥolam ḥaser on the tav, so the site's letter, the tsadi,
  is MAM's second and Koren's third; the row says so through its adjustment. That leaves 68
  sites where Codex could not find the letter.
* ``koren-six-301/outcomes.json``: Ben's verdict at 1 Chronicles 7:18, one of the other 3
  Koren sites among the 71, as his decision 301-2 A of 2026-12-18 has the extract carry it
  (``comparison_page`` gives his words). Koren divides MAM's atom into two atoms with a
  space, so the site is incomparable with MAM's atom: a new outcome, with that division as
  its reason. The extract does not say what Koren has there, since Codex did not find the
  letter. That leaves 67 sites where Codex could not find the letter.
* ``koren-atoms-301/outcomes.json``: Codex's blind check of Koren at the last 2 of those 6
  Koren sites, Psalms 74:5 and Ezra 10:9, by Ben's decision 301-1 A of the same message.
  At each, the locator's box was off the atom, and Ben's review of the 71 sites found where
  the atom is; Codex was shown a tile of the atom there, with a bar over the site's letter,
  and found the site's mark. Each row's placement says that a review found the atom, and
  its line is the locator's only where the tile's box is on the locator's line: at Psalms
  74:5 the review found the atom a line lower, so that row has no line. That leaves 65 sites
  where Codex could not find the letter, none of them in Koren.
* ``qamats-304/outcomes.json``: Ben's decision 304-4 C of 2026-12-18 at Jeremiah 37:1, with
  his flag (``comparison_page`` gives his words). At the 2 sites on the nun of MAM's atom,
  Koren's and the Simanim Tanakh's, the sidecar's entry makes the shewa vocal and each
  edition has it resting, and the outcome stays "differs". The record gives the reason, a
  qamats: each edition has a qamats qatan under the kaf, where MAM's data has a qamats gadol,
  as session 304 saw on the scans, and the nun has no dagesh ḥazaq. The edition's qamats
  qatan and its resting shewa go together, as MAM's qamats gadol and the sidecar's vocal
  shewa do. Each row gains ``differs_because``, with that reason, ``flagged_by``, the
  decision, and the adjustment decision-304-4; the first two are null at every other site
  but those that the twelfth record flags. Both rows keep their crops at this stage.
  The qamats refresh below applies the recorded correction to both rows.
* ``bgdkft-306/outcomes.json``: Ben's decisions 306-1 A and 306-2 A of 2026-12-18, after
  his message to Claude's commander that day (``comparison_page`` gives his words). A
  dagesh qal stands only in bet, gimel, dalet, kaf, pe and tav, and a dot in a vav is a
  shuruq dot or a dagesh ḥazaq, so by 306-1 A no site at a dot in a vav is compared: the
  extract drops its 81 such rows, 42 in the Simanim Tanakh and 39 in the Simanim Tiqqun,
  and their 7 crops. That leaves 1,521 rows, and 58 sites where Codex could not find the
  letter. By 306-2 A the 2 Simanim Tiqqun sites in its qere font, which has one size of
  dagesh, are incomparable, with that reason and no mark of the edition's. By 306-4 A a
  dagesh site on any other letter than the six raises (``_sidecar_mark``).
* ``simanim-atoms-296g/outcomes.json``: Codex's blind check of those 58 sites, 27 in the
  Simanim Tanakh and 31 in the Simanim Tiqqun, by Ben's decision 296-6 A of 2026-12-18
  (``comparison_page`` gives his words). At each, the locator's box was off the atom; in
  Ben's review of the sites where Codex could not find the letter, Claude found the atom on
  the scan, by OCR checked by eye or by eye, and Codex was shown a tile of the atom there,
  with a bar over the site's letter, and found the site's mark. Each row's placement and line
  follow the seventh record's rule. That leaves no site where Codex could not find the
  letter.
* ``sidecar-changes-311/outcomes.json``: Ben's decision 311-1 A of 2026-12-20
  (``comparison_page`` gives his words). Each change to the sidecar since the check at an
  atom that the comparison keeps, with the decision that made it: by 282-2 B of 2026-12-17
  and 304-5 A of 2026-12-18 the entries at Jeremiah 49:28 and Isaiah 53:12 left the sidecar,
  whose rules give each site's shewa resting, as the editions have it, so the 3 sites there
  agree in the same notation. ``export`` then checks every row against the live sidecar
  (``_live_sidecar_words``) and raises at a row whose atom has changed with no line in the
  record, so that the extract's sidecar side is the live sidecar's. Its qamats refresh
  entries update the four Ezra 4:15 and Jeremiah 37:1 rows after applying their
  earlier qamats judgments. The current variants and their source addresses are checked
  against MAM's data, and the rules give resting shewa as the two editions have it.
* ``qamats-variants-319/outcomes.json``: Ben's decisions 307-5 C, 307-8 and 319-2 A of
  2026-12-20 (``comparison_page`` gives his words), and the shared record of the rows that
  MAM's qamats template or a qamats size changes. MAM's data holds some atoms in its qamats
  template, in a dalet variant with a qamats qatan and a samekh variant with a qamats gadol
  on the same letter. At 12 letters the two variants differ in the shewa compared, resting
  in the dalet variant and, by the sidecar's entry, vocal in the samekh variant, and the
  full check compared the samekh variant. Each row at an atom whose variants differ gains
  ``qamats_variants``, both variants with the live sidecar's distinctions, and
  ``qamats_atom``, the variant or variants that the row compares. By 307-5 C, at the 12
  letters a row compares the variant whose qamats the edition has, as Codex found it, blind,
  in ``qamats-size-307-6/``, and ``qamats_pattern`` says whether that variant is the
  edition's pattern, Koren's dalet variant or the Simanim Tanakh's and the Simanim
  Tiqqun's samekh variant: so Koren's 6 rows there compare the dalet variant and agree in
  the same notation. By 307-8, Ezra 4:15's 2 rows, where each edition differs from both
  variants, compare both, and the record's flags give them Jeremiah 37:1's reason with the
  decision in ``flagged_by``; a flag may stand beside any adjustment. By 319-2 A, Koren's 6
  other letters among the 12, where the full check chose no site, become rows with the
  adjustment decision-319-2, places from the check's run, ``results.json``, and crops: each
  agrees in the same notation, but only against Koren's pattern. That makes 1,527 rows.
  Each changed atom is checked against MAM's data and the live sidecar, and each answer of
  Codex's against ``qamats-size-307-6/``. Session 320 extended the record by three more
  answers of Ben's of 2026-12-20 (``comparison_page`` gives his words). By 307-6 A, Codex
  checked, blind, the size of the qamats before the shewa at the comparison's other rows
  where the sidecar has a vocal shewa after a qamats gadol in MAM's data and the edition a
  resting one, and the flags give Jeremiah 37:1's reason to the 8 rows where it found a
  qamats qatan: Koren's and the Simanim Tanakh's at 1 Chronicles 23:6 and 24:3, and
  Koren's at 1 Chronicles 2:53 and 4:2, Isaiah 38:14 and Psalms 9:14. By 320-2 A, Koren's
  3 rows where it found a pataḥ there, at Ezra 4:9, Nehemiah 12:22 and Daniel 6:29, take a
  reason of their own, that the edition's resting shewa follows from its pataḥ; at Daniel
  6:29 the flag stands beside the adjustment marginal-qere. And the record's notes give 9
  rows ``notes``, as Ben asked, which tie each to rows like it or say what MAM's
  documentation note at its atom says; each claim that a note makes of MAM's data or of
  another row is checked (``_check_claim``), so that a change to an atom that a note names
  raises.
* ``doc-notes-320-5/judgments.json``: Ben's decision 320-5 B of 2026-12-20, "320-5: B, only
  the relevant doc-notes" (``comparison_page`` gives his words). For each compared letter at
  an atom with a documentation note in MAM's data, it judges whether the note bears on the
  letter: on the shewa or the dagesh there, on the vowel before it, or, at the row that the
  fifteenth record adds, on its qamats. The extract gives the
  note, from MAM's data, which the record does not copy, in ``doc_note`` at the rows of each
  letter it bears on, 382 rows. Each line's ``says``, the words of the note that its
  judgment rests on, must still be in the note, and a row whose atom gains or loses a note
  raises (``_apply_doc_notes``), so that every note at a compared atom is judged.
* ``weinberg-1968-326/annotations.json``: Ben's request of 2026-12-20, that the rows be
  annotated where Werner Weinberg's article "The Qamāṣ Qāṭān Structures" (Journal of
  Biblical Literature 87, 1968) bears on them, unless a relevant documentation note already
  cites it, and his answers to session 326's decisions (``comparison_page`` gives his words).
  Each line names a compared letter, keyed as the thirteenth record keys them, the places of
  the article that bear on it, each a section, an item of one or a note, on its printed
  page, and what the article says there, in English.  The extract gives the line's
  annotation, its citation and its words, in ``weinberg_1968`` at the letter's rows.  Each
  place is checked against the article's transcription in MAM-private,
  ``masorah-books/books/weinberg1968/weinberg1968.md``: that it has the place on that page,
  and the citation the line names there.  A row whose ``doc_note`` cites Weinberg raises
  (``_apply_weinberg``): if MAM's data gives an annotated letter a note that bears on it
  and cites the article, the annotation is no longer needed there.
* ``qamats-size-320-4/outcomes.json``: Ben's decisions 320-4 A and 320-3 A of 2026-12-20
  (``comparison_page`` gives his words). Codex checked, blind, the size of the qamats, and
  the shewa after it, at the comparison's 21 sites where the shewa is on the first of two
  identical letters, after a qamats gadol in MAM's data, and the edition agrees with the
  sidecar, and at 20 controls. At every site it found the shewa that the row has, so no
  outcome changes. By 320-3 A a row may compare another mark, MAM's data's against the
  edition's, at a letter that a check examined, so where Codex found a qamats qatan, at
  Psalms 9:14 in the Simanim Tanakh, a row compares the qamats on the letter before the
  site's: mark qamats, MAM's data's qamats gadol in ``sidecar_has`` and the edition's qamats
  qatan, differing, with the adjustment decision-320-4. That makes 1,528 rows. The row takes
  its atom, scan and placement from the site's row, and the place of its letter from Codex's
  tile, whose box ``_with_places`` checks against the run's. ``export`` applies this record
  after the twelfth and before the thirteenth, which judges the documentation note at the
  new row's letter too.

* ``ezra-4-15-analogues/outcomes.json``: Ben asked on 2026-12-21 to include the eight
  analogues of Ezra 4:15 from MAM-basics #398. The printed editions have resting shewa
  after the guttural at all 21 available sites. These are follow-up observations outside
  the original population. The rules give resting shewa in both variants of each atom.

``export`` applies the later records, checking each change against the state it changes, and
writes one row for each site that stays into ``gh-pages/sheva-dagesh-editions/sites.json``.
It also writes the scan crops in ``img/`` beside the extract. Then ``comparison_page``
renders the comparison as ``index.html`` and the results of the qamats template's
variants as ``qamats-variants.html``. It also renders the static pages of chosen sites in
``gh-pages/sheva-dagesh-subsets/``, by Ben's answer to decision 315-1 of 2026-12-20.

Ben chose this public extract and page on 2026-12-17, answering session 287's decision
287-3, "287-3: A", and, before anything was committed, put them in a study folder of their
own outside the published site, "289-5: A" (``comparison_page`` gives his words).
On 2026-12-21 he moved the full comparison to Pages.
The extract holds only categorical marks, no transcription of the editions' text: MAM's
atom, the site's letter, and the sidecar's and the edition's marks. Each row also has
MAM's atom with the sidecar's distinctions, ``sidecar_word``, from the check's
``key.json`` or, where the sidecar has changed at the atom since, from the eleventh record,
or, where the twelfth record changes the atom, from the live sidecar, for the letters that
the page shows under each atom, with those distinctions (``comparison_page`` gives Ben's
words of 2026-12-18 that asked for them).

The locator supplies each crop's initial box, at the scan's own resolution,
from the run whose tile Codex looked at: ``confirm/results.json``, or, on the 17 turned
pages, ``turned-17/results.json``. Where Codex found the locator's placement right, a red
bar above the crop marks the site's letter; where Codex found it wrong or was unsure, the
crop is wider, to take in the word's neighbours, and has no bar. The Koren crops at
Leviticus 26:12, Daniel 3:5 and 1 Chronicles 7:18 use the corrected boxes and letter spans in
``_KOREN_CROP_CORRECTIONS``. A word the locator did not
place has no crop, and neither has a site where Codex could not find the letter: Codex found
the locator's placement wrong at each of those, and its box, even widened, can show other
words only, as the Simanim Tiqqun's crops at E00106 and E00916 did. A site found in
Koren's marginal qere, by Part B of ``recheck-289/outcomes.json`` or by
``koren-qere-293/outcomes.json``, has a tight crop of the pointed marginal qere, with a red
bar over the checked letter. At 1 Chronicles 7:18 the crop shows both of Koren's atoms
with the bar over the shin. The 2 sites that ``bgdkft-306/outcomes.json`` makes incomparable keep their crops,
since Codex found each letter: the crop shows the atom in the qere font that makes the site
incomparable. The 2 sites of ``koren-atoms-301/outcomes.json`` agree with the sidecar in the same
notation, and the 58 of ``simanim-atoms-296g/outcomes.json`` agree with it, 55 shewa sites in the
same notation and 3 dagesh sites, so none of them has a crop; a site found by review whose
outcome wanted one would raise, since the locator's box is off its atom. The 3 sites of
``sidecar-changes-311/outcomes.json`` agree in the same notation once the sidecar's change is
applied, so their crops leave ``img/``. The rows at the 12 letters of
``qamats-variants-319/outcomes.json``, whose ``qamats_pattern`` is follows or against, keep or
get crops whatever their outcome so the results page can show each edition's qamats beside
MAM's two variants. The #400 rows whose shewa now agrees keep their crops for the static
shewa-before-dagesh-qal page. A new row's crop is cut from its box in the
check's run, whose page gives the em, with a red bar over the site's letter, since Codex's
tile there was that box. The row of ``qamats-size-320-4/outcomes.json`` differs, so it has a
crop, cut from the box of its site's row, with a red bar over the letter of the qamats, where
Codex's tile had it.
"""

from collections import Counter
from collections import defaultdict
import json
import re

from PIL import Image
from PIL import ImageDraw

from explicit_xataf import extract as note_extract
from mb_cmn import bib_locales
from mb_cmn import paths
from mb_cmn import provenance
from mb_cmn import template_names
from mb_cmn import uni_denorm
from phonetic_mam import sds
from sd_editions import comparison_page as page
from sd_editions import paired_observations
from sd_editions import pilot
from sd_editions import sample
from sd_editions import word_locator

FULL_CHECK = "full-check-2026-12-16"
EDITIONS = ("koren", "simanim-tanakh", "simanim-tiqqun")
SITES_BY_EDITION = {"koren": 742, "simanim-tanakh": 579, "simanim-tiqqun": 281}
# The sites that stay, after bgdkft-306/outcomes.json takes out every site at a dot in a vav.
SITES_KEPT_BY_EDITION = {"koren": 742, "simanim-tanakh": 537, "simanim-tiqqun": 242}
# The rows, after qamats-variants-319/outcomes.json adds Koren's 6 by decision 319-2 A and
# qamats-size-320-4/outcomes.json the Simanim Tanakh's 1 by decision 320-3 A.
ROWS_BY_EDITION = {"koren": 756, "simanim-tanakh": 546, "simanim-tiqqun": 247}

AGREES_SAME = "agrees, same notation"
AGREES_DIFFERENT = "agrees, different notation"
AGREES = "agrees"
DIFFERS = "differs"
AGREE_TO_DISAGREE = "agree to disagree"
UNDETERMINED = "undetermined"
INCOMPARABLE = "incomparable"
OUTCOMES = (
    AGREES_SAME,
    AGREES_DIFFERENT,
    AGREES,
    DIFFERS,
    AGREE_TO_DISAGREE,
    UNDETERMINED,
    INCOMPARABLE,
)
# analysis.json's outcome at the 57 Koren sites in a qere, each of which the recheck
# changes; decision 292-3 A keeps it out of the extract.
KETIV = "no mark at the letter: the edition has the ketiv's letters there"
# The outcomes whose sites get no crop: agreement in the same notation.
NO_CROP = (AGREES_SAME, AGREES)
# The groups of sites where the sidecar deliberately retains a vocal shewa against an
# edition's resting one: the issue that settled the group, the edition, the page's predicate
# for its Pattern menu's group, the compared letter, how many sites the issue asks about,
# and the note that gives the reason at each.  Each note quotes the whole of Avi Kadish's
# comment on the issue, since a paraphrase could say more than the comment does, above all,
# in #406, of the automation error, at which Avi only guesses.
RETAINED = (
    (
        "MAM-basics #406",
        "simanim-tanakh",
        page.darius_shewa,
        "resh",
        25,
        "The sidecar retains the vocal shewa on the resh. Avi Kadish wrote in MAM-basics"
        " #406: “This should remain as it is (שווא נע), not only following Koren, but also"
        " my edition of Simanim (which was printed in 2005). Maybe some kind of automation"
        " error crept into Simanim for this word. According to their own rules, it should"
        " be שווא נע.”",
    ),
    (
        "MAM-basics #405",
        "koren",
        page.barakh_shewa,
        "kaf",
        30,
        "The sidecar retains the vocal shewa on the first kaf. Of Koren's 30 such"
        " differences in verbs of the root ברך, Avi Kadish wrote in MAM-basics #405: “I"
        " think we should leave them as they are.”",
    ),
)

CANNOT_FIND = "Codex cannot find the letter"
UPSIDE_DOWN = "the scan is upside down"
WAS_UPSIDE_DOWN = "the scan was upside down"
QERE_FONT = "in the qere font, which has one size of dagesh"
DIVIDED_ATOM = "Koren divides MAM's atom into two atoms with a space"
IN_QERE_FONT = (
    "the Simanim Tiqqun has the atom in its qere font, which has one size of dagesh"
)
# Each reason that koren-six-301/outcomes.json or bgdkft-306/outcomes.json gives for
# incomparable, and the extract's wording of it, which follows the house prose that
# py/tests/test_prose_conventions.py checks.
INCOMPARABLE_BECAUSE = {
    "Koren's word division differs from MAM's": DIVIDED_ATOM,  # prose-ok: the record's value
    IN_QERE_FONT: IN_QERE_FONT,
}
# Session 320's wording, after Ben's words to it of 2026-12-20, that the reason be "stated as
# 'codetermined by' not 'flowing from'" (sheva-dagesh-editions/README.md).
QAMATS_QATAN_BEFORE = (
    "the edition has a qamats qatan on the letter before, where MAM's data has a qamats"
    " gadol, and the shewa's letter has no dagesh ḥazaq. The edition's qamats qatan and its"
    " resting shewa go together, as MAM's qamats gadol and the sidecar's vocal shewa do."
)
# Session 320's wording of decision 320-2 A's reason.  Ben's words of 2026-12-20 allow it to
# say "follows from", as the qamats qatan's reason does not: "here with patax we can view the
# vowel as fixed (since unlike qq vs qg, patax vs qamats is a manuscript distinction)"
# (sheva-dagesh-editions/README.md quotes his words exactly).
PATAH_BEFORE = (
    "the edition has a pataḥ on the letter before, where MAM's data has a qamats gadol, and"
    " the shewa's letter has no dagesh ḥazaq. The edition's resting shewa follows from its"
    " pataḥ, as the sidecar's vocal shewa does from MAM's qamats gadol."
)
# Each reason that qamats-304/outcomes.json or the flags of qamats-variants-319/outcomes.json
# give for a difference that another difference codetermines, or that follows from another
# difference, and the extract's wording.
DIFFERS_BECAUSE = {"qamats": QAMATS_QATAN_BEFORE, "patah": PATAH_BEFORE}

# What a later record did to a site; the page's generator says each in prose.
TURNED_CONFIRMED = "turned-confirmed"
TURNED_UNCONFIRMED = "turned-unconfirmed"
DECISION_281_1 = "decision-281-1"
SMALLER_TYPE = "smaller-type"
QERE_FONT_DOT = "qere-font"
TURNED_RECHECKED = "turned-rechecked"
MARGINAL_QERE = "marginal-qere"
DECISION_292_2 = "decision-292-2"
MARGINAL_QERE_FOUND = "marginal-qere-found"
MARGINAL_QERE_FOUND_HOLAM_MALE = "marginal-qere-found-holam-male"
DECISION_301_2 = "decision-301-2"
REVIEW_FOUND = "review-found"
DECISION_304_4 = "decision-304-4"
DECISION_306_2 = "decision-306-2"
DECISION_296_6 = "decision-296-6"
# Each decision by which the sidecar has changed at an atom since the check, as
# sidecar-changes-311/outcomes.json names it, and the adjustment it gives the atom's rows.
DECISION_282_2 = "decision-282-2"
DECISION_304_5 = "decision-304-5"
SIDECAR_CHANGED_BY = {
    "282-2 B": DECISION_282_2,
    "304-5 A": DECISION_304_5,
    "MAM-basics #400": page.ISSUE_400,
}
QAMATS_REFRESH = "qamats-refresh"
# Decision 319-2 A: a row that qamats-variants-319/outcomes.json adds.
DECISION_319_2 = "decision-319-2"
# Each decision that gives a row its differs_because, as the records name it, and the row's
# flagged_by: 304-4 C in qamats-304/outcomes.json, and those that the flags of
# qamats-variants-319/outcomes.json may name.
DECISION_307_5 = "decision-307-5"
DECISION_307_6 = "decision-307-6"
DECISION_320_2 = "decision-320-2"
FLAGGED_BY = {
    "304-4 C": DECISION_304_4,
    "307-5 C": DECISION_307_5,
    "307-6 A": DECISION_307_6,
    "320-2 A": DECISION_320_2,
}
# Each reason that a flag of qamats-variants-319/outcomes.json may give, the decisions that
# may give it, and what the flag says the edition has on the letter before, where MAM's
# data has a qamats gadol, with Codex's answer there in qamats-size-307-6/.  Codex's prompt
# (prompt-codex.md) offered it qamats gadol, qamats qatan or "other": a vowel that is
# neither, such as a xataf qamats or a patax, named in Codex's note. So at a patax its note
# must say CODEX_PATAH.
QAMATS_FLAGGED_BY = {"qamats": ("307-5 C", "307-6 A"), "patah": ("320-2 A",)}
FLAG_VOWELS = {"qamats": ("qamats qatan", "qamats qatan"), "patah": ("patah", "other")}
CODEX_PATAH = "has a patah."
# The adjustments of a site whose atom a review found off the locator's box.
EZRA_ANALOGUE = "ezra-4-15-analogue"
EZRA_ANALOGUES = "ezra-4-15-analogues/outcomes.json"
REVIEW_FOUND_BY = (REVIEW_FOUND, DECISION_296_6, EZRA_ANALOGUE)
# The adjustments of an incomparable site.
INCOMPARABLE_BY = (DECISION_301_2, DECISION_306_2)

# Codex's verdict on the locator's placement of the word, and the three cases with none.
RIGHT, WRONG, UNSURE = "right", "wrong", "unsure"
CORRECTED_CROP = "corrected crop"
NOT_PLACED = "not placed"
UNCONFIRMED = "unconfirmed"
IN_MARGIN = "marginal qere"
BY_REVIEW = "found by review"
RECHECK = "recheck-289/outcomes.json"
RECHECK_PART_A, RECHECK_PART_B = 130, 57
RECHECK_292_2 = "recheck-289/decision-292-2.json"
KOREN_QERE = "koren-qere-293/outcomes.json"
KOREN_QERE_SITES = 3
KOREN_SIX = "koren-six-301/outcomes.json"
KOREN_SIX_SITES = 1
KOREN_ATOMS = "koren-atoms-301/outcomes.json"
KOREN_ATOMS_SITES = 2
QAMATS_304 = "qamats-304/outcomes.json"
# Decision 304-4 C: the two sites, Koren's and the Simanim Tanakh's, on the nun of one atom
# at Jeremiah 37:1.
QAMATS_304_ID = "E04939"
QAMATS_304_EDITIONS = ("koren", "simanim-tanakh")
BGDKFT_306 = "bgdkft-306/outcomes.json"
# Decision 306-1 A: the population's sites at a dot in a vav, the extract's rows among them
# by edition, and those rows where Codex could not find the letter.
BGDKFT_306_POPULATION = 857
BGDKFT_306_LEAVING = {"simanim-tanakh": 42, "simanim-tiqqun": 39}
BGDKFT_306_CANNOT_FIND = (
    "E00549",
    "E00911",
    "E00913",
    "E00916",
    "E05680",
    "E07145",
    "E07991",
)
# Decision 306-2 A: the 2 Simanim Tiqqun sites in its qere font.
BGDKFT_306_SITES = 2
SIMANIM_ATOMS = "simanim-atoms-296g/outcomes.json"
# Decision 296-6 A: the 58 sites where Codex could not find the letter after the ninth
# later record, by edition.
SIMANIM_ATOMS_SITES = {"simanim-tanakh": 27, "simanim-tiqqun": 31}
# The books that simanim-atoms-296g/outcomes.json names in its verses, by their English
# names there.
SIMANIM_ATOMS_BOOKS = {
    "Genesis": bib_locales.BK_GENESIS,
    "Exodus": bib_locales.BK_EXODUS,
    "Leviticus": bib_locales.BK_LEVIT,
    "Numbers": bib_locales.BK_NUMBERS,
    "Deuteronomy": bib_locales.BK_DEUTER,
    "Joshua": bib_locales.BK_JOSHUA,
    "2 Kings": bib_locales.BK_SND_KGS,
    "Jeremiah": bib_locales.BK_JEREM,
    "Ezekiel": bib_locales.BK_EZEKIEL,
    "Zechariah": bib_locales.BK_ZEKHAR,
    "Psalms": bib_locales.BK_PSALMS,
    "Esther": bib_locales.BK_ESTHER,
}
QAMATS_VARIANTS = "qamats-variants-319/outcomes.json"
# Codex's blind check of qamats size, whose answers the twelfth record gives, and the check's
# run, whose boxes the rows that the twelfth record adds take.
QAMATS_SIZE = "qamats-size-307-6/outcomes.json"
QAMATS_SIZE_TILES = "qamats-size-307-6/selection.json"
FULL_RUN = "results.json"
# MAM's qamats template's two variants of an atom, by their parameters (sds's
# _SOURCE_TEXT_FIELDS): the dalet variant, by the rules of grammar, and the samekh variant,
# by the Sephardic system; and a row that compares both.
DALET, SAMEKH, BOTH = "dalet", "samekh", "both"
VARIANT_KEYS = {"\N{HEBREW LETTER DALET}": DALET, "\N{HEBREW LETTER SAMEKH}": SAMEKH}
# Decision 307-5 C: each edition's pattern, the variant whose qamats it usually has.
PATTERNS = page.EDITION_QAMATS_VARIANTS
FOLLOWS, AGAINST, NEITHER = "follows", "against", "neither"
# The decisions of the twelfth record's variants: by 319-2 A a line adds a row.
QAMATS_VARIANT_DECISIONS = ("307-5 C", "307-8", "319-2 A")
ADDED_BY = "319-2 A"
# The record's lines: its variants, the rows they add, its flags (2 by 307-5 C, 8 by 307-6 A
# and 3 by 320-2 A), and its notes.
QAMATS_VARIANT_ROWS, QAMATS_ADDED_ROWS, QAMATS_FLAGS = 16, 6, 13
QAMATS_NOTES = 9
# The fifteenth record, by decisions 320-4 A and 320-3 A: Codex's blind check of qamats size,
# and of the shewa after it, at 41 tiles, the tiles' geometry, and the decision by which the
# record's rows compare a qamats, MAM's data's against the edition's, at a letter the check
# examined.  The tiles: 21 comparison sites and 20 controls, of three kinds.
QAMATS_SIZE_320_4 = "qamats-size-320-4/outcomes.json"
QAMATS_SIZE_320_4_TILES = "qamats-size-320-4/selection.json"
DECISION_320_3 = "320-3 A"
DECISION_320_4 = "decision-320-4"
QAMATS_SIZE_320_4_SITE = (
    "test: an agreeing site whose shewa is on the first of two identical letters"
)
QAMATS_SIZE_320_4_CONTROLS = (
    "control: a qamats qatan in MAM's data before a shewa on the first of two identical"
    " letters",
    "control: a qamats qatan in MAM's data before a letter with a shewa",
    "control: the comparison agrees on a vocal shewa after a qamats gadol",
)
QAMATS_SIZE_320_4_COUNTS = {"tiles": 41, "sites": 21, "rows": 1}
# The mark of a row that compares a qamats, and the two sizes that it may have: in MAM's
# data, by its point, and in the edition, as Codex found it.
QAMATS_MARK = "qamats"
QAMATS_GADOL, QAMATS_QATAN = "qamats gadol", "qamats qatan"
# The fields of a line of the record's notes.
NOTE_FIELDS = {
    "id",
    "edition",
    "verse",
    "atom",
    "letter_number",
    "letter",
    "mark",
    "note",
    "claims",
}
# What a note's claim may be, each with its fields, checked by _check_claim: a meteg on the
# letter with the qamats gadol of MAM's atom at a place; MAM's atom at a place, which is the
# row's own but for its meteg marks, or but for an accent; MAM's atom at a place, with its
# points but not its accents, with a qamats qatan on a letter; a row with decision 304-4
# C's, 307-5 C's or 307-6 A's reason, that the edition has a qamats qatan and a resting
# shewa; and words that MAM's documentation note at the row's atom has.
NOTE_CLAIMS = {
    "meteg": ("verse", "atom", "letter_number"),
    "same word": ("verse", "atom"),
    "accent": ("verse", "atom", "here", "there"),
    "qamats qatan": ("verse", "atom", "word", "letter_number"),
    "flagged": ("id", "edition", "letter_number"),
    "documentation note": ("says",),
}
# The accents that an accent claim may name.
NOTE_ACCENTS = {
    "merkha": "\N{HEBREW ACCENT MERKHA}",
    "munaḥ": "\N{HEBREW ACCENT MUNAH}",
}
# MAM's template of a documentation note: its parameter 1 holds the text, and its parameter
# 2 the note.
DOC_NOTE_TEMPLATE = "נוסח"
# The thirteenth record, by decision 320-5 B: its lines, one for each compared letter at an
# atom with a documentation note in MAM's data, those whose note bears on the letter, and the
# rows of those letters, which give the note.
DOC_NOTES = "doc-notes-320-5/judgments.json"
DECISION_320_5 = "320-5 B"
DOC_NOTE_LINES, DOC_NOTE_RELEVANT, DOC_NOTE_ROWS = 345, 319, 384
# The record's top-level keys, and the fields of one of its lines.
DOC_NOTE_KEYS = {"description", "written_ny", "inputs", "lines"}
DOC_NOTE_FIELDS = {
    "id",
    "verse",
    "atom",
    "letter_number",
    "letter",
    "mark",
    "relevant",
    "bears_on",
    "why",
    "says",
}
# What a note that bears on the letter may bear on: the shewa or the dagesh at the letter,
# the vowel before it, or, at a row that compares a qamats (the fifteenth record), the
# qamats.
BEARS_ON = ("shewa", "dagesh", "vowel before", "qamats")
# The fourteenth record, by Ben's request of 2026-12-20 and his answers to session 326's
# decisions: its lines, one for each compared letter that Weinberg 1968 bears on, and the
# rows of those letters, which give the annotation.
WEINBERG = "weinberg-1968-326/annotations.json"
WEINBERG_LINES, WEINBERG_ROWS = 19, 22
# The record's top-level keys, and the fields of one of its lines.
WEINBERG_KEYS = {"description", "written_ny", "inputs", "lines"}
WEINBERG_FIELDS = {
    "id",
    "verse",
    "atom",
    "letter_number",
    "letter",
    "mark",
    "places",
    "says",
}
# The fields that a place of the article may have: a section, or an item of one, with the
# citation that it has, or a note, with or without one; each on its printed page.
WEINBERG_PLACES = (
    {"section", "page", "cites"},
    {"section", "item", "page", "cites"},
    {"note", "page"},
    {"note", "page", "cites"},
)
# The article's transcription in MAM-private, and the printed page it begins on.
WEINBERG_TRANSCRIPTION = ("masorah-books", "books", "weinberg1968", "weinberg1968.md")
WEINBERG_FIRST_PAGE = 151
# How each annotation begins, and the article's author in Hebrew, as MAM's documentation
# notes cite him.
WEINBERG_CITED = "Weinberg 1968, "
WEINBERG_HEBREW = "ויינברג"
SIDECAR_CHANGES = "sidecar-changes-311/outcomes.json"
# The atom takes its distinctions from the rules after deletion, or from the edited entry.
ENTRY_DELETED = "entry deleted"
ENTRY_EDITED = "entry edited"
# The sites where Codex could not find the letter, after the fifth later record, the
# sixth, the seventh, the ninth and the tenth.
CANNOT_FIND_AFTER_KOREN_QERE = 68
CANNOT_FIND_AFTER_KOREN_SIX = 67
CANNOT_FIND_AFTER = 65
CANNOT_FIND_AFTER_BGDKFT = 58
CANNOT_FIND_AFTER_SIMANIM_ATOMS = 0
# The least share of the shorter box's height by which a review's box and the locator's
# must overlap for the review's atom to be on the locator's line.
SAME_LINE_OVERLAP = 0.5
# The marginal qere's letters against MAM's atom, as koren-qere-293/outcomes.json records
# them, and the adjustment each gives its row.
KOREN_QERE_LETTERS = {
    "MAM's atom's letters": MARGINAL_QERE_FOUND,
    (
        "MAM's atom's letters and a vav after the first: a ḥolam male where MAM's atom has"
        " a ḥolam ḥaser on the first letter"
    ): MARGINAL_QERE_FOUND_HOLAM_MALE,
}

MARGIN_EM = 0.6  # a crop's margin, in ems, as the review sheets' tiles have
WIDE_MARGIN_EM = 2.0  # where Codex found the placement wrong or was unsure
BAR_H = 10
RED = (220, 0, 0)
JPEG_QUALITY = 90


def _load(folder, rel):
    return json.loads((folder / rel).read_text(encoding="utf-8"))


def _site_key(row):
    """A row's key in the check's records, which name the mark shewa or dot."""
    return row["id"], row["edition"], row["letter_number"], row["_full_check_mark"]


def _page_record(word, edition, scan):
    [record] = [p for p in word["pages"][edition] if p["page"] == scan]
    return record


def _sidecar_word(word, key, site):
    """MAM's atom with the distinctions that the check compared, from key.json.

    That is the sidecar's entry for the atom, or, at an atom with a varika and no entry,
    SDS's rules, in the sidecar's own notation: HEBREW POINT SHEVA NA MUDGASH for a vocal
    shewa and HEBREW POINT DAGESH HAZAQ MUDGASH for a dagesh ḥazaq.  Folded, it must be
    the atom that word gives.  ``export`` checks that it has the sidecar's mark at the
    site's letter (``_sidecar_mark``) once the ninth later record has taken out every site
    at a dot in a vav.
    """
    marked = (
        key["sidecar_form"] if key["sidecar_form"] is not None else key["rules_form"]
    )
    if sds.fold(marked) != word["word"]:
        raise ValueError(f"{site['id']}: key.json's atom is not sample.json's")
    if not uni_denorm.has_std_mark_order(marked):
        raise ValueError(f"{site['id']}: key.json's atom is not in MAM-normal order")
    return marked


def _sidecar_mark(row):
    """The sidecar's mark at the row's letter, from its sidecar_word.

    A dagesh site's letter is bet, gimel, dalet, kaf, pe or tav, the only letters where a
    dagesh qal stands; a dagesh site on any other letter raises (Ben's decision 306-4 A).
    At a row that compares a qamats (decision 320-3 A), the mark is MAM's data's qamats,
    which the sidecar does not change: a qamats gadol or a qamats qatan, by its point.
    """
    cluster = _letters(row["sidecar_word"])[row["letter_number"] - 1]
    if row["mark"] == "shewa":
        return "vocal" if sds.SHEVA_NA in cluster else "resting"
    if row["mark"] == QAMATS_MARK:
        sizes = [
            size
            for size, point in ((QAMATS_GADOL, _QAMATS), (QAMATS_QATAN, _QAMATS_QATAN))
            if point in cluster
        ]
        if len(sizes) != 1:
            raise ValueError(f"{row['id']}: not one qamats at the row's letter")
        return sizes[0]
    if row["mark"] != "dagesh":
        raise ValueError(f"{row['id']}: unknown mark {row['mark']!r}")
    if cluster[0] not in sds.BGDKPT:
        raise ValueError(
            f"{row['id']}: a dagesh site on {row['letter']}, outside bet, gimel, dalet,"
            " kaf, pe and tav"
        )
    return "hazaq" if sds.DAGESH_XAZAQ in cluster else "qal"


def _base_rows(folder):
    """One row per site of analysis.json, as first recorded."""
    analysis = _load(folder, "analysis.json")
    words = {w["id"]: w for w in _load(folder, "sample.json")["words"]}
    keys = {w["id"]: w for w in _load(folder, "key.json")["words"]}
    rows = []
    for site in analysis["sites"]:
        word = words[site["id"]]
        if not uni_denorm.has_std_mark_order(word["word"]):
            raise ValueError(f"{site['id']}: MAM's atom is not in MAM-normal order")
        [sample_site] = [
            s for s in word["sites"] if s["letter_number"] == site["letter_number"]
        ]
        record = _page_record(word, site["edition"], site["page"])
        codex = site["codex"]
        if site["tile"] is None:
            if not codex["found"]:
                raise ValueError(f"{site['id']}: Codex did not find the word")
            placement = NOT_PLACED
        else:
            placement = codex["placed"]
        if placement not in (RIGHT, WRONG, UNSURE, NOT_PLACED):
            raise ValueError(f"{site['id']}: unknown placement {placement!r}")
        rows.append(
            {
                "id": site["id"],
                "book": word["book"],
                "chapter": word["chapter"],
                "verse": word["verse"],
                "atom": word["atom_in_verse"],
                "word": word["word"],
                "sidecar_word": _sidecar_word(word, keys[site["id"]], site),
                "letter_number": site["letter_number"],
                "letter": sample_site["letter"],
                "mark": {"shewa": "shewa", "dot": "dagesh"}[site["mark"]],
                "varika": site["varika"],
                "edition": site["edition"],
                "scan": site["page"],
                "printed_page": record.get("printed_page"),
                "placement": placement,
                "sidecar_has": site["sidecar_has"],
                "edition_has": site["edition_has"],
                "outcome": site["outcome"],
                "undetermined_because": site["undetermined_because"],
                "incomparable_because": None,
                "differs_because": None,
                "flagged_by": None,
                "adjustment": None,
                "qamats_atom": None,
                "qamats_variants": None,
                "qamats_pattern": None,
                "notes": None,
                "doc_note": None,
                "weinberg_1968": None,
                "_full_check_mark": site["mark"],
                "_upside_down": site["upside_down_page"],
                "_margin": None,
                "_review": None,
                "_run": None,
            }
        )
    return rows


def _by_key(rows):
    out = {}
    for row in rows:
        key = _site_key(row)
        if key in out:
            raise ValueError(f"two rows for {key}")
        out[key] = row
    return out


def _expect(row, field, value, record):
    if row[field] != value:
        raise ValueError(
            f"{record}: {row['id']} {row['edition']} has {field} {row[field]!r},"
            f" not {value!r}"
        )


def _apply_turned(rows_by_key, folder):
    """turned-17/outcomes.json: 9 sites confirmed now, 130 still undetermined."""
    record = "turned-17/outcomes.json"
    doc = _load(folder, record)
    confirmed = set()
    for site in doc["sites"]:
        key = site["id"], site["edition"], site["letter_number"], site["mark"]
        row = rows_by_key[key]
        _expect(row, "outcome", site["full_check"]["outcome"], record)
        _expect(row, "undetermined_because", UPSIDE_DOWN, record)
        codex = site["codex"]
        row.update(
            edition_has=site["edition_has"],
            outcome=site["outcome"],
            undetermined_because=None,
            adjustment=TURNED_CONFIRMED,
            placement=codex["placed"] if site["tile"] else NOT_PLACED,
        )
        confirmed.add(key)
    for site in doc["full_check_sites"]:
        key = site["id"], site["edition"], site["letter_number"], site["mark"]
        row = rows_by_key[key]
        if key in confirmed:
            if site["now"] != "confirmed by Codex now":
                raise ValueError(
                    f"{record}: {key} is confirmed but says {site['now']!r}"
                )
            continue
        _expect(row, "outcome", site["full_check_outcome"], record)
        if site["now"] != "the tools now agree with the sidecar; not confirmed":
            raise ValueError(f"{record}: {key}: unknown state {site['now']!r}")
        if site["tools_now"] != row["sidecar_has"]:
            raise ValueError(
                f"{record}: {key}: the tools do not agree with the sidecar"
            )
        row.update(
            undetermined_because=WAS_UPSIDE_DOWN,
            adjustment=TURNED_UNCONFIRMED,
            placement=UNCONFIRMED,
        )
    upside = [r for r in rows_by_key.values() if r["_upside_down"]]
    if len(confirmed) != 9 or len(upside) != 139:
        raise ValueError(f"{record}: {len(confirmed)} confirmed, {len(upside)} sites")
    if any(r["adjustment"] is None for r in upside):
        raise ValueError(f"{record}: a site on a turned page is not in it")


def _apply_281_1(rows_by_key, folder):
    """Decision 281-1 A: 3 Simanim Tanakh dagesh sites agree with the sidecar."""
    record = "reread-simanim-dots-2026-12-16/comparison.json"
    doc = _load(folder, record)
    decided = doc["decision 281-1"]["sites recorded as agreeing with the sidecar"]
    sites = {
        s["id"]: s for s in doc["Codex's marks the crops contest (decision 281-1)"]
    }
    if sorted(decided) != sorted(sites):
        raise ValueError(f"{record}: decided sites are not the contested ones")
    for wid in decided:
        site = sites[wid]
        letter_number = int(site["letter"].split()[0])
        key = wid, site["edition"], letter_number, "dot"
        row = rows_by_key[key]
        _expect(row, "outcome", DIFFERS, record)
        _expect(row, "sidecar_has", site["sidecar_has"], record)
        row.update(
            edition_has=site["sidecar_has"], outcome=AGREES, adjustment=DECISION_281_1
        )


def _apply_280_1(rows_by_key, folder):
    """Decision 280-1 A: 4 shewa marks in smaller type unchanged, 2 qere-font dots
    undetermined."""
    record = "type-scale-280-1/outcomes.json"
    for site in _load(folder, record)["sites"]:
        key = site["id"], site["edition"], site["letter_number"], site["mark"]
        row = rows_by_key[key]
        _expect(row, "outcome", site["full_check_outcome"], record)
        if site["changed"] or site["outcome"] != row["outcome"]:
            raise ValueError(f"{record}: {key} changed; this exporter expects none to")
        _expect(row, "edition_has", site["edition_has"], record)
        row["adjustment"] = SMALLER_TYPE
    record = "type-scale-280-1/qere-font-outcomes.json"
    for site in _load(folder, record)["sites"]:
        key = site["id"], site["edition"], site["letter_number"], site["mark"]
        row = rows_by_key[key]
        _expect(row, "outcome", site["full_check"]["outcome"], record)
        if site["undetermined_because"] != QERE_FONT:
            raise ValueError(f"{record}: {key}: unknown reason")
        row.update(
            edition_has=None,
            outcome=UNDETERMINED,
            undetermined_because=QERE_FONT,
            adjustment=QERE_FONT_DOT,
        )


def _recheck_mark(site, key, record=RECHECK):
    """A recheck site's edition_has, outcome and reason, checked against its marks."""
    outcome = site["outcome"]
    if outcome == INCOMPARABLE:
        # Only Ben's verdict, through koren-six-301/outcomes.json, makes a site so.
        raise ValueError(f"{record}: {key}: incomparable in a check by Codex")
    if outcome not in (AGREES_SAME, AGREES_DIFFERENT, AGREES, DIFFERS, UNDETERMINED):
        raise ValueError(f"{record}: {key}: unknown outcome {outcome!r}")
    if outcome == UNDETERMINED:
        if (
            site["undetermined_because"] != CANNOT_FIND
            or site["edition_has"] is not None
        ):
            raise ValueError(f"{record}: {key}: an unknown reason, or a mark")
    elif site["undetermined_because"] is not None:
        raise ValueError(f"{record}: {key}: a reason with no undetermined outcome")
    return site["edition_has"], outcome, site["undetermined_because"]


def _apply_recheck_289(rows_by_key, folder):
    """recheck-289/outcomes.json: Part A, the 130 turned-page sites left unconfirmed;
    Part B, the 57 Koren ketiv sites, found in Koren's marginal qere."""
    doc = _load(folder, RECHECK)
    if len(doc["part_a"]) != RECHECK_PART_A or len(doc["part_b"]) != RECHECK_PART_B:
        raise ValueError(f"{RECHECK}: not {RECHECK_PART_A} and {RECHECK_PART_B} sites")
    for site in doc["part_a"]:
        key = site["id"], site["edition"], site["letter_number"], site["mark"]
        row = rows_by_key[key]
        _expect(row, "adjustment", TURNED_UNCONFIRMED, RECHECK)
        _expect(row, "placement", UNCONFIRMED, RECHECK)
        _expect(row, "outcome", UNDETERMINED, RECHECK)
        _expect(row, "undetermined_because", WAS_UPSIDE_DOWN, RECHECK)
        _expect(row, "sidecar_has", site["sidecar_has"], RECHECK)
        placed = site["codex"]["placed"]
        if placed not in (RIGHT, WRONG, UNSURE):
            raise ValueError(f"{RECHECK}: {key}: unknown placement {placed!r}")
        has, outcome, because = _recheck_mark(site, key)
        if because == CANNOT_FIND and placed != WRONG:
            raise ValueError(
                f"{RECHECK}: {key}: Codex cannot find a well-placed letter"
            )
        row.update(
            edition_has=has,
            outcome=outcome,
            undetermined_because=because,
            adjustment=TURNED_RECHECKED,
            placement=placed,
        )
    if any(r["adjustment"] == TURNED_UNCONFIRMED for r in rows_by_key.values()):
        raise ValueError(f"{RECHECK}: a turned site is still unconfirmed")
    for site in doc["part_b"]:
        key = site["id"], site["edition"], site["letter_number"], site["mark"]
        row = rows_by_key[key]
        _expect(row, "edition", "koren", RECHECK)
        _expect(row, "_full_check_mark", "shewa", RECHECK)
        _expect(row, "outcome", KETIV, RECHECK)
        _expect(row, "adjustment", None, RECHECK)
        _expect(row, "sidecar_has", site["sidecar_has"], RECHECK)
        # This exporter handles the one place Codex found every marginal qere.
        if site["codex"]["found"] != "beside the line":
            raise ValueError(f"{RECHECK}: {key}: found {site['codex']['found']!r}")
        margin = site["margin"]
        if margin["side"] not in ("left", "right") or not margin["beside the line"]:
            raise ValueError(f"{RECHECK}: {key}: unknown margin {margin!r}")
        has, outcome, because = _recheck_mark(site, key)
        if outcome in (AGREES, UNDETERMINED):
            raise ValueError(
                f"{RECHECK}: {key}: outcome {outcome!r} in a marginal qere"
            )
        row.update(
            edition_has=has,
            outcome=outcome,
            undetermined_because=because,
            adjustment=MARGINAL_QERE,
            placement=IN_MARGIN,
            _margin={"band_y": margin["band_y"], "x": margin["x"]},
        )
    if any(r["outcome"] == KETIV for r in rows_by_key.values()):
        raise ValueError(f"{RECHECK}: a ketiv site is not in it")


def _apply_292_2(rows_by_key, folder):
    """Decision 292-2 A: 1 Simanim Tanakh dagesh site of the recheck's Part A agrees with
    the sidecar."""
    record = RECHECK_292_2
    sites = _load(folder, record)["sites recorded as agreeing with the sidecar"]
    if len(sites) != 1:
        raise ValueError(f"{record}: not 1 site")
    for site in sites:
        key = site["id"], site["edition"], site["letter_number"], site["mark"]
        row = rows_by_key[key]
        _expect(row, "edition", "simanim-tanakh", record)
        _expect(row, "_full_check_mark", "dot", record)
        _expect(row, "adjustment", TURNED_RECHECKED, record)
        _expect(row, "outcome", DIFFERS, record)
        _expect(row, "edition_has", site["codex_has"], record)
        _expect(row, "sidecar_has", site["sidecar_has"], record)
        row.update(
            edition_has=site["sidecar_has"], outcome=AGREES, adjustment=DECISION_292_2
        )


def _apply_koren_qere_293(rows_by_key, folder):
    """koren-qere-293/outcomes.json: 3 Koren sites where Codex could not find the letter
    in the text, found in Koren's marginal qere."""
    record = KOREN_QERE
    sites = _load(folder, record)["sites"]
    if len(sites) != KOREN_QERE_SITES:
        raise ValueError(f"{record}: not {KOREN_QERE_SITES} sites")
    for site in sites:
        key = site["id"], site["edition"], site["letter_number"], site["mark"]
        row = rows_by_key[key]
        _expect(row, "edition", "koren", record)
        _expect(row, "_full_check_mark", "shewa", record)
        _expect(row, "outcome", UNDETERMINED, record)
        _expect(row, "undetermined_because", CANNOT_FIND, record)
        _expect(row, "placement", WRONG, record)
        _expect(row, "adjustment", None, record)
        _expect(row, "sidecar_has", site["sidecar_has"], record)
        # This exporter handles the one place Codex found every marginal qere.
        if site["codex"]["found"] != "beside the line":
            raise ValueError(f"{record}: {key}: found {site['codex']['found']!r}")
        margin = site["margin"]
        if margin["side"] not in ("left", "right") or not margin["beside the line"]:
            raise ValueError(f"{record}: {key}: unknown margin {margin!r}")
        if site["qere_letters"] not in KOREN_QERE_LETTERS:
            raise ValueError(
                f"{record}: {key}: unknown letters {site['qere_letters']!r}"
            )
        adjustment = KOREN_QERE_LETTERS[site["qere_letters"]]
        if adjustment == MARGINAL_QERE_FOUND_HOLAM_MALE and site["letter_number"] < 2:
            raise ValueError(f"{record}: {key}: the site's letter is not after the vav")
        has, outcome, because = _recheck_mark(site, key, record)
        if outcome in (AGREES, UNDETERMINED):
            raise ValueError(f"{record}: {key}: outcome {outcome!r} in a marginal qere")
        row.update(
            edition_has=has,
            outcome=outcome,
            undetermined_because=because,
            adjustment=adjustment,
            placement=IN_MARGIN,
            _margin={"band_y": margin["band_y"], "x": margin["x"]},
        )
    _expect_cannot_find(rows_by_key, CANNOT_FIND_AFTER_KOREN_QERE, record)


def _expect_cannot_find(rows_by_key, count, record):
    cannot_find = sum(
        r["undetermined_because"] == CANNOT_FIND for r in rows_by_key.values()
    )
    if cannot_find != count:
        raise ValueError(
            f"{record}: {cannot_find} sites where Codex cannot find the letter"
        )


def _apply_koren_six_301(rows_by_key, folder):
    """koren-six-301/outcomes.json: decision 301-2 A, 1 Koren site where Codex could not
    find the letter, incomparable with MAM's atom since Koren divides it into two atoms.

    The record also holds Ben's verdict on what Koren has at the site's letter; by decision
    301-2 A the extract does not say it, so this reads none of it, and edition_has stays
    null. The placement stays Codex's."""
    record = KOREN_SIX
    sites = _load(folder, record)["sites"]
    if len(sites) != KOREN_SIX_SITES:
        raise ValueError(f"{record}: not {KOREN_SIX_SITES} site")
    for site in sites:
        key = site["id"], site["edition"], site["letter_number"], site["mark"]
        row = rows_by_key[key]
        _expect(row, "edition", "koren", record)
        _expect(row, "_full_check_mark", "shewa", record)
        verse = f"{row['book']} {row['chapter']}:{row['verse']}"
        if verse != site["verse"]:
            raise ValueError(f"{record}: {key}: {site['verse']!r}, not {verse!r}")
        _expect(row, "scan", site["page"], record)
        _expect(row, "letter", site["letter"], record)
        _expect(row, "varika", site["varika"], record)
        _expect(row, "sidecar_has", site["sidecar_has"], record)
        _expect(row, "adjustment", None, record)
        before = site["before"]
        _expect(row, "outcome", before["outcome"], record)
        _expect(row, "undetermined_because", before["undetermined_because"], record)
        _expect(row, "placement", before["placed"], record)
        _expect(row, "outcome", UNDETERMINED, record)
        _expect(row, "undetermined_because", CANNOT_FIND, record)
        _expect(row, "placement", WRONG, record)
        if site["outcome"] != INCOMPARABLE:
            raise ValueError(f"{record}: {key}: unknown outcome {site['outcome']!r}")
        if site["incomparable_because"] not in INCOMPARABLE_BECAUSE:
            raise ValueError(
                f"{record}: {key}: unknown reason {site['incomparable_because']!r}"
            )
        if site["edition_has"] is not None or site["undetermined_because"] is not None:
            raise ValueError(f"{record}: {key}: a mark, or a reason it is undetermined")
        row.update(
            outcome=INCOMPARABLE,
            undetermined_because=None,
            incomparable_because=INCOMPARABLE_BECAUSE[site["incomparable_because"]],
            adjustment=DECISION_301_2,
        )
    _expect_cannot_find(rows_by_key, CANNOT_FIND_AFTER_KOREN_SIX, record)


def _shewa_outcome(sidecar_has, edition_has):
    """The outcome of a shewa site, from its two marks, as VOCABULARY defines it."""
    if sidecar_has not in ("vocal", "resting"):
        raise ValueError(f"unknown sidecar mark {sidecar_has!r}")
    if edition_has == sidecar_has:
        return AGREES_SAME
    if edition_has in ("hataf patah", "hataf qamats"):
        return AGREES_DIFFERENT if sidecar_has == "vocal" else DIFFERS
    if edition_has in ("vocal", "resting", "no shewa"):
        return DIFFERS
    raise ValueError(f"unknown edition mark {edition_has!r}")


def _dagesh_outcome(sidecar_has, edition_has):
    """The outcome of a dagesh site, from its two marks, as VOCABULARY defines it."""
    if sidecar_has not in ("hazaq", "qal"):
        raise ValueError(f"unknown sidecar mark {sidecar_has!r}")
    if edition_has == sidecar_has:
        return AGREES
    if edition_has in ("hazaq", "qal", "no dagesh"):
        return DIFFERS
    raise ValueError(f"unknown edition mark {edition_has!r}")


def _mark_outcome(row, edition_has):
    """The outcome of the row's site, from the sidecar's mark and edition_has."""
    if row["mark"] == "shewa":
        return _shewa_outcome(row["sidecar_has"], edition_has)
    if row["mark"] == "dagesh":
        return _dagesh_outcome(row["sidecar_has"], edition_has)
    raise ValueError(f"{row['id']}: unknown mark {row['mark']!r}")


def _apply_koren_atoms_301(rows_by_key, folder):
    """koren-atoms-301/outcomes.json: decision 301-1 A, 2 Koren sites where Codex could not
    find the letter, found on a tile of the atom where Ben's review found it."""
    record = KOREN_ATOMS
    sites = _load(folder, record)["sites"]
    if len(sites) != KOREN_ATOMS_SITES:
        raise ValueError(f"{record}: not {KOREN_ATOMS_SITES} sites")
    for site in sites:
        key = site["id"], site["edition"], site["letter_number"], site["mark"]
        row = rows_by_key[key]
        _expect(row, "edition", "koren", record)
        _expect(row, "_full_check_mark", "shewa", record)
        verse = f"{row['book']} {row['chapter']}:{row['verse']}"
        if verse != site["verse"]:
            raise ValueError(f"{record}: {key}: {site['verse']!r}, not {verse!r}")
        _expect(row, "scan", site["page"], record)
        _expect(row, "letter", site["letter"], record)
        _expect(row, "varika", site["varika"], record)
        _expect(row, "sidecar_has", site["sidecar_has"], record)
        _expect(row, "adjustment", None, record)
        before = site["before"]
        _expect(row, "outcome", before["outcome"], record)
        _expect(row, "undetermined_because", before["undetermined_because"], record)
        _expect(row, "placement", before["placed"], record)
        _expect(row, "outcome", UNDETERMINED, record)
        _expect(row, "undetermined_because", CANNOT_FIND, record)
        _expect(row, "placement", WRONG, record)
        codex = site["codex"]
        # This exporter handles only a tile that Codex found well placed.
        if codex["placed"] != RIGHT:
            raise ValueError(
                f"{record}: {key}: Codex placed the tile {codex['placed']!r}"
            )
        has, outcome, because = _recheck_mark(site, key, record)
        if codex["own"] != has:
            raise ValueError(
                f"{record}: {key}: Codex has {codex['own']!r}, not {has!r}"
            )
        if outcome != _shewa_outcome(row["sidecar_has"], has):
            raise ValueError(f"{record}: {key}: outcome {outcome!r} for {has!r}")
        x0, y0, x1, y1 = site["box"]
        lx0, lx1 = site["letter_x"]
        if not (x0 <= lx0 < lx1 <= x1 and y0 < y1):
            raise ValueError(f"{record}: {key}: the letter is outside the tile's box")
        row.update(
            edition_has=has,
            outcome=outcome,
            undetermined_because=because,
            adjustment=REVIEW_FOUND,
            placement=BY_REVIEW,
            _review={"box": site["box"], "full_check_line": site["full_check_line"]},
        )
    _expect_cannot_find(rows_by_key, CANNOT_FIND_AFTER, record)
    if any(
        r["edition"] == "koren" and r["undetermined_because"] == CANNOT_FIND
        for r in rows_by_key.values()
    ):
        raise ValueError(f"{record}: a Koren site where Codex cannot find the letter")


_QAMATS = "\N{HEBREW POINT QAMATS}"
_QAMATS_QATAN = "\N{HEBREW POINT QAMATS QATAN}"
_METEG = "\N{HEBREW POINT METEG}"
# The letter that qamats-304/outcomes.json names as having the qamats.
_QAMATS_LETTERS = {"kaf": "\N{HEBREW LETTER KAF}"}


def _letters(atom):
    return [cluster for cluster in sds.clusters(atom) if sds.is_letter(cluster[0])]


def _apply_qamats_304(rows_by_key, folder):
    """qamats-304/outcomes.json: decision 304-4 C, 2 sites whose shewa differs from the
    sidecar's where each edition has a qamats qatan on the letter before, and MAM's data a
    qamats gadol.

    The outcome stays differs.  What the record says of MAM's atom is checked against it:
    a qamats gadol on the letter before the site's, which the record calls a qamats, no
    dagesh ḥazaq at the site's letter in the sidecar's distinctions, and a resting shewa
    there by SDS's rules alone, so that the sidecar's vocal shewa is its entry's.  What it
    says of the editions' qamats is session 304's, from the scans, and is not checked
    here."""
    record = QAMATS_304
    sites = _load(folder, record)["sites"]
    if tuple(site["edition"] for site in sites) != QAMATS_304_EDITIONS:
        raise ValueError(f"{record}: not the sites of {QAMATS_304_EDITIONS}")
    for site in sites:
        key = site["id"], site["edition"], site["letter_number"], site["mark"]
        if site["id"] != QAMATS_304_ID or key not in rows_by_key:
            raise ValueError(f"{record}: {key}: not a site at {QAMATS_304_ID}")
        row = rows_by_key[key]
        _expect(row, "_full_check_mark", "shewa", record)
        verse = f"{row['book']} {row['chapter']}:{row['verse']}"
        if verse != site["verse"]:
            raise ValueError(f"{record}: {key}: {site['verse']!r}, not {verse!r}")
        _expect(row, "scan", site["page"], record)
        _expect(row, "printed_page", site["printed_page"], record)
        _expect(row, "letter", site["letter"], record)
        _expect(row, "varika", site["varika"], record)
        _expect(row, "sidecar_has", site["sidecar_has"], record)
        _expect(row, "adjustment", None, record)
        _expect(row, "differs_because", None, record)
        before = site["before"]
        _expect(row, "outcome", before["outcome"], record)
        _expect(row, "edition_has", before["edition_has"], record)
        _expect(row, "placement", before["placed"], record)
        _expect(row, "outcome", DIFFERS, record)
        _expect(row, "sidecar_has", "vocal", record)
        _expect(row, "edition_has", "resting", record)
        if site["outcome"] != DIFFERS or site["edition_has"] != row["edition_has"]:
            raise ValueError(f"{record}: {key}: an outcome or a mark changed")
        if site["differs_because"] != "qamats":
            raise ValueError(
                f"{record}: {key}: unknown reason {site['differs_because']!r}"
            )
        qamats = site["qamats"]
        if (qamats["mam_has"], qamats["edition_has"]) != ("qamats", "qamats qatan"):
            raise ValueError(f"{record}: {key}: unknown qamats {qamats!r}")
        if qamats["letter_number"] != row["letter_number"] - 1:
            raise ValueError(f"{record}: {key}: the qamats is not on the letter before")
        before_letter = _letters(row["word"])[qamats["letter_number"] - 1]
        if (
            before_letter[0] != _QAMATS_LETTERS[qamats["letter"]]
            or _QAMATS not in before_letter
            or _QAMATS_QATAN in before_letter
        ):
            raise ValueError(f"{record}: {key}: MAM's atom has no qamats gadol there")
        n = row["letter_number"] - 1
        if sds.DAGESH_XAZAQ in _letters(row["sidecar_word"])[n]:
            raise ValueError(f"{record}: {key}: a dagesh ḥazaq at the site's letter")
        if sds.SHEVA_NA in _letters(sds.apply_rules(row["word"]))[n]:
            raise ValueError(f"{record}: {key}: SDS's rules make the shewa vocal")
        row.update(
            differs_because=DIFFERS_BECAUSE[site["differs_because"]],
            flagged_by=FLAGGED_BY["304-4 C"],
            adjustment=DECISION_304_4,
        )
    flagged = sum(r["differs_because"] is not None for r in rows_by_key.values())
    if flagged != len(QAMATS_304_EDITIONS):
        raise ValueError(f"{record}: {flagged} sites with a reason they differ")


def _had_crop(row):
    """The crop a row has by the rule that ``_write_crops`` and the page keep: none at
    agreement in the same notation except for the results and subset pages, and
    where the locator did not place the atom, or where Codex could not find the letter.
    """
    if (
        (row["outcome"] in NO_CROP and not page.crop_on_agreement(row))
        or row["placement"] == NOT_PLACED
        or row["undetermined_because"] == CANNOT_FIND
    ):
        return None
    return f"img/{_crop_name(row)}"


def _apply_bgdkft_306(rows, rows_by_key, folder):
    """bgdkft-306/outcomes.json: decisions 306-1 A and 306-2 A.  Return the rows that stay.

    By 306-1 A every site at a dot in a vav leaves the comparison, since a dot in a vav is
    a shuruq dot or a dagesh ḥazaq and never a dagesh qal: the extract drops its 81 such
    rows, each checked against its state before.  The rows that leave must be exactly the
    rows at a dot outside bet, gimel, dalet, kaf, pe and tav.  By 306-2 A the 2 Simanim
    Tiqqun sites in its qere font, which decision 280-1 A left undetermined, are
    incomparable, with no mark of the edition's."""
    record = BGDKFT_306
    doc = _load(folder, record)
    population = {
        (site["id"], site["letter_number"])
        for site in doc["sites_leaving_the_comparison"]
        if site["letter"] == "vav"
    }
    if len(population) != BGDKFT_306_POPULATION:
        raise ValueError(f"{record}: not {BGDKFT_306_POPULATION} sites in a vav")
    leaving = doc["extract_rows_leaving"]
    if Counter(site["edition"] for site in leaving) != BGDKFT_306_LEAVING:
        raise ValueError(f"{record}: not the rows of {BGDKFT_306_LEAVING}")
    gone = set()
    for site in leaving:
        key = site["id"], site["edition"], site["letter_number"], site["mark"]
        row = rows_by_key[key]
        if (site["id"], site["letter_number"]) not in population:
            raise ValueError(f"{record}: {key}: not a site of the population")
        _expect(row, "_full_check_mark", "dot", record)
        _expect(row, "letter", "vav", record)
        verse = f"{row['book']} {row['chapter']}:{row['verse']}"
        if verse != site["verse"]:
            raise ValueError(f"{record}: {key}: {site['verse']!r}, not {verse!r}")
        _expect(row, "scan", site["scan"], record)
        _expect(row, "sidecar_has", site["sidecar_has"], record)
        before = site["before"]
        _expect(row, "outcome", before["outcome"], record)
        _expect(row, "undetermined_because", before["undetermined_because"], record)
        _expect(row, "edition_has", before["edition_has"], record)
        if _had_crop(row) != before["crop"]:
            raise ValueError(f"{record}: {key}: had the crop {before['crop']!r}")
        gone.add(key)
    outside = {
        key
        for key, row in rows_by_key.items()
        if row["_full_check_mark"] == "dot"
        and _letters(row["word"])[row["letter_number"] - 1][0] not in sds.BGDKPT
    }
    if outside != gone:
        raise ValueError(f"{record}: the rows leaving are not the rows outside the six")
    cannot_find = sorted(
        key[0]
        for key in gone
        if rows_by_key[key]["undetermined_because"] == CANNOT_FIND
    )
    if tuple(cannot_find) != BGDKFT_306_CANNOT_FIND:
        raise ValueError(f"{record}: Codex cannot find the letter at {cannot_find}")
    for key in gone:
        del rows_by_key[key]
    sites = doc["sites"]
    if len(sites) != BGDKFT_306_SITES:
        raise ValueError(f"{record}: not {BGDKFT_306_SITES} sites")
    for site in sites:
        key = site["id"], site["edition"], site["letter_number"], site["mark"]
        row = rows_by_key[key]
        _expect(row, "edition", "simanim-tiqqun", record)
        _expect(row, "_full_check_mark", "dot", record)
        verse = f"{row['book']} {row['chapter']}:{row['verse']}"
        if verse != site["verse"]:
            raise ValueError(f"{record}: {key}: {site['verse']!r}, not {verse!r}")
        _expect(row, "scan", site["page"], record)
        _expect(row, "letter", site["letter"], record)
        _expect(row, "sidecar_has", site["sidecar_has"], record)
        _expect(row, "adjustment", QERE_FONT_DOT, record)
        before = site["before"]
        _expect(row, "outcome", before["outcome"], record)
        _expect(row, "undetermined_because", before["undetermined_because"], record)
        _expect(row, "outcome", UNDETERMINED, record)
        _expect(row, "undetermined_because", QERE_FONT, record)
        if site["outcome"] != INCOMPARABLE:
            raise ValueError(f"{record}: {key}: unknown outcome {site['outcome']!r}")
        if site["incomparable_because"] not in INCOMPARABLE_BECAUSE:
            raise ValueError(
                f"{record}: {key}: unknown reason {site['incomparable_because']!r}"
            )
        if site["edition_has"] is not None or site["undetermined_because"] is not None:
            raise ValueError(f"{record}: {key}: a mark, or a reason it is undetermined")
        row.update(
            outcome=INCOMPARABLE,
            undetermined_because=None,
            incomparable_because=INCOMPARABLE_BECAUSE[site["incomparable_because"]],
            adjustment=DECISION_306_2,
        )
    if any(r["adjustment"] == QERE_FONT_DOT for r in rows_by_key.values()):
        raise ValueError(f"{record}: a site in the qere font is not in it")
    _expect_cannot_find(rows_by_key, CANNOT_FIND_AFTER_BGDKFT, record)
    return [row for row in rows if _site_key(row) not in gone]


def _apply_simanim_atoms_296g(rows_by_key, folder):
    """simanim-atoms-296g/outcomes.json: decision 296-6 A, the 58 sites where Codex could
    not find the letter after the ninth later record, found on a tile of the atom where
    Claude found it.

    The record follows the ninth, whose 306-1 A took the 7 sites at a dot in a vav out
    before Codex saw the tiles, so it is applied after it, to the rows that stay.  Its
    verses name books in English, through SIMANIM_ATOMS_BOOKS."""
    record = SIMANIM_ATOMS
    sites = _load(folder, record)["sites"]
    if Counter(site["edition"] for site in sites) != SIMANIM_ATOMS_SITES:
        raise ValueError(f"{record}: not the sites of {SIMANIM_ATOMS_SITES}")
    for site in sites:
        key = site["id"], site["edition"], site["letter_number"], site["mark"]
        if key not in rows_by_key:
            raise ValueError(f"{record}: {key}: not a site the comparison keeps")
        row = rows_by_key[key]
        book, chapter_verse = site["verse"].rsplit(" ", 1)
        if book not in SIMANIM_ATOMS_BOOKS:
            raise ValueError(f"{record}: {key}: unknown book {book!r}")
        if (SIMANIM_ATOMS_BOOKS[book], chapter_verse) != (
            row["book"],
            f"{row['chapter']}:{row['verse']}",
        ):
            raise ValueError(
                f"{record}: {key}: {site['verse']!r} is not the row's verse"
            )
        _expect(row, "atom", site["atom"], record)
        _expect(row, "scan", site["page"], record)
        _expect(row, "letter", site["letter"], record)
        _expect(row, "varika", site["varika"], record)
        _expect(row, "sidecar_has", site["sidecar_has"], record)
        _expect(row, "adjustment", None, record)
        before = site["before"]
        _expect(row, "outcome", before["outcome"], record)
        _expect(row, "undetermined_because", before["undetermined_because"], record)
        _expect(row, "placement", before["placed"], record)
        _expect(row, "outcome", UNDETERMINED, record)
        _expect(row, "undetermined_because", CANNOT_FIND, record)
        _expect(row, "placement", WRONG, record)
        codex = site["codex"]
        # This exporter handles only a tile that Codex found well placed.
        if codex["placed"] != RIGHT:
            raise ValueError(
                f"{record}: {key}: Codex placed the tile {codex['placed']!r}"
            )
        has, outcome, because = _recheck_mark(site, key, record)
        if codex["own"] != has:
            raise ValueError(
                f"{record}: {key}: Codex has {codex['own']!r}, not {has!r}"
            )
        if outcome != _mark_outcome(row, has):
            raise ValueError(f"{record}: {key}: outcome {outcome!r} for {has!r}")
        x0, y0, x1, y1 = site["box"]
        lx0, lx1 = site["letter_x"]
        if not (x0 <= lx0 < lx1 <= x1 and y0 < y1):
            raise ValueError(f"{record}: {key}: the letter is outside the tile's box")
        row.update(
            edition_has=has,
            outcome=outcome,
            undetermined_because=because,
            adjustment=DECISION_296_6,
            placement=BY_REVIEW,
            _review={"box": site["box"], "full_check_line": site["full_check_line"]},
        )
    _expect_cannot_find(rows_by_key, CANNOT_FIND_AFTER_SIMANIM_ATOMS, record)


def _live_sidecar_words(rows):
    """Each row's atom with the live sidecar's distinctions, by the row's key.

    The atom is found as the check found it (``sample.population``): every entry of the
    live sidecar in a row's verse, from ``sample.sidecar_entries``, is numbered by its
    address with ``sample.atom_number``, and the row's atom takes the entry at its number
    whose folded form is the row's word, or, with none, SDS's rules, as ``key.json`` does at
    an atom with a varika and no entry.  Where a template stores the atom in two
    parameters, the sidecar has an entry at each, and the two must agree.  Numbering by
    the atom, not by the address that ``key.json`` gives, lets a Wikisource refresh move
    an entry, as the sidecar's entries move, without a false change here."""
    forms = _live_forms({(row["book"], row["chapter"], row["verse"]) for row in rows})
    return {_site_key(row): _live_form(forms, row, row["word"]) for row in rows}


def _live_forms(verses):
    """The live sidecar's entries in the verses, their forms by (book, chapter, verse,
    atom), the atom numbered as ``_live_sidecar_words`` says."""
    texts = word_locator.Texts()
    forms = defaultdict(set)
    for entry in sample.sidecar_entries():
        verse = entry["book"], entry["chapter"], entry["verse"]
        if verse not in verses:
            continue
        atom, why = sample.atom_number(texts, entry)
        if why:
            raise ValueError(
                f"{verse}: the live sidecar's entry at path {entry['path']} offset"
                f" {entry['offset']}: {why}"
            )
        forms[(*verse, atom)].add(entry["form"])
    return forms


def _live_form(forms, row, word):
    """word, one of MAM's atoms at the row's atom, with the live sidecar's distinctions:
    the entry there whose folded form is word, or, with none, SDS's rules."""
    here = {
        form
        for form in forms[row["book"], row["chapter"], row["verse"], row["atom"]]
        if sds.fold(form) == word
    }
    if len(here) > 1:
        raise ValueError(f"{row['id']}: the live sidecar has two forms of the atom")
    return here.pop() if here else sds.apply_rules(word)


def _apply_sidecar_changes(rows_by_key, sites, live):
    """sidecar-changes-311/outcomes.json: decision 311-1 A, each change to the sidecar since
    the check at an atom the comparison keeps; then every row checked against the live
    sidecar.

    Each line is a site: the decision behind the change, and the site's state before it
    and after.  The row takes the atom with the live sidecar's distinctions, which must be
    the line's, and its mark there; the outcome is worked out again from the edition's
    mark, which does not change. At an atom with unchanged MAM text and no earlier
    adjustment, the exporter applies deletion of an entry or the change of one
    shewa to resting in an entry with other distinctions (MAM-basics #400). The
    refreshes that also change MAM text are applied after the qamats judgments, in
    _apply_qamats_refreshes."""
    record = SIDECAR_CHANGES
    listed = set()
    for site in sites:
        key = site["id"], site["edition"], site["letter_number"], site["mark"]
        if key not in rows_by_key or key in listed:
            raise ValueError(
                f"{record}: {key}: not a site the comparison keeps, or twice"
            )
        row = rows_by_key[key]
        verse = f"{row['book']} {row['chapter']}:{row['verse']}"
        if verse != site["verse"]:
            raise ValueError(f"{record}: {key}: {site['verse']!r}, not {verse!r}")
        _expect(row, "atom", site["atom"], record)
        _expect(row, "scan", site["page"], record)
        _expect(row, "letter", site["letter"], record)
        _expect(row, "varika", site["varika"], record)
        _expect(row, "adjustment", None, record)
        _expect(row, "differs_because", None, record)
        if site["decision"] not in SIDECAR_CHANGED_BY:
            raise ValueError(f"{record}: {key}: unknown decision {site['decision']!r}")
        adjustment = SIDECAR_CHANGED_BY[site["decision"]]
        change = site["change"]
        if change != ENTRY_DELETED and (change, adjustment) != (
            ENTRY_EDITED,
            page.ISSUE_400,
        ):
            raise ValueError(f"{record}: {key}: unknown change {site['change']!r}")
        before, after = site["before"], site["after"]
        for field in ("sidecar_word", "sidecar_has", "edition_has", "outcome"):
            _expect(row, field, before[field], record)
        if row["edition_has"] is None:
            raise ValueError(f"{record}: {key}: a site with no mark of the edition's")
        if site["entry"]["form"] != before["sidecar_word"]:
            raise ValueError(f"{record}: {key}: the old entry is not the atom before")
        if after["sidecar_word"] != live[key]:
            raise ValueError(
                f"{record}: {key}: the live sidecar has {live[key]!r} at the atom, not"
                f" {after['sidecar_word']!r}"
            )
        by_rules = after["sidecar_word"] == sds.apply_rules(row["word"])
        if by_rules != (change == ENTRY_DELETED):
            raise ValueError(
                f"{record}: {key}: the form's rules disagree with {change}"
            )
        if adjustment == page.ISSUE_400:
            _check_resting_shewa_edit(site, key)
        row["sidecar_word"] = after["sidecar_word"]
        row["sidecar_has"] = _sidecar_mark(row)
        _expect(row, "sidecar_has", after["sidecar_has"], record)
        outcome = _mark_outcome(row, row["edition_has"])
        if outcome != after["outcome"]:
            raise ValueError(f"{record}: {key}: outcome {outcome!r}, not the record's")
        row.update(outcome=outcome, adjustment=adjustment)
        listed.add(key)
    for key, word in live.items():
        row = rows_by_key[key]
        if row["sidecar_word"] != word:
            raise ValueError(
                f"{row['id']} {row['edition']} letter {row['letter_number']}: the live"
                f" sidecar has {live[key]!r} at the atom, not {row['sidecar_word']!r},"
                f" and {record} has no line for it; add one, with the decision that"
                " changed the sidecar"
            )


def _check_resting_shewa_edit(site, key):
    """Check that #400 changes only the named shewa, including on another row of the atom."""
    clusters = sds.clusters(site["before"]["sidecar_word"])
    index = site["changed_letter_number"] - 1
    if not 0 <= index < len(clusters) or sds.SHEVA_NA not in clusters[index]:
        raise ValueError(
            f"{SIDECAR_CHANGES}: {key}: no vocal shewa at the changed letter"
        )
    clusters[index] = clusters[index].replace(sds.SHEVA_NA, sds.SHEVA)
    if "".join(clusters) != site["after"]["sidecar_word"]:
        raise ValueError(f"{SIDECAR_CHANGES}: {key}: expected just one shewa to rest")


def _variant_key(source, path):
    """The variant, DALET or SAMEKH, of MAM's qamats template that holds the atom at path in
    the raw verse source, or None."""
    found = []
    for k in range(len(path) - 1):
        if path[k] != "tmpl_params" or path[k + 1] not in VARIANT_KEYS:
            continue
        node = source
        for part in path[:k]:
            node = node[part]
        if (
            isinstance(node, dict)
            and node.get("tmpl_name") == template_names.QAMATS_VARIANT
        ):
            found.append(VARIANT_KEYS[path[k + 1]])
    if len(found) > 1:
        raise ValueError(f"an atom in two qamats templates, at path {path}")
    return found[0] if found else None


def _template_variants(texts, verses):
    """MAM's two variants of each atom that the qamats template holds in the verses, by
    (book, chapter, verse, atom), where the two differ: each as the sidecar records an atom
    (``sds.reduce_form``), the atom numbered as ``sample.atom_number`` numbers it."""
    out = {}
    for book, chapter, verse in verses:
        source = texts.source_rows(book)[chapter, verse]
        found, _ = sds._source_atoms(source)
        here = defaultdict(dict)
        for (path, offset), _fragments, text in found:
            key = _variant_key(source, path)
            if key is None:
                continue
            entry = {
                "book": book,
                "chapter": chapter,
                "verse": verse,
                "path": list(path),
                "offset": offset,
                "form": text,
            }
            atom, why = sample.atom_number(texts, entry)
            if why or key in here[atom]:
                raise ValueError(
                    f"{book} {chapter}:{verse} path {path}: {why or 'a variant twice'}"
                )
            here[atom][key] = sds.reduce_form(text)
        for atom, variants in here.items():
            if set(variants) != {DALET, SAMEKH}:
                raise ValueError(f"{book} {chapter}:{verse} atom {atom}: one variant")
            if variants[DALET] != variants[SAMEKH]:
                out[book, chapter, verse, atom] = variants
    return out


def _check_tile(tiles, line, key, record):
    """Codex's answer that the record's line gives, against qamats-size-307-6/: the tile is
    the row's, placed right, with its qamats on the letter before the row's letter."""
    tile = tiles[line["tile"]]
    if (tile["id"], tile["edition"]) != (line["id"], line["edition"]) or not tile[
        "why"
    ].startswith("test: "):
        raise ValueError(f"{record}: {key}: tile {line['tile']} is not the row's")
    codex = {field: tile["codex"][field] for field in ("placed", "qamats", "shewa")}
    if line["codex"] != codex:
        raise ValueError(f"{record}: {key}: Codex's answer is {codex!r}")
    if codex["placed"] != RIGHT:
        raise ValueError(f"{record}: {key}: Codex placed the tile {codex['placed']!r}")
    if tile["qamats_letter"] != line["letter_number"] - 1:
        raise ValueError(f"{record}: {key}: the qamats is not on the letter before")
    return tile


def _added_row(line, key, words, run, rows_by_key, tiles, record):
    """A row that decision 319-2 A adds: a site of the check's population (words, from
    sample.json) that the check did not choose, with its place in the check's run, which is
    the box of Codex's tile."""
    if key in rows_by_key:
        raise ValueError(f"{record}: {key}: already a row")
    if (
        line["edition"] != "koren"
        or line["mark"] != "shewa"
        or line["before"] is not None
    ):
        raise ValueError(f"{record}: {key}: this exporter adds only Koren's shewa rows")
    word = words[line["id"]]
    [site] = [s for s in word["sites"] if s["letter_number"] == line["letter_number"]]
    if (site["mark"], site["letter"]) != ("shewa", line["letter"]):
        raise ValueError(f"{record}: {key}: not the population's site")
    [result] = [r for r in run["results"] if (r["id"], r["edition"]) == key[:2]]
    if not result["located"]:
        raise ValueError(f"{record}: {key}: the check's run did not place the atom")
    [read] = [s for s in result["sites"] if s["letter_number"] == line["letter_number"]]
    [page] = [
        p
        for p in run["pages"]
        if (p["edition"], p["page"]) == (line["edition"], result["page"])
    ]
    record_page = _page_record(word, line["edition"], result["page"])
    place = {
        "run": f"../{FULL_RUN}",
        "page": result["page"],
        "printed_page": record_page["printed_page"],
        "line": result["line"],
        "box": result["box"],
        "letter_x": read["letter_x"],
        "rotation_clockwise": page["rotation_clockwise"],
        "em": page["em"],
    }
    if line["place"] != place or place["rotation_clockwise"] != 0:
        raise ValueError(f"{record}: {key}: not the place in the check's run")
    where = tiles[line["tile"]]["where"]
    if (where["box"], where["line"], where["blue_x"]) != (
        place["box"],
        place["line"],
        place["letter_x"],
    ):
        raise ValueError(f"{record}: {key}: Codex's tile is not the run's box")
    varika = sds.VARIKA in _letters(word["word"])[line["letter_number"] - 1]
    if varika or line["varika"]:
        raise ValueError(f"{record}: {key}: this exporter adds no letter with a varika")
    return {
        "id": line["id"],
        "book": word["book"],
        "chapter": word["chapter"],
        "verse": word["verse"],
        "atom": word["atom_in_verse"],
        "word": word["word"],
        "sidecar_word": None,
        "letter_number": line["letter_number"],
        "letter": site["letter"],
        "mark": "shewa",
        "varika": varika,
        "edition": line["edition"],
        "scan": place["page"],
        "printed_page": place["printed_page"],
        "placement": RIGHT,
        "sidecar_has": None,
        "edition_has": line["codex"]["shewa"],
        "outcome": None,
        "undetermined_because": None,
        "incomparable_because": None,
        "differs_because": None,
        "flagged_by": None,
        "adjustment": DECISION_319_2,
        "qamats_atom": None,
        "qamats_variants": None,
        "qamats_pattern": None,
        "notes": None,
        "doc_note": None,
        "weinberg_1968": None,
        "_full_check_mark": "shewa",
        "_upside_down": False,
        "_margin": None,
        "_review": None,
        "_run": FULL_RUN,
    }


def _apply_qamats_variants(rows, rows_by_key, folder, refreshed):
    """qamats-variants-319/outcomes.json: decisions 307-5 C, 307-8 and 319-2 A, the
    variants of MAM's qamats template that each row at the template's atoms compares, the
    rows that 319-2 A adds, the rows whose shewa a qamats size codetermines or follows from
    a pataḥ (decisions 307-5 C, 307-6 A and 320-2 A), and the notes that session 320 gives
    some rows.  Return the rows, with the added ones.

    Each line of the record's variants is checked against the state it changes and against
    what it rests on: the row's state before, as the earlier records leave it; MAM's two
    variants at the row's atom, from MAM's data, and their distinctions, from the live
    sidecar; and Codex's answer, from qamats-size-307-6/. For a recorded refresh, this
    stage uses the earlier variants and _apply_qamats_refreshes checks the live ones.
    Where the two variants' marks at
    the row's letter differ, the row compares the variant whose qamats Codex found before
    the letter, and its pattern is FOLLOWS where that is the edition's pattern and AGAINST
    otherwise.  Where they agree and the edition differs from both, the row compares BOTH,
    and its pattern is NEITHER; where they agree with the edition, the row compares the
    edition's pattern, with no pattern.  A row at an atom whose variants differ with no line
    raises, as does a line at any other atom.  Each flag gives a row the reason that its
    shewa differs, with the decision in flagged_by, beside whatever adjustment it has
    (_apply_qamats_flags), and each note gives a row a note (_apply_qamats_notes).
    """
    record = QAMATS_VARIANTS
    doc = _load(folder, record)
    if doc["patterns"] != PATTERNS:
        raise ValueError(f"{record}: the editions' patterns are not {PATTERNS}")
    tiles = {t["tile"]: t for t in _load(folder, QAMATS_SIZE)["tiles"]}
    for tile in _load(folder, QAMATS_SIZE_TILES)["tiles"]:
        tiles[tile["tile"]]["where"] = tile["where"]
        tiles[tile["tile"]]["letters"] = tile["letters"]
    lines = doc["variants"]
    if len(lines) != QAMATS_VARIANT_ROWS:
        raise ValueError(f"{record}: not {QAMATS_VARIANT_ROWS} variants")
    words = {w["id"]: w for w in _load(folder, "sample.json")["words"]}
    run = _load(folder, FULL_RUN)
    added = []
    changed = {}
    for line in lines:
        key = line["id"], line["edition"], line["letter_number"], line["mark"]
        if key in changed or line["decision"] not in QAMATS_VARIANT_DECISIONS:
            raise ValueError(f"{record}: {key}: twice, or an unknown decision")
        if line["decision"] == ADDED_BY:
            row = _added_row(line, key, words, run, rows_by_key, tiles, record)
            added.append(row)
        elif key in rows_by_key:
            row = rows_by_key[key]
            for field in (
                "word",
                "sidecar_word",
                "sidecar_has",
                "edition_has",
                "outcome",
                "adjustment",
            ):
                _expect(row, field, line["before"][field], record)
            if _had_crop(row) != line["before"]["crop"]:
                raise ValueError(f"{record}: {key}: had the crop {_had_crop(row)!r}")
            for field in ("qamats_atom", "differs_because", "flagged_by"):
                _expect(row, field, None, record)
        else:
            raise ValueError(f"{record}: {key}: not a row the comparison keeps")
        verse = f"{row['book']} {row['chapter']}:{row['verse']}"
        if verse != line["verse"]:
            raise ValueError(f"{record}: {key}: {line['verse']!r}, not {verse!r}")
        _expect(row, "atom", line["atom"], record)
        _expect(row, "letter", line["letter"], record)
        changed[key] = row, line
    places = {
        (r["book"], r["chapter"], r["verse"], r["atom"]) for r, _ in changed.values()
    }
    verses = {place[:3] for place in places} | {
        (r["book"], r["chapter"], r["verse"]) for r in rows
    }
    texts = word_locator.Texts()
    templates = _template_variants(texts, verses)
    at_templates = {
        key
        for key, r in rows_by_key.items()
        if (r["book"], r["chapter"], r["verse"], r["atom"]) in templates
    }
    kept = {key for key, (_, line) in changed.items() if line["decision"] != ADDED_BY}
    if at_templates != kept:
        raise ValueError(
            f"{record}: rows at the template's atoms with no line, or the reverse:"
            f" {sorted(at_templates ^ kept)}"
        )
    forms = _live_forms({place[:3] for place in places})
    for key, (row, line) in changed.items():
        place = row["book"], row["chapter"], row["verse"], row["atom"]
        if place not in templates:
            raise ValueError(f"{record}: {key}: not an atom whose variants differ")
        variants = {}
        for variant in (DALET, SAMEKH):
            atom = line["atoms"][variant]
            if key in refreshed:
                word, marked = atom["word"], atom["sidecar_word"]
            else:
                word = templates[place][variant]
                marked = _live_form(forms, row, word)
            if not uni_denorm.has_std_mark_order(word):
                raise ValueError(
                    f"{record}: {key}: MAM's {variant} variant's mark order"
                )
            if (atom["word"], atom["sidecar_word"]) != (word, marked):
                raise ValueError(f"{record}: {key}: not MAM's {variant} variant")
            has = _sidecar_mark({**row, "sidecar_word": marked})
            if atom["sidecar_has"] != has:
                raise ValueError(f"{record}: {key}: the {variant} variant has {has}")
            variants[variant] = {"word": word, "sidecar_word": marked}
        if row["word"] not in (variants[DALET]["word"], variants[SAMEKH]["word"]):
            raise ValueError(f"{record}: {key}: the row's atom is neither variant")
        marks = {v: line["atoms"][v]["sidecar_has"] for v in (DALET, SAMEKH)}
        n = row["letter_number"] - 1
        if marks[DALET] != marks[SAMEKH]:
            tile = _check_tile(tiles, line, key, record)
            if tile["codex"]["qamats"] not in page.VARIANT_OF_QAMATS:
                raise ValueError(f"{record}: {key}: Codex's qamats is not one of two")
            compared, pattern = page.qamats_variant(
                row["edition"], tile["codex"]["qamats"]
            )
            dalet = _letters(variants[DALET]["word"])[n - 1]
            samekh = _letters(variants[SAMEKH]["word"])[n - 1]
            if _QAMATS_QATAN not in dalet or _QAMATS not in samekh:
                raise ValueError(f"{record}: {key}: no qamats of the template's before")
            if line["decision"] not in ("307-5 C", ADDED_BY):
                raise ValueError(f"{record}: {key}: a variant by {line['decision']}")
        elif row["outcome"] == DIFFERS:
            tile = _check_tile(tiles, line, key, record)
            if tile["codex"]["qamats"] != "qamats qatan" or line["decision"] != "307-8":
                raise ValueError(f"{record}: {key}: both variants, by no known reason")
            compared, pattern = BOTH, NEITHER
        else:
            if line["tile"] is not None or line["codex"] is not None:
                raise ValueError(f"{record}: {key}: a tile where the variant is moot")
            compared, pattern = PATTERNS[row["edition"]], None
        if (line["compared"], line["pattern"]) != (compared, pattern):
            raise ValueError(f"{record}: {key}: not {compared!r}, {pattern!r}")
        shown = variants[DALET if compared == BOTH else compared]
        row.update(
            word=shown["word"],
            sidecar_word=shown["sidecar_word"],
            qamats_atom=compared,
            qamats_variants=variants,
            qamats_pattern=pattern,
        )
        row["sidecar_has"] = _sidecar_mark(row)
        row["outcome"] = _mark_outcome(row, row["edition_has"])
        after = line["after"]
        for field in ("word", "sidecar_word", "sidecar_has", "outcome"):
            _expect(row, field, after[field], record)
        if row["adjustment"] == DECISION_319_2:
            _expect(row, "edition_has", after["edition_has"], record)
            _expect(row, "placement", after["placement"], record)
        if _had_crop(row) != after["crop"]:
            raise ValueError(f"{record}: {key}: wants the crop {_had_crop(row)!r}")
    if len(added) != QAMATS_ADDED_ROWS:
        raise ValueError(f"{record}: {len(added)} rows added")
    for row in added:
        rows_by_key[_site_key(row)] = row
    _apply_qamats_flags(doc["flags"], rows_by_key, tiles, record)
    _apply_qamats_notes(doc["notes"], rows_by_key, texts, record)
    return rows + added


def _apply_qamats_refreshes(rows_by_key, refreshed):
    """Apply the qamats corrections after the historical comparison judgments.

    Check each updated variant at its refreshed source address. The edition keeps
    its recorded mark and the sidecar takes its mark from the rules.
    """
    texts = word_locator.Texts()
    places = {
        key: _record_place(site["verse"], site["atom"], SIDECAR_CHANGES)
        for key, site in refreshed.items()
    }
    live = _live_forms({place[:3] for place in places.values()})
    for key, site in refreshed.items():
        where = f"{SIDECAR_CHANGES}: {key}"
        row = rows_by_key[key]
        place = places[key]
        if place != (row["book"], row["chapter"], row["verse"], row["atom"]):
            raise ValueError(f"{where}: the comparison site moved")
        if site["change"] != "entry deleted after qamats correction":
            raise ValueError(f"{where}: unknown change {site['change']!r}")
        for field, expected in site["before"].items():
            _expect(row, field, expected, where)
        _expect(row, "sidecar_has", "vocal", where)
        _expect(row, "edition_has", "resting", where)
        _expect(row, "outcome", DIFFERS, where)

        previous = row["qamats_variants"] or {"base": row}
        if previous.keys() != site["atoms"].keys():
            raise ValueError(f"{where}: the recorded variants differ")
        book, chapter, verse, number = place
        source = texts.source_rows(book)[chapter, verse]
        found, _ = sds._source_atoms(source)
        by_address = {anchor: text for anchor, _, text in found}
        variants = {}
        for variant, change in site["atoms"].items():
            if previous[variant]["sidecar_word"] != change["removed_entry"]["form"]:
                raise ValueError(f"{where}: the entry did not give the old distinction")
            path, offset = tuple(change["path"]), change["offset"]
            text = by_address.get((path, offset))
            if text is None:
                raise ValueError(f"{where}: no atom at {path}, offset {offset}")
            if (variant != (_variant_key(source, path) or "base")) or (
                _atom_number(texts, place[:3], (path, offset), text) != number
            ):
                raise ValueError(f"{where}: the refreshed address has a different atom")
            word = sds.reduce_form(text)
            if word != change["word"]:
                raise ValueError(f"{where}: MAM's atom is now {word!r}")
            letters = _letters(previous[variant]["word"])
            vowel_letter = row["letter_number"] - 2
            old_letter = letters[vowel_letter]
            if _QAMATS not in old_letter:
                raise ValueError(f"{where}: the old atom has no preceding qamats gadol")
            letters[vowel_letter] = old_letter.replace(_QAMATS, _QAMATS_QATAN)
            if _letters(word) != letters:
                raise ValueError(f"{where}: the preceding qamats correction differs")
            if any(sds.fold(form) == word for form in live[place]):
                raise ValueError(f"{where}: an entry still marks the refreshed atom")
            marked = sds.apply_rules(word)
            if _sidecar_mark({**row, "sidecar_word": marked}) != "resting":
                raise ValueError(f"{where}: the rules give a vocal shewa")
            variants[variant] = {"word": word, "sidecar_word": marked}

        compared = PATTERNS[row["edition"]] if row["qamats_variants"] else None
        row.update(
            **variants[compared or "base"],
            qamats_atom=compared,
            qamats_variants=variants if compared else None,
            qamats_pattern=None,
            sidecar_has="resting",
            adjustment=QAMATS_REFRESH,
            differs_because=None,
            flagged_by=None,
        )
        row["outcome"] = _mark_outcome(row, row["edition_has"])
        _expect(row, "outcome", site["outcome"], where)


def _apply_qamats_flags(lines, rows_by_key, tiles, record):
    """The twelfth record's flags: each gives a row whose shewa differs, the sidecar's vocal
    and the edition's resting, a reason in what the edition has on the letter before, where
    MAM's data has a qamats gadol and the shewa's letter has no dagesh ḥazaq, as Codex found
    it in qamats-size-307-6/.  By the reason qamats (decisions 307-5 C and 307-6 A), the
    edition has a qamats qatan there; by the reason patah (decision 320-2 A), a pataḥ,
    where Codex answered "other" and its note says so (FLAG_VOWELS).  The flag's decision
    goes in flagged_by; the row keeps its adjustment."""
    if len(lines) != QAMATS_FLAGS:
        raise ValueError(f"{record}: not {QAMATS_FLAGS} flags")
    for line in lines:
        key = line["id"], line["edition"], line["letter_number"], line["mark"]
        if key not in rows_by_key:
            raise ValueError(f"{record}: {key}: not a row the comparison keeps")
        row = rows_by_key[key]
        verse = f"{row['book']} {row['chapter']}:{row['verse']}"
        if verse != line["verse"]:
            raise ValueError(f"{record}: {key}: {line['verse']!r}, not {verse!r}")
        _expect(row, "atom", line["atom"], record)
        _expect(row, "letter", line["letter"], record)
        reason = line["reason"]
        if reason not in QAMATS_FLAGGED_BY or (
            line["decision"] not in QAMATS_FLAGGED_BY[reason]
        ):
            raise ValueError(f"{record}: {key}: an unknown decision or reason")
        before = line["before"]
        for field in ("sidecar_has", "edition_has", "outcome", "differs_because"):
            _expect(row, field, before[field], record)
        _expect(row, "outcome", DIFFERS, record)
        _expect(row, "sidecar_has", "vocal", record)
        _expect(row, "edition_has", "resting", record)
        _expect(row, "flagged_by", None, record)
        tile = _check_tile(tiles, line, key, record)
        qamats = line["qamats"]
        edition_has, codex_has = FLAG_VOWELS[reason]
        if (
            qamats["letter_number"] != tile["qamats_letter"]
            or qamats["mam_has"] != tile["mam_has"]
            or (qamats["mam_has"], qamats["edition_has"])
            != ("qamats gadol", edition_has)
            or tile["codex"]["qamats"] != codex_has
        ):
            raise ValueError(f"{record}: {key}: unknown qamats {qamats!r}")
        if reason == "patah" and CODEX_PATAH not in tile["codex"]["note"]:
            raise ValueError(f"{record}: {key}: Codex's note names no pataḥ")
        # The letters that the tile's bars marked, by qamats-size-307-6/selection.json.
        letters = [
            f"{qamats['letter_number']} ({qamats['letter']})",
            f"{row['letter_number']} ({row['letter']})",
        ]
        if tile["letters"] != letters:
            raise ValueError(
                f"{record}: {key}: tile {line['tile']} marks other letters"
            )
        n = row["letter_number"] - 1
        atoms = [row["word"]]
        if row["qamats_atom"] == BOTH:
            atoms = [v["word"] for v in row["qamats_variants"].values()]
        for atom in atoms:
            before_letter = _letters(atom)[n - 1]
            if _QAMATS not in before_letter or _QAMATS_QATAN in before_letter:
                raise ValueError(
                    f"{record}: {key}: MAM's atom has no qamats gadol there"
                )
        if sds.DAGESH_XAZAQ in _letters(row["sidecar_word"])[n]:
            raise ValueError(f"{record}: {key}: a dagesh ḥazaq at the site's letter")
        row.update(
            differs_because=DIFFERS_BECAUSE[line["reason"]],
            flagged_by=FLAGGED_BY[line["decision"]],
        )


def _apply_qamats_notes(lines, rows_by_key, texts, record):
    """The twelfth record's notes, which Ben asked session 320 for on 2026-12-20: each gives
    a row a note, which joins its notes.  MAM's documentation note at a row's atom is the
    thirteenth record's to give (_apply_doc_notes), not the notes'.

    The row's atom must be MAM's atom at its place as MAM's data has it now, its points
    and its meteg marks but not its accents, and each claim that the note makes of MAM's
    data or of another row is checked by its kind (NOTE_CLAIMS, _check_claim), so that a
    change to an atom or a row that a note names raises here.  A claim of what MAM's
    documentation note at the row's atom says is checked against the note as MAM's data
    has it now (_doc_note), read only for a line that makes such a claim.  Notes come after
    the flags, since a note may cite a row's flag."""
    if len(lines) != QAMATS_NOTES:
        raise ValueError(f"{record}: not {QAMATS_NOTES} notes")
    verses = {}

    def atom_at(place, where):
        """MAM's atom at place, (book, chapter, verse, atom), with its accents, the paths
        of its fragments in the raw verse, that verse, and whether the atom is the verse's
        last."""
        if place[:3] not in verses:
            verses[place[:3]] = _verse_atoms(texts, place[:3])
        source, atoms = verses[place[:3]]
        found = atoms.get(place[3], [])
        # No note here is at an atom that MAM's data holds in two parameters.
        if len(found) != 1:
            raise ValueError(f"{where}: {len(found)} atoms of MAM's at {place}")
        text, paths = found[0]
        return text, paths, source, place[3] == max(atoms)

    for line in lines:
        key = line["id"], line["edition"], line["letter_number"], line["mark"]
        where = f"{record}: {key}"
        if set(line) != NOTE_FIELDS:
            raise ValueError(f"{where}: a note's fields are not {sorted(NOTE_FIELDS)}")
        if key not in rows_by_key:
            raise ValueError(f"{where}: not a row the comparison keeps")
        row = rows_by_key[key]
        place = _record_place(line["verse"], line["atom"], where)
        if place != (row["book"], row["chapter"], row["verse"], row["atom"]):
            raise ValueError(f"{where}: {line['verse']!r}, atom {line['atom']}")
        _expect(row, "letter", line["letter"], record)
        if row["qamats_atom"] is not None:
            raise ValueError(f"{where}: a note at an atom of the qamats template")
        text, paths, source, _ = atom_at(place, where)
        if sds.reduce_form(text) != row["word"]:
            raise ValueError(f"{where}: MAM's atom is {text!r} now")
        note = line["note"]
        if not isinstance(note, str) or not note:
            raise ValueError(f"{where}: no note")
        if not line["claims"]:
            raise ValueError(f"{where}: a note that makes no claim")
        doc_note = None
        if any(claim.get("claim") == "documentation note" for claim in line["claims"]):
            doc_note = _doc_note(source, paths, where)
        for claim in line["claims"]:
            _check_claim(claim, row, text, note, doc_note, atom_at, rows_by_key, where)
        if key == ("E06412", "simanim-tanakh", 2, "shewa"):
            # Keep the name MAM uses for the printing described in its note.
            note = note.replace("the edition it calls ", "", 1)
        row["notes"] = [*(row["notes"] or ()), note]
    noted = [r for r in rows_by_key.values() if r["notes"] is not None]
    if len(noted) != QAMATS_NOTES:
        raise ValueError(f"{record}: {len(noted)} rows with notes")


def _annotate_ezra_5_8(rows_by_key):
    """Classify the retained difference after Avi Kadish accepted both MAM variants."""
    record = "MAM-basics #400"
    row = rows_by_key["E08483", "simanim-tanakh", 2, "shewa"]
    expected = {
        "book": "Ezra",
        "chapter": 5,
        "verse": 8,
        "atom": 20,
        "letter": "samekh",
        "qamats_atom": SAMEKH,
        "qamats_pattern": FOLLOWS,
        "sidecar_has": "vocal",
        "edition_has": "resting",
        "outcome": DIFFERS,
    }
    for field, value in expected.items():
        _expect(row, field, value, record)
    resting_variant = rows_by_key["E08483", "koren", 2, "shewa"]
    _expect(resting_variant, "qamats_atom", DALET, record)
    _expect(resting_variant, "sidecar_has", "resting", record)
    row["outcome"] = AGREE_TO_DISAGREE
    row["notes"] = [
        *(row["notes"] or ()),
        "Avi Kadish accepted both MAM variants in MAM-basics #400."
        " The sidecar retains a vocal shewa on the samekh in the Sephardic variant.",
    ]


def _annotate_retained(rows_by_key):
    """Classify each group of differences in RETAINED as retained, with its note.

    On 2026-12-25 Ben asked for the groups of MAM-basics #406 and #405 to be marked so,
    after Avi Kadish's comment on each issue (sheva-dagesh-editions/README.md quotes Ben's
    words and the comments).  An issue asks about a known number of differences, so another
    number of sites raises, and so does a site that is no plain difference between a vocal
    shewa and a resting one.
    """
    for record, edition, picks, letter, count, note in RETAINED:
        rows = [
            row
            for row in rows_by_key.values()
            if row["edition"] == edition and picks(row)
        ]
        if len(rows) != count:
            raise ValueError(f"{record}: {len(rows)} sites, not {count}")
        expected = {
            "letter": letter,
            "qamats_atom": None,
            "sidecar_has": "vocal",
            "edition_has": "resting",
            "outcome": DIFFERS,
            "differs_because": None,
        }
        for row in rows:
            for field, value in expected.items():
                _expect(row, field, value, record)
            row["outcome"] = AGREE_TO_DISAGREE
            row["notes"] = [*(row["notes"] or ()), note]


def _annotate_scan_findings(rows_by_key):
    """Explain what the checked scans and the MAM census support."""
    chronicles = rows_by_key["E08879", "koren", 3, "shewa"]
    _expect(chronicles, "adjustment", DECISION_301_2, "1 Chronicles 7:18")
    _expect(chronicles, "sidecar_has", "vocal", "1 Chronicles 7:18")
    chronicles["notes"] = [
        "Koren has a shin dot and no vowel point on the shin at the end of"
        " the first atom. The shin can be understood as closing a syllable with an"
        " implicit resting shewa. On that interpretation Koren’s two atoms differ in"
        " pronunciation from MAM’s single atom, whose written shewa the sidecar marks vocal."
    ]
    for site_id in ("E03511", "E03513"):
        kings = rows_by_key[site_id, "simanim-tiqqun", 2, "dot"]
        _expect(kings, "adjustment", DECISION_306_2, "2 Kings 4")
        _expect(kings, "sidecar_has", "qal", "2 Kings 4")
        kings["notes"] = [
            "The Simanim Tanakh prints a dagesh qal in the tav here. Across MAM’s"
            " pointed Scripture with the sidecar’s distinctions, no dagesh ḥazaq"
            " shares an atom-final letter with a shewa, including before maqaf."
            " This supports taking the Simanim Tiqqun’s dagesh as qal.",
            "The shewa is resting. The same check found no vocal shewa on an"
            " atom-final letter, including before maqaf. Yeivin gives resting shewa"
            " as the general rule at the end of a word (ITM §378).",
        ]


def _check_qamats_size_tile(tile, rows_by_key, record):
    """One tile of the fifteenth record, against what it rests on: Codex placed it right; a
    control's qamats is MAM's data's; and a comparison site's row is as the record says it
    was when the tile was cut, with the shewa that Codex found, on the letter after the
    qamats, so that no outcome changes.  Return the site's row, or None at a control."""
    where = f"{record}: {tile['tile']}"
    codex = tile["codex"]
    if codex["placed"] != RIGHT:
        raise ValueError(f"{where}: Codex placed the tile {codex['placed']!r}")
    if codex["qamats"] not in (QAMATS_GADOL, QAMATS_QATAN):
        raise ValueError(f"{where}: Codex found {codex['qamats']!r}")
    if tile["why"] in QAMATS_SIZE_320_4_CONTROLS:
        if codex["qamats"] != tile["mam_has"]:
            raise ValueError(f"{where}: a control that is not as MAM's data has it")
        return None
    if tile["why"] != QAMATS_SIZE_320_4_SITE:
        raise ValueError(f"{where}: chosen for an unknown reason")
    key = tile["id"], tile["edition"], tile["qamats_letter"] + 1, "shewa"
    row = rows_by_key.get(key)
    if row is None:
        raise ValueError(f"{where}: not a row the comparison keeps")
    for field in (
        "sidecar_has",
        "edition_has",
        "outcome",
        "differs_because",
        "adjustment",
        "placement",
        "scan",
    ):
        _expect(row, field, tile["row"][field], record)
    if _had_crop(row) != tile["row"]["crop"]:
        raise ValueError(f"{where}: the site's row had the crop {_had_crop(row)!r}")
    verse = f"{row['book']} {row['chapter']}:{row['verse']}"
    if (verse, row["atom"]) != (tile["verse"], tile["atom_in_verse"]):
        raise ValueError(f"{where}: not the site's verse and atom")
    if _sidecar_mark(
        {**row, "letter_number": tile["qamats_letter"], "mark": QAMATS_MARK}
    ) != (tile["mam_has"]):
        raise ValueError(f"{where}: MAM's data's qamats is not {tile['mam_has']!r}")
    if codex["shewa"] != row["edition_has"]:
        raise ValueError(f"{where}: Codex found the shewa {codex['shewa']!r}")
    return row


def _qamats_size_row(line, tile, site_row, where, record):
    """The row that the fifteenth record's line adds, beside its tile's site's row, whose
    atom, scan and placement it takes: it compares the qamats on the letter before the
    site's, MAM's data's against what Codex found, blind, on the tile."""
    if (line["decision"], line["mark"], line["outcome"]) != (
        DECISION_320_3,
        QAMATS_MARK,
        DIFFERS,
    ):
        raise ValueError(f"{where}: not a qamats that differs, by {DECISION_320_3}")
    expected = (
        tile["id"],
        tile["edition"],
        tile["qamats_letter"],
        tile["verse"],
        tile["atom_in_verse"],
        tile["mam_has"],
        tile["codex"]["qamats"],
    )
    if (
        line["id"],
        line["edition"],
        line["letter_number"],
        line["verse"],
        line["atom"],
        line["mam_has"],
        line["edition_has"],
    ) != expected:
        raise ValueError(f"{where}: not its tile's site and answer")
    if any(
        site_row[field] is not None
        for field in ("qamats_atom", "_margin", "_review", "_run")
    ):
        raise ValueError(
            f"{where}: this exporter adds a row only beside a plain site's"
        )
    cluster = _letters(site_row["word"])[line["letter_number"] - 1]
    if sample.LETTER_NAMES[cluster[0]] != line["letter"]:
        raise ValueError(f"{where}: not the {line['letter']}")
    if sds.VARIKA in cluster:
        raise ValueError(f"{where}: this exporter adds no letter with a varika")
    row = {
        **{
            field: site_row[field]
            for field in (
                "id",
                "book",
                "chapter",
                "verse",
                "atom",
                "word",
                "sidecar_word",
                "edition",
                "scan",
                "printed_page",
                "placement",
                "_upside_down",
            )
        },
        "letter_number": line["letter_number"],
        "letter": line["letter"],
        "mark": QAMATS_MARK,
        "varika": False,
        "sidecar_has": None,
        "edition_has": line["edition_has"],
        "outcome": DIFFERS,
        "undetermined_because": None,
        "incomparable_because": None,
        "differs_because": None,
        "flagged_by": None,
        "adjustment": DECISION_320_4,
        "qamats_atom": None,
        "qamats_variants": None,
        "qamats_pattern": None,
        "notes": None,
        "doc_note": None,
        "weinberg_1968": None,
        "_full_check_mark": QAMATS_MARK,
        "_margin": None,
        "_review": None,
        "_run": None,
    }
    row["sidecar_has"] = _sidecar_mark(row)
    if row["sidecar_has"] != line["mam_has"]:
        raise ValueError(f"{where}: MAM's data has {row['sidecar_has']!r}")
    return row


def _apply_qamats_size_320_4(rows, rows_by_key, folder):
    """qamats-size-320-4/outcomes.json, the fifteenth record: Ben's decisions 320-4 A and
    320-3 A of 2026-12-20 (``comparison_page`` gives his words).  Codex checked, blind, the
    size of the qamats, and the shewa after it, at the comparison's 21 sites where the
    edition agrees with the sidecar on a vocal shewa after a qamats gadol in MAM's data, on
    the first of two identical letters, and at 20 controls.  By 320-3 A a row may compare
    any mark at a letter that a check examined, MAM's data against the edition, so the
    record's rows give a row that compares the qamats at each site where Codex found it of
    another size than MAM's data's.  Return the rows, with the added ones.

    Each tile is checked (``_check_qamats_size_tile``), and the record's rows must be
    exactly the sites where Codex's qamats is not MAM's data's.  An added row's letter is
    placed as its tile placed it (selection.json); ``_with_places`` checks that the tile's
    box is the run's."""
    record = QAMATS_SIZE_320_4
    doc = _load(folder, record)
    wheres = {
        t["tile"]: t["where"] for t in _load(folder, QAMATS_SIZE_320_4_TILES)["tiles"]
    }
    tiles = {t["tile"]: t for t in doc["tiles"]}
    if set(wheres) != set(tiles) or len(tiles) != QAMATS_SIZE_320_4_COUNTS["tiles"]:
        raise ValueError(f"{record}: not the selection's tiles")
    sites = {}
    for name, tile in tiles.items():
        row = _check_qamats_size_tile(tile, rows_by_key, record)
        if row is not None:
            sites[name] = row
    if len(sites) != QAMATS_SIZE_320_4_COUNTS["sites"]:
        raise ValueError(f"{record}: {len(sites)} comparison sites")
    differ = {
        name
        for name in sites
        if tiles[name]["codex"]["qamats"] != tiles[name]["mam_has"]
    }
    lines = doc["rows"]
    if len(lines) != QAMATS_SIZE_320_4_COUNTS["rows"] or (
        {line["tile"] for line in lines} != differ
    ):
        raise ValueError(
            f"{record}: rows that are not the sites where the qamats differs"
        )
    added = []
    for line in lines:
        key = line["id"], line["edition"], line["letter_number"], line["mark"]
        where = f"{record}: {key}"
        if key in rows_by_key:
            raise ValueError(f"{where}: already a row")
        row = _qamats_size_row(
            line, tiles[line["tile"]], sites[line["tile"]], where, record
        )
        row["_tile"] = wheres[line["tile"]]
        added.append(row)
    for row in added:
        rows_by_key[_site_key(row)] = row
    return rows + added


def _record_place(verse, atom, where):
    """A record's verse, as "1Chronicles 2:54", and atom, as a place in MAM's data:
    (book, chapter, verse, atom)."""
    book, _, numbers = verse.rpartition(" ")
    chapter, _, number = numbers.partition(":")
    if (
        book not in bib_locales.ALL_BK39_IDS
        or not chapter.isdigit()
        or not number.isdigit()
        or type(atom) is not int
    ):
        raise ValueError(f"{where}: an unknown place {verse!r}, atom {atom!r}")
    return book, int(chapter), int(number), atom


def _verse_atoms(texts, verse):
    """MAM's atoms in a verse, (book, chapter, verse), each with its accents, by its
    number in the verse, as sample.atom_number numbers it: the raw verse, and, for each
    number, each atom there, one for each parameter that holds it, with the paths of its
    fragments in the raw verse."""
    book, chapter, number = verse
    source = texts.source_rows(book)[chapter, number]
    found, _ = sds._source_atoms(source)
    atoms = defaultdict(list)
    for anchor, fragments, text in found:
        atom = _atom_number(texts, verse, anchor, text)
        atoms[atom].append((text, [fragment.path for fragment in fragments]))
    return source, atoms


def _numbered_source_atom(texts, verse, anchor, text, letter_numbers):
    book, chapter, number = verse
    path, offset = anchor
    entry = {
        "book": book,
        "chapter": chapter,
        "verse": number,
        "path": list(path),
        "offset": offset,
        "form": text,
        "sites": [(number,) for number in letter_numbers],
    }
    return sample.atom_number(texts, entry)


def _atom_number(texts, verse, anchor, text):
    """The number of a source atom, as sample.atom_number numbers it."""
    atom, why = _numbered_source_atom(texts, verse, anchor, text, ())
    if why:
        raise ValueError(f"{verse} path {anchor[0]}: {why}")
    return atom


_ACCENT_BRANCHES = {
    template_names.DUAL_CANTILLATION: {
        "\N{HEBREW LETTER ALEF}": (1, "תחתון"),
        "\N{HEBREW LETTER BET}": (2, "עליון"),
    },
    **dict.fromkeys(
        template_names.STRESS_HELPER_TMPL_NAMES,
        {"1": (3, "Without stress helper"), "2": (4, "With stress helper")},
    ),
}


def _accent_branches(source, fragments):
    """Identify the source alternatives that contribute text to this atom."""
    branches = set()
    for fragment in fragments:
        node = source
        for i, part in enumerate(fragment.path):
            if part == "tmpl_params" and node["tmpl_name"] in _ACCENT_BRANCHES:
                branches.add(_ACCENT_BRANCHES[node["tmpl_name"]][fragment.path[i + 1]])
            node = node[part]
    return tuple(sorted(branches))


def _display_alternatives(candidates, key):
    """Deduplicate source copies and retain distinct cantillations or stress helpers."""
    texts = {text for _, text in candidates}
    if len(texts) == 1:
        (text,) = texts
        return (("", text),)
    labels = {branches: text for branches, text in candidates}
    if () in labels or len(labels) != len(candidates):
        raise ValueError(f"{key}: source alternatives without distinct labels")
    return tuple(
        (" · ".join(label for _, label in branches), text)
        for branches, text in sorted(labels.items())
    )


def _accented_atoms(rows):
    """Match the comparison's atoms in MAM-parsed plus for display.

    Use the comparison's verse, atom number, reduced text and selected qamats variant.
    Number only candidates for the compared text. The comparison's letter numbers are
    needed where the scan index and a trivial qere differ by a yod.
    """
    wanted = defaultdict(lambda: defaultdict(set))
    for row in rows:
        # A scan-checked counterpart can select either variant at these letters.
        atoms = (
            row["qamats_variants"].items()
            if row["qamats_pattern"] in (FOLLOWS, AGAINST)
            else page.compared_atoms(row)
        )
        for name, atom in atoms:
            key = page.display_key(row, name, atom)
            wanted[key[:3]][key[3:]].add(row["letter_number"])

    texts = word_locator.Texts()
    accented = {}
    for verse, wanted_atoms in wanted.items():
        book, chapter, number = verse
        source = texts.source_rows(book)[chapter, number]
        letters_by_form = defaultdict(set)
        for (_, name, word), numbers in wanted_atoms.items():
            letters_by_form[name, word].update(numbers)
        matches = defaultdict(set)
        for anchor, fragments, text in sds._source_atoms(source)[0]:
            word = sds.reduce_form(text)
            variant = _variant_key(source, anchor[0])
            numbers = letters_by_form.get((variant, word)) or letters_by_form.get(
                (None, word)
            )
            if numbers is None:
                continue
            atom, why = _numbered_source_atom(texts, verse, anchor, text, numbers)
            if why is not None:
                continue
            candidate = (_accent_branches(source, fragments), text)
            for name in {None, variant}:
                key = atom, name, word
                if key in wanted_atoms:
                    matches[key].add(candidate)
        for key in wanted_atoms:
            address = (*verse, *key)
            if not matches[key]:
                raise ValueError(f"{address}: no matching source atom for display")
            accented[address] = _display_alternatives(matches[key], address)
    return accented


def _doc_note_templates(source):
    """The documentation-note templates (DOC_NOTE_TEMPLATE) in a raw verse, source, by
    their ids: the topmost ones that explicit_xataf.extract.find_docnote_tmpls finds, the
    repository's closed dispatch for documentation-note discovery, which validates every
    other template and raises on one that it does not know."""
    found = note_extract.find_docnote_tmpls(source)
    if any(tmpl.get("tmpl_name") != DOC_NOTE_TEMPLATE for tmpl in found):
        raise ValueError(f"a documentation note that is not {DOC_NOTE_TEMPLATE}")
    return {id(tmpl) for tmpl in found}


def _holders(source, docs, path):
    """The paths of the documentation-note templates, of docs (_doc_note_templates), whose
    parameter 1 holds the fragment at path in the raw verse, source."""
    path = tuple(path)
    holders = set()
    node = source
    for k, part in enumerate(path):
        if path[k : k + 2] == ("tmpl_params", "1") and id(node) in docs:
            holders.add(path[:k])
        node = node[part]
    return holders


def _note_at(source, holder, where):
    """MAM's documentation note: the text of parameter 2 of the documentation-note template
    at holder in the raw verse, source, as explicit_xataf.extract.join_arg1_strings gives
    it, the repository's closed dispatch for a note's visible text, which raises on a
    template that it does not know.  Each doc-part separator becomes a newline, as in
    sigils.inventory's text of a note, so that each doc-part is a line.  Each doc-part must
    have text, and the note must be in MAM-normal mark order."""
    node = source
    for part in holder:
        node = node[part]
    note = note_extract.join_arg1_strings(node["tmpl_params"]["2"], doc_part_break="\n")
    if not all(part.strip() for part in note.split("\n")):
        raise ValueError(f"{where}: a documentation note with an empty doc-part")
    if not uni_denorm.has_std_mark_order(note):
        raise ValueError(f"{where}: a documentation note not in MAM-normal mark order")
    return note


def _doc_note(source, paths, where):
    """MAM's documentation note at an atom (_note_at): that of the one documentation-note
    template whose parameter 1 holds every fragment of the atom, at paths in the raw verse,
    source (_holders).  An atom with no such note raises."""
    docs = _doc_note_templates(source)
    holders = [_holders(source, docs, path) for path in paths]
    if (
        not holders
        or any(here != holders[0] for here in holders)
        or (len(holders[0]) != 1)
    ):
        raise ValueError(f"{where}: no one documentation note holds the atom")
    [holder] = holders[0]
    return _note_at(source, holder, where)


def _doc_notes(rows):
    """MAM's documentation note at the atom of each row whose atom has one, by the row's
    key (_site_key), from MAM's data as it is now, in one scan of the verses that have a
    row.

    In each such verse with a documentation-note template (_doc_note_templates), an atom's
    holders are the templates whose parameter 1 holds one of its fragments (_holders).  An
    atom with a holder is numbered as sample.atom_number numbers it (_atom_number), and a
    row's atom has a note where an atom at the row's place, without its accents, is the
    row's word.  All such atoms must share one holder, whose parameter 2 is the note
    (_note_at); else the row raises."""
    texts = word_locator.Texts()
    words = defaultdict(set)
    for row in rows:
        words[row["book"], row["chapter"], row["verse"]].add(row["word"])
    sources = {}
    held = defaultdict(set)
    for verse in sorted(words):
        book, chapter, number = verse
        source = texts.source_rows(book)[chapter, number]
        docs = _doc_note_templates(source)
        if not docs:
            continue
        sources[verse] = source
        found, _ = sds._source_atoms(source)
        for anchor, fragments, text in found:
            holders = set()
            for fragment in fragments:
                holders |= _holders(source, docs, fragment.path)
            form = sds.reduce_form(text)
            # An atom that is the word of no row in its verse is not numbered: no row
            # compares it, and sample.atom_number cannot number some such atoms, such as a
            # ketiv alternative at Jeremiah 2:3.
            if not holders or form not in words[verse]:
                continue
            atom = _atom_number(texts, verse, anchor, text)
            held[(*verse, atom)].add((form, frozenset(holders)))
    notes = {}
    for row in rows:
        place = row["book"], row["chapter"], row["verse"], row["atom"]
        holders = {here for form, here in held.get(place, ()) if form == row["word"]}
        if not holders:
            continue
        where = f"{DOC_NOTES}: {row['id']} {row['edition']}"
        if len(holders) != 1:
            raise ValueError(f"{where}: no one documentation note holds the atom")
        [here] = holders
        if len(here) != 1:
            raise ValueError(f"{where}: no one documentation note holds the atom")
        [holder] = here
        notes[_site_key(row)] = _note_at(sources[place[:3]], holder, where)
    return notes


def _apply_doc_notes(rows_by_key, folder):
    """doc-notes-320-5/judgments.json: Ben's decision 320-5 B of 2026-12-20, "320-5: B, only
    the relevant doc-notes", by which a row gives MAM's documentation note at its atom where
    the note bears on the row's letter: on the shewa or the dagesh there, or on the vowel
    before it.

    Each line judges one compared letter, keyed by id, letter number and mark, for every
    edition's row there, at an atom with a documentation note in MAM's data: whether the
    note bears on the letter (relevant), on what (bears_on), why, in English, and the words
    of the note that the judgment rests on (says).  Each line must name rows that the
    comparison keeps, at its verse, atom and letter.  The letters whose atom has a
    documentation note in MAM's data now (_doc_notes) must be exactly the record's, so that
    a row whose atom gains or loses a note raises until the note is judged here.  The note
    at each row of a line must still have each of its says, and where the note bears on the
    letter, each of the letter's rows gives it in doc_note, from MAM's data; the record
    does not copy it."""
    record = DOC_NOTES
    doc = _load(folder, record)
    if set(doc) != DOC_NOTE_KEYS:
        raise ValueError(f"{record}: its keys are not {sorted(DOC_NOTE_KEYS)}")
    lines = doc["lines"]
    if len(lines) != DOC_NOTE_LINES:
        raise ValueError(f"{record}: not {DOC_NOTE_LINES} lines")
    letters = defaultdict(list)
    for row in rows_by_key.values():
        letters[row["id"], row["letter_number"], row["mark"]].append(row)
    judged = {}
    for line in lines:
        if set(line) != DOC_NOTE_FIELDS:
            raise ValueError(f"{record}: fields that are not {sorted(DOC_NOTE_FIELDS)}")
        key = line["id"], line["letter_number"], line["mark"]
        where = f"{record}: {key}"
        if key in judged:
            raise ValueError(f"{where}: twice")
        relevant, bears_on, says = line["relevant"], line["bears_on"], line["says"]
        if not isinstance(relevant, bool) or (
            bears_on not in BEARS_ON if relevant else bears_on is not None
        ):
            raise ValueError(f"{where}: relevant {relevant!r}, bearing on {bears_on!r}")
        if not isinstance(line["why"], str) or not line["why"]:
            raise ValueError(f"{where}: no why")
        if (
            not isinstance(says, list)
            or not says
            or not all(isinstance(words, str) and words for words in says)
        ):
            raise ValueError(f"{where}: says is not a list of words")
        if key not in letters:
            raise ValueError(f"{where}: not a letter the comparison keeps")
        place = _record_place(line["verse"], line["atom"], where)
        for row in letters[key]:
            if place != (row["book"], row["chapter"], row["verse"], row["atom"]):
                raise ValueError(f"{where}: {line['verse']!r}, atom {line['atom']}")
            _expect(row, "letter", line["letter"], record)
        judged[key] = line
    bearing = sum(line["relevant"] for line in lines)
    if bearing != DOC_NOTE_RELEVANT:
        raise ValueError(f"{record}: {bearing} lines bear on their letter")
    notes = _doc_notes(list(rows_by_key.values()))
    noted = {
        (row["id"], row["letter_number"], row["mark"])
        for key, row in rows_by_key.items()
        if key in notes
    }
    if noted != set(judged):
        raise ValueError(
            f"{record}: by decision {DECISION_320_5}, every documentation note at a"
            " compared atom is judged; letters whose atom has a note with no line:"
            f" {sorted(noted - set(judged))}; lines at a letter whose atom has none:"
            f" {sorted(set(judged) - noted)}"
        )
    for key, line in judged.items():
        where = f"{record}: {key}"
        for row in letters[key]:
            note = notes.get(_site_key(row))
            if note is None:
                raise ValueError(
                    f"{where}: no documentation note at the atom of {row['edition']}'s row"
                )
            if not all(words in note for words in line["says"]):
                raise ValueError(f"{where}: MAM's documentation note does not say that")
            if line["relevant"]:
                _expect(row, "doc_note", None, record)
                row["doc_note"] = note
    documented = sum(row["doc_note"] is not None for row in rows_by_key.values())
    if documented != DOC_NOTE_ROWS:
        raise ValueError(f"{record}: {documented} rows with MAM's documentation note")


_PAGE_MARK_RE = re.compile(r"<!-- page (\d+) -->")
_HEADING_RE = re.compile(r"(?m)^(\d+(?:\.\d+)*)\. |^#+ ")
_ITEM_RE = re.compile(r"(?m)^([a-z])\) ")
_NOTE_RE = re.compile(r"(?m)^\[\^([^\]]+)\]: ")


def _weinberg_article():
    """The places of Weinberg 1968 that the fourteenth record may cite, from its
    transcription in MAM-private (WEINBERG_TRANSCRIPTION): each section's text by its
    number, each item's of a section by (number, letter), and each note's by its number,
    with a function giving the printed page of an offset in the body, and each note's
    pages, those of its references in the body.  The page marks must count up by one from
    WEINBERG_FIRST_PAGE, and each section and note must be numbered once."""
    private = paths.require_sibling("MAM-private", paths.sibling_repo("MAM-private"))
    text = private.joinpath(*WEINBERG_TRANSCRIPTION).read_text(encoding="utf-8")
    first_note = _NOTE_RE.search(text)
    body = text[: first_note.start()]
    marks = [(m.start(), int(m.group(1))) for m in _PAGE_MARK_RE.finditer(body)]
    expected = list(range(WEINBERG_FIRST_PAGE, WEINBERG_FIRST_PAGE + len(marks)))
    if [page_number for _, page_number in marks] != expected or marks[0][0] != 0:
        raise ValueError(f"{WEINBERG}: the transcription's page marks are out of order")

    def page_at(offset):
        return [page_number for start, page_number in marks if start <= offset][-1]

    heads = list(_HEADING_RE.finditer(body))
    sections, items = {}, {}
    for head, after in zip(heads, [*heads[1:], None]):
        number = head.group(1)
        if number is None:
            continue
        if number in sections:
            raise ValueError(f"{WEINBERG}: section {number} twice in the transcription")
        span = (head.start(), after.start() if after else len(body))
        sections[number] = span
        found = list(_ITEM_RE.finditer(body, *span))
        for item, next_item in zip(found, [*found[1:], None]):
            end = next_item.start() if next_item else span[1]
            items[number, item.group(1)] = (item.start(), end)
    defs = list(_NOTE_RE.finditer(text))
    notes, note_pages = {}, {}
    for definition, after in zip(defs, [*defs[1:], None]):
        name = definition.group(1)
        if not name.isdigit():
            continue
        number = int(name)
        if number in notes:
            raise ValueError(f"{WEINBERG}: note {number} twice in the transcription")
        notes[number] = text[definition.end() : after.start() if after else len(text)]
        references = [m.start() for m in re.finditer(re.escape(f"[^{name}]"), body)]
        if not references:
            raise ValueError(f"{WEINBERG}: note {number} has no reference")
        note_pages[number] = {page_at(reference) for reference in references}
    return body, page_at, sections, items, notes, note_pages


def _weinberg_annotation(line, article, where):
    """A line's annotation: WEINBERG_CITED, its places, each a section, an item of one or a
    note, with its page unless the place before it is on the same page, and what the line
    says.  Each place must be in the transcription (_weinberg_article) on its page: a
    section or an item with the citation that the place names in it on that page, and a
    note whose reference is on that page, and which has the citation the place names, if it
    names one."""
    body, page_at, sections, items, notes, note_pages = article
    places, says = line["places"], line["says"]
    if not isinstance(says, str) or not says.endswith(".") or not places:
        raise ValueError(f"{where}: no places, or says is not a sentence")
    parts, page_before = [], None
    for place in places:
        if set(place) not in WEINBERG_PLACES or type(place["page"]) is not int:
            raise ValueError(f"{where}: a place with fields {sorted(place)}")
        cites = place.get("cites")
        if cites is not None and (not isinstance(cites, str) or not cites):
            raise ValueError(f"{where}: a place that cites {cites!r}")
        if "note" in place:
            number = place["note"]
            if number not in notes or place["page"] not in note_pages[number]:
                raise ValueError(f"{where}: no note {number} on p. {place['page']}")
            if cites is not None and cites not in notes[number]:
                raise ValueError(f"{where}: note {number} does not cite {cites}")
            part = f"note {number}"
        else:
            number, item = place["section"], place.get("item")
            span = sections.get(number) if item is None else items.get((number, item))
            if span is None:
                raise ValueError(f"{where}: no section {number}, item {item}")
            offsets = [
                m.start() for m in re.finditer(re.escape(cites), body[: span[1]])
            ]
            if not any(o >= span[0] and page_at(o) == place["page"] for o in offsets):
                raise ValueError(
                    f"{where}: section {number}, item {item}, does not cite {cites} on"
                    f" p. {place['page']}"
                )
            part = f"§{number}" if item is None else f"§{number} {item}"
        if place["page"] != page_before:
            part += f", p. {place['page']}"
        page_before = place["page"]
        parts.append(part)
    return f"{WEINBERG_CITED}{', and '.join(parts)}: {says}"


def _apply_weinberg(rows_by_key, folder):
    """weinberg-1968-326/annotations.json: Ben's request of 2026-12-20 that the rows be
    annotated where Weinberg 1968 bears on them, unless a relevant documentation note
    already cites the article, and his answers to session 326's decisions.

    Each line names one compared letter, keyed as the thirteenth record keys them, for
    every edition's row there, the places of the article that bear on it, and what the
    article says there, in English (says).  Each line must name rows that the comparison
    keeps, at its verse, atom and letter, and each place must be in the transcription, on
    its page (_weinberg_annotation).  Each of the letter's rows gives the annotation in
    weinberg_1968, unless the row gives MAM's documentation note and the note cites
    Weinberg (WEINBERG_HEBREW): that raises, since the note then does what the annotation
    did.  This runs after _apply_doc_notes, which gives the rows their notes."""
    record = WEINBERG
    doc = _load(folder, record)
    if set(doc) != WEINBERG_KEYS:
        raise ValueError(f"{record}: its keys are not {sorted(WEINBERG_KEYS)}")
    lines = doc["lines"]
    if len(lines) != WEINBERG_LINES:
        raise ValueError(f"{record}: not {WEINBERG_LINES} lines")
    article = _weinberg_article()
    letters = defaultdict(list)
    for row in rows_by_key.values():
        letters[row["id"], row["letter_number"], row["mark"]].append(row)
    annotated = set()
    for line in lines:
        if set(line) != WEINBERG_FIELDS:
            raise ValueError(f"{record}: fields that are not {sorted(WEINBERG_FIELDS)}")
        key = line["id"], line["letter_number"], line["mark"]
        where = f"{record}: {key}"
        if key in annotated:
            raise ValueError(f"{where}: twice")
        if key not in letters:
            raise ValueError(f"{where}: not a letter the comparison keeps")
        place = _record_place(line["verse"], line["atom"], where)
        annotation = _weinberg_annotation(line, article, where)
        for row in letters[key]:
            if place != (row["book"], row["chapter"], row["verse"], row["atom"]):
                raise ValueError(f"{where}: {line['verse']!r}, atom {line['atom']}")
            _expect(row, "letter", line["letter"], record)
            if row["doc_note"] is not None and WEINBERG_HEBREW in row["doc_note"]:
                raise ValueError(
                    f"{where}: {row['edition']}'s row gives MAM's documentation note,"
                    " which cites Weinberg; remove the line, whose annotation the note"
                    " now makes needless"
                )
            _expect(row, "weinberg_1968", None, record)
            row["weinberg_1968"] = annotation
        annotated.add(key)
    count = sum(row["weinberg_1968"] is not None for row in rows_by_key.values())
    if count != WEINBERG_ROWS:
        raise ValueError(f"{record}: {count} rows with an annotation")


def _check_claim(claim, row, text, note, doc_note, atom_at, rows_by_key, where):
    """One claim of a note at row, whose atom with its accents is text, against MAM's data
    or the comparison's rows, by its kind (NOTE_CLAIMS); an unknown kind or field raises.
    doc_note is MAM's documentation note at the row's atom, from MAM's data (_doc_note),
    where the note makes a claim of it, and None elsewhere.
    """
    kind = claim.get("claim")
    if kind not in NOTE_CLAIMS or set(claim) != {"claim", *NOTE_CLAIMS[kind]}:
        raise ValueError(f"{where}: an unknown claim {claim!r}")
    if kind == "flagged":
        other = claim["id"], claim["edition"], claim["letter_number"], "shewa"
        if other not in rows_by_key or (
            rows_by_key[other]["differs_because"] != QAMATS_QATAN_BEFORE
        ):
            raise ValueError(f"{where}: {other} has no qamats qatan and resting shewa")
        return
    if kind == "documentation note":
        if doc_note is None or not all(
            isinstance(words, str) and words and words in doc_note
            for words in claim["says"]
        ):
            raise ValueError(f"{where}: MAM's documentation note does not say that")
        return
    place = _record_place(claim["verse"], claim["atom"], where)
    there, _, _, last = atom_at(place, where)
    if kind == "meteg":
        clusters = _letters(there)
        n = claim["letter_number"]
        if not 0 < n <= len(clusters) or not (
            _METEG in clusters[n - 1]
            and _QAMATS in clusters[n - 1]
            and _QAMATS_QATAN not in clusters[n - 1]
        ):
            raise ValueError(f"{where}: no meteg with a qamats gadol in {there!r}")
        # In the verse's last atom, the last U+05BD is its silluq, not a meteg.
        if last and not any(_METEG in cluster for cluster in clusters[n:]):
            raise ValueError(f"{where}: the silluq, not a meteg, in {there!r}")
    elif kind == "same word":
        if place[:3] == (row["book"], row["chapter"], row["verse"]) or (
            sds.reduce_form(there).replace(_METEG, "")
            != row["word"].replace(_METEG, "")
        ):
            raise ValueError(f"{where}: {there!r} is not the row's atom")
    elif kind == "accent":
        here, other = (NOTE_ACCENTS.get(claim[side]) for side in ("here", "there"))
        if (
            here is None
            or other is None
            or text.count(here) != 1
            or there != text.replace(here, other)
        ):
            raise ValueError(f"{where}: {there!r} is not {text!r} but for an accent")
    elif kind == "qamats qatan":
        word, n = claim["word"], claim["letter_number"]
        clusters = _letters(word)
        if (
            sds.reduce_form(there) != word
            or word not in note
            or not 0 < n <= len(clusters)
            or _QAMATS_QATAN not in clusters[n - 1]
        ):
            raise ValueError(f"{where}: MAM's data has {there!r}, not {word!r}")
    else:
        raise ValueError(f"{where}: no check for the claim {kind!r}")


# The runs of the locator whose tiles Codex looked at: the confirmation's, the turned pages',
# and, at the rows that decision 319-2 A adds, the check's own run, whose box Codex's tile in
# qamats-size-307-6/ was.
CONFIRM_RUN = "confirm/results.json"
TURNED_RUN = "turned-17/results.json"
RUNS = (CONFIRM_RUN, TURNED_RUN, FULL_RUN)

# Crop edges and letter spans in the upright Koren scans, checked on 2026-12-21.
# Leviticus 26:12 marks the first khaf. Daniel 3:5 marks the mem and the nun.
_KOREN_CROP_CORRECTIONS = (
    ("E01052", 4, "A3-L-196.jpg", 16, (1470, 3014, 1834, 3179), (1602, 1658)),
    ("E08204", 3, "F1-Da-208.jpg", 2, (954, 612, 1334, 806), (1160, 1223)),
    ("E08204", 5, "F1-Da-208.jpg", 2, (954, 612, 1334, 806), (1056, 1094)),
    ("E08879", 3, "FC-1C-285.jpg", 7, (1048, 1447, 1479, 1617), (1284, 1366)),
)

# Checked bounds and red bar spans, in pixels from the top left of the review band.
_KOREN_MARGIN_CROPS = {
    ("E05070", 2): ((249, 73, 693, 211), (382, 411)),
    ("E05445", 6): ((44, 102, 496, 253), (204, 225)),
    ("E06533", 3): ((253, 92, 565, 250), (397, 445)),
    ("E06618", 2): ((249, 84, 526, 245), (407, 441)),
    ("E07537", 3): ((245, 68, 495, 201), (337, 375)),
    ("E08212", 5): ((251, 68, 523, 213), (339, 368)),
    ("E08329", 2): ((48, 87, 323, 209), (217, 263)),
}


def _run(row):
    """The run whose record of the row's word gives its line and its crop."""
    if row["_run"] is not None:
        if row["_run"] != FULL_RUN or row["adjustment"] != DECISION_319_2:
            raise ValueError(f"{row['id']}: the run {row['_run']!r} by no decision")
        return FULL_RUN
    return TURNED_RUN if row["_upside_down"] else CONFIRM_RUN


def _placements(folder):
    """Each run's records of the words, by (id, edition): the locator's record of the word,
    with its page's rotation."""
    runs = {}
    for rel in RUNS:
        doc = _load(folder, rel)
        rotations = {
            (p["edition"], p["page"]): p["rotation_clockwise"] for p in doc["pages"]
        }
        target = runs[rel] = {}
        for result in doc["results"]:
            key = result["id"], result["edition"]
            if key in target:
                raise ValueError(f"{rel}: two results for {key}")
            result["rotation_clockwise"] = rotations[result["edition"], result["page"]]
            target[key] = result
    return runs


def _with_places(rows, runs):
    """Each row's line and the locator's word record for its crop, or None."""
    for row in rows:
        if row["adjustment"] == EZRA_ANALOGUE:
            row["_place"] = None
            continue
        run = _run(row)
        result = runs[run].get((row["id"], row["edition"]))
        if result is not None and result["page"] != row["scan"]:
            raise ValueError(f"{row['id']}: the run's page is not the row's")
        if row["_margin"] is not None and (result is None or not result["located"]):
            raise ValueError(f"{row['id']}: a marginal qere beside no located ketiv")
        if result is None or not result["located"]:
            if row["placement"] not in (NOT_PLACED, UNCONFIRMED):
                raise ValueError(f"{row['id']} {row['edition']}: a tile with no box")
            row["line"] = None
            row["_place"] = None
            continue
        if row["mark"] == QAMATS_MARK:
            # The run read no qamats.  The fifteenth record's tile is the run's box, and
            # placed the site's letter, the one after the qamats, where the run did; it
            # gives the letter of the qamats.
            tile = row["_tile"]
            [after] = [
                s
                for s in result["sites"]
                if s["letter_number"] == row["letter_number"] + 1
            ]
            if (tile["box"], tile["line"], tile["blue_x"]) != (
                result["box"],
                result["line"],
                after["letter_x"],
            ):
                raise ValueError(
                    f"{row['id']}: the fifteenth record's tile is not the run's"
                )
            read = {"letter_x": tile["red_x"]}
        else:
            [read] = [
                s for s in result["sites"] if s["letter_number"] == row["letter_number"]
            ]
        row["line"] = result["line"]
        if row["_review"] is not None:
            if row["_review"]["full_check_line"] != result["line"]:
                raise ValueError(
                    f"{row['id']}: the review's record of the line differs"
                )
            if not _same_line(row["_review"]["box"], result["box"]):
                row["line"] = None  # the review found the atom off the locator's line
        row["_place"] = {
            "run": run,
            "box": result["box"],
            "rotation_clockwise": result["rotation_clockwise"],
            "letter_x": read.get("letter_x"),
        }


def _same_line(box, other):
    """Whether two boxes overlap in height by SAME_LINE_OVERLAP of the shorter's."""
    overlap = min(box[3], other[3]) - max(box[1], other[1])
    shorter = min(box[3] - box[1], other[3] - other[1])
    return overlap >= SAME_LINE_OVERLAP * shorter


def _apply_crop_corrections(rows_by_key):
    for site_id, letter, scan, line, box, span in _KOREN_CROP_CORRECTIONS:
        row = rows_by_key[site_id, "koren", letter, "shewa"]
        record = "Koren scan crop corrections"
        _expect(row, "scan", scan, record)
        _expect(row, "line", line, record)
        _expect(row, "placement", WRONG, record)
        if row["_place"] is None or row["_place"]["rotation_clockwise"] != 0:
            raise ValueError(
                f"{record}: {site_id} letter {letter} needs an upright scan"
            )
        row["_place"].update(box=box, letter_x=span)
        row["placement"] = CORRECTED_CROP


def _crop_name(row):
    short = {"koren": "kor", "simanim-tanakh": "stn", "simanim-tiqqun": "stq"}
    return f"{short[row['edition']]}-{row['id']}-{row['letter_number']}.jpg"


def _cut(gray, place, bar, margin):
    x0, y0, x1, y1 = place["box"]
    cx0, cx1 = max(0, x0 - margin), min(gray.shape[1], x1 + margin)
    cy0, cy1 = max(0, y0), min(gray.shape[0], y1)
    crop = Image.fromarray(gray[cy0:cy1, cx0:cx1]).convert("RGB")
    out = Image.new("RGB", (crop.width, crop.height + BAR_H), "white")
    out.paste(crop, (0, BAR_H))
    if bar:
        lx0, lx1 = place["letter_x"]
        ImageDraw.Draw(out).rectangle([lx0 - cx0, 0, lx1 - cx0, BAR_H - 3], fill=RED)
    return out


def _cut_margin(gray, row):
    """Cut the checked part of the review band around the pointed marginal qere."""
    margin = row["_margin"]
    x0, x1 = margin["x"]
    y0, y1 = margin["band_y"]
    box, span = _KOREN_MARGIN_CROPS[row["id"], row["letter_number"]]
    left, top, right, bottom = box
    if not (
        x0 + right <= x1 and y0 + bottom <= y1 and left <= span[0] < span[1] < right
    ):
        raise ValueError(
            f"{row['id']}: checked crop extends outside the marginal qere band"
        )
    place = {
        "box": (x0 + left, y0 + top, x0 + right, y0 + bottom),
        "letter_x": (x0 + span[0], x0 + span[1]),
    }
    return _cut(gray, place, bar=True, margin=0)


def _write_crops(rows, img_dir, folder):
    """Cut each row's crop, page by page, and remove any other crop in img_dir."""
    pages_em = {}
    for rel in RUNS:
        for p in _load(folder, rel)["pages"]:
            pages_em[rel, p["edition"], p["page"]] = p["em"]
    todo = {}
    for row in rows:
        row["crop"] = None
        if row["_place"] is None:
            continue
        if row["outcome"] in NO_CROP and not page.crop_on_agreement(row):
            continue
        if row["placement"] == BY_REVIEW:
            # The locator's box is off the atom; this exporter cuts no crop elsewhere.
            raise ValueError(f"{row['id']}: a site found by review wants a crop")
        if row["undetermined_because"] == CANNOT_FIND:
            if row["placement"] != WRONG:
                raise ValueError(f"{row['id']}: Codex cannot find a well-placed letter")
            continue
        place = row["_place"]
        key = row["edition"], row["scan"], place["rotation_clockwise"]
        todo.setdefault(key, []).append(row)
    img_dir.mkdir(parents=True, exist_ok=True)
    names = set()
    for (edition, scan, rotation), page_rows in sorted(todo.items()):
        gray = word_locator.load_page(edition, scan, rotation)
        for row in page_rows:
            em = pages_em[row["_place"]["run"], edition, scan]
            name = _crop_name(row)
            if row["_margin"] is not None:
                # The recheck's tiles were cut from the scan as stored.
                if rotation != 0:
                    raise ValueError(f"{row['id']}: a marginal qere on a turned scan")
                crop = _cut_margin(gray, row)
            else:
                corrected = row["placement"] == CORRECTED_CROP
                bar = corrected or (
                    row["placement"] == RIGHT and row["_place"]["letter_x"] is not None
                )
                margin = (
                    0 if corrected else int((MARGIN_EM if bar else WIDE_MARGIN_EM) * em)
                )
                crop = _cut(gray, row["_place"], bar, margin)
            crop.save(img_dir / name, quality=JPEG_QUALITY, optimize=True)
            row["crop"] = f"img/{name}"
            names.add(name)
    for old in img_dir.iterdir():
        if old.name not in names:
            old.unlink()
    return len(names)


def _order(row):
    return (
        bib_locales.get_bknu(row["book"]),
        row["chapter"],
        row["verse"],
        row["atom"],
        row["letter_number"],
        EDITIONS.index(row["edition"]),
    )


FIELDS = (
    "id",
    "book",
    "chapter",
    "verse",
    "atom",
    "word",
    "sidecar_word",
    "qamats_atom",
    "qamats_variants",
    "letter_number",
    "letter",
    "mark",
    "varika",
    "edition",
    "scan",
    "printed_page",
    "line",
    "placement",
    "sidecar_has",
    "edition_has",
    "outcome",
    "qamats_pattern",
    "undetermined_because",
    "incomparable_because",
    "differs_because",
    "flagged_by",
    "adjustment",
    "notes",
    "doc_note",
    "weinberg_1968",
    "crop",
)

DESCRIPTION = (
    "The full check of the Sheva-dagesh sidecar against Koren, the Simanim Tanakh and the"
    " Simanim Tiqqun: one row for each of the 1,521 chosen sites that the comparison keeps,"
    " for 6 sites that Ben chose by hand (decision 319-2 A), and for 1 qamats (decision"
    " 320-3 A), and for 21 shewas in eight analogues of Ezra 4:15. The 1,549 rows each"
    " record what an edition has at a letter of one of MAM's atoms and the outcome. The"
    " sixteen later records are applied. By decision 320-3 A a row may compare another"
    " mark, MAM's data's against the edition's, at a letter that a check examined: by the"
    " fifteenth record, Codex's blind check of qamats size before a shewa on the first of"
    " two identical letters, one row compares a qamats, whose mark is qamats."
    " The sidecar's side is the sidecar as it is now: the eleventh record carries each"
    " change to the sidecar since the check at an atom compared here, with the decision"
    " that made it. A dagesh is compared only in bet, gimel, dalet, kaf, pe and tav, the"
    " letters where a dagesh qal stands, so the 81 chosen sites at a dot in a vav, which is"
    " a shuruq dot or a dagesh ḥazaq, have no row. Where the edition's"
    " text cannot be compared with MAM's atom, the outcome is incomparable, and the row"
    " gives the reason and no mark of the edition's. Where another difference between the"
    " edition and MAM's atom codetermines the edition's shewa, such as a qamats qatan where"
    " MAM's data has a qamats gadol, or the edition's shewa follows from one, such as a"
    " pataḥ where MAM's data has a qamats gadol, the outcome is still differs, and"
    " differs_because gives the reason. Some rows have notes. Where MAM's documentation"
    " note at a row's atom bears on the row's letter, on the shewa or the dagesh there, on"
    " the vowel before it or, at a row that compares a qamats, on that qamats, as the"
    " thirteenth record judges, doc_note gives that note."
    " Where Werner Weinberg's article “The Qamāṣ Qāṭān Structures” (1968) bears on a row's"
    " letter, and the row gives no documentation note that cites it, weinberg_1968 says"
    " what the article says there, by the fourteenth record."
    " Where MAM's data holds the atom in its qamats template, in two"
    " variants that differ, qamats_variants gives both, qamats_atom the one or both that the"
    " row compares, by the twelfth record, and qamats_pattern whether that is the edition's"
    " usual variant. Written by"
    " py/main_sd_editions.py export-comparison from MAM-private's"
    " shadow/Sheva-dagesh-sidecar/full-check-2026-12-16/, which holds the scans' crops and"
    " the agents' records."
)

VOCABULARY = {
    "id": (
        "the full check's id for MAM's atom; where the twelfth record changes the variant"
        " of the qamats template that a row compares, the row keeps the id of the atom that"
        " the check compared"
    ),
    "atom": "the atom's place in its verse, counting MAM's atoms split on spaces and maqaf, from 1",
    "word": (
        "MAM's atom, its letters and its points, meteg and varika among them, but not"
        " its accents, as the sidecar records it with its distinctions folded to ordinary"
        " shewa and dagesh, in MAM-normal mark order; where qamats_atom is not null, the"
        " variant that the row compares, or the dalet variant where it compares both"
    ),
    "qamats_atom": {
        DALET: (
            "MAM's data holds the atom in its qamats template, {{מ:קמץ|ד=…|ס=…}}, in two"
            " variants that differ, and the row compares the dalet variant, by the rules of"
            " grammar, which has a qamats qatan where the samekh variant has a qamats gadol"
        ),
        SAMEKH: (
            "as dalet, where the row compares the samekh variant, by the Sephardic system,"
            " which has a qamats gadol where the dalet variant has a qamats qatan"
        ),
        BOTH: (
            "as dalet, where the row compares both variants, which have the sidecar's mark"
            " at the site's letter, by decision 307-8: the edition differs from both"
        ),
    },
    "qamats_variants": (
        "where qamats_atom is not null, MAM's two variants of the atom, dalet and samekh,"
        " each with its word and its sidecar_word, as those fields are defined; null at"
        " every other row"
    ),
    "sidecar_word": (
        "word with the sidecar's distinctions, as the check recorded them or, where the"
        " sidecar has changed at the atom since or the twelfth record changes the atom, as"
        " it has them now, in the sidecar's own notation: HEBREW POINT SHEVA NA MUDGASH (U+05C8) in place of each vocal"
        " shewa and HEBREW POINT DAGESH HAZAQ MUDGASH (U+05C9) in place of each dagesh"
        " ḥazaq; from the sidecar's entry for the atom, or, at an atom with no entry,"
        " from the rules of SDS, the sidecar's decoder"
    ),
    "letter_number": "the site's letter, counting the atom's letters from 1",
    "mark": (
        "shewa or dagesh; Koren was compared at shewa marks only, and a dagesh only in bet,"
        " gimel, dalet, kaf, pe or tav; or qamats, at a row that compares the size of a"
        " qamats, MAM's data's against the edition's (decision 320-3 A)"
    ),
    "varika": (
        "whether MAM's data has a varika on the compared letter. There the sidecar's"
        " side is a vocal shewa (decision 263-1 B)"
    ),
    "scan": "the scan's file name in the edition's folder of scans",
    "printed_page": "the edition's own page number; the Simanim Tiqqun's scans have none",
    "line": (
        "the line of the scan on which the locator placed the atom, or null; null also"
        " where a review found the atom off that line"
    ),
    "placement": {
        RIGHT: "Codex found the locator's placement of the site's letter right",
        CORRECTED_CROP: "Codex checked and recut the image around the atom and its letter",
        WRONG: "Codex found it wrong and looked for the letter nearby",
        UNSURE: "Codex was unsure of it",
        NOT_PLACED: "the locator did not place the atom; Codex found it on the scan",
        UNCONFIRMED: "on a turned page; no agent has looked at the placement",
        IN_MARGIN: (
            "a site in a qere that Koren has, pointed, in its margin beside the line where"
            " the locator placed the ketiv; Codex found the letter there"
        ),
        BY_REVIEW: (
            "the locator's box was off the atom, and Codex could not find the letter there;"
            " in Ben's review of the sites where Codex could not find the letter, Ben"
            " (koren-atoms-301/outcomes.json) or Claude"
            " (simanim-atoms-296g/outcomes.json) found the atom, and Codex found the"
            " letter on a tile of the atom there; the adjustment says which"
        ),
    },
    "sidecar_has": (
        "the sidecar's mark: vocal or resting, a shewa; hazaq or qal, a dagesh; at a row"
        " that compares a qamats, MAM's data's, qamats gadol or qamats qatan, from"
        " sidecar_word, since the sidecar does not change a qamats"
    ),
    "edition_has": (
        "the edition's mark as Codex found it: vocal, resting, hataf patah, hataf qamats or"
        " no shewa; hazaq, qal or no dagesh; qamats gadol or qamats qatan; null where"
        " undetermined or incomparable"
    ),
    "outcome": {
        AGREES_SAME: "a shewa where the edition has the sidecar's vocal or resting shewa",
        AGREES_DIFFERENT: (
            "a shewa where the edition has a ḥataf and the sidecar a vocal shewa, by Ben's"
            " ruling of 2026-12-16 that a ḥataf is a notation for a vocal shewa"
        ),
        AGREES: "a dagesh where the edition has the sidecar's dagesh",
        DIFFERS: (
            "the two marks differ, and at a row that compares a qamats, the edition has a"
            " qamats of the other size; where another difference between the edition and"
            " MAM's atom codetermines the edition's mark, or the mark follows from one,"
            " differs_because says which"
        ),
        AGREE_TO_DISAGREE: (
            "the sidecar deliberately retains a vocal shewa where the edition has a resting"
            " shewa in the same atom, and in the same variant where MAM's data has two; the"
            " row's notes say why"
        ),
        UNDETERMINED: "what the edition has is not known",
        INCOMPARABLE: (
            "the edition's text cannot be compared with MAM's atom at the site, for the"
            " reason incomparable_because gives; the extract gives no mark of the"
            " edition's there"
        ),
    },
    "qamats_pattern": {
        FOLLOWS: (
            "at one of the 12 letters where the qamats template's two variants differ in the"
            " shewa compared, resting in the dalet variant and vocal in the samekh variant,"
            " the row compares the variant whose qamats Codex found before the letter,"
            " blind, on the scan (qamats-size-307-6/), and that variant is the edition's"
            " pattern, by decision 307-5 C: the dalet variant in Koren, the samekh variant in"
            " the Simanim Tanakh and the Simanim Tiqqun"
        ),
        AGAINST: (
            "as follows, where the variant is against the edition's pattern: the row agrees,"
            " if it agrees, only by charity, comparing the variant that the edition has"
        ),
        NEITHER: (
            "the row compares both variants (qamats_atom both), since the edition differs"
            " from both"
        ),
    },
    "undetermined_because": [CANNOT_FIND, WAS_UPSIDE_DOWN, QERE_FONT],
    "incomparable_because": list(INCOMPARABLE_BECAUSE.values()),
    "differs_because": list(DIFFERS_BECAUSE.values()),
    "flagged_by": {
        DECISION_304_4: (
            "decision 304-4 C of 2026-12-18 gives the row its differs_because"
            " (qamats-304/outcomes.json)"
        ),
        DECISION_307_5: (
            "decision 307-5 C of 2026-12-20 gives the row its differs_because, from Codex's"
            " blind check of qamats size (qamats-variants-319/outcomes.json)"
        ),
        DECISION_307_6: (
            "decision 307-6 A of 2026-12-20 gives the row its differs_because, from Codex's"
            " blind check of qamats size, which found a qamats qatan on the letter before"
            " (qamats-variants-319/outcomes.json)"
        ),
        DECISION_320_2: (
            "decision 320-2 A of 2026-12-20 gives the row its differs_because, from Codex's"
            " blind check of qamats size, which found a pataḥ on the letter before"
            " (qamats-variants-319/outcomes.json)"
        ),
    },
    "adjustment": {
        TURNED_CONFIRMED: (
            "on a page scanned upside down and then turned; Codex confirmed the site on the"
            " turned scan (turned-17/outcomes.json)"
        ),
        TURNED_UNCONFIRMED: (
            "on a page scanned upside down and then turned; the tools agree with the"
            " sidecar on the turned scan, but no agent has confirmed it"
        ),
        DECISION_281_1: (
            "decision 281-1 A: the scan has the edition's dagesh ḥazaq square at the site's"
            " letter, which the reader and Codex's tile missed"
        ),
        SMALLER_TYPE: (
            "decision 280-1 A: in smaller type; Codex confirmed it again, with no change"
        ),
        QERE_FONT_DOT: (
            "decision 280-1 A: in the Simanim Tiqqun's qere font, which has one size of"
            " dagesh"
        ),
        TURNED_RECHECKED: (
            "on a page scanned upside down and then turned; Codex confirmed the site on the"
            " turned scan in a later recheck (recheck-289/outcomes.json)"
        ),
        MARGINAL_QERE: (
            "first recorded as the ketiv's letters, from Koren's text; Codex found the mark"
            " in the qere that Koren has, pointed, in its margin (recheck-289/outcomes.json)"
        ),
        DECISION_292_2: (
            "decision 292-2 A: on a page scanned upside down and then turned; Codex found a"
            " dagesh qal on the turned scan in a later recheck, but the scan has the"
            " edition's dagesh ḥazaq square at the site's letter"
            " (recheck-289/decision-292-2.json)"
        ),
        MARGINAL_QERE_FOUND: (
            "first recorded as undetermined, since Codex could not find the letter in"
            " Koren's text, which has the accented ketiv; Codex found the mark in the qere"
            " that Koren has, pointed, in its outer margin (koren-qere-293/outcomes.json)"
        ),
        MARGINAL_QERE_FOUND_HOLAM_MALE: (
            "as marginal-qere-found, where Koren's qere also has a vav after its first"
            " letter, a ḥolam male where MAM's atom has a ḥolam ḥaser, so the site's letter"
            " is one place later in Koren's qere than letter_number, which counts MAM's"
            " atom's letters"
        ),
        DECISION_301_2: (
            "decision 301-2 A: first recorded as undetermined, since Codex could not find"
            " the letter; Koren divides MAM's atom into two atoms there, so the site is"
            " incomparable (koren-six-301/outcomes.json). The checked crop shows both"
            " atoms and marks the shin with a bar"
        ),
        REVIEW_FOUND: (
            "decision 301-1 A: first recorded as undetermined, since the locator's box was"
            " off the atom and Codex could not find the letter; Codex found the mark, blind,"
            " on a tile of the atom where Ben's review found it"
            " (koren-atoms-301/outcomes.json)"
        ),
        DECISION_304_4: (
            "decision 304-4 C: the outcome stays differs, with the reason that"
            " differs_because gives; the sidecar's vocal shewa is its entry's, which stays,"
            " and SDS's rules alone give the shewa resting (qamats-304/outcomes.json)"
        ),
        DECISION_306_2: (
            "decision 306-2 A: first recorded as undetermined, by decision 280-1 A, since"
            " the Simanim Tiqqun has the atom in its qere font, which has one size of"
            " dagesh; the site is incomparable, and the extract gives no mark of the"
            " edition's there (bgdkft-306/outcomes.json)"
        ),
        DECISION_296_6: (
            "decision 296-6 A: first recorded as undetermined, since the locator's box was"
            " off the atom and Codex could not find the letter; in Ben's review of those"
            " sites, Claude found the atom on the scan, by OCR checked by eye or by eye,"
            " and Codex found the mark, blind, on a tile of the atom there"
            " (simanim-atoms-296g/outcomes.json)"
        ),
        DECISION_282_2: (
            "decision 282-2 B of 2026-12-17: first recorded as differing, with the vocal"
            " shewa that the sidecar's entry for the atom gave; the entry has since left"
            " the sidecar, whose rules give a resting shewa"
            " (sidecar-changes-311/outcomes.json)"
        ),
        DECISION_304_5: (
            "decision 304-5 A of 2026-12-18: first recorded as differing, with the vocal"
            " shewa that the sidecar's entry for the atom gave; the entry has since left"
            " the sidecar, whose rules give a resting shewa"
            " (sidecar-changes-311/outcomes.json)"
        ),
        page.ISSUE_400: (
            "for MAM-basics #400, the sidecar gives the shewa before the dagesh qal"
            " in this atom as resting, following Koren and the Simanim Tanakh"
            " (sidecar-changes-311/outcomes.json)"
        ),
        QAMATS_REFRESH: (
            "a Wikisource revision gave the vowel before the shewa a qamats qatan."
            " The vocal-shewa entry was removed and the sidecar's rules give a resting"
            " shewa (sidecar-changes-311/outcomes.json)."
        ),
        DECISION_319_2: (
            "decision 319-2 A of 2026-12-20: a site of the check's population that the check"
            " did not choose, which Ben chose by hand; Codex found the edition's mark,"
            " blind, on a tile of the atom in its check of qamats size, and the row's place"
            " is the check's own run's, results.json (qamats-variants-319/outcomes.json)"
        ),
        DECISION_320_4: (
            "decisions 320-4 A and 320-3 A of 2026-12-20: a row that compares a qamats, at"
            " the letter before a site where the shewa is on the first of two identical"
            " letters; Codex found the edition's qamats, blind, on a tile of the atom in its"
            " check of qamats size, and the row's atom, scan and place are the site's row's,"
            " with its letter where the tile placed it (qamats-size-320-4/outcomes.json)"
        ),
        EZRA_ANALOGUE: (
            "a shewa in one of the eight analogues of Ezra 4:15 (MAM-basics #398),"
            " checked on the scan outside the original population. Both qamats variants"
            " have resting shewa under the sidecar rules. The row shows the dalet variant"
            " (ezra-4-15-analogues/outcomes.json)"
        ),
    },
    "notes": (
        "the site's notes, or null if it has none. The notes on related sites and MAM's"
        " documentation notes come from qamats-variants-319/outcomes.json. The note on"
        " the retained difference at Ezra 5:8 comes from MAM-basics #400. The note on the"
        " retained differences on the resh of Darius comes from MAM-basics #406, and the"
        " note on those on the first kaf in ברך from MAM-basics #405."
    ),
    "doc_note": (
        "MAM's documentation note at the row's atom, in Hebrew, as MAM's data has it now,"
        " where the thirteenth record (doc-notes-320-5/judgments.json) judges that it bears"
        " on the row's letter, on the shewa or the dagesh there, on the vowel before it or,"
        " at a row that compares a qamats, on that qamats;"
        " null at every other row, whether or not its atom has one. It is the note's"
        " visible text, one doc-part a line, separated by a newline, with each template in"
        " the note given as the text it shows"
    ),
    "weinberg_1968": (
        "an annotation, in English, where Weinberg 1968 bears on the row's letter: Werner"
        " Weinberg, “The Qamāṣ Qāṭān Structures”, Journal of Biblical Literature 87 (1968),"
        " pp. 151–165, transcribed in MAM-private, masorah-books/books/weinberg1968/"
        "weinberg1968.md. It gives the article's places, each a section, an item of one or"
        " a note, on its printed page, and says in a few words what the article says there,"
        " by the fourteenth record (weinberg-1968-326/annotations.json); null at every other"
        " row, and at a row whose doc_note cites the article"
    ),
    "crop": (
        "the crop of the scan beside the page, or null; at a site in Koren's marginal"
        " qere, a crop of the pointed qere; at a row whose qamats_pattern is"
        " follows or against, a crop whatever the outcome"
    ),
}


def _check_qamats(row):
    """A row's qamats fields are of their vocabularies and agree with each other: the
    row's word is the variant it compares, a pattern of neither goes with both variants,
    and a pattern of follows or against with one, whose pattern it says."""
    atom, variants, pattern = (
        row["qamats_atom"],
        row["qamats_variants"],
        row["qamats_pattern"],
    )
    if atom is None:
        if variants is not None or pattern is not None:
            raise ValueError(f"{row['id']}: qamats fields with no qamats_atom")
        return
    if atom not in (DALET, SAMEKH, BOTH) or pattern not in (
        FOLLOWS,
        AGAINST,
        NEITHER,
        None,
    ):
        raise ValueError(f"{row['id']}: an unknown qamats_atom or qamats_pattern")
    if set(variants) != {DALET, SAMEKH}:
        raise ValueError(f"{row['id']}: not MAM's two variants")
    shown = variants[DALET if atom == BOTH else atom]
    if (row["word"], row["sidecar_word"]) != (shown["word"], shown["sidecar_word"]):
        raise ValueError(f"{row['id']}: the row's atom is not the variant it compares")
    if (pattern == NEITHER) != (atom == BOTH):
        raise ValueError(f"{row['id']}: both variants with no pattern of neither")
    if pattern in (FOLLOWS, AGAINST):
        expected = FOLLOWS if atom == PATTERNS[row["edition"]] else AGAINST
        if pattern != expected:
            raise ValueError(f"{row['id']}: the pattern is {expected}, not {pattern}")
    if (row["adjustment"] == DECISION_319_2) and pattern != AGAINST:
        raise ValueError(f"{row['id']}: a row of 319-2 A that follows the pattern")


def _apply_ezra_analogues(rows_by_key, folder):
    """Add the scan observations for the eight analogues of Ezra 4:15."""
    texts = word_locator.Texts()
    records = _load(folder, EZRA_ANALOGUES)["atoms"]
    verses = {(r["book"], r["chapter"], r["verse"]) for r in records}
    live = _live_forms(verses)
    added = []
    for record in records:
        ref = record["book"], record["chapter"], record["verse"]
        position = (*ref, record["atom"])
        where = f"{EZRA_ANALOGUES}: {position}"
        number = record["letter_number"]
        if texts.links(ref[0])[ref[1:]][record["atom"] - 1][0] != record["letters"]:
            raise ValueError(f"{where}: the atom's letters differ")
        source, atoms = _verse_atoms(texts, ref)
        variants = defaultdict(set)
        for atom, paths in atoms[record["atom"]]:
            keys = {_variant_key(source, path) for path in paths} - {None}
            if len(keys) != 1 or not keys <= {DALET, SAMEKH}:
                raise ValueError(f"{where}: atom outside the qamats variants")
            variants[keys.pop()].add(sds.reduce_form(atom))
        if set(variants) != {DALET, SAMEKH} or any(
            len(forms) != 1 for forms in variants.values()
        ):
            raise ValueError(f"{where}: expected one form of each qamats variant")
        [word] = variants[DALET]
        marked = _live_form(live, record, word)
        for [form] in variants.values():
            letters = _letters(_live_form(live, record, form))
            if (
                _QAMATS_QATAN not in letters[number - 2]
                or sds.SHEVA not in letters[number - 1]
                or sds.SHEVA not in _letters(sds.apply_rules(form))[number - 1]
            ):
                raise ValueError(
                    f"{where}: expected resting shewa after a qamats qatan"
                )
        for site in record["sites"]:
            edition, scan = site["edition"], site["scan"]
            if not any(
                page["page"] == scan
                for page in sample._pages(texts, edition, ref[0], position[1:])
            ):
                raise ValueError(f"{where}: {edition} {scan} does not contain the atom")
            if site["edition_has"] != "resting":
                raise ValueError(f"{where}: expected the edition's resting shewa")
            row = dict.fromkeys(FIELDS) | {
                "id": record["id"],
                "book": ref[0],
                "chapter": ref[1],
                "verse": ref[2],
                "atom": record["atom"],
                "word": word,
                "sidecar_word": marked,
                "letter_number": number,
                "letter": sample.LETTER_NAMES[record["letters"][number - 1]],
                "mark": "shewa",
                "varika": False,
                "edition": edition,
                "scan": scan,
                "printed_page": site["printed_page"],
                "line": site["line"],
                "placement": BY_REVIEW,
                "sidecar_has": "resting",
                "edition_has": site["edition_has"],
                "outcome": AGREES_SAME,
                "adjustment": EZRA_ANALOGUE,
                "_full_check_mark": "shewa",
            }
            key = _site_key(row)
            if key in rows_by_key:
                raise ValueError(f"{where}: duplicate site {key}")
            rows_by_key[key] = row
            added.append(row)
    return added


def export():
    """Write the extract and the crops; return a summary of what was written."""
    folder = pilot.sidecar_shadow() / FULL_CHECK
    rows = _base_rows(folder)
    if len(rows) != sum(SITES_BY_EDITION.values()):
        raise ValueError(f"{len(rows)} sites")
    rows_by_key = _by_key(rows)
    _apply_turned(rows_by_key, folder)
    _apply_281_1(rows_by_key, folder)
    _apply_280_1(rows_by_key, folder)
    _apply_recheck_289(rows_by_key, folder)
    _apply_292_2(rows_by_key, folder)
    _apply_koren_qere_293(rows_by_key, folder)
    _apply_koren_six_301(rows_by_key, folder)
    _apply_koren_atoms_301(rows_by_key, folder)
    _apply_qamats_304(rows_by_key, folder)
    rows = _apply_bgdkft_306(rows, rows_by_key, folder)
    _apply_simanim_atoms_296g(rows_by_key, folder)
    changes = _load(folder, SIDECAR_CHANGES)
    refreshed = {}
    for site in changes["qamats_refreshes"]:
        key = site["id"], site["edition"], site["letter_number"], site["mark"]
        if key not in rows_by_key or key in refreshed:
            raise ValueError(f"{SIDECAR_CHANGES}: {key}: unknown or repeated site")
        refreshed[key] = site
    unchanged_text = [row for row in rows if _site_key(row) not in refreshed]
    _apply_sidecar_changes(
        rows_by_key, changes["sites"], _live_sidecar_words(unchanged_text)
    )
    for edition, count in SITES_KEPT_BY_EDITION.items():
        if sum(r["edition"] == edition for r in rows) != count:
            raise ValueError(f"{edition}: not {count} sites")
    if len(rows) != sum(SITES_KEPT_BY_EDITION.values()):
        raise ValueError(f"{len(rows)} sites kept")
    rows = _apply_qamats_variants(rows, rows_by_key, folder, refreshed)
    _apply_qamats_refreshes(rows_by_key, refreshed)
    rows = _apply_qamats_size_320_4(rows, rows_by_key, folder)
    _apply_doc_notes(rows_by_key, folder)
    _apply_weinberg(rows_by_key, folder)
    rows.extend(_apply_ezra_analogues(rows_by_key, folder))
    _annotate_ezra_5_8(rows_by_key)
    _annotate_retained(rows_by_key)
    _annotate_scan_findings(rows_by_key)
    for row in rows:
        if row["outcome"] not in OUTCOMES:
            raise ValueError(f"{row['id']}: unknown outcome {row['outcome']!r}")
        has = _sidecar_mark(row)
        if has != row["sidecar_has"]:
            raise ValueError(
                f"{row['id']}: the atom with the sidecar's distinctions has {has} at the"
                " site's letter"
            )
        if (row["outcome"] == INCOMPARABLE) != (row["adjustment"] in INCOMPARABLE_BY):
            raise ValueError(f"{row['id']}: incomparable by no known decision")
        if (row["placement"] == BY_REVIEW) != (row["adjustment"] in REVIEW_FOUND_BY):
            raise ValueError(f"{row['id']}: found by review by no known record")
        # A flag names its decision in flagged_by, beside whatever adjustment the row has;
        # decision 304-4 C's flag goes with its adjustment.
        flagged = row["differs_because"] is not None
        if flagged != (row["flagged_by"] in FLAGGED_BY.values()):
            raise ValueError(f"{row['id']}: a reason it differs by no known decision")
        if (row["flagged_by"] == DECISION_304_4) != (
            row["adjustment"] == DECISION_304_4
        ):
            raise ValueError(
                f"{row['id']}: decision 304-4 C's flag without its adjustment"
            )
        if flagged and (row["outcome"] != DIFFERS or row["mark"] != "shewa"):
            raise ValueError(f"{row['id']}: a reason it differs at no shewa difference")
        # Only the fifteenth record adds a row that compares a qamats (decision 320-3 A).
        if (row["mark"] == QAMATS_MARK) != (row["adjustment"] == DECISION_320_4):
            raise ValueError(f"{row['id']}: a qamats compared by no known decision")
        notes = row["notes"]
        if notes is not None and (
            not notes or not all(isinstance(n, str) and n for n in notes)
        ):
            raise ValueError(f"{row['id']}: notes that are not a list of texts")
        # Only the fourteenth record gives a row an annotation of Weinberg 1968's.
        annotation = row["weinberg_1968"]
        if annotation is not None and not annotation.startswith(WEINBERG_CITED):
            raise ValueError(f"{row['id']}: an annotation that does not cite Weinberg")
        _check_qamats(row)
        if (row["outcome"] == UNDETERMINED) != (
            row["undetermined_because"] is not None
        ):
            if row["undetermined_because"] is None:
                raise ValueError(f"{row['id']}: undetermined with no reason")
            raise ValueError(f"{row['id']}: a reason with no undetermined outcome")
        if (row["outcome"] == INCOMPARABLE) != (
            row["incomparable_because"] is not None
        ):
            if row["incomparable_because"] is None:
                raise ValueError(f"{row['id']}: incomparable with no reason")
            raise ValueError(f"{row['id']}: a reason with no incomparable outcome")
        if row["outcome"] == INCOMPARABLE and row["edition_has"] is not None:
            raise ValueError(f"{row['id']}: an incomparable site with a mark")
    for edition, count in ROWS_BY_EDITION.items():
        if sum(r["edition"] == edition for r in rows) != count:
            raise ValueError(f"{edition}: not {count} rows")
    if len(rows) != sum(ROWS_BY_EDITION.values()):
        raise ValueError(f"{len(rows)} rows")
    accented = _accented_atoms(rows)
    runs = _placements(folder)
    _with_places(rows, runs)
    _apply_crop_corrections(rows_by_key)
    site_root = paths.repo_root() / "gh-pages"
    study = site_root / page.DIRECTORY
    crops = _write_crops(rows, study / "img", folder)
    for row in rows:
        if row["crop"] != _had_crop(row):
            raise ValueError(f"{row['id']}: the crop {row['crop']!r} breaks its rule")
    rows.sort(key=_order)
    words = {word["id"]: word for word in _load(folder, "sample.json")["words"]}
    scan_checks = _load(
        paths.repo_root() / "sheva-dagesh-editions", "paired-scan-checks.json"
    )["observations"]
    companions = paired_observations.derive(rows, words, runs[FULL_RUN], scan_checks)
    doc = provenance.with_json_provenance(
        {
            "description": DESCRIPTION,
            "vocabulary": VOCABULARY,
            "sites": [{k: row[k] for k in FIELDS} for row in rows],
            "paired_observations_description": (
                "Counterparts at the sites in this extract, joined by book, chapter, "
                "verse, atom, letter number and mark. The paired page includes both "
                "Koren and the Simanim Tanakh at every atom and the Simanim Tiqqun "
                "where it has a site in the check. Evidence 'scan' gives a mark "
                "checked on its printed source, 'software' a mark measured in the "
                "full run, and 'unavailable' the reason a comparison is unavailable. "
                "At a shewa where the MAM variants differ, preceding_qamats gives the "
                "letter number and qamats size checked at the same scan location."
            ),
            "paired_observations": companions,
        },
        __file__,
    )
    target = study / page.SITES_FILE
    target.write_text(
        json.dumps(doc, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    rendered = page.render(
        study,
        accented,
        generated_comment=provenance.generated_html_comment(page.__file__),
    )
    variants_page = page.render_qamats_variants(
        study, generated_comment=provenance.generated_html_comment(page.__file__)
    )
    subsets = page.render_subsets(
        study,
        site_root / page.SUBSETS_DIRECTORY,
        generated_comment=provenance.generated_html_comment(page.__file__),
    )
    return {
        "sites": len(rows),
        "paired observations": len(companions),
        "crops": crops,
        "extract": str(target),
        "page": rendered,
        "results page": variants_page,
        "subsets": subsets,
    }
