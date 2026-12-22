# Plan: Kindle and paper editions of MAM and its introduction

State: live, written 2026-11-22 and revised 2026-12-13. Planning only: Stage 0 is done, no later
stage has run, and none starts until Ben says to execute it, in a fresh session. No decision waits
on him: he answered the four open ones the same day (“Decisions ledger”, entries 3 to 6), the
revision of 2026-11-23, which adds Open Siddur's typesetting mechanism as a concrete print
candidate (“Requirements ledger”, entry 8), opened none, and on 2026-12-13 he decided that no stage
waits on Avi Kadish (entry 7), which removed the step of asking Avi that remained of Stage 0, that
the Kindle device test stays within Stage 1 (entry 8), and that the findings on Kindle's support for
embedded fonts are recorded here (entry 9).

Written 2026-11-22 by Claude (Opus 5.5), in a session that the session “Commander for Claude's
forests” started at Ben's request. Ben's words under “Ben's request” are quoted exactly, as the
commander relayed them and as its transcript holds them; everything else in this plan is that
agent's reconstruction, from the research recorded under “What the plan rests on”. A fresh session
executes this plan; the session that wrote it does not. Its thin issue is
[#376](https://github.com/bdenckla/MAM-basics/issues/376), filed on 2026-11-22, with the text Ben
approved, by a second session that the commander started, “Kindle and paper plan: Ben's decisions
and the issue”. That session also recorded Ben's answers to the plan's four open decisions, as
“Decisions ledger”, entries 3 to 6, and brought the rest of the plan into line with them, in words
of its own. On 2026-11-23 a third session that the commander started at Ben's request, “Print
edition: typesetting mechanism, and Open Siddur's”, added Open Siddur's typesetting mechanism
(“Requirements ledger”, entry 8), in words of its own, from the research recorded under “Open
Siddur's mechanism”. On 2026-12-13 session 243 of the commander's sequence, started at Ben's request
to learn what support Kindle has for embedded fonts, recorded his decision that no stage waits on
Avi Kadish (“Decisions ledger”, entry 7) and brought the rest of the plan into line with it, in
words of its own. Later that day session 247, which continued session 243's work when that session
neared the limit of its context, recorded Ben's answers to session 243's two other decisions
(entries 8 and 9) and, as the second asked, added session 243's findings on Kindle's support for
embedded fonts to “Kindle”, Stage 1's Kindle check and “Risks”, item 1, in words of its own.

## Ben's request

Ben typed the following in the commander at 14:40:31 UTC (09:40 New York time) on 2026-11-22:

> create a session that will create a thin github issue and thicker markdown plan regarding creating a self-published Kindle and paper version of the Introduction to MAM (both Hebrew and English) and MAM itself (including Decalogue (and maybe song-formatted) appendices))

He added, at 14:43:29 UTC (09:43 New York time):

> regarding that kindle and paper plan, note that this would be a multi-volume edition where each volume could contain only a portion of a book of the bible, or, in contrast, multiple volumes. This many-to-one and one-to-many arrangement is common in series such as Da-at Miqra.

This plan reads his “multiple volumes” as “multiple books”: one volume may hold several books, his
“many-to-one”, and one book may run across several volumes, his “one-to-many”. He confirmed that
reading, on which the volume map below rests (“Decisions ledger”, entry 3).

On 2026-11-23, at 09:52:33 UTC (04:52 New York time), he typed the following in the commander, as
the commander relayed it to the session that made this plan's revision of that day:

> start a session that will:
>
> 1. report what concrete mechanisms, if any, were proposed for the actual typesetting (PDF generation) in the planning for a multi-volume print edition of MAM
> 2. if appropriate, add to the plan the idea of using, as a concrete mechanism, whatever concrete mechanism Open Siddur uses to publish its books that include selections from MAM (lualuatex or something?)

This plan reads his “Open Siddur” as Open Siddur's processor, opensiddur/opensiddur-processor on
GitHub, which typesets the PDFs of the books that opensiddur/opensiddur-projects releases.

## What this plan does

It plans self-published editions of three works, each as a **Kindle edition**, an eBook sold
through Amazon's Kindle Direct Publishing (KDP), and as a **printed edition**, made by a
**print-on-demand service**, a printer that prints and binds each copy when it is ordered:

1. **The Hebrew introduction:** Hebrew Wikisource's introduction to MAM, mirrored in
   `in/mam-ws-intro/`.
2. **The English introduction.** The reviewed translation prepared for the
   [GitHub Pages edition](PLAN-english-intro.md).
3. **The MAM edition:** MAM's text in volumes whose boundaries need not match the books', with a
   Decalogue appendix and perhaps a song-form appendix.

It says what each edition is made from, how one generator in this repository writes all of them,
how the MAM edition's volumes divide the books, which typesetting toolchain each edition uses,
what the rights and platform policies require, and in what stages the work runs. It publishes,
buys and signs up for nothing: every such act is Ben's, stage by stage (Stage 7).

## Requirements ledger

1. **A thin issue and a thicker plan.** Ben's first message. Implemented by this plan and by the
   issue its authorship paragraph names.
2. **The introduction in Hebrew, as a Kindle edition and a printed one.** Ben's first message.
   Active: Stages 1 to 3 and 7.
3. **The introduction in English, likewise.** Ben's first message. Active: Stages 1, 2, 4 and 7,
   depending on the translation's own plan.
4. **MAM itself, likewise.** Ben's first message. Active: Stages 1, 2, 5 and 7.
5. **A Decalogue appendix.** Ben's first message. Active: Stage 6.
6. **A song-form appendix, “maybe”.** Ben's first message. Unresolved: a deferred decision of
   Stage 6, with this plan's recommendation.
7. **Volumes that need not match the books, in both directions, as in Da'at Miqra.** Ben's second
   message. Active: “The volume map” and Stages 2 and 5; the reading of his “multiple volumes” is
   “Decisions ledger”, entry 3. Da'at Miqra is his example of the principle, not a division to copy:
   Ben, 2026-11-22, “Yes I was just giving it as an example, not at all suggesting (as you perhaps
   inferred) that we would use its exact division.”
8. **Open Siddur's typesetting mechanism, “if appropriate”.** Ben's message of 2026-11-23.
   Implemented: “Open Siddur's mechanism”, under “What the plan rests on”, finds it appropriate as a
   concrete form of the plan's LuaLaTeX candidate, to be borrowed rather than run. The candidates
   table and items 8 and 9 of “Typesetting toolchains”, “What the text shows”, item 2, Stage 1's
   step 2, “Deferred decisions”, item 1, “Risks”, item 8, and the input manifest carry it;
   “Checkouts, programs and ownership”, item 6, lists its packages.
9. **Source for the English introduction.** Ben's hosting direction of 2026-12-10 makes the
   [offsite translation](PLAN-english-intro.md#hosting-decision-2026-12-10) the source for Stage 4.
   Active. Stage 4 awaits a complete, reviewed version of that translation.

## Decisions ledger

1. **The MAM edition prints MAM's documentation notes.** Ben, 2026-11-22, while this plan was
   being written: “Regarding page estimates, make page estimates assuming MAM's doc-notes will be
   included. This will make most books of the Torah (and other Aleppo-missing sections) much
   longer than without doc-notes”. This plan takes his “will be included” as that decision; how
   the notes are set is deferred to Stage 1. Active.
2. **Ordinary paper.** Ben, the same day: “Our multi-volume approach has various benefits, one of
   which is that we can use normal-thickness paper.” A statement of the design's purpose, recorded
   under “The volume map”. Active.
3. **A volume may hold several books, and a book may run across several volumes.** Ben, 2026-11-22,
   at 20:52:29 UTC (15:52 New York time), in the session “Kindle and paper plan: Ben's decisions and
   the issue”, accepting at once the recommendation of each of the four decisions under “Open
   decisions” as pushed in `75434292`: “I concur with all four of your recommendations in the
   decision document.” This entry records the first, 1A, which confirms the reading of his “multiple
   volumes” as “multiple books” under “Ben's request”, on which “The volume map” rests. Active.
4. **The MAM edition comes first, beginning with its first volume,** the Torah in the recommended
   arrangement, about 378 pages with its notes. Ben, in the message of entry 3, accepting 2A of the
   four: “I concur with all four of your recommendations in the decision document.” So Stage 5, step
   1, builds that volume before Stage 3 or Stage 4 starts. Active.
5. **Ben asks Avi Kadish to take part now, before Stage 1.** Ben, in the message of entry 3,
   accepting 3A of the four: “I concur with all four of your recommendations in the decision
   document.” He asks Avi whether Avi will provide the editions to KDP and IngramSpark himself, or
   authorize Ben in writing; how Avi wants the editions credited; whether he wants a say in how they
   present MAM and its notes; and whether anyone else holds rights in MAM or its introduction that
   he cannot speak for. Stage 1 starts only once Ben has asked. Avi's answer decides which channels
   the editions are built for, so Stages 3 and 5, which build them, wait for it, relayed by Ben.
   Superseded on 2026-12-13 by entry 7.
6. **The issue is filed as drafted.** Ben, in the message of entry 3, accepting 4A of the four: “I
   concur with all four of your recommendations in the decision document.” Filed on 2026-11-22 as
   [#376](https://github.com/bdenckla/MAM-basics/issues/376). Implemented.
7. **No stage waits on Avi Kadish, whom Ben tells about the editions.** Ben, 2026-12-13, at 13:35
   New York time, in session 243 of the commander's sequence, quoting that session's decision page,
   which restated entry 5: “"Stage 1 starts only once you have asked Avi Kadish to take part.": I see
   no reason to need ask Avi anything about this project. At a minimum it would be polite to *tell*
   him about it, ideally somewhat before completion, but certainly not gating any phase before
   actual publication/completion.” This supersedes entry 5. Telling Avi is Ben's own step, at a time
   of his choosing, and no stage waits on it. The platforms' rules on content that is free on the
   web still meet the editions at publication, Stage 7 (“Rights and the platforms' rules”, items 3
   and 4). Active.
8. **The Kindle device test stays within Stage 1.** Ben, 2026-12-13, at 13:44 New York time, in
   session 243 of the commander's sequence, answering the two decisions of that session's decision
   page: “1B  2A”, followed on a line of its own by “For the record I have a Kindle Voyage with
   firmware version 5.13.6”. His “1B” chose, of the page's Decision 1, to leave the Kindle device
   test within Stage 1 rather than run a small Kindle test of Taamey D at once, ahead of the rest
   of Stage 1 (1A), which the page recommended. Stage 1, step 3, item 4, says what the test covers,
   his Kindle Voyage among it. Active.
9. **The answer on Kindle's embedded fonts goes into this plan, with no comment on #376.** Ben, in
   the message of entry 8: his “2A” chose, of the same page's Decision 2, to revise this plan,
   rather than comment on the issue (2B), do both (2C) or neither (2D). Implemented on 2026-12-13
   in “Kindle”, items 3 to 6 and 9 and the list after them, Stage 1, step 3, item 4, “The
   appendices”, item 2, “Checkouts, programs and ownership”, item 6, and “Risks”, item 1; nothing
   was posted on #376.

## Open decisions

None. Ben answered on 2026-11-22 the four that this plan first listed here, as pushed in `75434292`,
and “Decisions ledger”, entries 3 to 6, records his answers. Each later stage asks its own decisions
on a decision page of its own (“Deferred decisions”).

## Checkouts, programs and ownership

1. **Source:** MAM-basics' `main`, at this plan's commit or a descendant of it. Before each stage
   the executor records `git rev-parse HEAD` and checks with
   `git merge-base --is-ancestor <this plan's commit> HEAD` that it descends from it.
2. **Development checkout:** a full MAM-basics clone in a forest that the executing agent owns,
   as the user-level instructions' “Clone forests and portable work” allots them, assigned by the
   commander if one is running. Before editing, the executor verifies it with
   `git rev-parse --show-toplevel`, `git rev-parse HEAD`, the branch and
   `git status --porcelain`, and records its absolute path and HEAD in the stage's commit
   message. Every command below runs from that clone's root. A linked worktree also works, with
   the `linked-worktrees` skill's rules and its home clone's interpreter.
3. **Interpreter:** the clone's own `.venv/Scripts/python.exe`.
4. **Skills and instructions:** `AGENTS.md`; `hebrew-prose` with its `references/mam-basics.md`,
   and `references/rendered-prose.md` for any rendered page, before prose about accentuation,
   the Decalogue's two cantillations or song form; `iterative-document-editing` before revising
   this plan; `github-issues` before any comment on this plan's issue; `mam-wikisource-refresh`
   only if a stage refreshes MAM's data.
5. **Integration:** the session that executes a stage owns its integration: it commits on `main`,
   naming its paths, fetches and merges `origin/main`, runs the checks the stage names, and pushes
   `main` normally. The checks follow `doc/review-trial.md` and `AGENTS.md`, “What this
   repository's products are, and which check a change owes”.
6. **Programs outside Python:** a current TeX Live, with LuaLaTeX, babel, polyglossia, luabidi,
   reledmac and pdfx; Node.js, with the Vivliostyle CLI and DAISY's Ace; Java, with EPUBCheck;
   Amazon's Kindle Previewer, which on Windows may also need Microsoft's Visual C++ 2013 runtime
   to handle embedded fonts (Stage 1, step 3, item 4); a PDF/X preflight tool, which Stage 1
   chooses; and, to load a test book onto an e-ink Kindle, calibre with its KFX Output plugin,
   which drives Kindle Previewer.
   Installing any of them changes Ben's machine, so each installation waits for his word; Stage 1
   names what it needs before it starts.

## What the plan rests on

The local facts below were read at commit `45a975f7`, and the English introduction's plan and mirror
at `e079f702`. The web research was done on 2026-11-22 by read-only sub-agents of the session that
wrote this plan, one question each, except where a section says otherwise, as “Kindle” and “Open
Siddur's mechanism” do; each claim names its source, and anything a sub-agent could not confirm is
marked so. Platform rules and prices change: Stage 7 re-reads every one of them before
acting on it.

### Sources in this repository

1. **MAM's text.** `MAM-parsed/plus/`, one JSON file for each of the 24 books, is the complete
   product (`MAM-parsed/README.md`). MAM-with-doc's generator, `py/main_mam_with_doc.py`, reads
   it through `mb_cmn/read_books_from_mam_parsed_plus.py` and renders it as render-element trees,
   whose render tags a per-consumer mapping turns into HTML
   (`py/py_misc/ren_html_from_ren_el_mapping.py`); a survey reports any tag that a mapping
   handles but no page uses (`py/main_mam_with_doc.py`, `_handle_survey_results`).
   MAM-simple is “a simple but incomplete extract”, and it gives each chanted word that MAM gives
   with and without a stress helper in the form without it, where MAM-with-doc shows the form
   with it (`MAM-simple/README.md`).
2. **The two cantillations.** In the two Decalogues, Exodus 20 and Deuteronomy 5, MAM has both
   the תחתון cantillation and the עליון one, which MAM-simple's JSON names the
   `cant-alef` and `cant-bet` strands, with `cant-combined`, a combined representation of the
   two; Genesis 35:22 has the same structure for its פשוטה and מדרשית
   cantillations (`gh-pages/MAM-simple/reading-mam-simple-json.html`, “Dual cantillation”).
3. **Mark order.** Every rendered sequence of MAM's text passes `uni_check.check`
   (`py/py_misc/uni_check.py`, called from `py/render_wt/render_wikitext_helpers.py`), which
   asserts MAM-normal order and that the text is not fragile: neither NFC nor HarfBuzz's mark
   reordering, which `py/mb_cmn/uni_norm_fragile.py` models for HarfBuzz 15.0.0, changes it in a
   way a reader could see. So a typesetter that shapes with HarfBuzz draws MAM's marks as Taamey
   D's shaping checks do: those checks shape 120,437 test cases with HarfBuzz, through vharfbuzz
   (`Taamey-D/README.md`, “Checking the font's shaping”; `DATA-LICENSES.md`, the
   `Taamey-D/qa-in/` row).
4. **The appendices' sources.** `in/mam-ws-special/` mirrors 36 pages byte for byte (`AGENTS.md`,
   “MAM special pages are mirrored with every Wikisource chapter download”):
   1. `decalogue.mediawiki`, the Decalogue page, whose four sections set the
      cantillations תחתון and עליון side by side: for Exodus, for Deuteronomy, Exodus against
      Deuteronomy, and in a pointed study edition;
   2. `decalogue-base.mediawiki`, which holds each Decalogue in each cantillation, in the
      Tiberian tradition and in the printed tradition, and the Reuben verse, Genesis 35:22;
   3. `decalogue-vowels.mediawiki`, the Decalogues' vowels, and `decalogue-en.mediawiki`, an
      English page about the Decalogue;
   4. for each of eight passages, a page of its accents (`*-taamim`), of its song form
      (`*-layout`) and of its further forms (`*-alternates`): the Song of the Sea (Exodus 15),
      Ha'azinu (Deuteronomy 32), the kings of Canaan (Joshua 12), the Song of Deborah (Judges 5),
      David's song (2 Samuel 22), the song of the times (Ecclesiastes 3), the ten sons of Haman
      (Esther 9) and Asaph's song (1 Chronicles 16); and those eight chapters' own pages.
5. **The Hebrew introduction.** `in/mam-ws-intro/` mirrors its 13 pages byte for byte; the tree is
   exempt from the MAM-normal rule, and the pages move when Avi Kadish edits them, unannounced
   (`in/mam-ws-intro/README.md`). Its table of contents, `root.mediawiki`, lists a summary, five
   chapters and the appendices; the keys to the Aleppo Codex and to the Leningrad Codex, the
   Westminster typing page and the two technical guides are subpages outside that list. The open
   discrepancies between it and MAM's documentation notes are tracked in #346
   (`doc/intro-doc-audit/README.md`).
6. **The English introduction.** The [web edition plan](PLAN-english-intro.md) and the evaluation
   of the English Wikisource draft, `doc/intro-en-evaluation-2026-11-22.md`, were pushed on
   2026-11-22 in `f317c7a6`, by the session “English Introduction to MAM: mirror, review and plan”.
   English Wikisource holds a partial draft, never reviewed: seven subpages of `User:Dovi/Miqra according
   to the Masorah/Introduction`, in the user space of Avi Kadish's account, of roughly 17,000
   words in all, navigation and the data-sheet guide included (that plan's table, “The English
   on English Wikisource”), beside the 102,242 words of the Hebrew prose pages that “MAM's size
   in print” counts. The note to the reader on the root page,
   signed by Mitchell Powell, calls it a student's partial draft and releases it under CC BY-SA.
   Chapter 1 has only its title, chapter 2 two of its sections, chapter 3 and the appendices
   parts of their text, and chapters 4 and 5 no page at all; the evaluation records 242
   shortfalls (its summary table, “All”). About 6,400 more words of English are only in five
   pages under `gh-pages/`, one of them AI-generated and not yet reviewed by a human (that plan,
   “The English held only in gh-pages”). That plan's Phase 1 mirrored the English pages byte for
   byte in `in/mam-ws-intro-en/`, under the slugs of the Hebrew pages they translate, on
   2026-11-22 in `d3f52187`; `py/main_download.py fr-ws-intro-en` refreshes the mirror
   (`in/mam-ws-intro-en/README.md`). With the hosting decision of 2026-12-10, the mirror is a
   reference and a source of sample text for the toolchain trial. The print and Kindle editions
   of the English introduction await the complete, reviewed offsite translation.
7. **The font.** Taamey D 1.24, pinned in `in/font-support/taamey-d-1.24/` and loaded by the site
   from `gh-pages/woff2/Taamey_D.woff2`, is under the GNU GPL version 2 with a font-embedding
   exception: embedding the font, or unaltered portions of it, in a document does not by itself
   bring the document under the GPL (`in/font-support/taamey-d-1.24/FONT-NOTICE.txt`). Its
   copyright is Ben's (2021), its Hebrew glyphs' Yoram Gnat's (2009 to 2010), and its Latin
   glyphs' (URW)++'s (1999). Its build is hand-run and needs FontForge (`Taamey-D/README.md`).
8. **MAM's license.** MAM is under CC BY-SA 4.0, as “prepared by Seth (Avi) Kadish” with
   technical assistance from Erel Segal-Halevi and Benjamin Denckla; attribution in Hebrew is to
   Hebrew Wikisource by its Hebrew name with a link to the Hebrew page, and in every other
   language to “Hebrew Wikisource” with a link to an English Wikisource page
   (`DATA-LICENSES.md`, “The MAM statement, repeated verbatim”). `DATA-LICENSES.md` gives the
   introduction and the special pages the same terms.
9. **Python packages already installed.** `requirements.txt` lists Playwright, which drives
   Chromium, uharfbuzz, vharfbuzz, fontTools and lxml; `constraints.txt` pins mwparserfromhell
   0.7.2, a wikitext parser, as a dependency.

### MAM's size in print, with its documentation notes

Ben, 2026-11-22, during the planning: “Regarding page estimates, make page estimates assuming
MAM's doc-notes will be included. This will make most books of the Torah (and other
Aleppo-missing sections) much longer than without doc-notes”. So every estimate below includes
the notes, and the text alone is given only beside them.

**How it was measured,** on 2026-11-22, as a dated observation for planning rather than a
maintained measurement: Stage 1 measures real pages, and Stage 2's generator reports them for
every volume thereafter.

1. **The text** was measured by a read-only sub-agent at commit `45a975f7`, from
   `MAM-simple/json-vtrad-mam/`, with ketiv and qere both counted, as MAM-with-doc prints them,
   and the combined cantillation in the three passages that have two; a recount from
   `MAM-parsed/plus/` matched its letters and atoms in all 39 books. The whole text has 929
   chapters, 23,202 verses, 306,525 atoms, 263,941 chanted words, 1,201,806 letters and 2,838,309
   characters, of which 1,046,086 are points and 251,134 accents.
2. **The notes** were measured by the planning session from MAM-with-doc's rendered pages, as a
   reader of that edition sees them: each verse row's note cell, with its lemma and its parts,
   and each book's big-doc page. They come to 406,468 characters, 14 percent of the text's
   characters across the whole, but 26 percent in Genesis, 35 in Deuteronomy, 42 in Daniel, and
   from 31 to 71 in the Five Megillot, and from 3 to 9 percent in Joshua through Ezekiel.
3. **Two page models**, both with a 0.875-inch inside margin, KDP's minimum for 701 to 828
   pages, and a title page for each book:
   1. **Model (a):** 6 × 9 inches, one column, Taamey D at 13 points on 20: about 1,210 letters a
      page in prose, and about 680 in Psalms, Proverbs and Job, set two stichs to a line. Notes at
      9 points, 80 characters a line and 42 lines a page.
   2. **Model (b):** 7 × 10 inches, two columns, at 11 points on 16.5: about 2,270 letters a
      page in prose, and about 980 in those three books, a stich to a column's line. Notes at 8.5
      points, 50 characters a column's line and 104 column lines a page.
   3. **Two note layouts:** each lemma and each part beginning a new line, as MAM-with-doc sets
      them, which gives the estimate below; or the parts run on as an apparatus, which gives the
      smaller figure in parentheses.
   4. A setting as loose as Koren's one-volume Hebrew Tanakh, listed at 1,387 pages, about 865
      letters a page, takes about 1.24 times model (a)'s text pages; that listing comes from
      booksellers' pages whose sizes disagree, and nobody checked it against a specification.
4. **Pages with the notes:**

   | Part | Model (a) | Model (a), text alone | Model (b) |
   |---|---|---|---|
   | Torah | 378 (318) | 259 | 198 |
   | Former Prophets | 258 (243) | 231 | 138 |
   | Latter Prophets | 282 (262) | 249 | 155 |
   | Psalms, Proverbs and Job | 256 (227) | 206 | 166 |
   | The Five Megillot | 61 (49) | 38 | 34 |
   | Daniel to Chronicles | 180 (158) | 140 | 95 |
   | The whole Tanakh | 1,414 (1,258) | 1,122 | 785 |

5. **The notes lengthen the books unevenly**, as Ben foresaw: in model (a), Genesis from 64 pages
   to 100, Exodus from 54 to 75, Deuteronomy from 48 to 78, Daniel from 21 to 39 and the Megillot
   from 38 to 61, while Joshua through Ezekiel grow by 7 to 19 percent.
6. **No book comes near a page limit.** The largest, Psalms, is about 157 pages in model (a)
   with its notes; Jeremiah, the largest prose book, about 80. So a page limit bounds only a
   volume that holds several books, and a split of one book across volumes, Ben's one-to-many,
   is a choice of volume size rather than a necessity.
7. **The appendices:** the Decalogue page with its transcluded text about 24 pages in model (a)
   and 11 in (b), since it shows each cantillation twice; the Decalogue's base page, which holds
   each once, about 8 and 4; the eight songs in song form about 24 and 9; their further forms
   about 34 and 16 (the text sub-agent's measurement).
8. **The Hebrew introduction:** its root page, summary, five chapters and appendices hold 102,242
   words, about 258 pages at 6 × 9 inches, in 11-point text with 9-point footnotes, or 134 at
   7 × 10. The two codex keys would add about 47 or 19 pages, and the Westminster typing page
   and the technical guides about 102 or 43, mostly tables.

### How printed Bibles divide into volumes

`UPenn` below is the University of Pennsylvania's catalog, a record at
`https://find.library.upenn.edu/catalog/<id>`, the one library catalog that allowed the
sub-agent in; the National Library of Israel's and others' refused automated access.

1. **Da'at Miqra,** Mossad HaRav Kook's commentary series, has 30 volumes of about 25 cm for 20
   titles, its first volumes, Joshua and Job, from 1970 and its last from 2003. The publisher's
   set page and its listing of the volumes sold singly give 30, as Hebrew Wikipedia does
   (https://mosadharavkook.com/tag/%d7%93%d7%a2%d7%aa-%d7%9e%d7%a7%d7%a8%d7%90/ and its
   `/page/2/`; https://he.wikipedia.org/wiki/%D7%93%D7%A2%D7%AA_%D7%9E%D7%A7%D7%A8%D7%90):

   | Title | Volumes | Division |
   |---|---|---|
   | Genesis | 3 | 1–17, 18–36, 37–50, at the parashot Vayera and Vayeshev |
   | Exodus | 2 | 1–20, 21–40, at Mishpatim |
   | Leviticus | 2 | 1–15, 16–27, the second inferred from the first's title |
   | Numbers, Deuteronomy, Joshua, Judges | 1 each | |
   | Samuel | 2 | 1 Samuel, 2 Samuel |
   | Kings | 2 | 1 Kings 1:1–22:40, then 1 Kings 22:41 to the end of 2 Kings |
   | Isaiah | 2 | division not found |
   | Jeremiah, Ezekiel | 1 each | |
   | The Twelve | 2 | Hosea to Micah, Nahum to Malachi, inferred from the volumes' authors |
   | Psalms | 2 | 1–72, 73–150 |
   | Proverbs, Job | 1 each | |
   | The Five Megillot | 1 | all five |
   | Daniel, Ezra–Nehemiah | 1 each | |
   | Chronicles | 2 | 1 Chronicles, 2 Chronicles |

   The volumes run to hundreds of pages each, commentary included: Genesis's three are 728, 680 and
   576 pages on the publisher's product pages, and the extents in UPenn's records are of the same
   order. So Ben's many-to-one is the Megillot's volume, and his one-to-many is every title in two
   or three volumes; Kings shows that a break may follow the page count rather than the book's own
   division.
2. **Miqra'ot Gedolot HaKeter** (Bar-Ilan University, 1992 to 2019) gives the 24 books in 21
   volumes: Genesis at Toledot (25:19), Exodus at Mishpatim, and Psalms at 73 are split, while
   Joshua with Judges, Daniel with Ezra–Nehemiah, and the Megillot each share a volume (UPenn
   9924616153503681; Hebrew Wikipedia's article on it).
3. **Text-only editions:** Breuer's for Mossad HaRav Kook (1977 to 1982) in three volumes, Torah,
   Nevi'im and Ketuvim, of 25 cm (UPenn 9916431383503681); the Jerusalem Crown (2000) in one, of
   874 and 33 pages at 23 cm (UPenn 9930785903503681); Koren's in one, in several sizes, its
   personal size 1,312 pages (a retailer's listing,
   https://www.judaicaplace.com/koren-tanach-1-volume-medium-size-hardcover/9789653010512/), with
   a limited edition of 1963 in three; the JPS Hebrew-English Tanakh (1999) in one of 2,040
   pages at 6 × 9 inches (https://jps.org/resources/tanakh-customer-guide/).
4. **The order of the books.** Printed editions put Ketuvim in the order Psalms, Proverbs, Job,
   the Megillot, Daniel, Ezra–Nehemiah and Chronicles; the Tiberian codices put Chronicles first.
   MAM's introduction commits MAM to the printed order (`in/mam-ws-intro/ch2.mediawiki`, its
   sections on the order of the books and on how this edition presents it), and the volumes keep
   it.
5. **What it means for MAM.** Da'at Miqra's division would give MAM, with its notes, 30 volumes of
   about 23 to 82 pages in model (a), 47 on average, Leviticus 16–27 under KDP's 24-page minimum;
   Genesis's three would be about 30, 42 and 28 pages. Its volumes are thick because of the
   commentary, and Miqra'ot Gedolot HaKeter's 21 would be little thicker. So the edition can take
   their principle, volumes that break where readers expect and that need not match the books,
   without taking their division.

### Print on demand

A Hebrew book opens from what an English reader calls its back, with the spine on the right of
the front cover. KDP's help pages show no update dates; the other services' dates are given
where they show one. Abbreviations: `KDP` for https://kdp.amazon.com/en_US/help/topic/, `IS` for
https://help.ingramspark.com/hc/en-us/articles/, `LU` for
https://help.lulu.com/en/support/solutions/articles/.

1. **KDP** binds a Hebrew paperback right to left: choosing Hebrew as the book's language does it,
   and a file whose reading direction does not match is rejected. The interior PDF runs in
   reading order from page 1. A Hebrew hardcover can only be bound left to right, and KDP's
   Expanded Distribution, its route to other stores, excludes Hebrew paperbacks and every
   hardcover, so a Hebrew KDP paperback sells on Amazon only (KDP GML3FXP998V8WS4U, G201953020,
   GQTT4W3T5AYK7L45). KDP's language list shows Hebrew with no restriction, which conflicts with
   its Hebrew page (KDP G200673300).
2. **IngramSpark** binds right to left, in paperback and in case-laminate, cloth and jacketed
   hardcovers, through a “Right-to-Left Content” option chosen when the title is set up, which
   only its support can remove; the interior PDF then runs in reverse page order, and it has
   right-to-left cover templates for each binding (its File Creation Guide, pages 15 and 28 to
   33, https://www.ingramspark.com/hubfs/downloads/file-creation-guide.pdf, modified
   2026-08-24; IS 40815017557261, updated 2026-11-18). Its network reaches more than 45,000
   retailers and libraries, and for a Hebrew title it advises giving the English title first in
   the metadata (IS 5341507452173;
   https://www.ingramspark.com/blog/global-discoverability-guidance). The spine stamping of its
   cloth hardcovers takes English letters only.
3. **Lulu** has no right-to-left setting: the PDF runs in reverse page order, the cover puts the
   front panel on the left, and Lulu's store preview then shows the back cover (LU 64000255590,
   modified 2026-06-08). Its retail distribution needs metadata in Latin letters (“Rights and the
   platforms' rules”, item 3).
4. **Others.** Barnes & Noble Press has refused public-domain works since 2026-04-22, sells only on
   its own site and app, and does not document right-to-left binding; BookBaby advertises
   right-to-left Hebrew printing, unconfirmed because its page refused the sub-agent's fetch;
   Blurb stops at 480 pages; Bookpod, in Jerusalem, is starting automated print on demand and
   publishes no specifications (https://www.ynetnews.com/business/article/rk6ti6rhfx, October
   2026).
5. **Page limits**, minimum to maximum pages, as each service's pages give them:

   | Service and binding | Trims (inches) | White paper | Cream paper | Other paper |
   |---|---|---|---|---|
   | KDP paperback | 5 × 8 to 8 × 10, including 6 × 9 and 7 × 10 | 24–828 | 24–776 | groundwood 24–812 |
   | KDP paperback | 8.5 × 11 | 24–590 | 24–550 | groundwood 24–578 |
   | KDP case-laminate hardcover, left to right only | 5.5 × 8.5 to 8.25 × 11 | 75–550 | 75–550 | — |
   | IngramSpark paperback | 4 × 6 to 8.5 × 11 | 18–1,200 | 18–1,050 | groundwood 18–900 |
   | IngramSpark case laminate | 5 × 8 to 8.5 × 11 | 18–1,200 | 18–1,050 | groundwood 18–840 |
   | IngramSpark cloth or jacketed hardcover | 5 × 8 to 6.14 × 9.21 | 18–1,200 | 18–1,050 | 18–840 |
   | Lulu paperback, casewrap or linen | 6 × 9 and others | 32–800 | 32–800 | — |

   None offers the thin paper Bibles are printed on; the thinnest is IngramSpark's 50-pound
   white.
6. **Interior files.** KDP recommends PDF/X-1a, with every font embedded, images at 300 dpi or
   more, and a 0.125-inch bleed; its inside margin is at least 0.75 inch for 501 to 700 pages and
   0.875 inch for 701 to 828, and its outside margin at least 0.25 inch (KDP G202145060,
   G201834240). IngramSpark takes PDF/X-1a:2001 or PDF/X-3:2002, fonts embedded, with bleed on
   every edge but the binding (its guide, pages 8 and 9). Lulu asks for an inside margin of 1.125
   inches for 400 to 600 pages and 1.25 above (its Book Creation Guide, dated 2025-12-11,
   https://assets.lulu.com/media/guides/en/lulu-book-creation-guide.pdf).
7. **Costs** for a 6 × 9 black-and-white book, before any discount:
   1. KDP paperback, $1.00 plus $0.012 a page: $8.20 at 600 pages, $10.60 at 800. KDP pays 60%
      of a list price of $9.99 or more, less the printing cost (KDP G201834340, GHT976ZKSKUXBB6H).
   2. IngramSpark, on its rate card effective 2026-02-01
      (https://www.ingramspark.com/hubfs/Rate%20Card_IngramSpark_2026.pdf): paperback $1.33 plus
      $0.0146 a page, $10.09 at 600 pages and $13.01 at 800; case laminate $5.31 plus $0.0132 a
      page, $13.23 and $15.87; jacketed $7.76 plus $0.0147 a page, $16.58 and $19.52. Set-up and
      revisions are free; each sale pays a distribution fee of 1.875% of the list price, and the
      publisher receives the list price less the wholesale discount, 53 to 55% for the trade or a
      short 40%, less the printing cost (IS 41657495062029, updated 2026-11-20).
8. **Series.** KDP's series pages take paperbacks and hardcovers, with no boxed set in print (KDP
   G201757800); IngramSpark's titles have series name and number fields.
9. **So:** model (a)'s five volumes, at about 240 to 380 pages each with their notes, cost roughly
   $3.90 to $5.50 to print as KDP paperbacks, or $4.85 to $6.85 as IngramSpark paperbacks; every
   volume of every candidate arrangement is under every service's limit; a right-to-left hardcover
   exists only at IngramSpark; and the build must write each interior twice, in reading order for
   KDP and in reverse page order for IngramSpark and Lulu.

### Kindle

`KPG` below is Amazon's Kindle Publishing Guidelines, version 2026.3
(https://kindlegen.s3.amazonaws.com/AmazonKindlePublishingGuidelines.pdf); `Previewer guide` is
Amazon's Kindle Previewer User Guide, published for Previewer 4.0.6 and dated 2026-12-04
(https://driz46fl8b4jf.cloudfront.net/UserGuideKPR4_EN.pdf); and `KDP` followed by an id is a KDP
help page, as under “Print on demand”. Items 3 to 6 and 9, and the list after them of what Amazon's
documentation leaves silent or out of date, were revised on 2026-12-13 from the research of session
243 of the commander's sequence, which read those two guides, KDP's help pages, three MobileRead
threads and HarfBuzz's README that day, each site's robots.txt first; the session that made the
revision checked the guides' claims against their text and read three of the KDP pages again.

1. **KDP accepts Hebrew eBooks,** and lists Hebrew for paperbacks and hardcovers too; upload of
   a PDF is limited to nine Western European languages, Hebrew not among them
   (https://kdp.amazon.com/en_US/help/topic/G200673300). Its Hebrew page asks for a `.doc`,
   `.docx` or EPUB manuscript, rejects a file whose reading direction differs from the one chosen
   when the title was set up, and says that Kindle for Web, the reader in a browser, has no
   right-to-left support, and that X-Ray, Word Wise and page numbers are unavailable
   (https://kdp.amazon.com/en_US/help/topic/GML3FXP998V8WS4U).
2. **The support is new.** In June 2023 KDP told an author that Kindle readers could not handle
   Hebrew characters (https://corp.unicode.org/pipermail/unicode/2023-June/010560.html); the
   changelog of calibre's KFX Output plugin says on 2025-10-12 that Amazon supports Hebrew from
   Kindle Previewer 3.98.0 (https://www.mobileread.com/forums/showthread.php?t=272407); an
   Israeli publisher announced Hebrew KDP eBooks on 2025-12-21
   (https://alefbooks.co.il/news/digital-books-in-hebrew-amazon/). No announcement by Amazon was
   found.
3. **The route is EPUB 3, then Kindle Previewer, then upload.** Kindle Create's list of eBook
   languages omits Hebrew (KPG, section 2.1.1), and Kindle Previewer opens a `.docx` only for
   English (https://kdp.amazon.com/en_US/help/topic/G202131170). Previewer 4 opens EPUB, KPF,
   DOC, DOCX, HTML, XHTML and OPF files, and no longer MOBI, AZW or PRC (Previewer guide, section
   1.6.1 and its revision history). The KPF file it writes may be sent to Amazon for publishing
   (section 1.6.2), but KDP's Hebrew page names only DOC, DOCX and EPUB (item 1), so for Hebrew the
   upload is the EPUB, the format in which the publisher writes the font's `@font-face` rule
   itself. Any error or warning that Previewer reports blocks publication (KPG, section 2.2.1).
   Previewer only simulates a tablet, a phone and an e-reader, and the KPF file it writes cannot be
   loaded onto a device (Previewer guide, section 1.6.2). The guide lists Hebrew among Previewer's
   languages (section 1.5), a change that its revision history records, undated, under revision
   4.1.
4. **Right to left, and what Amazon delivers.** The package document must give a page direction
   other than left to right (KPG, section 11.1). Enhanced Typesetting supports `dir="rtl"` (KPG,
   section 18.1), and Hebrew is among its languages in KPG version 2026.3, whose revision history
   says that this version updated the list (section 17.5). Amazon converts the upload and sends
   each reader one of two formats. A book with Enhanced Typesetting, whose files the community
   calls KFX, a name that Amazon's guides do not use, reaches Kindle e-readers from the sixth
   generation, Fire tablets from the third, and the iOS, Android, PC and Mac apps; a customer with
   an older device receives a KF8 version, the format of an AZW3 file (section 17.6). For Arabic
   and the Indian languages Enhanced Typesetting is the only route, since Previewer exports no MOBI
   for them (Previewer guide, section 1.6.2); the guide says nothing of Hebrew, and no Amazon page
   says whether a Hebrew title reaches a device that takes only KF8. The changelog of calibre's KFX
   Output plugin, in its entry for version 2.18.0 of 2025-10-12, says that e-ink Kindles need
   firmware 5.18.5 or later to handle Amazon's Hebrew and Persian books properly
   (https://www.mobileread.com/forums/showthread.php?t=272407); session 243 read that entry only
   through a summary of the post, whose full text was too long for its fetch tool.
5. **Nothing shows that Kindle positions Hebrew marks from an embedded font.**
   1. **Which fonts.** Kindle supports embedded OpenType (OTF) and TrueType (TTF) fonts, advises
      against Type 1, and shows a reflowable book that uses Type 1 in Kindle's own fonts by default
      (KPG, section 11.3.8); `@font-face` is supported (section 19.2). No Amazon document mentions
      WOFF or WOFF2, though EPUB 3.3 makes WOFF2 a core media type (“Typesetting toolchains”, item
      7), so a Kindle EPUB embeds `Taamey-D/font-m-TaD/Taamey_D.ttf`, of 55,704 bytes, rather than
      the site's `gh-pages/woff2/Taamey_D.woff2`, of 22,484, and sets it on the book's `body`.
   2. **Whether the reader keeps it.** On devices and apps that take KF8 the reader can turn the
      publisher's fonts on or off, and Amazon recommends its own fonts unless an embedded font is
      needed to convey the publisher's intent (KPG, section 11.3.8). A book's main font is set on
      `body`; a font forced onto body text in other ways may leave customers unable to change their
      font; the upload moves the `font-family` used in most of the content onto `body`; and where
      unclosed tags cause an override conflict, Amazon removes the book's font files (sections
      11.3.2 and 11.3.9). On MobileRead in 2022 one user wrote that the reader must choose
      Publisher Font, which is not the default on the Paperwhite, Voyage and Oasis, and another
      found that a KFX file showed its embedded Hebrew fonts whatever the setting
      (https://www.mobileread.com/forums/showthread.php?t=344645, posts 2 and 4). With the
      publisher's font off, Kindle draws Hebrew in a font of its own, which Amazon does not name; a
      user in the same thread wrote that e-ink Kindles that support right-to-left books ship Hebrew
      fonts, with Code2000 as the fallback. What current firmware ships is undocumented.
   3. **Licensing, size and obfuscation.** The publisher secures the font's rights (KPG, section
      11.3.8), and Taamey D's font-embedding exception allows embedding (“Sources in this
      repository”, item 7; “Risks”, item 6). Amazon's guide sets no limit on a font's size. An
      EPUB may be up to 650 MB, with each HTML file in it under 30 MB and fewer than 300 of them
      (KPG), and at US$0.15 a megabyte (item 7) the TTF adds less than a cent to a sale's delivery
      cost. The guide is silent on obfuscation. The KFX Output plugin repairs obfuscated fonts
      because they stop Previewer from converting a book
      (https://www.mobileread.com/forums/showpost.php?p=3287738, “Dealing with Conversion
      Errors”), so the EPUB embeds the font unobfuscated (“Typesetting toolchains”, item 7).
   4. **What Amazon says of shaping: nothing.** No Amazon document mentions OpenType features,
      GSUB, GPOS, mark positioning or complex-script shaping. Enhanced Typesetting advertises
      kerning and ligatures (KPG, section 17.1), which a renderer takes from a font's own tables,
      without saying whose font. KDP's Arabic page lists misplaced tashkeel, Arabic's vowel marks,
      among the typing errors to check for, without saying what causes them (KDP
      GUQT4C8J6RR6V8TY). HarfBuzz's README lists Amazon Kindle among the products that use it
      (https://github.com/harfbuzz/harfbuzz/blob/ae8e111455a430fc51e6abe1555435192ff5db7d/README.md,
      at its commit of 2026-12-13), without saying which renderer, which version, or whether
      embedded fonts pass through it.
   5. **The only evidence: two MobileRead reports, both from before Amazon supported Hebrew.** In
      2019, on a Kindle Touch, an Urdu book with a TTF embedded in an AZW3 file showed its letters
      unjoined, while Kindle's own fonts joined them, and converting the book to KFX joined them
      (https://www.mobileread.com/forums/showthread.php?t=320330). In January 2022 a Hebrew book
      embedding David Libre in an AZW3 file showed its points shifted off their letters with
      Publisher Font chosen, while the same font installed in the device's font folder placed them
      correctly (https://www.mobileread.com/forums/showthread.php?p=4192270, in thread 344645); a
      second user reproduced it, blamed the AZW3 format, and found the embedded fonts shown in a
      KFX version, without saying where its points stood. So the KF8 renderer seems to skip an
      embedded font's OpenType tables, for joining and for marks alike, while applying an installed
      font's, and the KFX renderer applied an embedded font's joining. Nothing found tests Hebrew
      points, let alone accents, in a KFX file, or anything at all since Amazon's Hebrew support
      began. A project that builds Kindle books from Sefaria's texts loads its fonts onto the device
      rather than embedding them (https://kindleseforim.paritcher.com/), and no Koren, Sefaria or
      ArtScroll Kindle edition was found.
   6. **For MAM in particular,** Kindle's HarfBuzz version is unknown: one older than 5.0.0 lacks
      the Hebrew rule of “Typesetting toolchains”, item 1, while MAM's text is checked against
      HarfBuzz 15.0.0's sort of its marks (item 2 there). A device test shows any difference.
6. **No fixed-layout way round it.**
   1. **Print Replica** keeps a print layout, but it is closed to Hebrew, since Kindle Create, which
      makes it, omits Hebrew (KPG, section 2.1.1) and KDP takes a PDF only in nine Western European
      languages (KDP G200634390), and it does not run on e-ink Kindles (KDP G200634390,
      GMUKXSTBCN6F2TGM; KPG, section 3, its table of formats).
   2. **A fixed-layout book without pop-ups** reaches e-ink Kindles, Fire tablets and the iOS and
      Android apps, but gives its reader no font settings, offers no text selection on e-ink
      Kindles, and is meant only for type large enough to read on every device without
      magnification (KPG, section 3, its table of formats, and section 14). A fixed-layout book
      must package its fonts with `@font-face`, and its reader cannot change them (KPG, section
      12.3.2). That would end the reader's switch of item 5, but not the question of mark
      positioning, since the packaged font meets the same unproven shaping. No KDP page says
      whether KDP takes a fixed-layout Hebrew book.
   3. **Text drawn as images** reaches e-ink Kindles too, but cannot be searched, makes large files
      (item 7), and goes against KDP's Arabic page, which asks for an eBook of reflowable text
      rather than scanned pages, whose text a reader cannot resize (KDP GUQT4C8J6RR6V8TY); KDP's
      Hebrew page is silent on it.
7. **File size and royalty.** The 70% royalty deducts US$0.15 a megabyte delivered on Amazon.com,
   and since 2026-07-07 needs a list price between $2.99 and $12.99
   (https://kdp.amazon.com/en_US/help/topic/G200634500, updated 2026-04-21;
   https://kdp.amazon.com/en_US/help/topic/G200634560). A reflowable volume of a few megabytes
   costs cents to deliver; a volume of page images would cost more per sale than its price.
8. **Other stores.** Apple Books supports right-to-left page progression and embedded fonts but
   lists Hebrew among the languages it does not fully support, without saying what is missing
   (https://help.apple.com/itc/applebooksstoreformatting/en.lproj/static.html); Google Play
   Books accepts every language and supports embedded fonts in EPUB 3, though features vary by
   platform (https://support.google.com/books/partner/answer/3316879); whether Kobo takes Hebrew
   was not confirmed.
9. **So:** one EPUB 3, with `lang="he"`, `dir="rtl"`, a right-to-left page progression and Taamey D
   embedded as its TTF, unobfuscated and set on the book's `body`, is the master of every eBook
   edition; and the Kindle edition of anything with cantillation waits until a test book of the
   hardest mark combinations reads correctly on real devices: an e-ink Kindle at firmware 5.18.5
   or later, a Fire tablet, the iOS and Android apps and the desktop app, each with the
   publisher's font turned on and off. Kindle Previewer alone proves nothing about rendering. Even
   then a Kindle edition cannot depend on Taamey D, since its reader can turn the font off, so the
   test also reads the text in Kindle's own Hebrew font, and the edition may need a note asking
   its reader to choose Publisher Font.

Where Amazon's documentation is silent or out of date, as session 243 found it on 2026-12-13:

1. **Silent:** WOFF and WOFF2; font obfuscation; any limit on a font file's size, and subsetting;
   OpenType shaping and mark positioning, and which renderer uses HarfBuzz; which Hebrew fonts
   Kindle ships, and which it uses when the publisher's font is off; whether a Hebrew title reaches
   a device that takes only KF8, and which firmware Hebrew needs; whether KDP takes Previewer's
   KPF file for a Hebrew title.
2. **Out of date or inconsistent:** KDP's HTML copy of KPG's appendix on Enhanced Typesetting and
   Page Flip (KDP GNY87A6WM6EK6YEE) omits Hebrew and Persian from Enhanced Typesetting's languages,
   which KPG version 2026.3 lists, and KDP's other page on Enhanced Typesetting (KDP G202087570)
   lists Hebrew but omits Arabic; the Previewer guide's list of languages (section 1.5) omits
   Arabic and Hindi, while its section 1.6.2 discusses exporting Arabic books; KPG, section 17.6,
   gives app versions for iOS 7 to 9 and for Android Jelly Bean to Marshmallow; KPG, section
   11.3.2, sends its reader to section 15 for Enhanced Typesetting, which is section 17; and no KDP
   help page shows when it was last updated.

### Typesetting toolchains

HarfBuzz's sources are cited at commit `276cf4a7` of https://github.com/harfbuzz/harfbuzz.

1. **HarfBuzz shapes nearly every path, and it sets the marks' order.** Before a font's lookups
   run, it sorts each run of marks, stably, by its own modified combining classes, so that
   canonically equivalent strings render alike (`src/hb-ot-shape-normalize.cc`, lines 36 to 75
   and 375 to 405). For Hebrew it permutes classes 10 to 26 into the order that the SBL Hebrew
   font's manual recommends, beginning shin dot, sin dot, dagesh, rafe and holam, and leaves the
   accents their classes, so that every accent follows every point (`src/hb-unicode.hh`, lines
   320 to 349). Its Hebrew shaper then swaps one pair: after a patah or qamats, a sheva or hiriq
   followed by U+05BD or an accent of class 220 (`src/hb-ot-shaper-hebrew.cc`, lines 165 to
   190), a rule that came from harfbuzz/harfbuzz#2947
   (https://github.com/harfbuzz/harfbuzz/issues/2947) and was first released in HarfBuzz 5.0.0
   (https://github.com/harfbuzz/harfbuzz/releases/tag/5.0.0). A combining
   grapheme joiner, of class 0, stops the sort, and Taamey D deletes it (`Taamey-D/README.md`,
   “Taamey D support scope”).
2. **So MAM's stored order reaches the font only across a joiner,** and any HarfBuzz path draws
   MAM-normal text as it draws the text's NFC form. This repository's fragility check models that
   reordering for HarfBuzz 15.0.0 (“Sources in this repository”, item 3), and Taamey D's shaping
   checks shape with HarfBuzz 15.0.0, which uharfbuzz 0.57.0 bundles in this environment (read on
   2026-11-22). A typesetter therefore draws MAM as those checks do when its HarfBuzz behaves as
   15.0.0's does; Stage 1 records each engine's version.
3. **Which engines use it.** Chromium's Blink shapes with HarfBuzz
   (https://chromium.googlesource.com/chromium/src/+/HEAD/third_party/blink/renderer/platform/fonts/README.md),
   Pango has since 2019, and so WeasyPrint
   (https://blogs.gnome.org/mclasen/2019/07/27/more-text-rendering-updates/), XeTeX has since 2013,
   with ICU's character properties
   (https://khaledhosny.github.io/2013/03/15/xetex-ported-to-harfbuzz-and-more.html), and so does
   SILE. Prince shapes with its own Allsorts, which copies HarfBuzz's Hebrew order but not the 5.0.0
   rule (https://github.com/yeslogic/allsorts). LuaLaTeX's node mode normalizes to NFC before
   shaping and is reported to mishandle letters with several marks
   (https://github.com/olsak/OpTeX/discussions/158, 2024-08-09); its HarfBuzz mode has been babel's
   default for Hebrew since babel 24.14
   (https://latex3.github.io/babel/news/whats-new-in-babel-24.14.html).
4. **Unicode 18's two new points,** HEBREW POINT SHEVA NA MUDGASH (U+05C8) and HEBREW POINT DAGESH
   HAZAQ MUDGASH (U+05C9), are known to HarfBuzz from 14.5.0, of 2026-09-20, and to ICU from 79.1,
   of 2026-10-22; TeX Live's sources still pin ICU 78.2, so XeTeX treats both as unassigned
   (https://github.com/TeX-Live/texlive-source/blob/e73d75f8e070869316e6a148cfda73ab05abcaf3/libs/README).
   MAM's data holds neither today: the planning session counted none in `MAM-simple/`,
   `MAM-parsed/plus/`, `in/mam-ws-intro/` or `Taamey-D/qa-in/` on 2026-11-22. But MAM-normal order
   provides for U+05C9 (`AGENTS.md`, “Hebrew marks go in MAM-normal order, not Unicode-normal
   order”), so the engine chosen must know both points before MAM uses them.
5. **The candidates**, with versions as of 2026-11-22:

   | Toolchain | Shaping | Right to left | PDF/X | EPUB | Cost and license |
   |---|---|---|---|---|---|
   | LuaLaTeX with babel 26.16, HarfBuzz mode | HarfBuzz | mature | X-1a, X-3, X-4 through pdfx | no | free |
   | LuaLaTeX with polyglossia, luabidi and reledmac, as Open Siddur's processor writes it | HarfBuzz on the Hebrew family | in use for MAM's text | none written; pdfx could add it | no | free; the processor's code LGPL-3.0-or-later |
   | XeLaTeX with polyglossia and bidi | HarfBuzz, ICU's properties | mature, frozen | through pdfx | no | free |
   | ConTeXt LMTX | its own | capable, thinly documented for Hebrew | its own | not checked | free |
   | WeasyPrint 70.0 | Pango, then HarfBuzz | documented as unsupported | X-1a to X-5g | no | BSD |
   | Prince 16 | Allsorts | supported, limits unchecked | X-1a, X-3, X-4 | no | $495 for the desktop licence |
   | Vivliostyle CLI 11.5.0 | Chromium, then HarfBuzz | Chromium's | X-1a only through a deprecated step | yes | AGPL-3.0 |
   | AH Formatter V7.5 | unknown | Hebrew listed | X-1a, X-3, X-4 | no | $1,250, then $250 a year |
   | The project's own XHTML, checked by EPUBCheck 5.4.0 and Ace 1.4.6 | the reading system's | spine `rtl`, `dir`, `lang` | — | yes | free |

6. **Print.** LuaLaTeX with babel in HarfBuzz mode is the most mature right-to-left path: babel
   26.16 sets columns right to left, has a footnote layout for bidirectional documents, and counts
   in Hebrew letters (https://ctan.math.illinois.edu/macros/latex/required/babel/base/babel.pdf).
   PDF/X comes from the pdfx package, three of whose four maintainers CTAN marks inactive
   (https://ctan.org/pkg/pdfx); LaTeX's own `\DocumentMetadata` writes the metadata and
   validates nothing. LaTeX's team adds no new functionality for XeTeX (LaTeX News 40, November
   2024). Of the HTML-to-PDF engines, Vivliostyle has footnotes, page floats and `direction`, but
   its PDF/X step is deprecated and only labels the file
   (https://github.com/vivliostyle/vivliostyle-cli/blob/main/docs/special-output-settings.md).
   So every route needs a preflight of its PDF/X that does not trust the file's own label.
7. **EPUB.** EPUB 3.3, of 2026-01-13, takes `page-progression-direction="rtl"` on the spine, and
   WOFF2 is one of its core media types; font obfuscation is a last resort that reading systems
   need not decode (https://www.w3.org/TR/epub-33/), and Taamey D is free to copy, so it goes in
   unobfuscated. Apple Books uses a book's embedded fonts only when the book asks it to
   (https://help.apple.com/itc/booksassetguide/en.lproj/itc74d42b31e.html). The most faithful
   EPUB is XHTML that the generator writes itself, with every code point exact, checked by
   EPUBCheck and by DAISY's Ace.
8. **Prior art.** SIL's PTXprint typesets Scripture with footnotes from USFM
   (https://software.sil.org/ptxprint/), and eBible.org distributes the WLC as EPUB 3 and PDF
   (https://ebible.org/details.php?id=hboWLC). Open Siddur's processor sets MAM's own text with
   LuaLaTeX in HarfBuzz mode (“Open Siddur's mechanism”).
9. **So:** the generator writes XHTML, which is the EPUB; print takes the most mature engine,
   LuaLaTeX in HarfBuzz mode, written in the manner of Open Siddur's processor, which already sets
   MAM's text in it (“Open Siddur's mechanism”, item 7), or the same XHTML through Vivliostyle, if
   Stage 1 finds that it sets MAM as well, which would leave one source for both; and an independent
   PDF/X preflight checks every interior before upload.

### Open Siddur's mechanism

Open Siddur's processor, https://github.com/opensiddur/opensiddur-processor, makes the HTML and PDF
books that opensiddur/opensiddur-projects releases from its TEI files; three books of that
repository's release `v20261108`, of 2026-11-08, set MAM's text. Two read-only sub-agents of the
session that added this section read the processor, the projects and the hosted builder through
GitHub's API on 2026-11-23, and that session checked the claims below at the commits cited. `OSP`
below is
`https://github.com/opensiddur/opensiddur-processor/blob/474cb10ebb49261d672c693550003c0f45960463/`,
the processor's `main` of 2026-11-23; its tag `v0.7.0` (`723b083c`), which built the release's
books, typesets in the same way and declares its Hebrew font identically (`typography_tex.py`,
lines 309 to 313 at the tag). `OSR` below is
`https://github.com/opensiddur/opensiddur-projects/blob/c91943dc9ec9b039447bbed358e982cc529ae621/`,
the release's tag.

1. **The pipeline.** A compiler resolves a book's transclusions into one linear XML file. From it
   the PDF stage writes LaTeX, through an XSLT 3.0 stylesheet,
   `opensiddur/exporter/tex/reledmac.xslt`, for the text, and Python,
   `opensiddur/exporter/tex/typography_tex.py`, for the preamble, from a book's YAML `typography`
   settings, which `doc/typography.md` documents; then it runs LuaLaTeX (OSP
   `scripts/tei-to-pdf.sh`; `opensiddur/exporter/pdf/pdf.py`, lines 1 to 15). It runs
   `lualatex -interaction=nonstopmode -halt-on-error`, BibTeX if anything is cited, and LuaLaTeX
   again while the log asks for a rerun, at most six passes of up to an hour each (`pdf.py`, lines
   84 to 87, 137 to 157 and 266 to 277). The code is under the GNU LGPL, version 3 or later (OSP
   `LICENSE`; `pyproject.toml`, line 8), whose terms let GPL-3.0 code such as this repository's
   adapt it, its notices kept.
2. **Its Hebrew.** fontspec declares the Hebrew family with
   `[Renderer=HarfBuzz,Script=Hebrew,BoldFont={*},AutoFakeBold=2]`, beside a comment that HarfBuzz
   shaping is what places the vowels and the cantillation correctly (`typography_tex.py`, lines 310
   to 314). The Latin family, and any family a book's settings add, gets no `Renderer`, so Hebrew
   set in one of them would be shaped in luaotfload's node mode (lines 337 to 344 and 357 to 363).
   polyglossia sets English as the default language and Hebrew as the other (`reledmac.xslt`,
   lines 148 to 150), and its Hebrew module loads luabidi
   (`opensiddur/exporter/tex/install-tex.sh`, line 11). The exporter normalizes nothing and
   replaces no character, so the code points of its TEI reach the `.tex` unchanged, and HarfBuzz
   then sorts their marks as “Typesetting toolchains”, item 1, describes. Fonts are named by family
   and checked against fontconfig (`opensiddur/exporter/typography.py`, lines 408 to 458). The
   default Hebrew chain is Frank Ruehl CLM, Ezra SIL, SBL Hebrew and FreeSerif
   (`doc/typography.md`, lines 74 to 80), and the release builds install Culmus, Ezra SIL, Linux
   Libertine and FreeFont from Ubuntu's packages (`.github/workflows/release-book.yml`, lines 67
   to 72).
3. **Its notes and its pages.** reledmac sets every note in its apparatus series B, as a footnote
   marked in the text by a raised mark, a number by default, with no lemma and no line reference
   (`reledmac.xslt`, lines 407 to 411 and 4075 to 4105); line numbers run in the outer margin,
   every fifth line (`typography_tex.py`, lines 745 to 790). reledpar sets a parallel text in two
   columns or on facing pages, in batches of 500 blocks, since it holds no more than 5,120 chunks
   in one group (`reledmac.xslt`, lines 100 to 107). The paper is US letter by default, or another
   standard size or a custom one, set through the geometry package (`typography.py`, lines 210 to
   224); PDFs are bound on the right by default, with the margins mirrored to match (OSP
   `CHANGELOG.md`, lines 92 and 93; `typography_tex.py`, lines 444 to 465). Nothing writes bleed,
   crop marks, a trim or bleed box, PDF/X, PDF/A or a cover, and no code reorders the pages.
4. **The books with MAM's text.** Two of the three have PDFs. The Humash (annual cycle) sets MAM in
   one column facing the JPS 1917 translation in the other, on US letter paper at 11 points, with
   MAM's notes and with Frank Ruehl CLM first in its Hebrew chain (OSR
   `settings/chumash-opensiddur-he/annual.yaml`, lines 38 and 39, and 113 to 157); the Heidenheim
   Haggadah with English translation fills from MAM the biblical text it lacks. The Expanded
   Ashkenazi Siddur is HTML only. The Humash's PDF, of 9,439,943 bytes, took 1 hour 14 minutes to
   typeset in the release's run on GitHub's runner
   (https://github.com/opensiddur/opensiddur-projects/actions/runs/42529362985), whose job may run
   330 minutes; the job's comment says the full Humash takes “about 90 minutes to typeset on a
   desktop” (`release-book.yml`, lines 42 to 44). The sub-agents' searches of the processor, the
   projects and the hosted builder, opensiddur-infra, found no mention of print on demand, bleed,
   PDF/X or CMYK: the books' “printed book” is the PDF.
5. **Its MAM text.** Its converter reads MAM's Google Sheet as exported on 2026-05-27, before the
   sheet was frozen on 2026-09-12, and parses the sheet's wikitext with handlers of its own for
   MAM's templates (OSP `opensiddur/importer/miqra_al_pi_hamasorah/miqra_wikitext.py`), so its
   choices among MAM's alternatives are its own, not the explicit ones that “What the text shows”
   requires of this edition.
6. **Its limits.**
   1. The processor's open issues 86 and 87, opened on 2026-08-21, weigh Typst and SILE as
      replacements for LuaLaTeX with reledmac and reledpar; issue 86 cites reledpar's limit of
      5,120 chunks, and puts HarfBuzz shaping first among a replacement's requirements
      (https://github.com/opensiddur/opensiddur-processor/issues/86,
      https://github.com/opensiddur/opensiddur-processor/issues/87).
   2. The stylesheet patches internal macros of reledmac and reledpar (`reledmac.xslt`, lines 477
      to 522, among others), which a new release of either package can break, and no build pins
      its TeX Live: the release builds take whatever Ubuntu's packages hold on GitHub's runner
      (`opensiddur/exporter/tex/install-tex.sh`; `release-book.yml`, line 42).
   3. A missing glyph does not fail a build, since the log is read only for rerun messages
      (`pdf.py`, lines 137 to 157), and no test checks where a vowel or an accent lands.
   4. The hosted builder records an earlier report about vowel placement that its comparison of an
      old and a new TeX image has not resolved
      (https://github.com/opensiddur/opensiddur-infra/blob/cbbf4d07668194aef0464d296539a5437bec6133/docs/verification.md,
      lines 104 and 149).
7. **So:** Open Siddur's mechanism is a fitting concrete candidate. It is this plan's LuaLaTeX
   candidate in HarfBuzz mode, already setting MAM's points and accents at book length, with
   working answers for notes, a right binding, trims and reruns, under a license that lets this
   repository adapt its code. It can be used in two ways:
   1. **Borrow its design, recommended.** The generator writes LaTeX in the processor's manner,
      from the render-element trees: fontspec's `Renderer=HarfBuzz` on every family that can set
      Hebrew, not only the Hebrew one; polyglossia with luabidi, or babel; reledmac for MAM's
      notes, either as footnotes keyed by marks, as the processor sets them, or as a lemma
      apparatus, which reledmac provides and the processor turns off; the geometry package for the
      trim; the mirrored margins of a right binding; and the rerun loop with `-halt-on-error`. To
      that it adds what print on demand needs and the processor lacks: Taamey D loaded from this
      repository's file through fontspec's `Path` option, PDF/X through pdfx with the independent
      preflight, trim and bleed boxes, each interior in reading order and in reverse (“Print on
      demand”, item 9), and a build that fails on a missing character. It keeps this plan's own
      requirements too: the layout features of “What the text shows”, item 3, and Stage 1's
      comparison of every mark with HarfBuzz's own rendering.
   2. **Run the processor itself, not recommended for the edition.** Its text would be its
      converter's reading of a snapshot older than the sheet's freezing, with choices of its own,
      rather than the closed dispatch over `MAM-parsed/plus/` that “What the text shows” requires;
      it loads fonts by installed name and writes no PDF/X; and the edition would depend on
      another organization's code, whose maintainers are weighing a move off LaTeX. Its released
      Humash can still serve Stage 1 as a specimen of the mechanism setting MAM's text (Stage 1,
      step 2).

### Identifiers

1. **An ISBN identifies one format of one edition.** A multi-volume set takes an ISBN for the set
   and one for each volume; each volume's own ISBN is required when the volumes are sold
   separately, and each volume should list all the set's ISBNs
   (https://www.isbn-international.org/node/88).
2. **A publisher buys from the agency of the country where it is based**
   (https://www.isbn-international.org/node/87), so Ben would buy from Bowker, at $125 for one,
   $295 for 10, $575 for 100 and $1,500 for 1,000. Those prices are unconfirmed: the sub-agent
   could not fetch myidentifiers.com and took them from its search snippets and from guides of
   October 2026 (https://www.myidentifiers.com/get-your-isbn-now). Israel's agency is not the
   National Library of Israel but the Israel Center for Libraries, which charges and addresses
   publishers based in Israel (https://icl.org.il/isbn).
3. **A Kindle edition needs no ISBN;** Amazon gives it an ASIN
   (https://kdp.amazon.com/en_US/help/topic/G7DMSKCM9DVS65TC).
4. **A service's free ISBN ties the book to that service.** KDP's covers print only, names the
   imprint “Independently published”, and cannot be used elsewhere
   (https://kdp.amazon.com/en_US/help/topic/G201834170). IngramSpark's, for publishers in the United
   States, names “Indy Pub” and serves one IngramSpark title
   (https://www.ingramspark.com/free-isbn). Lulu's needs its Global Distribution and makes Lulu the
   publisher
   (https://help.lulu.com/en/support/solutions/articles/64000255597-publishing-a-print-book-for-global-distribution).
5. **How many.** One ISBN for each volume in each printed format, and one for the set in each
   format if the set is sold as a unit: five volumes in paperback alone take five, or six with a
   set ISBN, and a hardcover doubles that; the two introductions take one each per format. A
   hundred ISBNs bought once cover the whole plan with room for later editions.

### Rights and the platforms' rules

1. **The license allows selling.** Hebrew Wikisource's text is under CC BY-SA 4.0, and since the
   Wikimedia Terms of Use of 7 June 2023 also under the GFDL, at the reuser's choice; edits made
   before then stay under CC BY-SA 3.0 as well, and the introduction's chapter 1, begun in 2013,
   holds both (https://foundation.wikimedia.org/wiki/Policy:Terms_of_Use, section 7;
   https://creativecommons.org/2023/06/29/wikipedia-moves-to-cc-4-0-licenses/). English
   Wikisource's policy allows commercial reuse and treats a translation as derived from its
   source (https://en.wikisource.org/wiki/Wikisource:Copyright_policy). MAM's own statement puts
   all of MAM under CC BY-SA 4.0 (“Sources in this repository”, item 8).
2. **What CC BY-SA 4.0 asks of a sold book**
   (https://creativecommons.org/licenses/by-sa/4.0/legalcode.en):
   1. credit in the manner the licensor reasonably asks, which for MAM is its own statement's
      attribution; the copyright, license and disclaimer notices kept; a link where practical;
      changes marked; and the license's text or address (section 3(a));
   2. an adaptation licensed under CC BY-SA 4.0 or later (section 3(b)); but a change made only
      to fit a format is never an adaptation (section 2(a)(4)), and Creative Commons' FAQ says
      the same of formatting a work first published online for print, while a translation is an
      adaptation (https://creativecommons.org/faq/);
   3. no added terms and no technical protection that limit what a recipient may do with the
      text (section 2(a)(5)(C)): so **the Kindle edition is sold without DRM**, which KDP leaves to
      the publisher (https://kdp.amazon.com/en_US/help/topic/GDDXGH9VR22ACM8U);
   4. no suggestion that the licensor endorses the edition (sections 2(a)(6) and 2(b)(2)).
3. **The platforms' rules are the obstacle.**
   1. **KDP** refuses copyrighted content that is freely available on the web “unless it's
      provided by the owner of the copyright”, says nothing of Creative Commons, and may ask for
      proof of rights, which a copyright page does not supply
      (https://kdp.amazon.com/en_US/help/topic/G200672390,
      https://kdp.amazon.com/en_US/help/topic/G200672400). A book wholly or mostly in the public
      domain must be set apart by original material, such as annotations or a translation, earns
      only the 35% royalty, and is excluded from KDP Select, which also demands exclusivity that a
      text free on Wikisource cannot give
      (https://kdp.amazon.com/en_US/help/topic/G200743940,
      https://kdp.amazon.com/en_US/help/topic/G200644210,
      https://kdp.amazon.com/en_US/help/topic/GD9PMU58BV24QFZ7).
   2. **IngramSpark** refuses content free on the web unless the publisher owns its copyright, and
      may decline public-domain works that differ little from books already sold
      (https://www.ingramspark.com/content-guidelines).
   3. **Lulu's retail channels** reject public-domain content and content free elsewhere, with no
      exception for the owner; they also require titles in Latin letters and take only English
      eBooks
      (https://help.lulu.com/en/support/solutions/articles/64000295259-common-retail-distribution-rejection-reasons).
      Lulu's own store may still sell such a book
      (https://help.lulu.com/en/support/solutions/articles/64000255498).
4. **So, under the platforms' own rules, whether Avi Kadish takes part decides where the editions
   can be sold.** MAM was “prepared by Seth (Avi)
   Kadish”, its introduction is his to edit (`in/mam-ws-intro/README.md`), and Ben, though a
   contributor to both, is not their only copyright owner. If Avi supplies the content, or gives Ben
   written authorization that a platform accepts, KDP and IngramSpark can take it; if not, the
   editions are limited to channels that take freely licensed content, such as Lulu's own store.
   Whether a platform accepts a licensee under CC BY-SA, or an owner's written permission, as
   content that the owner supplies is unconfirmed: only the platform can say. Ben first chose to ask
   Avi before Stage 1 (“Decisions ledger”, entry 5), then decided on 2026-12-13 that no stage waits
   on Avi, whom he will tell about the editions, ideally somewhat before their completion (entry
   7). So these rules meet the editions only at publication, Stage 7.
5. **Questions for a lawyer, if Ben wants one,** and not answered here: whether Amazon's terms for
   Kindle buyers add terms that section 2(a)(5)(C) forbids even without DRM; whether an edition
   that adds front matter and appendices is a collection or an adaptation; how a notice should
   word text under both CC BY-SA 3.0 and 4.0; and whether KDP would treat MAM as mostly public
   domain, since its consonantal text is ancient while its edition is modern.

## The design

### The three editions

| Edition | Made from | eBook | Printed book |
|---|---|---|---|
| The Hebrew introduction | the pages of `in/mam-ws-intro/` that Stage 3 selects | the generator's EPUB 3, for Kindle and the other stores | the print toolchain that Stage 1 chooses, in one column, right to left |
| The English introduction | the reviewed English source of the [GitHub Pages edition](PLAN-english-intro.md#offsite-edition-and-upkeep) | the same, left to right | the same, left to right |
| The MAM edition | `MAM-parsed/plus/`, text and notes, through the render-element trees; the appendices from `MAM-parsed/plus/` and `in/mam-ws-special/` | the same EPUB 3, one book for each volume; on Kindle only once Stage 1's device test passes | the print toolchain that Stage 1 chooses, at the trim and columns it chooses, right to left |

### The volume map

1. **Spans.** A volume is an ordered list of spans, and a span is a range of verses within one of
   MAM's 39 books, the books as MAM-with-doc's pages count them, from
   `gh-pages/MAM-with-doc/A1-Genesis.html` to `FD-2Chronicles.html`: Samuel, Kings, Chronicles
   and Ezra–Nehemiah are two books each there, and each of the Twelve is one. A span runs from a
   first chapter and verse to a last. So a volume can hold part of a book, one book, or several
   books, and a book can run across several volumes: Ben's one-to-many and many-to-one.
2. **The map is data.** A tracked JSON file, `in/book-editions/mam-volumes.json`, lists the
   volumes in order. For each it gives a number, its titles, its spans, and the appendices it
   carries. The generator reads it, and nothing in the code names a volume's range.
3. **A lint keeps the map whole.** `py/tests/test_book_editions_volume_map.py`, lint-shaped as
   the testing rule asks, checks that the spans run in MAM's book order with no gap and no
   overlap, so that every verse of `MAM-parsed/plus/` lies in exactly one volume, and that each
   span begins at a chapter's first verse and ends at a chapter's last, except where the map
   gives the reason for another boundary, such as a parashah that begins inside a chapter. A
   missing book file fails the lint rather than skipping it.
4. **A page budget bounds each volume.** Each built volume stays under the chosen service's page
   limit for its trim, paper and binding, with room left for its front matter, its appendices
   and later growth. The generator reports each volume's page count, and a build over the limit
   fails.
5. **Breaks fall where readers already find one.** In order of preference: a book's end; a
   division of the book itself, such as the five books of Psalms (1–41, 42–72, 73–89, 90–106 and
   107–150); in the Torah, a parashah's beginning; otherwise a chapter boundary chosen to balance
   the volumes.
6. **The books keep MAM's order:** the Torah; Joshua, Judges, Samuel, Kings, Isaiah, Jeremiah,
   Ezekiel and the Twelve; Psalms, Proverbs, Job, the Five Megillot (Song of Songs, Ruth,
   Lamentations, Ecclesiastes, Esther), Daniel, Ezra–Nehemiah and Chronicles. MAM-with-doc's file
   names group them in six, A to F: the Torah, the Former Prophets, the Latter Prophets, Psalms
   to Job, the Megillot, and Daniel to Chronicles.
7. **Ordinary paper.** Ben, 2026-11-22, of the finding that no print-on-demand service offers the
   thin paper Bibles are printed on: “Our multi-volume approach has various benefits, one of
   which is that we can use normal-thickness paper.”
8. **Candidate arrangements.** Page counts are model (a)'s with the notes, each part on its own
   line, from “MAM's size in print, with its documentation notes”, before front matter and
   appendices; a text setting as loose as Koren's adds about a quarter to the text's share.
   1. **Three volumes, Torah, Nevi'im and Ketuvim,** as Breuer's edition for Mossad HaRav Kook
      divided them: about 378, 539 and 497 pages. Nevi'im is the volume nearest a limit: about
      650 pages at Koren's density, over KDP's 550 for a hardcover, which in Hebrew KDP binds
      only left to right anyway, and under 828 for its paperback.
   2. **Five volumes, by MAM's own groups:** the Torah (about 378 pages); the Former Prophets
      (258); the Latter Prophets (282); Psalms, Proverbs and Job (256); and the Five Megillot with
      Daniel to Chronicles (241), since the Megillot alone (61) would make too thin a volume.
   3. **Six volumes:** arrangement 2 with the Torah in two, Genesis and Exodus (175) and
      Leviticus to Deuteronomy (203), which balances all six between about 175 and 282 pages.
   4. **Smaller volumes, by choice.** Any of these can be divided further, down to parts of
      books, if Ben wants lighter volumes: the map allows it, and no page limit forces it.

   Da'at Miqra is the example of the principle, not a candidate: Ben, 2026-11-22, “I was just
   giving it as an example, not at all suggesting (as you perhaps inferred) that we would use its
   exact division.” Its division would give MAM volumes of about 23 to 82 pages (“How printed
   Bibles divide into volumes”, item 5).

   Recommendation: the five volumes of arrangement 2. They follow divisions a reader of the
   Hebrew Bible already knows, each holds whole books, so that no reader looks for the rest of a
   book in another volume, and each is far under every service's limit; arrangement 3 is the
   choice if the Torah's 378 pages should come down to the others' size. Ben chooses at Stage 2,
   when Stage 1's measured pages replace the model's.
9. **Titles and numbering.** Volumes are numbered in MAM's book order, and each volume's title
   names its range, such as a book's name, “Psalms 1–72”, or “the Twelve”. Whether the titles
   and the spine are in Hebrew only, or in Hebrew and English, is deferred to Stage 5.

### What the text shows

1. **What MAM-with-doc shows, unless Ben decides otherwise.** The book is a new consumer of the
   render-element trees that MAM-with-doc's generator renders. Its mapping names every render tag
   that MAM-with-doc's mapping handles, each with its book rendering, and raises on any other
   tag; the same unused-tag survey runs over it. That is the closed dispatch that the user-level
   rule “Template dispatch is closed” requires, and it makes every display choice explicit:
   which of ketiv and qere, which strand in the two Decalogues and in Genesis 35:22, which vowel
   alternative, and which form of a chanted word that has a stress helper. Stage 2 records
   MAM-with-doc's answer to each in the generator's dispatch, and the book follows it.
2. **The documentation notes are printed** (“Decisions ledger”, entry 1). How they are set is
   deferred to Stage 1's trial: as MAM-with-doc sets them, each lemma and each part on a line of
   its own, at the foot of the page or in a column beside the text; or run on as an apparatus;
   and, in an eBook, as notes that open from a mark in the text. In LaTeX, reledmac can set them at
   the foot of the page either way: as notes keyed by marks, as Open Siddur's Humash prints MAM's
   notes, or as a lemma apparatus (“Open Siddur's mechanism”, items 3 and 7).
3. **Layout features.** Stage 2 lists every layout feature from the render-tag survey rather than
   from memory. The ones known now are the petuḥah and setumah breaks, the layout of poetic
   verses, the large and small letters, the inverted nuns, MAM's gray maqaf (`MAM-parsed/README.md`,
   “consumer cautions”), and the verse repeated after the last verse of Isaiah, Malachi,
   Ecclesiastes and Lamentations (MAM-simple's `good-ending`).
4. **Numbers.** Chapters and verses are numbered in Hebrew letters, as Hebrew Bibles number them.

### The appendices

1. **The Decalogue appendix** (requirement 5) sets each Decalogue in its תחתון and עליון
   cantillations side by side, in the Tiberian tradition, as the first two sections of
   `in/mam-ws-special/decalogue.mediawiki` do. The main text shows the combined representation,
   as MAM-with-doc does: the render option `ro_cantillation` chooses among `rv-cant-combined`,
   its default, `rv-cant-alef`, `rv-cant-bet` and `rv-cant-all-three`
   (`py/render_wt/render_wikitext.py`, the comment at its top, which counts three passages with
   two cantillations: the Reuben verse and the two Decalogues), and MAM-with-doc's generator sets
   no value, while MAM-simple's sets `rv-cant-all-three` (`py/mb_xml/xml_render.py`). So the
   appendix renders the two Decalogues from `MAM-parsed/plus/` once with `rv-cant-alef` and once
   with `rv-cant-bet`, the data that the main text comes from, and cannot differ from it; its
   arrangement, headings and order come from the Decalogue page.
   Stage 6 first compares those strands with the sections of `decalogue-base.mediawiki` that the
   page transcludes, letter for letter and mark for mark, and reports any difference to Ben
   before choosing a source. Deferred to Stage 6: whether the appendix also carries the printed
   tradition's versions, the page's Exodus-against-Deuteronomy section, its pointed study
   edition, the vowels page, and the Reuben verse, Genesis 35:22, in its
   cantillations פשוטה and מדרשית.
2. **The song-form appendix** (requirement 6, Ben's “maybe”) would set the eight passages' song
   forms, from the `*-layout` pages, perhaps with their further forms from the `*-alternates` pages.
   It follows MAM's own design: MAM's introduction gives the song forms, as it gives the Decalogue's
   two cantillations, pages of their own beside the continuous text of the chapters, for two reasons
   it states. The scribes' customs for the Torah's song form differ slightly, and a page of its own
   can set the important ones side by side for the reader to choose among; and a song form does not
   always suit a reader who wants to read the text continuously, or to copy it. It does the same for
   two full performances of a form like a song's, the ten sons of Haman and the song of the times
   (`in/mam-ws-intro/ch2.mediawiki`, the subsection headed צורת השיר במהדורתנו, line 730, and the
   list of song-form pages after it). So the MAM edition's main text, like MAM's chapters, runs on
   through those passages, and a song form appears only in the appendix. A song form is a fixed
   arrangement of text and gaps on the page. A printed page keeps it exactly; a reflowable eBook
   cannot, since the reader's font size and screen width move every line. Recommendation, deferred
   to Stage 6: include it in the printed MAM edition, and in the Kindle edition only if Stage 1's
   trial of one song-form page shows a form that Kindle keeps intact. Kindle's fixed layout either
   packages the font, with the same unproven shaping, or draws the text as images (“Kindle”, item
   6), so a song form that reflowable text cannot keep would reach Kindle only in a fixed layout
   whose shaping Stage 1 has proved, as an image, or not at all.
3. **Where the appendices go** is deferred to Stage 6: at the end of the volume that holds each
   passage, so that Exodus 20's Decalogue and the Song of the Sea sit in the volume with Exodus;
   or all together in the last volume; or in a volume of their own.

### Typography and layout

1. **Pointed Hebrew is set in Taamey D**, as the user-level instructions require, embedded in
   every PDF and EPUB. Software that draws the text takes the font from this repository's
   `Taamey-D/font-m-TaD/Taamey_D.ttf` at the pinned release, never from a copy installed on the
   machine.
2. **Unpointed Hebrew keeps the surrounding font.** The Hebrew introduction's prose, the headings
   and the running heads need a Hebrew text face whose license permits embedding; English prose
   needs a Latin one. Both choices are deferred to Stage 1, which tries candidates.
3. **Trim, columns and margins** come from Stage 1's measurements against the chosen service's
   limits. The two page models of “MAM's size in print, with its documentation notes” are the
   starting candidates: 6 × 9 inches in one column, or 7 × 10 in two.
4. **Running heads** name the book and chapter on each page of the MAM edition, and the chapter
   on each page of an introduction.

### Front and back matter

Each volume has a title page with the series title, the volume's number and range; a copyright
page, in the edition's language, with MAM's license statement and its attribution, Taamey D's
notice, and the edition's sources, as “Versions and printings” says; a table of contents; the
list of all volumes; and a note on where MAM and its documentation notes are online. Whether a
volume has a preface, and whose words it would be, is deferred to Stage 5: this plan writes no
preface for Ben or Avi.

### The generator

1. **One hand-run program**, `py/main_book_editions.py`, with its package `py/book_editions/`, as
   the user-level rule “Python entry points and imports” asks: subcommands write an edition's or
   a volume's typesetting sources, build them with the programs outside Python, and report page
   counts.
2. **Inputs:** `MAM-parsed/plus/` through the render-element trees; `in/mam-ws-special/` and
   `in/mam-ws-intro/`, parsed with closed dispatch over every template they use, each validated
   and an unknown one raising; the reviewed offsite English source at Stage 4; Taamey D at its
   pinned release; and the tracked files under `in/book-editions/`: the volume map and each
   edition's front and back matter.
3. **Outputs:** the typesetting sources, under `out/book-editions/`, and the built PDF and EPUB
   files, under `.novc/book-editions/`, never tracked: they are large binaries, and each is
   rebuilt from a recorded commit. Whether the typesetting sources are tracked is deferred to
   Stage 2; recommendation: track them, so that a change in what the book shows appears in a
   diff that the executor reads, as the generated outputs elsewhere here do.
4. **Not a mega step.** It needs programs outside Python, as Taamey D's build needs FontForge, so
   it stays out of `py/main_0_mega.py` (`Taamey-D/README.md`, “Building the font”). Then
   `AGENTS.md`'s rule for hand-run generators applies: a change to it or to an input it reads
   requires rerunning it and reading its tracked outputs. Deferred to Stage 2, with a
   recommendation: that Ben exempt it from reruns after a refresh of MAM's text, as he exempted
   MAM-for-Sefaria, MAM-OSIS and MAM-morphhb, since a printed edition changes only with a new
   printing; any other change to the generator or its inputs still owes a rerun.
5. **Licensing rows.** Each new tracked path that holds MAM's text, or a volume's front matter,
   gets its row in `DATA-LICENSES.md`'s table, in the same commit.

### Versions and printings

MAM and its introduction keep changing on Wikisource, so each printing is a snapshot. Its copyright
page records the MAM-basics commit it was built from, the date of the Wikisource download behind
`in/mam-ws/`, and, for an introduction, the revision ids that `in/mam-ws-intro/manifest.json`
records. A new printing is a deliberate act (Stage 8). Whether a later printing needs new ISBNs
depends on how much it changes, by the ISBN agency's rules on new editions, which Stage 8 reads when
the time comes.

### Identifiers

Each printed volume takes an ISBN in each of its formats, and the set one more in each format if it
is sold as a unit; the Kindle editions take none (“Identifiers”, under “What the plan rests on”).
Recommendation, deferred to Stage 7: Ben's own ISBNs, from Bowker, under an imprint of his choosing,
since a service's free ISBN ties its title to that service and names the service as the imprint.
Five volumes and two introductions, each in paperback and hardcover, with a set ISBN for each of the
MAM edition's two formats, take 16; ten would be too few, and a hundred leave room for later
editions.

### Rights, credits and DRM

1. **License and credit.** Every edition is under CC BY-SA 4.0, as MAM is. Its copyright page
   carries MAM's license statement and attribution in the edition's language (`DATA-LICENSES.md`,
   “The MAM statement, repeated verbatim”), the license's address, and a note of what the edition
   changed: its layout, its front and back matter and its appendices. For the English introduction,
   carry forward the offsite edition's translation credits and attribution for any reused material.
2. **No DRM, and no KDP Select.** CC BY-SA 4.0 forbids technical measures that limit what a reader
   may do with the text, so every eBook is sold without DRM; KDP Select's exclusivity is closed to
   it anyway.
3. **Avi Kadish's part.** Ben tells Avi about the editions, ideally somewhat before their
   completion, and no stage waits on it (“Decisions ledger”, entry 7).
4. **The font's notice,** with its license, its copyright holders and the address of its source
   archive, is on every copyright page (“Risks”, item 6).
5. **No endorsement implied.** The editions say who prepared them, and suggest no endorsement by
   Hebrew Wikisource or the Wikimedia Foundation.

## Stages

Every stage runs in a fresh session, on Ben's word to execute that stage, in a development
checkout that “Checkouts, programs and ownership” describes. Each stage that changes a tracked
file commits on `main`, naming its paths, with a message written to a file; fetches and merges
`origin/main`; runs the focused checks it names, as `doc/review-trial.md`, “Focused work and
nightly checks”, asks, and no others; says in the message of its last commit what it skipped and
why; and pushes `main`. It updates this plan's `State:` line and its decisions ledger in the same
commit as the stage's work. An unexpected diff in any tracked file is a finding, not something to
commit.

### Stage 0: Ben's decisions

Done. On 2026-11-22 Ben answered the four open decisions, accepting each recommendation; the
session “Kindle and paper plan: Ben's decisions and the issue” recorded his answers as “Decisions
ledger”, entries 3 to 6, and filed this plan's issue, #376, with the text he approved. The step that
entry 5 left him, asking Avi Kadish to take part before Stage 1, fell away on 2026-12-13, when he
decided that no stage waits on Avi (entry 7).

### Stage 1: a toolchain trial on samples

**Purpose.** To learn, before anything is built to keep, whether each candidate toolchain sets
MAM's pointed and cantillated Hebrew correctly in print and in each eBook reader, and how much
text a page holds.

**Preconditions.** The programs the trial needs installed, each on Ben's word: those named in
“Checkouts, programs and ownership”, item 6, as far as the trial uses them. No stage waits on Avi
Kadish (“Decisions ledger”, entry 7).

**Steps.**

1. A scratch script under the gitignored `.novc/book-editions-trial/` writes the samples from
   `MAM-parsed/plus/` and the mirrors, through the render-element trees, with no tracked change:
   1. Genesis 1:1–2:3, prose with petuḥah and setumah breaks;
   2. Exodus 20, the Decalogue in the main text, and the Decalogue page's first two sections;
   3. Exodus 15 in the main text, and the Song of the Sea's song-form page;
   4. Psalms 1 to 3 and 119:1–16, and Job 3, poetic verses;
   5. a page of the hardest words for the font: the 300 words of `Taamey-D/qa-in/` with the
      most marks for their letters, set as running text;
   6. from the Hebrew introduction, the section of chapter 2 about the Decalogue's display, which
      has a table and pointed examples;
   7. a page of sample English prose from the partial Wikisource draft in
      `in/mam-ws-intro-en/ch3.mediawiki`.
2. Build each sample with each candidate toolchain, as a print PDF at the candidate trims and as an
   EPUB 3 with Taamey D embedded. The print candidates are LuaLaTeX in HarfBuzz mode, writing
   PDF/X-1a through pdfx, in two forms, with babel and in the manner of Open Siddur's processor,
   with polyglossia, luabidi and reledmac (“Open Siddur's mechanism”, item 7); and the same XHTML
   as the EPUB, set by Vivliostyle. The EPUB is the scratch script's own XHTML, with `lang="he"`,
   `dir="rtl"`, a right-to-left page progression and Taamey D embedded and unobfuscated. Record
   each engine's HarfBuzz version, and run each PDF through the preflight. If Ben agrees to the
   download, also read Open Siddur's released Humash, `chumash-opensiddur-he-annual-v20261108.pdf`
   (9,439,943 bytes), from opensiddur-projects' release `v20261108`, at high zoom, as a specimen of
   the mechanism setting MAM's text in another font.
3. Check each build:
   1. **Shaping.** Set the hardest-words page with HarfBuzz itself, through vharfbuzz and Taamey
      D, and compare each build's rendering of it with that reference at high zoom: every mark
      on the same letter and in the same place. A difference is a finding.
   2. **Text.** Extract the text of each PDF and EPUB and compare it, code point for code
      point, with the sample's source text; a difference other than one the build declares,
      such as a dropped verse number, is a finding.
   3. **EPUB validity.** EPUBCheck reports no error.
   4. **Kindle.** The test book is the EPUB of step 2, with `Taamey-D/font-m-TaD/Taamey_D.ttf`
      embedded, unobfuscated, and set on the book's `body` (“Kindle”, item 5). Kindle Previewer
      converts it, and its previews of an e-ink Kindle, a Fire tablet and the phone and tablet apps
      show each sample; screenshots of each problem go in the trial's record. On Windows, Previewer
      may need Microsoft's Visual C++ 2013 runtime to handle embedded fonts, as the KFX Output
      plugin's post says (https://www.mobileread.com/forums/showpost.php?p=3287738). Then a test
      book of the hardest words goes onto whichever of these Ben has, each with the publisher's
      font turned on and off, and its text is read in Kindle's own Hebrew font as well as in
      Taamey D (“Decisions ledger”, entry 8):
      1. an e-ink Kindle at firmware 5.18.5 or later, which the KFX Output plugin's changelog says
         Hebrew needs (“Kindle”, item 4);
      2. Ben's Kindle Voyage, at firmware 5.13.6 on 2026-12-13, below 5.18.5: first whether its
         firmware can be updated to 5.18.5 or later, then what it shows at the firmware it runs,
         and whether Amazon sends it the KFX format or KF8, in which both MobileRead reports failed
         (“Kindle”, item 5);
      3. a Fire tablet, the iOS and Android apps, and the PC or Mac app;
      4. Apple Books and Google Play Books, where they can be tried without publishing.

      Kindle Previewer's simulation alone proves nothing about rendering (“Kindle”, item 9).
   5. **Density.** Count the letters, and the verses, that a full page holds at each trim and
      layout; the volume map's page budget is computed from those counts.
4. Write the trial's record, `doc/book-editions-trial-<date>.md`, a finished receipt: what was
   built with what, every finding, the densities, and a recommendation for each decision the
   trial opens. Screenshots the record needs are tracked beside it, in
   `doc/book-editions-trial-<date>/`, with a row in `DATA-LICENSES.md`'s table for them.

**Decisions it opens:** Stage 1's deferred decisions (“Deferred decisions”, item 1), asked on
the executing session's decision page with the trial's findings.

**Checks.** A documentation commit: `git diff --check`, and a read of every tracked diff.

### Stage 2: the generator and the volume map

**Preconditions.** Stage 1's decisions answered.

**Steps.**

1. Write `py/main_book_editions.py` and `py/book_editions/`, as “The generator” says, with the
   mapping and the closed template dispatch that “What the text shows” describes, and the
   toolchain that Ben chose after Stage 1.
2. Write `in/book-editions/mam-volumes.json`, the volume arrangement that Ben chooses from
   “Candidate arrangements”, and its lint, `py/tests/test_book_editions_volume_map.py`.
3. Write the differential check of the edition's text, `py/tests/test_book_editions_text.py`:
   for every verse, the text the generator writes equals MAM-simple's text of that verse, read
   from `MAM-simple/json-vtrad-mam/`, except for the differences a named, closed table in the
   test declares, such as the forms with a stress helper that MAM-with-doc shows and MAM-simple
   does not. MAM-simple's generator, `py/main_mam_simple.py`, is the oracle; a difference
   outside the table fails, and an empty population fails rather than passing.
4. Ask Ben the two deferred decisions of this stage: whether the typesetting sources are
   tracked, and whether a refresh of MAM's text obliges rerunning the generator.

**Checks.** Black on every changed Python file; the two new tests, through the one runner, whose
arguments pass to pytest:

```powershell
./.venv/Scripts/python.exe py/main_test.py py/tests/test_book_editions_volume_map.py py/tests/test_book_editions_text.py
```

and the generator run over every volume, with each tracked output's diff read. The suite and the
mega run nightly, as `doc/review-trial.md` says.

### Stage 3: the Hebrew introduction

**Preconditions.** Stage 2 pushed; Stage 5, step 1, done (“Decisions ledger”, entry 4).

**Steps.**

1. Fix the edition's contents, a deferred decision of this stage: recommended, the summary, the
   five chapters and the appendices, which the table of contents in `root.mediawiki` lists; the
   keys to the codices, the Westminster typing page and the technical guides left out, as pages
   about tools rather than about the edition.
2. Refresh the mirror with `py/main_download.py fr-ws-intro`, read its diff, and commit it, so
   that the edition is built from the introduction as it then stands, recorded by
   `manifest.json`.
3. Check the edition's pointed examples with `uni_norm_fragile.is_hb_fragile` from
   `py/mb_cmn/uni_norm_fragile.py`, reading and never rewriting the mirror: a fragile cluster is
   reported to Ben, since the mirror is byte-verbatim by design.
4. List the discrepancies of #346 that touch the edition's text, for Ben to judge before the
   text is frozen.
5. Build the print PDF and the EPUB; check them as Stage 1 did; give Ben the files' paths.

**Checks.** The generator's tracked outputs, read; the same focused checks as Stage 2 for any
code it changes.

### Stage 4: the English introduction

Added 2026-12-22: the English edition keeps technical terms and sigla in Hebrew and explains them on
hover. A paper or Kindle reader may have no hover, so this volume prints a list of them in its front
or back matter, as [english-translation-decisions.md](english-translation-decisions.md) records.

Follow Stage 3's build and checks once the [offsite English translation](PLAN-english-intro.md)
is complete and reviewed. Use a recorded revision of the English source prepared for the offsite
edition. Carry the translation's source and contributor credits into the print PDF and EPUB.

### Stage 5: the MAM edition

**Preconditions.** Stage 2 pushed, with the volume map Ben chose.

**Steps.**

1. Build the first volume (“Decisions ledger”, entry 4) as a print PDF and an EPUB, and check them
   as Stage 1 did; give Ben the files to read before anything is ordered or uploaded.
2. With his corrections made, build the remaining volumes, one commit for each change to the
   generator or the map, and report every volume's page count against the budget.
3. Ask Ben the deferred decisions of this stage: the titles' language, and any preface.

### Stage 6: the appendices

1. Compare the Decalogue page's strands with `MAM-parsed/plus/`'s, as “The appendices” says, and
   report the result.
2. Ask Ben the deferred decisions of this stage: the Decalogue appendix's contents, the
   song-form appendix, and where the appendices go.
3. Build them into the volumes he chose, and check them as Stage 1 did.

### Stage 7: publication

Every act in this stage is outward-facing, and some cost money, so each is Ben's or waits for
his explicit word, given for that act: an account is his to create; a purchase, such as ISBNs or
a proof copy, is confirmed with its item and total before it is made; an upload or a publication
is confirmed with the title and the files. The agent prepares and checks; it creates no account,
enters no password or payment detail, and accepts no terms.

Telling Avi Kadish about the editions is Ben's own step, at a time of his choosing, ideally somewhat
before their completion (“Decisions ledger”, entry 7). The platforms' rules on content that is free
on the web apply at this stage (“Rights and the platforms' rules”, items 3 and 4).

1. **Identifiers.** Buy ISBNs from Bowker, on Ben's word with the price confirmed, or take a
   service's free ISBN for a title sold only through that service (“Identifiers”); a Kindle edition
   takes none.
2. **Listing.** For each title: its series and volume number, its contributors as Ben settles
   them, its language, description, categories and keywords, its price and territories, and
   DRM turned off, as “Rights, credits and DRM” says.
3. **Files.** Upload the interior PDF, the cover PDF and the EPUB; read the service's own
   previewer for each.
4. **Proofs.** Order a printed proof of each new title, on Ben's word, and read it.
5. **Publication.** Publish on Ben's word.
6. **Record.** A finished receipt, `doc/book-editions-publication-<date>.md`, records each
   title's identifiers, the commit it was built from, and each uploaded file's SHA-256.

### Stage 8: later printings

A refresh of MAM's text does not by itself make a new printing (see “The generator”). When Ben asks
for one, rebuild from the then-current `main`, read the diffs of the tracked typesetting sources,
and follow Stage 7 for the upload. Whether the printing takes new ISBNs follows the ISBN agency's
rules on new editions, read at that time.

## Deferred decisions

Each is asked when its stage arrives, on that stage's decision page, with what the earlier
stages found.

1. **Stage 1:** the toolchain for print, LuaLaTeX with babel or in Open Siddur's manner, or
   Vivliostyle, and for the eBooks; how, or whether, the Kindle edition of MAM's text is made; the
   trim, columns and paper; the text faces for unpointed Hebrew and for Latin script; how the notes
   are set; whether the trial downloads Open Siddur's released Humash as a specimen.
2. **Stage 2:** the volume arrangement (“Candidate arrangements”); whether the typesetting
   sources are tracked; whether a refresh of MAM's text obliges rerunning the generator.
3. **Stage 3:** the Hebrew introduction's contents.
4. **Stage 5:** the language of the volumes' titles and spines; whether a volume has a preface,
   and whose words it would be.
5. **Stage 6:** the Decalogue appendix's contents; whether the song-form appendix is made, and
   in which editions; where the appendices go.
6. **Stage 7:** the services, KDP, IngramSpark or both; where the ISBNs come from, and how many;
   whether a hardcover is made; the imprint's name; the credits; the prices.
7. **Stage 8:** when a new printing is made.

## Risks

1. **Kindle's rendering of cantillation.** No source shows that any Kindle renderer positions Hebrew
   marks from an embedded font: the only reports, from before Amazon supported Hebrew, show the KF8
   renderer skipping an embedded font's shaping and the KFX renderer applying an embedded font's
   joining, and nothing tests Hebrew marks in a KFX file (“Kindle”, item 5). A reader can turn the
   publisher's font off, so Kindle's own Hebrew font, which Amazon does not name, must pass as well;
   and a fixed-layout book, which keeps the publisher's font, still needs its shaping (“Kindle”,
   item 6). So the Kindle edition of anything with cantillation waits on Stage 1's device test.
2. **The platforms' rules on freely available content,** which meet the editions at publication,
   Stage 7 (“Rights and the platforms' rules”, items 3 and 4); no earlier stage waits on Avi Kadish
   (“Decisions ledger”, entry 7).
3. **Right-to-left binding:** a right-to-left hardcover exists only at IngramSpark, and KDP's
   Hebrew paperback sells only on Amazon.
4. **The text moves.** MAM and the Hebrew introduction change on Hebrew Wikisource, and the
   offsite English translation has its own revisions. Each printing is a snapshot whose
   corrections wait for the next printing (Stage 8).
5. **Fragile mark orders in the introduction,** which is exempt from the MAM-normal rule: Stage 3
   reads them and reports any to Ben, never rewriting the mirror.
6. **The font's license in a sold eBook.** The font-embedding exception keeps the document free
   of the GPL, but the font inside an EPUB is still a copy of a GPL version 2 program, so each
   edition's copyright page names the font, its license, its copyright holders and the address
   of the release's source archive under `gh-pages/taamey-d/downloads/`. Whether that suffices
   is Ben's judgment as the font's maintainer, or a lawyer's.
7. **Programs installed on Ben's machine,** each on his word (Stage 1).
8. **The LaTeX packages' internals.** Open Siddur's processor patches internal macros of reledmac
   and reledpar, which a new release of either can break (“Open Siddur's mechanism”, item 6); a
   generator that borrows its design patches as little as it can, and Stage 1 records the versions
   it used.

## Input manifest

| Input | Identity | Use | Disposition |
|---|---|---|---|
| `MAM-parsed/plus/` | 24 JSON files, from `in/mam-ws/` | the MAM edition's text and notes | read through the render-element trees |
| `MAM-simple/json-vtrad-mam/` | 24 JSON files | the oracle of Stage 2's differential check | read |
| `gh-pages/MAM-with-doc/` | 39 book pages and their big-doc pages | what the edition shows, and the measure of the notes | read; not an input of the generator |
| `in/mam-ws-special/` | 36 pages, with `manifest.json` | the Decalogue and song-form appendices | read; never edited |
| `in/mam-ws-intro/` | 13 pages, with `manifest.json` | the Hebrew introduction | refreshed at Stage 3; never edited |
| `in/mam-ws-intro-en/` | 8 pages, with `manifest.json`, mirrored 2026-11-22 | sample English prose from the Wikisource draft | read for the Stage 1 toolchain trial |
| Offsite English introduction | complete, reviewed English source described in the [web edition plan](PLAN-english-intro.md) | the English introduction for print and Kindle | record and read its source revision at Stage 4 |
| Taamey D | the release pinned in `in/font-support/taamey-d-1.24/`; `Taamey-D/font-m-TaD/Taamey_D.ttf` | pointed Hebrew | embedded |
| `DATA-LICENSES.md` | “The MAM statement, repeated verbatim” | the editions' license and attribution | quoted on each copyright page |
| opensiddur/opensiddur-processor | `main` at `474cb10e` and tag `v0.7.0` at `723b083c`, read on GitHub on 2026-11-23 | the design of the LuaLaTeX candidate (“Open Siddur's mechanism”) | read; adapted under its LGPL if Stage 1 chooses it; never run by the generator |
| Open Siddur's released Humash | `chumash-opensiddur-he-annual-v20261108.pdf`, 9,439,943 bytes, opensiddur-projects' release `v20261108` | Stage 1's specimen | downloaded only on Ben's word; never tracked |
| `in/book-editions/` | to be written at Stage 2 | the volume map and the front and back matter | tracked |
