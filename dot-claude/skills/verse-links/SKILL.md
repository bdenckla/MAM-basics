---
name: verse-links
description: Build the links Ben asks for when he looks a verse or an atom up — mgketer.org and masoretica.org for the Aleppo Codex; tanach.us, masoretica.org and Sefaria's image of the Leningrad Codex page with the atom's estimated column and line; MAM-with-doc and MAM on Hebrew Wikisource; and the rarer mechon-mamre.org and Chabad CTR links — by running MAM-basics' py/main_verse_links.py, never by writing a URL by hand. Also load before showing Ben a verse or word in his scanned printed editions, the ones MAM-basics' scan-pages index covers.
when_to_use: Load when Ben asks for any of those links, or for where an atom is in the Leningrad Codex — "the masoretica and mgketer links for 2 Chronicles 28:23", "a sefaria link and the atom estimate" — and before any message that names a verse for Ben to look up in a manuscript or an edition. Not needed for links a generated page already has, such as the mgketer diff cards'. Also load before citing a UXLC change, whose tanach.us change link Ben wants, and before linking a MAM doc-note in anything you write, such as an issue, a page, a report, a document or an email.
---

Ben, 2026-09-10: *"all the time I'm asking for one or more of the following: masoretica link,
mgketer.org link, tanach.us link, sefaria.org leningrad image link, leningrad atom location
estimate, MAM with doc link, wikisource MAM link, and some rarer ones: mechon mamre link, chabad
ctr link"*. One command in MAM-basics builds every one of them. **Run it, and never assemble one
of these URLs by hand**: the book spellings masoretica.org takes, mechon-mamre.org's book codes
and hexadecimal chapter, and the percent-encoded Hebrew of a Wikisource page name are each easy
to get subtly wrong. The command's builders agree with the ones the mgketer diff cards use on 278
of 278 cases, checked 2026-09-10.

## Running the command

Run from the selected MAM-basics repository root. A full clone uses its own interpreter;
a linked worktree uses its home clone's interpreter by absolute path with this script path:

```
./.venv/Scripts/python.exe py/main_verse_links.py <book> <c:v> [<hebrew> | --atom N]
```

1. **`<book>` is a bk39 id, and several are not the obvious spelling**: `Levit`, `Deuter`,
   `Tsefaniah`, `1Samuel`, `2Kings`, `1Chronicles`, and `"Song of Songs"`, quoted for its spaces.
   An unknown id is refused with the full list.
2. **Name the atom by its Hebrew text or by `--atom N`.** A pointed or punctuated form is matched
   against the UXLC exactly first and returns only when that exact form occurs once. Otherwise the
   matcher retains only Hebrew letters U+05D0 through U+05EA, so it ignores vowels, accents,
   format characters, a sof pasuq and a maqaf. A bare consonantal form always uses that
   letters-only pass and works only when its letters occur once in the verse. Repeated occurrences
   require `--atom`, whether the repeated atoms have the same pointing or different pointing.
   With neither, the Leningrad Codex line gives where the verse starts and ends.
3. **`--atom` counts the UXLC's atoms, not MAM's**: one per `<w>` and per `<q>` of the UXLC core
   XML, a ketiv not counted. When the Hebrew given matches none of the verse's atoms, or more than
   one, the command lists the atoms numbered in exactly that count and exits 1; rerun with
   `--atom`.
4. **It needs nothing beyond MAM-basics' tracked data**: no `REPOS_ROOT`, no network, no sibling
   clone. Codex runs it the same way.
5. **For text about a doc-note, add `--doc-note`.** The command then prints only the two forms that
   Ben chose for GitHub issues on 2026-12-29, `Psalms 73:1: [mwd](…)` and
   `Psalms 73:1: [mwd](…) [ws](…)`, and the verse in the English edition,
   `Psalms 73:1: [mwd in English](…)`. The `mwd` links open where the verse and its doc-notes both
   show, which for long doc-notes is another page than the `MwD` link's, and the `ws` link opens
   the chapter at the verse. “The link for a doc-note”, below, says when to give which.

`--help` is the full statement, including the versification caveat below.

## Claude cloud runtime

This command uses tracked MAM-basics data and needs no network, private sibling or account
source files. Run it from the verified Linux checkout with that checkout's own hydrated
environment, installed against tracked requirements and constraints:

```
./.venv/bin/python py/main_verse_links.py <book> <c:v> [<hebrew> | --atom N]
```

Verify that the interpreter and required packages exist before running it. Windows environment
checks do not establish Linux compatibility. Installing this skill does not hydrate Python.

## What each printed link is

One markdown link per line, in this order:

| Label | What it is |
| --- | --- |
| `mgketer` | mgketer.org's page for the **chapter** |
| `MwD` | the verse in MAM-with-doc, on its book's page, where a long doc-note is only a link to another page |
| `MAM-ws` | MAM on Hebrew Wikisource, the **chapter's** page |
| `tica` | the verse at masoretica.org, in the Aleppo Codex |
| `MM` | the verse at mechon-mamre.org |
| `UXLC` | the verse at tanach.us |
| `tica LC` | the verse at masoretica.org, in the Leningrad Codex |
| `LC F<page>` | Sefaria's image of that Leningrad Codex page, with the estimator's column and line for the atom; a verse crossing a page break gets two such lines |
| `CTR` | the chapter in Chabad's Complete Tanach with Rashi, **only where MAM-basics records Chabad's URL for it** — ten chapters on 2026-09-10: seven psalms, Proverbs 8, Exodus 20 and Deuteronomy 5. For any other chapter the line says so and gives Chabad's index of the CTR instead. |

## The link for a doc-note

Wherever you link a MAM doc-note, in an issue, a page, a report, a document or an email, link it to
MAM with doc, which shows the verse with its doc-notes, or to its English edition, MAM-with-engdoc,
where the English is at issue. On a decision page, always link it to the English edition. Link the
chapter on Wikisource, whose page does not show the doc-notes, only where somebody is asked or
invited to edit there by hand.

Ben gave this rule for GitHub issues on 2026-12-29: “when a doc-note is at issue, always give a
"MwD" (MAM with doc) link and only give a "ws" link if editing is suggested.” That day he chose to
have it hold wherever a session links a doc-note, in session 97's decision 97-2 A. He chose the
English edition for every decision page on 2026-12-30, in session 101's decision 101-9 A; the
`decision-pages` skill, “A doc-note's link shows the doc-note”, has his words.

1. **Copy the links from the output of `--doc-note`.** A script that writes many calls
   `doc_note_links` and `mam_with_engdoc_notes_url`, in `py/mb_cmn/verse_external_links.py`.
2. **Try a link to the English edition before you give it.** The site is deployed by hand, so a page
   that is new on `main` is not live yet: on 2026-12-29 the live site had only Ruth in that edition.
   Where the page is not live, link MAM with doc and quote the English. Pages under `gh-pages/` need
   no such try, since they are deployed together with the edition.
3. **Say once what the labels mean** in a text that uses `mwd` and `ws`. An email has no labels:
   its links stand under English words, as the user-wide section “Emails written for Ben to send”
   says.
4. **Leave pages that are already published as they are.**

For an issue, the `github-issues` skill has more, in `references/reading-and-writing.md`, “The link
for a doc-note”: how to write an item, and what to link where the Introduction's own text is at
issue.

## Presenting the links to Ben

1. **Links, not downloads.** Ben, 2026-09-10, when a session offered to download a page image
   from each codex: *"Normally i'm more interested in getting an mgketer.org link than an image since for
   one thing I don't think its aleppo images are easy (or allowed?) to download. for leningrad
   images, i'm more interested in a sefaria image link plus an estimate of the atom location, or
   a tanach.us link for the verse (which will take me to the sefaria link and give me its own %
   estimate of the atom location, not as good as my estimator but still pretty helpful)"*.
   Download an image only when he asks for one.
2. **Relay the links he asked for, copied from the output verbatim.** If he named none, relay
   them all; the output is short.
3. **Show MAM's form of the atom whenever an atom is at issue**, lifted from MAM's data and never
   retyped. Ben asked for this of printed-edition lookups on 2026-09-10 — *"You didn't show me to
   the Zech 13:3 final word to confirm what I'm looking for (please do in future)"* — and his
   reason, that he confirms by the form that the atom he has found is the one meant, holds for a
   manuscript page as well. Where the client can render an inline widget, show pointed Hebrew in
   one at twice the chat's text size and regular weight, never as a markdown heading, which is
   bold: *"many fonts don't show pointed Hebrew well in bold"* (Ben, 2026-09-10).
4. **Say which count an atom number is in.** The `LC` line's "atom 11 of 11" counts the UXLC's
   atoms, as item 3 of the previous section describes; do not present it as MAM's atom number,
   which can differ.
5. **Present the line as an estimate, and leave what the manuscript has for Ben to read.** The
   page comes from the UXLC's page index, and the column and line are interpolated by word
   count. The column agreed with Holman's own on 117 of 124 atoms, measured 2026-08-12
   (`py/main_estimate_uxlc_locations.py`). The line has been checked against the image twice,
   and both times the estimate put the atom lower on the page than it is: Lamentations 2:3 was
   estimated at line 12.9 and is on line 10, and Psalms 72:15 at line 5.5 and is on line 3
   (Ben's readings, 2026-08-04 and 2026-09-10). When Ben reads a position off an image, record
   it with a crop and a calibration note in the README for the work the lookup served. A crop
   published on a generated page may live under `gh-pages/img/`, while its calibration and
   provenance note remains in the applicable `doc/*-snips/README.md`, as the Psalms 72:15 note in
   `doc/meteg-after-silluq-snips/README.md` does. An unpublished evidence crop may remain beside
   its README, as `doc/lam-2-3-akhla-snips/README.md` documents. Never report what the Leningrad Codex has on the UXLC's authority — a
   transcription is evidence about the transcription.
6. **Mind versification.** Every link takes the reference as given. Where MAM's versification
   and the UXLC's differ — the UXLC's Numbers 25:19 is MAM's 26:1 — run the command once with
   each reference. It exits 1 when the UXLC has no such verse, after printing the other links.
7. **Never guess a Chabad article id.** A CTR chapter URL is an article id, and only ten are
   recorded. If Ben wants CTR links routinely, the fix is a table of every chapter's id fetched
   from chabad.org once, which is a download and so his decision.
8. **Cite a UXLC change by its tanach.us change link.** Ben, 2026-10-28, of a report that
   pointed to a UXLC change through local paths: *"you gave me two useless links and did not
   give me the one link you should have known I would have wanted: the tanach.us link to the
   relevant change proposal(s)."* Read the change's `release`, `changeset` and `n` from
   `in/UXLC-misc/all_changes.json`, and compute the link by calling `expand_uxlc_change_ref`,
   in `py/accgram/rtms_report.py`, on the compact form `<release>/<changeset>-<n>`; never
   retype it. A path to the change record, or to the UXLC's XML, is no substitute.

## Showing a verse or word in Ben's scanned editions

Ben, 2026-12-02, of a page that showed Exodus 39:11 cropped from each scanned edition that
MAM-basics' scan-pages index covers: *"this was a very useful presentation and it or something
like it should be used in the future when I want to look up a word across all my scanned
editions. Except the unpointed Simanim Tiqqun lookups (2 of them) are not relevant."* Of the
report, which led with a link to each scan and named the page last: *"you sort of buried it so
in practice I painstakingly opened all those individual links (it is a two-step process, they
are not just clickable) and found each one on the page after zooming in to an appropriate
level"*.

1. **Find the pages with the scan-pages lookup**, `py/main_scan_pages.py lookup <book> <c:v>`,
   as `doc/scan-pages.md` describes. A verse across a page break returns two pages: show both.
2. **Crop Koren, the Simanim Tanakh and the Simanim Tiqqun with the word index, and open the
   rest.** For those three editions, run `py/main_scan_pages.py crops <book> <c:v> [<phrase>]
   --out <dir>`, with `<dir>` a folder that item 6 allows. For each of their pages that holds
   the query, it writes a PNG of the lines that hold it, and `crops.json` beside them, naming
   each crop's scan, printed page and the lines it shows, and each atom's `status`, its label
   in the word index, and its box. At a Koren ketiv/qere the crop also takes in the outer
   margin (item 7). Read every crop. The four labels are Ben's 313-5 A of 2026-12-20:
   - **A sure or likely word's box is outlined in red**, with a line of context above and
     below. `sure`: the word locator and OCR put the word in the same place, or the box was
     drawn on the scan by eye. `likely`: one place stands and nothing contradicts it. Every
     sure and likely box in a sample of 2026-12-20 was on its word, but few boxes have been
     looked at: check the word in the box by eye before reporting it.
   - **An unsure word's places are only hints.** `crops.json` gives one place as `box` and a
     second, where there is one, as `other`, and the crop outlines each dashed in orange and
     shows its line with two lines above and two below. The word may be at either, on one of
     those lines, or neither. Find it there by eye, with the verse numbers (item 8), and never
     report a hint as where the word is. Ben's note on a box at Ezra 10:9, which raised his
     decision 296-2 A of 2026-12-17: *"I would prefer an algorithm that "admitted" its
     uncertainty and for instance just said "I think it is only this line" rather than make
     such terrible/embarrassing guesses."*
   - **Open the page** where `crops.json` lists an atom as `not found` or its page as
     `unrecorded`, where an unsure word is in none of the places and lines its crop shows,
     and where a red box is off its word.
   - **For Jerusalem Crown and Dotan BHL, and wherever the index falls short,** open every
     page and find the verse on it. Crop the lines that hold it, with a line of context, at a
     scale where points and accents read. A position read off a downscaled overview is
     approximate: crop generously, read the crop, then tighten. Show no page you have not
     opened.
3. **Make one local page.** At the top, MAM's form of the verse or word, lifted from MAM's data
   and never retyped, in Taamey D. Below it, the crops stacked one above the other, each under
   a Latin label naming the edition and its printed page. Last, a table with each scan's
   `file:///` link, printed page, where on the page the verse is, and how it was found: by
   `crops` from a red box, by eye at or around an unsure word's places, or by eye on the
   opened page.
4. **Leave out the Simanim Tiqqun's unpointed text**: its scroll-text column and its unpointed
   D section. Its pointed column is the one to show.
5. **Lead the report with the page's link.** Ben opens one link and sees every edition; the
   links to the scans live on the page, not at the top of the report.
6. **The crops are Ben's private copies.** Write the page and its crops in a gitignored scratch
   directory or a session's notes folder, never in a tracked tree.
7. **At a ketiv/qere, look for Koren's pointed qere in its outer margin.** Ben, 2026-12-17, of
   1 Kings 8:26, where the full check of the Sheva-dagesh sidecar had recorded Koren as having
   only the ketiv's letters: *"you (Claude) and Codex need to learn to look for Koren's marginal
   pointed qere in such cases"*. Koren's text has the **accented ketiv**, Ben's term: the ketiv's
   letters with their accents and no vowel points. The pointed qere, with its points and
   accents, stands in the page's outer margin beside the ketiv's line: the right margin on an
   even printed page and the left on an odd one, with the verse numbers in the other margin. To
   say what Koren has at a letter of a qere, read the marginal qere, and crop the margin with
   the line. Session 293 looked at these pages on 2026-12-17:
   - **Two qeres beside one line** stand side by side in the verse's order, the first on the
     right, sometimes with a vertical bar between them. **A line with three** puts one on a
     second row of the margin, just above or below the first, so look half a line up and down
     too (Jeremiah 50:11, page 442; Jeremiah 51:34, page 446). A bar beside a single qere can
     be the paseq of the qere's own legarmeh, not a separator (Joshua 18:19, page 30).
   - **Koren's marginal qere can differ in its letters from MAM's qere.** At Joshua 18:19 (page 30)
     Koren's qere has a ḥolam male, a vav with its dot, after the tav, where MAM's qere has a ḥolam
     ḥaser on the tav. Read the qere's letters from the margin, and never take them from MAM's
     qere.
   - **Not every ketiv/qere has a marginal qere.** Where MAM's data uses its mater-lectionis
     ketiv/qere template (`TRIVIAL_QERE` in `py/mb_cmn/template_names.py`), and at about one
     ordinary ketiv/qere in twenty, mostly where the qere adds a letter at the word's end,
     Koren's text has the ketiv's letters with the qere's points and the margin has nothing
     (Genesis 49:11, page 77; Genesis 27:29, page 39). A word read aloud but not officially
     written leaves a space in the text that holds only the qere's accent, with its pointed qere
     in the margin (Ruth 3:5 and 3:17, page 160). A word officially written but not read aloud
     stands unpointed in the text, with nothing in the margin (Ruth 3:12).
   - **A Koren word box frames the text, never the margin.** At a ketiv/qere, a box that
     MAM-basics' word locator draws (`py/sd_editions/word_locator.py`) frames the accented
     ketiv, so a look at a box alone misses the pointed qere.
   - **Read sides from separate crops.** Say which margin holds what only from a crop of that
     margin alone, never from a view of the whole page or line. On 2026-12-17 sessions 292 and
     293 each read a whole view of a Koren page with its sides swapped, and a separate crop of
     each margin corrected both.
8. **Koren's verse numbers say which line each verse begins on.** Beside a line, in the margin
   opposite the pointed qere, Koren has the number of every verse that begins on that line,
   stacked when two or more begin there. So a verse's first atom is on the line beside its
   number, and a verse whose number stands beside the same line as the next verse's number lies
   wholly on that line, as Psalms 74:5 does on printed page 39, beside ה and ו. Find a word's
   line from the verse numbers before looking for the word on it. Ben, 2026-12-17, of a word box
   a line too high there:
   *"Does Claude and/or Codex not know how to read the marginal verse numbers in Koren? The marginal verse number corresponds (or numbers plural correspond) to the verses that start on that line. So in this case with marginal verse numbers ה and ו (meaning 5 and 6) tightly stacked next to a line, we know that line wholly contains verse 5 (Ps 74:5), so we know that line (and not the one above it) contains the word we're looking for, בִּסְﬞבׇךְ."*

   The Simanim Tanakh follows the same rule: its verse numbers stand in the inner margin, right of
   the text on odd pages and left of it on even ones, stacked when two or more verses begin on a
   line, with the chapter’s number beside verse 1; its topic headings stand in the other margin. In
   the Torah, the Simanim Tiqqun has its verse numbers between its two columns, whose lines are the
   same, beside the line on which each verse begins; when two or more begin there, it has their
   numbers side by side with commas, as יג א,ב for chapter 13, verses 1 and 2, not stacked. In its
   haftarot and megillot it has each verse’s number small, inside the line, just before the verse’s
   first word.

## Where each piece lives in MAM-basics

All under the selected MAM-basics checkout. Change a link there, never in this skill:

1. `py/main_verse_links.py` — the command.
2. `py/mb_cmn/verse_external_links.py` — the mgketer, MwD, MAM-ws, tica and MM builders for all
   39 books, and those of `--doc-note`: `doc_note_links` and `mam_with_engdoc_notes_url`. It is
   the shared module `MAM-private/doc/PLAN-share-verse-link-builders.md` designs,
   written 2026-09-10 with this command as its only consumer; the plan's other stages are
   paused, so the mgketer diff cards still build their own copies of those links.
3. `py/hkq_cmn/uxlc_external_links.py` for tanach.us and `py/hkq_cmn/uxlc_manuscript_page.py` for
   Sefaria's image URL.
4. `py/uxlc_misc/my_uxlc_location.py`, the estimator, and `py/uxlc_misc/my_uxlc_find_atom.py`,
   which matches Hebrew to an atom for this command and for `py/main_uxlc_estimate_atom_loc.py`.
5. `in/chabad-ctr/*.json` and `in/accgram/ctr_decalogue.json`, the recorded CTR URLs.

This skill's canonical copy is `MAM-basics/dot-claude/skills/verse-links/`, and it is shared with
Codex: a change reaches `~/.claude/skills/verse-links/` and `~/.agents/skills/verse-links/` by the
procedure in `MAM-basics/dot-claude/README.md`.
