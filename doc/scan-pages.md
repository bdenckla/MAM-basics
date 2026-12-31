# Scan-pages index: bring up five scanned editions at a bcv

State: runbook

Ben's ask, 2026-08-06: *"index important editions I have scanned (in 'ScansOfBooks') so
that, given a bcv (book-chapter-verse) reference, I can run a program that will bring up the
relevant page in all those editions (JC1 (Jerusalem crown), Koren, Simanim Tiqqun (if the
bcv is in Torah or haftarah), Simanim Tanakh, Dotan BHL)."*

This file is the single plan-and-findings document for the undertaking (per Ben's
one-tracked-plan rule). The current instructions are under [Using the index](#using-the-index). Dated
findings below record the work as it stood at each checkpoint. Its thin pointer issue is #349, filed on
2026-10-31.

## Using the index

Jerusalem Crown, Dotan BHL, Koren and Simanim Tanakh have ordinary-body
lookup for all 39 books. The Simanim Tiqqun covers the indexed Torah,
haftarah and megillah occurrences and two Decalogue appendix intervals.
Its unpointed D section is outside the lookup scope.

Run from the repository root with its Python environment. Lookup prints
local scan links. A verse across a page break returns both scans. To select
a page by its text, add a phrase that locates a unique atom position.
Append `t` or `e` to a Decalogue reference to select the named reading.

To show Ben what a lookup finds, follow the `verse-links` skill's
“Showing a verse or word in Ben's scanned editions”.

```powershell
./.venv/Scripts/python.exe py/main_scan_pages.py lookup Exodus 20:9
```

```powershell
./.venv/Scripts/python.exe py/main_scan_pages.py lookup Exodus 20:9e --edition jc1
```

For Koren, the Simanim Tanakh and the Simanim Tiqqun, `crops` writes, for each page
that holds a verse or a phrase in it, a PNG of the lines that hold it with each atom's
box from the word index outlined, and `crops.json` beside them. Its `--out` folder must
be one that Git ignores or one outside every Git working tree, since the crops are copies
of Ben's scans. Each word in the index has one label, sure, likely, unsure or not found:
see section 5.8 of
[Word-level index of Koren, the Simanim Tanakh and the Simanim Tiqqun](#word-level-index-of-koren-the-simanim-tanakh-and-the-simanim-tiqqun).
`crops` outlines a sure or likely word's box in red. An unsure word's places are only
hints: `crops` outlines each dashed in orange and shows its line with two lines above and
two below, since the word may be on any of them.
`words` regenerates an edition's word file from the scans, with the word locator and
OCR, which together label each word, about 3 to 5 s a page with the three editions run at
once.

```powershell
./.venv/Scripts/python.exe py/main_scan_pages.py crops Exodus 39:11 --out .novc/crops-exodus-39-11
```

Use `check` to validate the tracked catalogs and report page-density
advisories. It uses the tracked MAM text. Use `survey` to refresh the inventory
from the scan folder in `BOOK_SCANS_ROOT`, which defaults to
`$HOME/OneDrive/Documents/ScansOfBooks`. Refresh preserves the adopted page
intervals and refuses unreviewed changes to the text-page inventory. Use
`census` with a whole book's verified page-edge file to adopt a replacement
partition, following the [OCR workflow](#ocr-workflow-for-future-censuses).

## Status

The entries below describe the dated state of the research branch and catalogs.

- 2026-08-06, session 1 (Ben + Claude): scan folders surveyed (findings below); plan
  written. No phase has run; no code exists yet.
- 2026-08-07, session 1 continued: two design corrections from Ben. Versification: a page
  does not absorb an off-by-one numbering difference (first fixed as a ±1-page display
  floor, `e136ba8`). Then the deeper one: **no page error is acceptable, estimates
  included** — so the containment-anchor-plus-interpolation design, and that ±1 floor
  with it, were replaced by the exact page-record model of `codex-index-leningrad`. Also
  settled by Ben the same day: the Simanim Tiqqun's unpointed D section stays out of
  lookup ("don't worry about unpointed").
- 2026-08-07, session 2 (a worktree): **Phase 0 ran and is done** — findings below, in
  place of what that phase's plan text said. The `survey` and `check` subcommands, the
  `py/scan_pages/` library and the pytest lint exist; all 5,720 files are classified and
  the five indexes are tracked. Three of Phase 0's claims were refuted by measuring
  them, one of them by Ben mid-session; each correction is recorded where the claim was.
- 2026-08-07, still session 1, three more decisions from Ben: the Decalogues get
  strand-aware lookup (a bare bcv → the body Decalogue, whichever strand the edition's
  body has; a `t`/`e` suffix names the strand wanted); lookup is by phrase-qualified or
  phrase-unqualified verse (both in Decisions below); and "phrase" is used in its broad
  sense throughout this undertaking — a run of one or more consecutive atoms, so a lone
  chanted word or even a lone atom counts.
- 2026-09-10: one design change from Ben, and no code touched. Finding the page is
  separated from showing it — `lookup` returns records and prints a link per edition on
  stdout, and the generated HTML bring-up is out. In Decisions below, the bring-up bullet
  becomes two — the new design and what it replaces — and the cwd-independence bullet's
  stdout clause is rewritten. **Phase 1 has still not started**: `py/main_scan_pages.py` has `survey` and
  `check` and no `lookup` or `census`, and all 156 records across the four full-Tanakh
  editions are still unread seeds — every one has a null `start_phrase`, none has a
  `stop_phrase`, and no edition has a segment. Measured that day from
  `in/scan-pages/*.json`.
- 2026-09-10, later that day, a worktree session at `f92c061c`: **a ten-page cost probe
  ran on koren's Genesis, and Phase 1 has still not started.** Ben asked how slow the
  page-edge method is before the census commits to it, and the answer — about 29 seconds
  of session wall-clock a page, with all 20 edges located exactly — is recorded under
  Phase 1 below, in the paragraphs headed "Cost probe, 2026-09-10". The probe built no
  tooling, and none of its ten records entered `in/scan-pages/koren.json`.
- 2026-11-02: **Phase 1's first-book pilot is implemented on an isolated research
  branch.** JC and BHL each have two verified Obadiah page portions, covering all
  21 verses. At that checkpoint the catalogs contained 158 records: four completed records
  and 154 unread seeds. Exact `lookup` and whole-book `census` exist; `check`
  re-locates both edge cues and verifies complete adjacent-atom coverage for every
  declared book. This is the first-book review boundary, not a completed universal
  index. The commands, observed splits and remaining limitations are below.
- 2026-11-02, next bounded batch: Jonah is fully censused in JC and BHL, adding
  six book/page portions. The catalogs now contain 162 records: ten completed
  records and 152 unread seeds. All 69 verses of Obadiah and Jonah are covered
  in each edition. Both BHL Jonah page breaks continue verses excluded by the
  new page's printed header; the adopted records use actual running text.
- 2026-11-02, Micah batch: ten further book/page portions are censused in JC
  and BHL. All 174 verses of Obadiah, Jonah and Micah are covered in each
  edition. The catalogs contain 170 records: twenty completed records and
  150 unread seeds. Ordinary ketiv/qere is supported only when each form
  occupies one atom; phrase lookup uses its qere spelling.
- 2026-11-02, Nahum batch: six further portions complete Nahum in both
  editions, bringing coverage to 221 verses in four books per edition.
  The catalogs contain 174 records: twenty-six completed records and
  148 unread seeds. Explicit small-letter markup retains the letter within
  its word. Unique edge cues may span verses on the same page.
- 2026-11-02, Habakkuk batch: five further portions complete Habakkuk in both
  editions, bringing coverage to 277 verses in five books per edition.
  The catalogs contain 177 records: thirty-one completed records and
  146 unread seeds. No text-projection changes were needed for this batch.
- 2026-11-03, Zephaniah batch: six further portions complete Zephaniah in
  both editions, bringing coverage to 330 verses in six books per edition.
  The catalogs contain 181 records: thirty-seven completed records and
  144 unread seeds. The explicit paseq template keeps neighboring words
  separate, following the maintained atom definitions.
- 2026-11-03, Haggai batch: seven further portions complete Haggai in both
  editions, bringing coverage to 368 verses in seven books per edition.
  The catalogs contain 186 records: forty-four completed records and
  142 unread seeds. No text-projection changes were needed for this batch.
- 2026-11-03, Zechariah batch: twenty-one further portions complete Zechariah
  in both editions, bringing coverage to 579 verses in eight books per edition.
  The catalogs contain 205 records: sixty-five completed records and
  140 unread seeds. No text-projection changes were needed for this batch.
- 2026-11-03, Malachi batch: eight further portions complete Malachi in both
  editions, bringing coverage to 634 verses in nine books per edition. The
  catalogs contain 211 records: seventy-three completed records and 138 unread
  seeds. Explicit large-letter markup retains its letter within the word;
  BHL's repeated closing verse is recorded as same-page display evidence.

- 2026-11-03, Amos batch: 15 further portions complete Amos in both
  editions, bringing coverage to 780 verses in 10 books per edition. The
  catalogs contain 224 records: 88 completed records and 136 unread seeds.

- 2026-11-03, Joel batch: 9 further portions complete Joel in both
  editions, bringing coverage to 853 verses in 11 books per edition. The
  catalogs contain 231 records: 97 completed records and 134 unread seeds.

- 2026-11-03, Hosea batch: 15 further portions complete Hosea in both
  editions, bringing coverage to 1050 verses in 12 books per edition. The
  catalogs contain 244 records: 112 completed records and 132 unread seeds.

- 2026-11-03, Ezekiel completion: the seven remaining opening portions
  (JC 481-483; BHL 733-736) are verified, completing chapters 1-4 (82 verses /
  1,213 atoms). Both unequal ketiv/qere cases now have explicit, closed
  one-written-word/two-qere-word mappings with indivisible page spans.
  All 119 Ezekiel portions are adopted: 49 JC and 70 BHL, covering all
  1,273 verses / 18,732 atoms per edition without gaps. The independent
  MAM-simple comparison agrees for every verse. All 116 prior interval
  observations relocate unchanged; four formerly partial pages are closed.
  The accepted total is 13 books / 2,323 verses per edition, with 231 completed
  portions and 130 unread seeds across the five catalogs (361 records).
  These results are on the isolated research branch; main is unchanged.

- 2026-11-03, Jeremiah completion: all 136 ordinary-body portions are now
  adopted on the isolated research branch after explicit approval: 56 JC
  and 80 BHL, covering 1,364 verses / 21,833 atoms per edition. Accepted
  lookup reaches 14 books / 3,687 verses per edition. The five catalogs
  contain 495 records: 367 completed portions and 128 unread seeds, with
  two body segments. Exact guarded mappings and source correspondences
  remain intact. No main integration or deployment occurred.

- 2026-11-04, approved Psalms adoption: **173 ordinary-body portions** are now
  adopted on the isolated research branch: **93 JC and 80 BHL**, covering all
  **150 psalms /2,527 verses /19,586 canonical atoms** per edition. Accepted
  coverage reaches **15 books /6,214 verses** per edition. The five catalogs
  contain **666 records: 540 completed portions and 126 unread seeds**, with two
  body segments. New records contain the approved relative filenames, printed
  page numbers, canonical ranges and consonantal boundary cues; every new note
  is null. No scans, crops or private research files are included.
  Persisted records exactly match the approved fields. Actual lookup passes all
  **56 split-verse cases** and seven CLI cases, including BHL145:18 on printed
  pages942-943 and phrase-qualified lookup on either side of that split. The
  maintained catalog check and ten focused index tests pass (one repetitive
  existing edge-query test deselected). The other three editions remain
  uncensused for Psalms. Main integration and
  deployment remain outside this research-branch adoption.

- 2026-11-06, **Ben adopted local letter-only OCR followed by visual review for
  all future scan indexing.** The trial found the verified break as the sole best
  suggestion for 22 of 23 joins, including all six joins in the fresh sample.
  The scan crops resolved the remaining tie. The workflow below supersedes
  reading and transcribing each scan before locating its boundaries in MAM.

- 2026-11-13, **Ben authorized local adoption of the five-edition patches on
  `codex/scan-index-laptop-20261104` in GitRepos3.** Koren and Simanim Tanakh
  have all 39 ordinary-body books. Jerusalem Crown and Dotan BHL now cover 27
  books each, from Jeremiah through the last body page. The Simanim Tiqqun
  lookup covers the verified Torah, haftarot, megillot and two appendices.
  See [Local adoption on 2026-11-13](#local-adoption-on-2026-11-13) for the
  catalog scope, lookup decisions and checks.
- 2026-11-14, the local main integration adopts the finished five-edition
  indexes, named lookups, inventory refresh and density review. See
  [Local main integration](#local-main-integration-2026-11-14).
- 2026-12-17 to 2026-12-18, sessions 295 to 295e of the commander for Claude's forests:
  **the word-level index of Koren, the Simanim Tanakh and the Simanim Tiqqun is built and in
  use.** All seven steps of its plan ran: the `words` generator and its lint, the three
  editions' word files, the `crops` consumer and the `verse-links` skill's section, 65 box
  verdicts, and, for Ben's 296-8 A, a second pass in which OCR checks every page's boxes.
  See [Word-level index of Koren, the Simanim Tanakh and the Simanim
  Tiqqun](#word-level-index-of-koren-the-simanim-tanakh-and-the-simanim-tiqqun), sections 10
  and 11.

## Codex entry indexes

`in/lci_recs.json` is the public Leningrad Codex entry index. Its canonical top level
has exactly `header` and `body`. The header contains `description`,
`consumer_notice`, the retained LCIndex and USC-WSRP provenance fields, and
`column-dictionary`. The body alone contains page records. Each page record uses the
fields named by `column-dictionary`, including page, column, line, book, chapter,
verse, and atom boundaries plus an optional note.

The Aleppo, Cambridge and Evr. II B 55 entry indexes use the same `{header, body}` contract;
their format-specific fields are documented in `aleppo/README.md`, `cam1753/README.md` and
`evr-ii-b-55/README.md`. Each header's `consumer_notice.documentation` points to the relevant
consumer guide.

These entry indexes are locator indexes, not manuscript transcriptions or Bible editions.
Ranges and text cues identify positions on photographed pages; a cue copied or derived
from MAM is not evidence that the manuscript has MAM's pointing or mark order. A range
can begin or end mid-verse. Gaps and incomplete coverage are meaningful and must not be
rounded to whole verses or filled from another edition. Line-break and geometry data
are separate evidence and must not be inferred from an entry-index record. A Leningrad
record's `note` can describe its page's layout as read from the page image, such as page
F132A's "column 1 has 28 lines!", where MAM-basics' location estimator assumes 27 lines per
column. Such notes are incidental: most pages have none, and a missing note says nothing
about a page's layout.

## Decisions (proposed 2026-08-06 by the planning session unless attributed to Ben; Ben can veto the proposals)

- **Home repo: MAM-basics** (any full clone of it, venv at
  `.venv/Scripts/python.exe`). All of Ben's Python lives here now and new issues are filed
  here. The scans themselves stay where they are and no image enters the repo; the repo
  tracks only index *metadata* (filenames, page-boundary records) — uncopyrightable
  facts, fine in a public repo.
- **One name token everywhere: `scan_pages` / `scan-pages`.** Entry point
  `py/main_scan_pages.py` with subcommands (`survey`, `lookup`, `census`, `check`); library
  code under `py/scan_pages/`; tracked index data under `in/scan-pages/`; this doc
  `doc/scan-pages.md`.
- **Lookup input: bk39 id, chapter:verse, an optional strand suffix, an optional
  phrase** — `lookup Genesis 12:3`, `lookup Exodus 20:3e תעשה`. The bk39 ids are the
  ones `py/mb_cmn/bib_locales.py` documents ("A pithy example of a valid value for
  book39 is 1Samuel"); nothing fancier — per Ben's standing "CLI ergonomics aren't worth
  it," the program has essentially one user and he can type the canonical id. Two rules
  of Ben's, 2026-08-07. **Phrase**, here and everywhere in this undertaking, has its
  broad sense: a run of one or more consecutive atoms, so a lone chanted word or even a
  lone atom counts. And lookup is either by **phrase-qualified verse** — an error if the
  phrase does not pin a unique spot within that verse — or by **phrase-unqualified
  verse**, which returns each page covering part of the verse.
  A phrase-qualified lookup returns the page covering the phrase's first atom,
  so a phrase deep in a page-straddling verse brings up the later page.
- **Verse text and counts come from the landed MAM-parsed product at runtime** (via
  `mb_cmn/read_books_from_mam_parsed_plus.py`), not from a second tracked copy — no
  duplicated artifact to drift. Versification: MAM's, and only MAM's. A page record is
  made by locating each page-edge phrase in MAM's text (the record shape below), so an
  edition's printed verse numbers never enter the data, and the scattered loci where an
  edition's numbering differs from MAM's by a verse or two cannot produce a wrong
  record. (An earlier version of this bullet claimed a page absorbs an off-by-one
  numbering difference; Ben refuted that on 2026-08-07 — a verse at a page edge spills to the
  neighboring page when the numberings disagree about it. The first fix, a ±1-page
  display floor, treated a page error as acceptable, which Ben also refused. The exact
  record model replaced both.)
- **Ben's decision, 2026-08-07: no page error is ever acceptable, so the data model is
  the one that makes a page error inexpressible — now MAM-basics'.** In
  `uxlc/data/lci_augrecs.json`,
  every page has a record of where it starts and where it stops, down to the atom
  within the verse (`bkid`, `startc`, `startv`, `startp`, `stopc`, `stopv`, `stopp` —
  bkids in the `mb_cmn/bib_locales.py` convention, e.g. `Levit`), and consecutive pages
  meet at adjacent atoms, so complete records are a contiguous partition of the text into
  pages. Any bcv then maps to its page — and to both pages, when its atoms genuinely
  split across two records — with no estimate anywhere. The data can still be wrong; the
  model cannot hide it, because a gap, an overlap, or a skipped page is a lint failure
  (below). Page level only: the line/column fields those Leningrad records have as nulls
  — and the line-level depth the Aleppo repo's Job data goes to — are deliberately out of
  scope here, at least for now. For Koren, the Simanim Tanakh and the Simanim Tiqqun,
  Ben's approval of 2026-12-17 lifts this: see [Word-level index of Koren, the Simanim Tanakh and the Simanim Tiqqun](#word-level-index-of-koren-the-simanim-tanakh-and-the-simanim-tiqqun).
- **Lookup is exact or it refuses.** Within a censused range (a book, or a segment such
  as one haftarah, whose every body page has its record), lookup returns the page the
  bcv starts on, plus the next page when the records show the verse continuing onto it. Outside a
  censused range it says so and names what is censused — it never guesses. No
  interpolation, no uncertainty window, nothing labeled "estimate": Ben, 2026-08-07,
  twice — a page error is not acceptable.
- **The Decalogues are strand-aware (Ben, 2026-08-07).** A bare bcv in either Decalogue
  brings up the **body** Decalogue. The catalog records which strands the source
  review verifies in the running text. A **bcvs**, such as `Exodus 20:3t` or
  `Exodus 20:3e`, requests a named strand. The lookup selects the body scan
  when the running text carries that strand and the appendix when the appendix
  alone carries it. Named phrase lookup uses MAM's atom coordinates for the
  requested strand. The records use the same coordinates for both strands.
  bhl's `Appendix` ×5 and
  koren's `V` ×55 are natural places for a second strand's Decalogue to surface; Phase
  0's classification should look.
- **Records are captured from visually verified page-edge phrases, located in MAM's
  text.** Following Ben's 2026-11-06 decision, use the [OCR workflow](#ocr-workflow-for-future-censuses)
  to propose the first and last atoms on each page. Store letters-only `start_phrase`
  and `stop_phrase` evidence confirmed on the scans. `census` locates each phrase in
  MAM-parsed and derives the atom numbers. Lengthen a cue when needed to resolve its
  position uniquely. Each stored phrase can be checked against the scan and the text.
- **Finding the page is separated from showing it, and `lookup` prints its answer on
  stdout (Ben's decision, 2026-09-10).** The resolution — a bcv, an optional strand suffix
  and an optional phrase in; a page record or records out — is a library function under
  `py/scan_pages/` that renders nothing, writes nothing and opens nothing. Ben's reason,
  2026-09-10: *"the main point is to find the page, and that part of the code should be
  totally abstracted from what you do with the page, which might have multiple answers
  depending on the application."* **The first use of that library is deliberately a very
  short `main`** (Ben, 2026-09-10) that prints one `file:///` link per matching scan.
  Its shortness is the test that the separation holds:
  anything the resolution left for its caller to do would show up as length right here. An
  edition whose range is not censused gets an honest refusal naming what is censused,
  never a guess. Everything beyond the link rides along later, in a JSON output shape some
  second application asks for — the record behind each answer, its phrases, the neighboring
  pages — and none of it is built until an application wants it. **The program opens
  nothing**, for Ben and for a session alike.
- **What that replaces, and why.** From 2026-08-06 to 2026-09-10 the bullet above
  specified one generated HTML page under `.novc/scan-pages/`, one section per edition,
  the page images inline via `file:///` URLs with `loading="lazy"` because the JPGs run
  1–18 MB, prev/next links, and `os.startfile` as the default when Ben ran it. Ben's
  objection, 2026-09-10: with no UI being added, an HTML page is a wrapper around links
  that an external image viewer already handles, and its one real cost — the
  lazy-loading — existed only because that page embedded the images. The three things it
  bought all survive as printed text: several editions at once become several lines,
  prev/next become two more links, and the record reads more easily as text than inside a
  generated page. What is genuinely lost is seeing several editions side by side in one
  scroll, which is thin at 5100×7100, where one page at a time is what fits. The
  `os.startfile` default went with it, against the standing rule that a link costs one
  click when the page is not already open and a duplicate window when it is.
- **Ben's decision, 2026-12-02: a verse or word looked up across the scanned editions is shown
  to him as one page of crops.** Of such a page for Exodus 39:11 he wrote: *"this was a very
  useful presentation and it or something like it should be used in the future when I want to
  look up a word across all my scanned editions. Except the unpointed Simanim Tiqqun lookups
  (2 of them) are not relevant."* The page is a session's presentation of what `lookup`
  returns, not a change to the program, which still prints only links and opens nothing.
  Cropping a few lines from each page restores the one loss the previous bullet names, seeing
  several editions side by side in one scroll. The `verse-links` skill's “Showing a verse or
  word in Ben's scanned editions” gives the procedure.
- **The program is cwd-independent.** Scans root and repo paths are anchored in code
  (`mb_cmn.paths.book_scans_root()`: `~/OneDrive/Documents/ScansOfBooks` unless
  `BOOK_SCANS_ROOT` overrides it; `mb_cmn/paths.py` for siblings), never cwd-relative, so it
  runs from anywhere. UTF-8 stdio reconfigure first
  thing in `main()`, per the global rules — and load-bearing rather than precautionary
  since 2026-09-10, because the answer itself now goes to stdout: a JSON ride-along that
  holds the page-edge phrases puts Hebrew there. Until that day this clause said real
  output went to the HTML file and stdout got only short ASCII progress.
- **Edition ids** (used in filenames, JSON, and the CLI):

  | id | folder under ScansOfBooks | files |
  | --- | --- | --- |
  | `jc1` | `JC1 Jerusalem Crown` | 927 |
  | `koren` | `Koren Classic Tanakh` | 1332 |
  | `simanim-tanakh` | `Feldheim Simanim Tanakh` | 1552 |
  | `simanim-tiqqun` | `Feldheim Simanim Tiqqun` | 614 |
  | `bhl` | `Biblia Hebraica Leningradensia` | 1295 |

### Canonical holdings outside the current five-edition index

This subsection was added by commit `622b48fd` on 2026-09-24; no source here identifies a separately
dated decision by Ben.

The canonical Da'at Miqra scan is
`C:/Users/BenDe/OneDrive/Documents/ScansOfBooks/Da-at Miqra`. It is available and
organized by biblical book, but it is not one of the five editions currently indexed by
`py/main_scan_pages.py` and has no `in/scan-pages/` index. A Da'at Miqra index is possible
future work, not a phase of the current five-edition undertaking.

`C:/Users/BenDe/OneDrive/Documents/Tanakh/misc/Breuer-DM-mekorot-hanosah.pdf` is a
low-quality, noncanonical copy and is not a substitute for the canonical scan. It remains
untouched; deleting it would be a separate, explicitly authorized task.

## Survey findings (measured 2026-08-06 against the live OneDrive folder)

Scans root: `C:/Users/BenDe/OneDrive/Documents/ScansOfBooks`. The file counts above and
every claim below were read from the folder on 2026-08-06 with ad hoc PowerShell not worth
preserving; Phase 0's `survey` subcommand is the re-derivation command for all of them, and
a mismatch when it runs is a finding, not an error in this doc. Caveat: the folder is under
OneDrive, so files can be cloud-only placeholders; `survey` should fail loudly on a
zero-availability file rather than index it silently.

**Four editions share one book-code family in their filenames** (Koren-style: Torah
`G E L N D`; Former Prophets `Js Ju 1S 2S 1K 2K`; Latter Prophets `I Je Ee` + twelve
`Ho Jl A O Jn Mi Na Hb Ts Hg Zc Ma`; Writings `Ps Pr Jb S R La Ec Es Da Er Ne 1C 2C`).

**Phase 0 found that family is this repo's, exactly, so no table was written for it.** A
book token is `bib_locales.short(bk39id)` and a koren-family section token is
`bib_locales.ordered_short(bk39id)`, both verbatim; `py/scan_pages/book_codes.py` inverts
those two functions instead of restating them, and so cannot drift from the convention the
rest of the repo uses. It also means a koren-family body filename names its book twice,
once per code, and the parser rejects any filename where the two disagree. Only bhl needed
tables written by hand, for its longforms.

The body-page filename shapes:

- **jc1**: `NNN-<bk>.jpg` (e.g. `220-Js.jpg`) — NNN is the scan sequence and likely the
  printed page number; front matter `#NN-<desc>.jpg`; end matter `NNN-NN-<desc>.jpg`;
  service tokens `blank`, `ToC` appear as the `<bk>` slot.
- **koren**: `<sec><n>-<bk>-NNN.jpg` for big books with per-book numbering restarting at
  001 (`A1-G-001.jpg`), but `<secletter><sub>-<bk>-NNN.jpg` with *continuous* printed page
  numbers for the books scanned later (`BA-1S-087.jpg` … `CL-Ma-589.jpg`,
  `FA-Er-229.jpg` … `FD-2C-374.jpg`). Sections: A Torah, B Former Prophets, C Latter
  Prophets, D Ps/Pr/Jb, E Megillot, F Da/Er/Ne/Chronicles, then `V` ×55, `W`,
  `X-back-cover`, `Y` spine. **`V` is Koren's back matter**, 58 separately numbered pages
  whose printed contents page is `V-001.jpg` (read 2026-08-07): 3 ספר התנ״ך שבהוצאת קורן,
  9 דברי ברכה, 13 חילופי נוסחאות, 17 and 33 the Hebrew renderings of the Aramaic in Daniel
  and in Ezra, 38 עשרת הדיברות בטעם העליון, 40–42 the Torah readings, 46 ברכות ההפטרה,
  47 סדר ההפטרות, 58 שמות הטעמים. In `V` the scan number equals the printed page number,
  which `V-030.jpg` confirms: it has printed page 30, inside the Daniel rendering the
  contents page places at 17–33. Only printed 38 and 39 hold biblical text, and both were
  read: they are the Decalogue in the עליון, `V-038.jpg` headed
  עשרת הדיברות שבפרשת יתרו and `V-039.jpg` עשרת הדיברות שבפרשת ואתחנן. `W-001.jpg` is the
  edition's colophon. Printed-number gaps exist (e.g. `BC-1K-187` then `BC-1K-189`); see
  the divider-leaf finding below, which is what most of them are.
- **simanim-tanakh**: `<sec>-<bk>-NNNN.jpg` (`B1-Js-0360.jpg`, `D2-Pr-1150.jpg`); front
  matter in **three** separately numbered runs, `1-*`, `2-*` (including `2-03-ToC.jpg`) and
  `3-*`. The `3-` run was missed by the 2026-08-06 tally and by Phase 0's first pass at the
  filename shapes, and `survey` refusing to classify it is how it surfaced — the two files
  are the Torah divider, `3-1.jpg` the title page תורה and `3-2.jpg` its contents page.
  The `A9-*` singletons are **an עליון Decalogue appendix**: `A9-0349.jpg` is its section
  title page, reading עשרת הדברות בטעם עליון, and `10C` in `A9-A2-10C-0350.jpg` and
  `A9-A5-10C-0351.jpg` is the Ten Commandments, qualified by the section code of the book
  each is drawn from. `V` ×83 is the מאורעות התנ״ך supplement, כולל סדר ההפטרות — apparatus,
  not biblical text, so out of lookup (`V-1463.jpg` its title page, `V-1500.jpg` a topical
  index under the running head נושאי המאורעות בכתובים). `W-1552.jpg`, the last numbered
  leaf, has the publisher's back-cover artwork over וְעַתָּה כִּתְבוּ לָכֶם אֶת־הַשִּׁירָה הַזֹּאת, with the
  scanned back cover proper filed separately as `X-back-cover.jpg`.
- **bhl**: `NNNN-<bk>.jpg` with continuous scan numbering (`0296-D.jpg`,
  `0620-Isaiah.jpg`) — but the book token is *mixed-convention*: mostly the short family
  (`G`, `Js`, `Ps`) with longform outliers (`Isaiah` ×62, `Ruth` ×5, `Song` ×5, and
  singleton `Deut`/`Exod` section-title pages), plus service tokens `blank` ×40, `title`
  ×27, `Appendix` ×5, `ToC` (in `#08-v-ToC.jpg`-style front matter), `back-cover`,
  `spine`. The book-code table in `py/scan_pages/` gets the longforms as extra rows.
  bhl's five `Appendix` files are the appendices' title pages (A Manuscript Variants,
  B Petuhot and Setumot, C The Shape of the Songs, D Deviation in Gemination, E Scripture
  Readings), and its 28 bare-numbered `NNNN.jpg` files are their continuation pages. Its
  second-strand Decalogue is not there but named outright: `1227-Exod-Decalogue-Upper.jpg`
  and `1228-Deut-Decalogue-Upper.jpg`.

**A filename number is a PRINTED page number, in every edition — and a book's first file is
usually not its first page of text.** Ben established the first half on 2026-08-07, against
a Phase 0 claim that simanim-tanakh's numbers counted scans: he had worked to name the files
by printed page, and the apparent 2-page discrepancy that prompted the claim had another
cause entirely. `BB-2S-0505.jpg` settles it directly — the page has `505` printed at its
foot. What the discrepancy really shows is the second half: **each book opens with a divider
leaf, named with the book's codes and so indistinguishable by name from a page of its text.**
simanim-tanakh's `A2-E-0085.jpg` is the Torah contents with שמות 87 picked out, koren's
`A2-E-081.jpg` is a bare שמות, and simanim-tanakh's Torah contents page independently gives
שמות as starting at printed 87 — so the text of Exodus begins at `A2-E-0087.jpg`, two leaves
after the book's first file. This matters because the plan assumed a book's first body page
came free from the filename codes; it does not.

**The divider leaves are found from the listing, and the pass is built to miss rather than
invent.** A divider's blank verso was generally not scanned, so a missing number straight
after a book's first file betrays it; that signal caught 21 of them in koren and 22 in
simanim-tanakh, and every case checked against an image was indeed a divider. It has false
negatives, though — simanim-tanakh gives the כתובים section its divider under Psalms' codes
as `D1-Ps-0993.jpg`, whose verso *was* scanned, so nothing in the listing marks it and only
reading it did (Psalms' text begins at `D1-Ps-0994.jpg`). The pass is therefore deliberately
one-sided: a miss costs a seeded record one leaf early, which the census corrects, whereas a
false positive would move a book's start off a page that really does hold text. `survey`
reports every book whose divider it did not find — 18 in koren, 17 in simanim-tanakh, mostly
the books that continue a book24 and genuinely have none — so the census reads those first.

**A koren-family book's first text page generally also holds the end of the previous book,
and the filename does not say so.** `BB-2S-0505.jpg` is named for 2Samuel and has the whole
of 1Samuel 31 before 2Samuel 1 begins near its foot. jc1 and bhl name both books in such a
case (`544-A-O.jpg`, `0825-A-O.jpg`) and the parser reads both; the koren family names only
the later one. So a `bkids` list from a koren-family filename is the book that *starts*
there, not the complete contents, and the census puts two records on such a page.

**simanim-tiqqun is the special one.** Five filename sections, meanings established by
reading sample pages (`B10.jpg`, `B60.jpg`, `C012.jpg`, `C400.jpg`, `D10.jpg`,
`E10-06.jpg` on 2026-08-06; `C300.jpg`, `C395.jpg`, `C408.jpg`, `C415.jpg`, `C420.jpg`,
`C440.jpg` on 2026-08-07):

- `A01`–`A04`: covers/endpapers.
- `B01`–`B74`: separately page-numbered front matter — introductory essays and
  the per-parasha simanim apparatus (`B60.jpg` is apparatus page 60, פרשת משפטים).
- `C001`–`C444`: the main body. **Scan number = printed page number** (`C012.jpg` is
  printed page 12). The running head has book · chapter range · parasha (e.g.
  `בראשית · יא יב · לך לך`), and the text appears twice per page (pointed and unpointed
  columns). The C range holds more than Torah, and both further contents are observed,
  not presumed. **Haftarot**: `C300.jpg`'s running head is הפטרת בהר; the top of the page
  is the end of the previous haftarah (Ezekiel 44, haftarat Emor), and mid-page the
  heading הפטרת בהר with the source line בירמיה פרק לב introduces Jeremiah 32 — the same
  pointed-and-unpointed dual layout as the Torah pages. So the haftarot are in C, in
  parasha order, each under a heading naming it and its source book and chapter (a gift
  to the census). **Megillot.** The printed contents on `B04.jpg` list all five
  megillot. The Ecclesiastes opening is observed on `C367.jpg`, and its
  closing portion shares `C378.jpg` with the Esther opening. Esther ends
  on `C391.jpg`. Song of Songs opens on `C392.jpg` and ends on the shared page
  `C397.jpg`, where Ruth begins. Ruth ends on the shared page `C402.jpg`,
  where Lamentations begins. `C409.jpg` has Lamentations' final numbered
  verse 5:22 followed by another printed occurrence of 5:21. These inspected
  portions have parallel pointed and unpointed columns of running text.
  The local adoption verified all intervening body pages. **The notes supplement.**
  `C410.jpg` is blank, `C411.jpg` is the קומץ מנחת שי title, `C412.jpg` is blank,
  and running notes begin on
  `C413.jpg` under ספר בראשית / פרשת בראשית. Earlier reads recorded notes
  on `C415.jpg`, `C420.jpg` and `C440.jpg`. The catalog classifies `C413.jpg`
  through `C443.jpg` as the notes supplement. The notes and auxiliary pages
  are outside lookup.
- `D01`–`D60`: a compact, *unpointed-only* Torah, scanned rotated 90° (`D10.jpg` is
  Devarim). Out of lookup — Ben, 2026-08-07: "don't worry about unpointed."
- `E01`–`E32` (`E05-01.jpg`-style dual numbering): a color promotional/method booklet.
  Excluded from lookup.

**Not covered by masoretica.org** — that site maps verses to *manuscript* pages (187
manuscripts); none of these five printed editions is there, so there is no shortcut around
building this index.

## Design

Tracked index, one JSON per edition at `in/scan-pages/<edition-id>.json`:

```json
{
  "edition": "jc1",
  "folder": "JC1 Jerusalem Crown",
  "pages": [
    {"file": "#01-front-cover.jpg", "kind": "cover"},
    {"file": "220-Js.jpg", "kind": "body", "bkids": ["Joshua"]},
    {"file": "876-02-Exod-Decalogue.jpg", "kind": "decalogue",
     "bkids": ["Exodus"], "strands": ["taxton", "elyon"],
     "note": "both strands, side by side on the one page"}
  ],
  "segments": [],
  "recs": [
    {"page": "013-G.jpg",
     "bkid": "Genesis", "startc": 1, "startv": 1, "startp": 1,
     "stopc": 1, "stopv": 31, "stopp": 12,
     "start_phrase": null, "stop_phrase": "...", "note": null}
  ]
}
```

- `pages` is the complete sorted listing (front and back matter included, classified), so
  the index is meaningful — and lintable — on a clone with no scans folder at all. Phase 0
  made each entry an object rather than the bare filename this sample first drew, because
  the classification has to live somewhere and not all of it is derivable from a filename:
  koren's `V-038.jpg` is a Decalogue page and nothing in that name says so. Storing it does
  not create a drift risk — `check` re-derives every classification from the listing and
  compares, which makes the stored copy a differential check rather than a second truth.
  The kinds are defined in `py/scan_pages/page_kinds.py`, and exactly two of them,
  `body` and `decalogue`, hold text a lookup may return.
- `recs` reuse `lci_recs.json`'s column dictionary at page level (its line/column fields
  simply don't exist here), plus the two phrase-evidence fields. Recording *both* ends of
  every page is deliberate redundancy: each record is verifiable against its own page
  image alone, and the contiguity lint then cross-checks every adjacent pair.
- `survey` seeds each book's first body page with its start half — `startc/startv/startp`
  of 1:1 atom 1, `start_phrase` null because no page was read for it. The census fills
  everything else. That "comes free from the filename book codes" as first written, but
  only after the divider-leaf pass above; the null `start_phrase` is what marks a seed as
  unread, and for the 35 books whose divider was not found it is doing real work.
- **All four full-Tanakh editions have a separate עליון Decalogue, and jc1's page has both
  strands on it.** The inventory, all read on 2026-08-07: jc1's supplements have
  `876-02-Exod-Decalogue.jpg` and `877-03-Deut-Decalogue.jpg`, each printing the two
  strands side by side, the right column headed בטעם התחתון and with verse numbers, the
  left בטעם העליון and without; koren's `V-038.jpg` and `V-039.jpg` have the עליון alone;
  simanim-tanakh's `A9-A2-10C-0350.jpg` and `A9-A5-10C-0351.jpg` sit under a section title
  page reading עשרת הדברות בטעם עליון; bhl's `1227-Exod-Decalogue-Upper.jpg` and
  `1228-Deut-Decalogue-Upper.jpg` are headed "The Decalogue with Upper Cantillation
  (טעם עליון)", the Exodus one naming its range as 20:2–13. **So a page can belong to two
  strand-tagged segments at once**, and the tiling lint below exempts strand-tagged
  segments from disjointness for exactly that reason. The local adoption sections
  below record which named ranges have been verified.
- The four full-Tanakh catalogs use `segments` for runs of censused body pages.
  The Simanim Tiqqun uses `tiqqun.occurrences`. Each occurrence has a section,
  a book and a printed-reading identifier. Its page records have inclusive
  canonical atom ranges and may name a scan that also carries another occurrence.
  The validator checks contiguity within each occurrence. Approved rite ranges
  select and clip a haftarah occurrence. The library returns all matching
  occurrences and the CLI prints one link per physical scan.
- The Simanim Tiqqun's `tiqqun.type_spans` warn later users of its scans about words
  printed otherwise than in the page's ordinary type. Each span names its page, its book
  and its first and last atoms, inclusive, and its kind; the validator checks that the
  span lies on its page within one of its book's occurrences. The one kind so far is
  `qere font`, named by Ben on 2026-12-16: some qere, such as those at 2 Kings 4:16 and
  4:23, are set in a lighter font with marks of its own, whose dagesh ḥazaq at Exodus 16:2
  and 16:7 measures no larger than the ordinary font's dagesh qal. Not every qere is in
  it: at Numbers 23:13 the page prints the ketiv's letters with the qere's vowels, in the
  ordinary font. Session 274 recorded the seven words it found in the qere font on
  2026-12-16, at Ben's request: "Some how tag or flag these two words for any future users
  of SimTiq, so they are warned about them". The list is not a survey of every such word.
  The qere font's dagesh is a small round dot whether ḥazaq or qal, so the Sheva-dagesh
  edition tools' mark reader (`py/sd_editions/mark_reader.py`) answers a dot in a
  recorded word "undistinguished", as in Koren, by Ben's decision 4B of 2026-12-16, and
  flags a shewa there unreadable. Session 271's decision 2 foresaw recording verified
  spans of smaller type here as well.

**Lint, not example tests.** `check` (also run as a pytest lint, one new file
`py/tests/test_scan_pages_index.py`) verifies over the tracked JSONs:

- every rec's page is in `pages`, is of a kind a rec may sit on, and names a book that
  page holds; every position parses against MAM verse counts (FAIL, never skip, when
  MAM-parsed is absent — per the repo's missing-input rule);
- every stored classification is re-derived from the listing and compared — a differential
  check of all 5,720 pages against an independent derivation of the same fact, and the one
  lint that already does full-scale work at Phase 0;
- within an ordinary segment or a printed occurrence, consecutive records in reading
  order meet at adjacent atoms. The Simanim Tiqqun permits distinct occurrences to
  share a scan. Strand-tagged segments may also share a scan, as with the two
  Decalogue strands on one Jerusalem Crown sheet;
- each stored phrase, re-located in MAM-parsed text, lands exactly at its rec's recorded
  atoms — a differential check of every record against an independent derivation;
- atoms-per-page stays within a sane band, flagging the outliers a misread produces.

The last two arrive with Phase 1: both need the phrase locator and the atom splitter that
the census builds, and neither has data to run on until stop halves exist. Phase 0 built
the rest, and `check` prints how much it verified so a green run that checked nothing would
be visible.

The model cannot express a page error; these lints are what catch wrong *data*. A
boundary placed at the wrong atom has to lie about two adjacent pages consistently to
survive contiguity, and fool the phrase re-location besides. This is the mechanical-lint
shape Ben's test rules allow; no example-based unit tests.

**The cost of exactness is a census, and it is bounded.** Every body page's edges get
read once: ~900–1500 pages per edition, ~5100 in all. That is the price of "a page error
is not possible at the data-model level," paid once per edition, in book-sized chunks
with lints, a chat report and a commit after each chunk (Ben's standing
work-in-responsive-chunks rule). A censused book is exact immediately; everything else
keeps refusing rather than guessing, so partial progress is always safe to use.

## Preconditions for the executing session

- Repos: any full MAM-basics clone (venv at `.venv/Scripts/python.exe`), with its
  product `MAM-parsed/` present (verse counts). Scans at
  `C:/Users/BenDe/OneDrive/Documents/ScansOfBooks` with the five folders named above.
- Worktree-isolable (Ben asked 2026-08-07). Every tracked write is in MAM-basics, so a
  worktree isolates the undertaking fully; the spill is read-only. The scans path is
  absolute and checkout-independent. Since the 2026-09-06 product move,
  `mb_cmn.paths.mam_parsed_path()` selects the MAM-parsed product inside the
  same checkout and fails if its plus inputs are absent. A worktree runs its
  home clone's venv by absolute path, per the global rules.
- Baseline: **915 passed, 5 skipped**, measured 2026-08-07 at `fc23077` from the repo root
  of the primary clone. The 320 this bullet used to cite, from `doc/metsudah-vs-ctr.md`, is
  stale by a wide margin — that figure predates the accgram and CLC code arriving on
  2026-08-01 — so treat the count here as the baseline and `doc/metsudah-vs-ctr.md`'s as
  a historical note. Phase 0 took it to **919**: two tests in the new lint file, and two
  more because `test_entry_point_subcommands.py` parametrizes over the entry points and
  there is now one more. **Re-measured 2026-09-10 at `f92c061c`, in a worktree with
  `REPOS_ROOT` set: 987 passed, 5 skipped, of 992 collected**, so 919 is a historical figure
  now, the suite having gained 68 tests since Phase 0's 924. Re-establish it from the repo
  root with `./.venv/Scripts/python.exe py/main_test.py`,
  and re-measure rather than trust it.
- **A worktree now runs the suite green, as of 2026-08-07 — same 919 passed, 5 skipped,
  with `REPOS_ROOT=C:/Users/BenDe/GitRepos` set.** Until that day it could not, and this
  bullet said so and told a future session to expect the failures. Two separate defects
  caused them, neither anything to do with scan-pages, and both were measured before Phase 0
  wrote a line:
  - `py/mb_cmn/read_books_from_mam_parsed_plus.py` is on the repo `CLAUDE.md`'s
    vendored-file exception list, so its cwd-relative `"../MAM-parsed"` default — which
    neither `REPOS_ROOT` nor `REPO_MAM_PARSED_DIR` reaches — had to stay. The seventeen call
    sites that had been taking that default now pass `mb_cmn.paths.mam_parsed_path()`
    instead, which is the same thing `py/scan_pages/check.py` already did.
  - `py/mb_cmn/provenance.py` built its generated-by breadcrumb from the checkout
    directory's name, which in a worktree is the worktree's, so
    `MAM-simple/doc/versification-differences.md` regenerated as "generated by
    busy-chebyshev-613a3b/py/..." and its differential test failed. `this_repo_name()` now
    resolves the main clone through the worktree's `.git` file.

  So a worktree suite is trustworthy, and an unexplained failure in one is a finding rather
  than the known background noise it used to be. Running the full suite in the home clone
  after merging is still worth doing, but no longer the only way to see a real result.
- Tracked files this undertaking may touch: this doc, `py/main_scan_pages.py`,
  `py/scan_pages/*`, `in/scan-pages/*`, `py/tests/test_scan_pages_index.py`, and
  the scan entry point declarations in `py/tests/test_mega_coverage.py`. **Nothing
  else is expected to change** — no MAM data, no generated artifacts, no sibling repos; an
  unexpected diff elsewhere is a finding.
- No `sys.path` surgery (the entry point in `py/` gives `scan_pages.*` imports for free);
  black on every touched `.py`; commit and push per the global rules; load the
  `hebrew-prose` skill before writing findings prose into this doc (parasha names,
  megillot, "the Simanim Tiqqun" never a bare "Simanim").
- Scan evidence: the executing session reads local image crops or original JPGs to verify
  OCR suggestions and printed page numbers. Batch the paired crops for review.

## Phases (each ends with a chat report and a commit; pause for Ben where marked)

### Phase 1 pilot: exact Obadiah lookup in JC and BHL, 2026-11-02

All four original images were inspected, their printed footer numbers were read,
and the internal page breaks were re-read in native-pixel crops. The source cues
below describe the Obadiah portion of a shared page, not all of that page's text.
No image or crop is stored in this repository.

| Edition | Scan filename | Observed printed page | Obadiah interval in MAM atom positions |
|---|---|---|---|
| `jc1` | `544-A-O.jpg` | 544 | 1:1 atom 1 through 1:9 atom 1 |
| `jc1` | `545-O-Jn.jpg` | 545 | 1:9 atom 2 through the book's final atom |
| `bhl` | `0825-A-O.jpg` | 825 | 1:1 atom 1 through 1:18 atom 2 |
| `bhl` | `0826-O-Jn.jpg` | 826 | 1:18 atom 3 through the book's final atom |

The JC break is between `וחתו` and `גבוריך`; the BHL break is between
`והיה בית` and `יעקב אש`. Those readings were checked at native resolution.

The first page in each edition also contains Amos; the second also contains Jonah.
Those neighboring book portions were uncensused at this pilot checkpoint. Jonah
was subsequently completed in the continuation below; Amos remains uncensused.
The BHL header on page 826
starts its Obadiah range at 1:19, but the actual first running text continues
1:18. The stored boundary follows the running text, not the header.

Use the home clone's interpreter from a worktree. For example:

```powershell
python py/main_scan_pages.py lookup Obadiah 1:9 --edition jc1 --edition bhl
python py/main_scan_pages.py lookup Obadiah 1:9 "גבוריך תימן" --edition jc1
python py/main_scan_pages.py lookup Obadiah 1:18 "יעקב אש" --edition bhl
python py/main_scan_pages.py check
```

An unqualified verse returns every page the verse touches: JC verse 9 returns
544 and 545; BHL verse 18 returns 825 and 826. A unique phrase resolves to the
page of its first atom: the two qualified examples return JC 545 and BHL 826.
The library returns records without rendering or opening anything. The CLI's
stdout contains only local file links; uncensused editions and strands are
reported on stderr. A request with no covered edition exits with status 1.
These commands also passed from outside the checkout.

The census command is `census <edition> <book39> <edge-json>`. Its input is a JSON
array with one entry per body page for that book, in scan order. Each entry has
`page`, an independently observed integer `printed_page`, `note`, and `start`
and `stop` arrays shaped `[chapter, verse, "letters-only cue"]`. The chapter
and verse identify the cue's first atom for a start, or last atom for a stop;
matching the cue derives its atom number. A cue may span neighboring verses,
but must match uniquely with that endpoint in the given verse and must lie
entirely within its observed page interval. Adoption checks all of the book's pages and
its first and last atoms before writing anything. The stored records retain
both cues; the input need not become a second tracked copy.

The initial body segment explicitly lists its completed `bkids` and their page
identities. It may cover only the Obadiah portions of its boundary pages. A later
whole-book batch can extend this contiguous body run in either direction;
adopting a distant book with intervening uncensused body pages is refused.
This preserves the existing plan's single contiguous body segment while making
partial coverage explicit. Lookup never treats an unread seed as coverage.

The first-phase text projection accepts Scripture strings, the target of a
`נוסח` note, vowel alternatives whose consonantal atoms agree, the explicit
legarmeh marker `מ:לגרמיה-2` and paseq `מ:פסק` as boundaries without atoms, and the main
one-atom form of the modern trivial ketiv/qere template, matching MAM-simple.
The Micah continuation adds ordinary ketiv/qere when both forms are one atom,
using the qere spelling at that common position. Ezekiel adds the named
vowel-alternative wrapper inside such a form, only with string alternatives
whose consonantal atoms agree and preserve a single slot. The Nahum continuation adds
the special-letter word wrapper and small-letter template; Malachi adds the
explicit large-letter template. All retain their Scripture parameter without
inserting a word boundary. Hosea adds the named `פפ` paragraph-break template,
which contributes a separator while its optional annotation contributes no
Scripture. Ezekiel also supports the explicitly named special two-word
ketiv/qere subtype with exactly two ordered atoms in both forms, and the
matching one-atom written-but-not-read form. A read-but-not-written word
contributes no atom, following the maintained written-atom reader; its
matching one-atom display/reading forms are checked before omission.
The four native-verified unequal forms at Ezekiel 8:6 and 9:11 and
Jeremiah 6:29 and 18:3 select the maintained qere pair and declare
both canonical atoms an indivisible source-written-word span. The template
subtype and both consonantal forms must match exactly; unknown forms and
ambiguous span locations are refused. Census, check and lookup reject a
page start or end inside a mapped pair. The named two-word special subtype
also admits an explicit parameterless paseq between its two qere atoms;
other nested forms refuse. The named three-samekh break is a separator
without an atom, following the maintained definitions. Other multi-atom ketiv/qere,
unimplemented templates and named Decalogue strands remain unsupported.
Extending those cases needs explicit source alignment;
template names or argument shapes are not grounds for guessing it. An
atoms-per-page advisory band remains deferred until representative full-page
censuses exist. This pilot does not claim that every planned Phase 1 feature
is finished.

Verification: the focused scan-page and entry-point checks passed (six tests).
An independent comparison against MAM-simple covers every verse and atom of
the adopted book. Every source edge cue resolves back to its recorded page.
Additional direct checks confirmed both split verses, phrase-qualified hits,
uncensused and ambiguous-query refusals, failed-census write neutrality,
idempotent census regeneration, and cwd-independent CLI output. `survey` now
refuses before overwriting any adopted census; census-preserving inventory
refresh is not yet implemented. `check` validates without reading the scans.

### Jonah continuation, 2026-11-02

The authorized next bounded batch completed Jonah in both editions. The four
additional original images were inspected, and native crops checked both sides
of each internal page break. The beginning and end of the book were also checked
at native size. Existing Obadiah coverage remains valid.

| Edition | Scan filename | Observed printed page | Jonah interval in MAM atom positions |
|---|---|---|---|
| `jc1` | `545-O-Jn.jpg` | 545 | 1:1 atom 1 through 1:14 atom 8 |
| `jc1` | `546-Jn.jpg` | 546 | 1:14 atom 9 through 4:8 atom 17 |
| `jc1` | `547-Jn-Mi.jpg` | 547 | 4:8 atom 18 through 4:11 atom 23 |
| `bhl` | `0826-O-Jn.jpg` | 826 | 1:1 atom 1 through 1:12 atom 1 |
| `bhl` | `0827-Jn.jpg` | 827 | 1:12 atom 2 through 3:7 atom 5 |
| `bhl` | `0828-Jn.jpg` | 828 | 3:7 atom 6 through 4:11 atom 23 |

The JC breaks are after `אל נא` and `נפשו`, with the next pages starting
`נאבדה בנפש האיש הזה` and `למות ויאמר`. BHL page 826 ends with the opening
`ויאמר` of 1:12; page 827 starts `אליהם שאוני` despite its header beginning
at 1:13. Page 827 ends with `מטעם המלך` in 3:7; page 828 starts `וגדליו לאמר`
despite its header beginning at 3:8. The final cue in both editions is
`ובהמה רבה`. The shared Micah portion of JC page 547 is not indexed yet.

For example, `lookup Jonah 1:12 --edition bhl` returns 826 and 827, while adding
the phrase `אליהם שאוני` returns only 827. Likewise, unqualified BHL 3:7 and JC
1:14 and 4:8 return both pages, with phrase-qualified lookups resolving to the
correct later page. All four breaks were checked directly.

The independent MAM-simple comparison now checks all 48 Jonah verses and 688
Jonah atoms as well as Obadiah. The six focused tests passed. Direct checks
confirmed every split above, phrase resolution, idempotent Jonah regeneration,
and the earlier Obadiah/refusal/write-neutrality checks. The full suite and mega
were not run for this isolated bounded batch under the focused-check policy.
This continuation does not authorize or imply a large census without the
first-book record-shape review below.

### Micah continuation, 2026-11-02

All ten Micah book/page portions were inspected. Nine original images were new
to this batch; shared JC 547 was re-read at the Micah opening and its final
lines. Native-pixel crops verified every page edge, the book transitions and
the four ordinary ketiv/qere positions. Printed footer numbers were read
separately from filenames. No image or crop is stored in this repository.

| Edition | Scan filename | Observed printed page | Micah interval in MAM atom positions |
|---|---|---|---|
| `jc1` | `547-Jn-Mi.jpg` | 547 | 1:1 atom 1 through 2:10 atom 3 |
| `jc1` | `548-Mi.jpg` | 548 | 2:10 atom 4 through 4:9 atom 13 |
| `jc1` | `549-Mi.jpg` | 549 | 4:9 atom 14 through 6:10 atom 8 |
| `jc1` | `550-Mi-Na.jpg` | 550 | 6:10 atom 9 through 7:20 atom 10 |
| `bhl` | `0829-Mi.jpg` | 829 | 1:1 atom 1 through 2:5 atom 3 |
| `bhl` | `0830-Mi.jpg` | 830 | 2:5 atom 4 through 3:11 atom 15 |
| `bhl` | `0831-Mi.jpg` | 831 | 3:11 atom 16 through 5:2 atom 11 |
| `bhl` | `0832-Mi.jpg` | 832 | 5:2 atom 12 through 6:8 atom 19 |
| `bhl` | `0833-Mi.jpg` | 833 | 6:9 atom 1 through 7:16 atom 4 |
| `bhl` | `0834-Mi-Na.jpg` | 834 | 7:16 atom 5 through 7:20 atom 10 |

BHL's headers on 830, 831, 832 and 834 begin at 2:6, 3:12, 5:3 and 7:17
respectively, but their actual opening text continues the preceding verse.
JC 549 begins with the final atom of 4:9, `כיולדה`; JC 550 begins with the
final atom of 6:10, `זעומה`. A verse-only page boundary would miss these words.
The ordinary body coverage reached Micah's end at this checkpoint. The Nahum
portions of JC 550 and BHL 834 were completed in the following continuation.

Micah's ordinary ketiv/qere occurs at 1:3, 1:8, 1:10 and 3:2. In both editions
each form occupies one word position, verified in the images. The text reader
accepts only the two explicit ordinary template names `כו״ק` and `קו״כ`,
validates their current schema and requires one atom in each form. It uses
parameter 2, the qere in either display order, matching the independent
MAM-simple `kq-q` child. Phrase lookup therefore uses `במתי`, `שולל`,
`התפלשי` and `רע` at those four positions; ketiv aliases are not implemented.
Multi-atom forms still refuse, even when their atom counts agree. This batch
does not choose an alignment rule for them.

All 105 Micah verses and 1,396 atoms agree with the independent MAM-simple
export. The six focused tests passed. Direct checks covered all seven
within-verse splits, phrase-qualified lookups including a phrase spanning a
page break, the complete-verse boundary at BHL 832/833, all four qere phrases
in both editions, and idempotent census regeneration. The full suite and
mega were not run under the focused-check policy. This remains a bounded
continuation before the large-census review boundary below.

### Nahum continuation, 2026-11-02

All six Nahum portions were read, including four additional original images
and the shared pages JC 550 and BHL 834. Native-pixel crops verify both page
edges, the word at 1:3 and the book boundaries. Printed footers were checked
separately from scan filenames. No image or crop is stored in this repository.

| Edition | Scan filename | Observed printed page | Nahum interval in MAM atom positions |
|---|---|---|---|
| `jc1` | `550-Mi-Na.jpg` | 550 | 1:1 atom 1 through 1:6 atom 1 |
| `jc1` | `551-Na.jpg` | 551 | 1:6 atom 2 through 3:11 atom 9 |
| `jc1` | `552-Na-Hb.jpg` | 552 | 3:11 atom 10 through 3:19 atom 18 |
| `bhl` | `0834-Mi-Na.jpg` | 834 | 1:1 atom 1 through 2:3 atom 1 |
| `bhl` | `0835-Na.jpg` | 835 | 2:3 atom 2 through 3:11 atom 8 |
| `bhl` | `0836-Na-Hb.jpg` | 836 | 3:11 atom 9 through 3:19 atom 18 |

JC 550 ends with only the first atom of 1:6, `לפני`; JC 552 begins with only
the last atom of 3:11, `מאויב`. BHL 835 and 836 begin with continuations of
2:3 and 3:11 although their headers start at 2:4 and 3:12 respectively.
The Habakkuk portions of JC 552 and BHL 836 were uncensused at this checkpoint;
the following continuation completed them.

Nahum 1:3 contains a special-letter word wrapper (`מ:אות-מיוחדת-במילה`)
with a nested small-letter template (`מ:אות-ק`). Their documented Scripture
parameter is parameter 1. The reader validates these two explicit schemas and
recurses into that parameter, joining `ב`, `ס` and `ופה` within one atom,
`בסופה`. Descriptive fields contribute no text. This follows the existing
MAM projection definitions and agrees with the independent MAM-simple
`slh-word` / `letter-small` structure. It makes no inference about the printed
letter's size. Other unfamiliar templates and multi-atom ketiv/qere still
refuse explicitly.

BHL 834 ends with the first `כי` of 2:3. That verse contains two occurrences,
so a one-word cue fails the uniqueness check. Its visible preceding words
give the unique stop cue `אמץ כח מאד כי`, crossing 2:2 into 2:3. The locator
now supports such cross-verse cues: a start reference anchors the phrase's
first atom, and a stop reference anchors its last. Both complete phrase spans
must remain inside the recorded page. No new record fields or exception to
unique matching is needed. Phrase lookup anchors its first atom's verse,
so `lookup Nahum 2:2 "אמץ כח מאד כי" --edition bhl` returns 834;
`lookup Nahum 2:3 "כי" --edition bhl` still refuses as ambiguous.

All 47 Nahum verses and 558 atoms agree with the independent MAM-simple
export. Six focused tests passed, now checking every adopted source cue as a
full position span. Direct checks cover all four within-verse splits,
qualified lookups, the intact one-atom word at 1:3, a phrase crossing a page
break, the cross-verse stop cue, repeated short-phrase refusal and idempotent
census regeneration. The full suite and mega were not run under the ordinary
focused-check policy. The large-census review boundary below still applies.

### Habakkuk continuation, 2026-11-02

All five Habakkuk portions were read, including three additional original
images and the shared pages JC 552 and BHL 836. Native-pixel crops verify
each start/stop cue and the book boundaries. Printed footers were checked
separately from scan filenames. No image or crop is stored in this repository.

| Edition | Scan filename | Observed printed page | Habakkuk interval in MAM atom positions |
|---|---|---|---|
| `jc1` | `552-Na-Hb.jpg` | 552 | 1:1 atom 1 through 2:7 atom 9 |
| `jc1` | `553-Hb-Ts.jpg` | 553 | 2:8 atom 1 through 3:19 atom 11 |
| `bhl` | `0836-Na-Hb.jpg` | 836 | 1:1 atom 1 through 1:13 atom 6 |
| `bhl` | `0837-Hb.jpg` | 837 | 1:13 atom 7 through 2:18 atom 2 |
| `bhl` | `0838-Hb.jpg` | 838 | 2:18 atom 3 through 3:19 atom 11 |

JC's break falls between the complete verses 2:7 and 2:8. BHL 837 and 838
begin with continuations of 1:13 and 2:18 although their headers start at
1:14 and 2:19 respectively. BHL 837 ends with just `מה הועיל`, the first two
atoms of 2:18. The Zephaniah portion of JC 553 was uncensused at this
checkpoint; the following continuation completed it.

The existing reader projects all 56 Habakkuk verses and 671 atoms without a
new template rule; the complete stream agrees with the independent MAM-simple
export. Six focused tests passed. Direct checks cover both BHL within-verse
splits and their unique phrase hits, JC's complete-verse boundary, a phrase
spanning a BHL page break, and idempotent census regeneration in both editions.
The full suite and mega were not run under the ordinary focused-check policy.
The large-census review boundary below still applies.

### Zephaniah continuation, 2026-11-03

All six Zephaniah portions were read, including five additional original
images and the shared page JC 553. Native-pixel crops verify both page edges,
book transitions and the adjacent words at 3:15. Printed footers were checked
separately from scan filenames. No image or crop is stored in this repository.
The internal book ID used by the commands and index is `Tsefaniah`.

| Edition | Scan filename | Observed printed page | Zephaniah interval in MAM atom positions |
|---|---|---|---|
| `jc1` | `553-Hb-Ts.jpg` | 553 | 1:1 atom 1 through 1:1 atom 14 |
| `jc1` | `554-Ts.jpg` | 554 | 1:1 atom 15 through 2:11 atom 16 |
| `jc1` | `555-Ts-Hg.jpg` | 555 | 2:12 atom 1 through 3:20 atom 21 |
| `bhl` | `0839-Ts.jpg` | 839 | 1:1 atom 1 through 2:2 atom 2 |
| `bhl` | `0840-Ts.jpg` | 840 | 2:2 atom 3 through 3:7 atom 1 |
| `bhl` | `0841-Ts-Hg.jpg` | 841 | 3:7 atom 2 through 3:20 atom 21 |

JC 553 ends within the opening verse, after `חזקיה`; JC 554 continues with
`בימי`. JC's next break is between the complete verses 2:11 and 2:12.
BHL 840 and 841 continue 2:2 and 3:7 although their headers start at 2:3 and
3:8 respectively. BHL 840 ends with only the first atom of 3:7, `אמרתי`.
The Haggai portions of JC 555 and BHL 841 were uncensused at this checkpoint;
the following continuation completed them.

The existing maintained rules in `mb_cmn/template_names.py`'s
`NO_ATOM_TMPL_NAMES` and `hkq_cmn/qere_projection.py` establish that the
explicit paseq template `מ:פסק` separates its neighbors without contributing
an atom. The scan-page reader validates its parameterless schema and emits
a separator, just as for its supported legarmeh marker. This preserves
`ישראל` and `יהוה` as distinct atoms 7 and 8 at 3:15; dropping the template
without a separator would join them. The independent MAM-simple export
represents the boundary as `lp-paseq`. This adopts the maintained convention;
it introduces no new editorial interpretation or generic template fallback.

All 53 Zephaniah verses and 767 atoms agree with MAM-simple. Six focused
tests passed. Direct checks cover all three within-verse splits, unique
phrase hits, JC's whole-verse boundary, a phrase crossing a BHL page break,
the intact adjacent words at 3:15 in both editions, and idempotent census
regeneration. The full suite and mega were not run under the ordinary
focused-check policy. The large-census review boundary below still applies.

### Haggai continuation, 2026-11-03

All seven Haggai portions were read, including five additional original
images and the shared pages JC 555 and BHL 841. Native-pixel crops verify
both page edges and the book transitions. Printed footer numbers were checked
separately from scan filenames. No image or crop is stored in this repository.

| Edition | Scan filename | Observed printed page | Haggai interval in MAM atom positions |
|---|---|---|---|
| `jc1` | `555-Ts-Hg.jpg` | 555 | 1:1 atom 1 through 1:2 atom 8 |
| `jc1` | `556-Hg.jpg` | 556 | 1:2 atom 9 through 2:12 atom 14 |
| `jc1` | `557-Hg-Zc.jpg` | 557 | 2:12 atom 15 through 2:23 atom 20 |
| `bhl` | `0841-Ts-Hg.jpg` | 841 | 1:1 atom 1 through 1:2 atom 4 |
| `bhl` | `0842-Hg.jpg` | 842 | 1:2 atom 5 through 2:4 atom 14 |
| `bhl` | `0843-Hg.jpg` | 843 | 2:4 atom 15 through 2:22 atom 13 |
| `bhl` | `0844-Hg-Zc.jpg` | 844 | 2:22 atom 14 through 2:23 atom 20 |

All five internal page breaks split verses. BHL 842, 843 and 844 continue
1:2, 2:4 and 2:22 although their headers begin at 1:3, 2:5 and 2:23.
The ending formula `נאם יהוה צבאות` occurs twice in 2:23, so the observed
stop cue is the longer unique `כי בך בחרתי נאם יהוה צבאות`. The shorter
formula still refuses as an ambiguous phrase query. The Zechariah portions
of JC 557 and BHL 844 were uncensused at that checkpoint.

The existing reader projects all 38 Haggai verses and 600 atoms without a
new rule; the entire stream agrees with MAM-simple. Six focused tests passed.
Direct checks cover every split, unique phrase hits, a phrase crossing a
page break, refusal of the repeated short formula, and idempotent census
regeneration in both editions. The full suite and mega were not run under
the ordinary focused-check policy. The large-census review boundary below
still applies.

The next natural adjacent group at that checkpoint was Zechariah and Malachi,
completing the forward end of the Twelve. Grouping their shared images does
not change the whole-book adoption gates or per-page native verification.

### Zechariah continuation, 2026-11-03

All twenty-one Zechariah portions were read in native edge bands, including
nineteen additional original images and the shared Haggai pages JC 557 and
BHL 844. Book-transition layouts were checked in full-page previews. Printed
footers were checked independently of filenames. Each cue is unique in the
whole book and lies entirely within its source page. The private evidence
retains source hashes, dimensions, crop coordinates and navigation pointers.

| Edition | Scan filename | Observed printed page | Zechariah interval in MAM atom positions |
|---|---|---:|---|
| JC | `557-Hg-Zc.jpg` | 557 | 1:1 atom 1 through 1:12 atom 13 |
| JC | `558-Zc.jpg` | 558 | 1:12 atom 14 through 3:7 atom 6 |
| JC | `559-Zc.jpg` | 559 | 3:7 atom 7 through 5:11 atom 12 |
| JC | `560-Zc.jpg` | 560 | 6:1 atom 1 through 7:14 atom 3 |
| JC | `561-Zc.jpg` | 561 | 7:14 atom 4 through 8:23 atom 12 |
| JC | `562-Zc.jpg` | 562 | 8:23 atom 13 through 10:12 atom 3 |
| JC | `563-Zc.jpg` | 563 | 10:12 atom 4 through 12:8 atom 17 |
| JC | `564-Zc.jpg` | 564 | 12:8 atom 18 through 14:10 atom 22 |
| JC | `565-Zc-Ma.jpg` | 565 | 14:10 atom 23 through 14:21 atom 24 |
| BHL | `0844-Hg-Zc.jpg` | 844 | 1:1 atom 1 through 1:14 atom 1 |
| BHL | `0845-Zc.jpg` | 845 | 1:14 atom 2 through 2:17 atom 2 |
| BHL | `0846-Zc.jpg` | 846 | 2:17 atom 3 through 4:9 atom 6 |
| BHL | `0847-Zc.jpg` | 847 | 4:9 atom 7 through 6:5 atom 2 |
| BHL | `0848-Zc.jpg` | 848 | 6:5 atom 3 through 7:7 atom 18 |
| BHL | `0849-Zc.jpg` | 849 | 7:8 atom 1 through 8:12 atom 16 |
| BHL | `0850-Zc.jpg` | 850 | 8:12 atom 17 through 9:8 atom 4 |
| BHL | `0851-Zc.jpg` | 851 | 9:8 atom 5 through 10:10 atom 5 |
| BHL | `0852-Zc.jpg` | 852 | 10:10 atom 6 through 11:17 atom 10 |
| BHL | `0853-Zc.jpg` | 853 | 11:17 atom 11 through 13:2 atom 6 |
| BHL | `0854-Zc.jpg` | 854 | 13:2 atom 7 through 14:10 atom 7 |
| BHL | `0855-Zc-Ma.jpg` | 855 | 14:10 atom 8 through 14:21 atom 24 |

Seven of eight JC breaks and ten of eleven BHL breaks split verses. The BHL
headers omit the opening continuations on 845 (1:14), 846 (2:17), 847 (4:9),
848 (6:5), 850 (8:12), 851 (9:8), 852 (10:10), 853 (11:17), 854 (13:2) and
855 (14:10); 849 begins at 7:8, matching its header. Headers alone would miss
these first atoms. JC 565 and BHL 855 also open Malachi, uncensused at that
checkpoint; the following continuation completed those portions.

The existing reader projects all 211 verses and 3,127 atoms, independently
matching MAM-simple. Six focused tests passed (30 deselected); the catalog
check reports five editions, 5,720 pages, 205 records and two segments without
problems. Direct checks cover all seventeen within-verse breaks, qualified and
cross-page phrase lookup, refusal of the twice-occurring word in 14:9,
and idempotent regeneration. Initial transcription slips and a repeated short
cue were rejected before any index write; lengthened, source-visible cues
resolve uniquely. No projection rule or record field changed.

### Malachi continuation, 2026-11-03

All eight Malachi portions were read in native edge bands and full-page
previews, including six additional images and shared JC 565/BHL 855.
Printed footers and BHL headers were checked separately from filenames.
Private evidence retains exact original identities, hashes and crop boxes.

| Edition | Scan filename | Observed printed page | Malachi interval in MAM atom positions |
|---|---|---:|---|
| JC | `565-Zc-Ma.jpg` | 565 | 1:1 atom 1 through 1:12 atom 11 |
| JC | `566-Ma.jpg` | 566 | 1:13 atom 1 through 3:5 atom 10 |
| JC | `567-Ma.jpg` | 567 | 3:5 atom 11 through 3:24 atom 15 |
| BHL | `0855-Zc-Ma.jpg` | 855 | 1:1 atom 1 through 1:3 atom 8 |
| BHL | `0856-Ma.jpg` | 856 | 1:3 atom 9 through 2:5 atom 8 |
| BHL | `0857-Ma.jpg` | 857 | 2:5 atom 9 through 3:4 atom 4 |
| BHL | `0858-Ma.jpg` | 858 | 3:4 atom 5 through 3:21 atom 15 |
| BHL | `0859-Ma.jpg` | 859 | 3:22 atom 1 through 3:24 atom 15 |

One of two JC breaks and three of four BHL breaks split verses. BHL 856,
857 and 858 begin with continuations of 1:3, 2:5 and 3:4; their headers
start at 1:4, 2:6 and 3:5. BHL 859 begins at 3:22, matching its header.

Malachi 3:22 contains the explicit large-letter template `מ:אות-ג` within
`SLH_WORD`. Its maintained `IN_WORD_TMPL_NAMES` membership and exact
parameter-1 schema establish its contribution. The reader now validates and
recurses into that parameter, preserving the zayin in `זכרו` as one atom.
The independent MAM-simple comparison handles its explicit `letter-large`
node and agrees on all 55 verses and 876 atoms. This projection says nothing
about a source edition's printed letter size.

BHL 859 prints 3:23 again, unnumbered, after 3:24. Its record's stop cue
marks the canonical 3:24 ending, and its note preserves the following
repetition. Both occurrences of 3:23 are on the same page, so verse-to-page
lookup remains exact; this index has no occurrence coordinates. Following
`mb_cmn/mam_json_verses.py`, the independent comparison explicitly validates
and excludes MAM-simple's `good-ending` node from the final verse's atoms.
It contributes no additional verse or atom interval. JC 567 ends with 3:24
without that following repetition.

Six focused tests pass (30 deselected), including complete independent atom
comparison; the catalog check reports five editions, 5,720 pages, 211 records
and two segments without problems. Direct checks cover all four within-verse
splits, qualified and cross-page lookups, ambiguous-phrase refusal, intact
3:22 word/lookup, both final verses and idempotent regeneration. Black and
whitespace checks pass. The full suite and mega were not run under the
ordinary focused-check policy. No main integration or deployment occurred.
The large-census review boundary below still applies.

### Amos continuation, 2026-11-03

All 15 Amos portions were read in native edge bands, including
13 additional images. Full-page previews were used at book
transitions. Printed footer numbers and BHL running headers were read
separately from filenames. Exact original identities, hashes and crop boxes
are retained privately.

| Edition | Scan filename | Observed printed page | Amos interval in MAM atom positions |
|---|---|---:|---|
| JC | `539-Jl-A.jpg` | 539 | 1:1 atom 1 through 1:14 atom 10 |
| JC | `540-A.jpg` | 540 | 1:14 atom 11 through 3:12 atom 13 |
| JC | `541-A.jpg` | 541 | 3:12 atom 14 through 5:11 atom 17 |
| JC | `542-A.jpg` | 542 | 5:11 atom 18 through 7:2 atom 10 |
| JC | `543-A.jpg` | 543 | 7:2 atom 11 through 8:13 atom 3 |
| JC | `544-A-O.jpg` | 544 | 8:13 atom 4 through 9:15 atom 14 |
| BHL | `0817-Jl-A.jpg` | 817 | 1:1 atom 1 through 1:10 atom 2 |
| BHL | `0818-A.jpg` | 818 | 1:10 atom 3 through 2:13 atom 7 |
| BHL | `0819-A.jpg` | 819 | 2:13 atom 8 through 4:2 atom 9 |
| BHL | `0820-A.jpg` | 820 | 4:2 atom 10 through 5:6 atom 14 |
| BHL | `0821-A.jpg` | 821 | 5:7 atom 1 through 6:2 atom 17 |
| BHL | `0822-A.jpg` | 822 | 6:2 atom 18 through 7:10 atom 11 |
| BHL | `0823-A.jpg` | 823 | 7:10 atom 12 through 8:11 atom 17 |
| BHL | `0824-A.jpg` | 824 | 8:11 atom 18 through 9:14 atom 2 |
| BHL | `0825-A-O.jpg` | 825 | 9:14 atom 3 through 9:15 atom 14 |

All five JC breaks and seven of eight BHL breaks split verses. BHL headers omit opening continuations on 818 (1:10), 819 (2:13), 820 (4:2), 822 (6:2), 823 (7:10), 824 (8:11) and 825 (9:14). BHL 821 begins at 5:7, matching its header. Shared JC 539/BHL 817 still contain uncensused Joel; the Obadiah portions of JC 544/BHL 825 were already indexed.

No new projection rule was needed; all 146 verses and 2,042 atoms match independent MAM-simple.

Six focused tests passed (30 deselected), including complete independent atom comparison. Direct checks cover all twelve within-verse breaks, qualified and cross-page lookup, repeated-atom refusal and idempotent adoption. Cue checks rejected three transcription slips before the first index write; the corrected source-visible cues are unique across the book. The full suite and mega were omitted under the ordinary focused-check policy. The catalog check reports five editions, 5,720 pages, 224 records and two segments without problems. No main integration or deployment occurred. The large-census review boundary below still applies.

### Joel continuation, 2026-11-03

All 9 Joel portions were read in native edge bands, including
7 additional images. Full-page previews were used at book
transitions. Printed footer numbers and BHL running headers were read
separately from filenames. Exact original identities, hashes and crop boxes
are retained privately.

| Edition | Scan filename | Observed printed page | Joel interval in MAM atom positions |
|---|---|---:|---|
| JC | `536-Ho-Jl.jpg` | 536 | 1:1 atom 1 through 1:3 atom 1 |
| JC | `537-Jl.jpg` | 537 | 1:3 atom 2 through 2:15 atom 5 |
| JC | `538-Jl.jpg` | 538 | 2:15 atom 6 through 4:10 atom 1 |
| JC | `539-Jl-A.jpg` | 539 | 4:10 atom 2 through 4:21 atom 7 |
| BHL | `0813-Ho-Jl.jpg` | 813 | 1:1 atom 1 through 1:6 atom 11 |
| BHL | `0814-Jl.jpg` | 814 | 1:6 atom 12 through 2:8 atom 9 |
| BHL | `0815-Jl.jpg` | 815 | 2:8 atom 10 through 2:27 atom 7 |
| BHL | `0816-Jl.jpg` | 816 | 2:27 atom 8 through 4:16 atom 6 |
| BHL | `0817-Jl-A.jpg` | 817 | 4:16 atom 7 through 4:21 atom 7 |

All three JC breaks and all four BHL breaks split verses. JC 536 ends at 1:3 atom 1, and JC 538 ends at 4:10 atom 1; each following page continues that verse. BHL headers omit opening continuations on 814 (1:6), 815 (2:8), 816 (2:27) and 817 (4:16). JC 536 and BHL 813 still contain uncensused Hosea; Amos portions on JC 539/BHL 817 are already indexed.

No new projection rule was needed; all 73 verses and 957 atoms match independent MAM-simple.

Six focused tests passed (30 deselected), including complete independent atom comparison. Direct checks cover all seven within-verse breaks, qualified and cross-page lookup, repeated-atom refusal and idempotent adoption. The cue check rejected a missing initial vav before any index write; the corrected source-visible cue is unique. The full suite and mega were omitted under the ordinary focused-check policy. The catalog check reports five editions, 5,720 pages, 231 records and two segments without problems. No main integration or deployment occurred. The large-census review boundary below still applies.

### Hosea continuation, 2026-11-03

All 15 Hosea portions were read in native edge bands, including
13 additional images. Full-page previews were used at book
transitions. Printed footer numbers and BHL running headers were read
separately from filenames. Exact original identities, hashes and crop boxes
are retained privately.

| Edition | Scan filename | Observed printed page | Hosea interval in MAM atom positions |
|---|---|---:|---|
| JC | `531-Ho.jpg` | 531 | 1:1 atom 1 through 2:19 atom 1 |
| JC | `532-Ho.jpg` | 532 | 2:19 atom 2 through 5:1 atom 17 |
| JC | `533-Ho.jpg` | 533 | 5:1 atom 18 through 7:13 atom 5 |
| JC | `534-Ho.jpg` | 534 | 7:13 atom 6 through 9:17 atom 9 |
| JC | `535-Ho.jpg` | 535 | 10:1 atom 1 through 12:8 atom 6 |
| JC | `536-Ho-Jl.jpg` | 536 | 12:9 atom 1 through 14:10 atom 16 |
| BHL | `0805-Ho.jpg` | 805 | 1:1 atom 1 through 2:10 atom 8 |
| BHL | `0806-Ho.jpg` | 806 | 2:10 atom 9 through 3:5 atom 2 |
| BHL | `0807-Ho.jpg` | 807 | 3:5 atom 3 through 5:4 atom 2 |
| BHL | `0808-Ho.jpg` | 808 | 5:4 atom 3 through 7:3 atom 3 |
| BHL | `0809-Ho.jpg` | 809 | 7:3 atom 4 through 8:13 atom 10 |
| BHL | `0810-Ho.jpg` | 810 | 8:13 atom 11 through 10:3 atom 15 |
| BHL | `0811-Ho.jpg` | 811 | 10:4 atom 1 through 11:10 atom 11 |
| BHL | `0812-Ho.jpg` | 812 | 11:11 atom 1 through 13:10 atom 12 |
| BHL | `0813-Ho-Jl.jpg` | 813 | 13:10 atom 13 through 14:10 atom 16 |

Three of five JC breaks and six of eight BHL breaks split verses. BHL headers omit opening continuations on 806 (2:10), 807 (3:5), 808 (5:4), 809 (7:3), 810 (8:13) and 813 (13:10); 811 and 812 match their opening references, 10:4 and 11:11. All shared Joel portions are already indexed, so every listed book on the Twelve's source images is now censused.

The explicit פפ rule follows maintained WHITESPACE_TMPL_NAMES/NO_ATOM_TMPL_NAMES and the current optional parameter-1 schema. It emits a separator and excludes the annotation; independent MAM-simple represents this as spi-pe2. Hosea 1:2 retains בהושע and ויאמר as separate atoms 4 and 5, with 21 atoms and no annotation words. All 197 verses and 2,381 atoms agree with independent MAM-simple. No generic fallback or new editorial convention was introduced.

Six focused tests passed (30 deselected), including complete independent atom comparison. Direct checks cover all nine within-verse breaks, qualified and cross-page lookup, repeated-atom refusal and idempotent adoption. The annotated-break check confirms separate adjacent words, excludes annotation atoms, and refuses an unknown template name or invalid parameter schema. Black and catalog/whitespace checks passed. Cue checks rejected transcription slips before any index write. The full suite and mega were omitted under the ordinary focused-check policy. The catalog check reports five editions, 5,720 pages, 244 records and two segments without problems. No main integration or deployment occurred. The large-census review boundary below still applies.

### Ezekiel completion, 2026-11-03

Ten bounded native-inspection checkpoints complete all 49 JC and 70 BHL
ordinary-body portions of Ezekiel. The final opening group adds these
directly observed intervals; earlier checkpoints supply every later page.

| Edition | Scan image | Printed page | Observed interval |
|---|---|---:|---|
| JC | `481-Ee.jpg` | 481 | 1:1 atom 1 through 1:28 atom 9 |
| JC | `482-Ee.jpg` | 482 | 1:28 atom 10 through 3:16 atom 1 |
| JC | `483-Ee.jpg` | 483 | 3:16 atom 2 through 4:14 atom 1 |
| BHL | `0733-Ee.jpg` | 733 | 1:1 atom 1 through 1:21 atom 9 |
| BHL | `0734-Ee.jpg` | 734 | 1:21 atom 10 through 2:10 atom 5 |
| BHL | `0735-Ee.jpg` | 735 | 2:10 atom 6 through 3:19 atom 5 |
| BHL | `0736-Ee.jpg` | 736 | 3:19 atom 6 through 4:9 atom 10 |

BHL headers omit the physical opening continuations on 734 (1:21),
735 (2:10) and 736 (3:19). The body text supplies the exact boundaries.
The seven new portions join the previously inspected chapter-4 continuations
without gaps. Printed page numbers were checked separately from image identities.

The native forms and maintained selected-qere semantics establish one written
word corresponding to two canonical qere atoms at 8:6 (atoms 7-8) and 9:11
(atoms 12-13). JC486/BHL741 contain the first whole pair; JC487/BHL742 contain
the second. Both native written forms and their qere annotations were already
inspected in the preceding checkpoints, and those originals were rehashed.
Only the exact two subtype/form combinations are admitted. Protected spans
propagate through the selected Scripture target, including 9:11's enclosing
note; documentation contributes no atoms. A repeated pair within a verse
is refused rather than assigned an occurrence. This closes the four partial
physical pages without changing the older fragment observations.

All 1,273 verses / 18,732 atoms match the independently decoded MAM-simple
export. Whole-book partitions pass 117 adjacent joins and 107 split-verse
checks. Four deliberately invalid page partitions, one per mapping and edition,
remain canonically contiguous but split a protected pair; all are rejected.
Fourteen malformed-form checks and two ambiguous-span checks also refuse.
Each edition refuses 1,131 repeated-atom queries. Original scans and detailed
source provenance remain private; no image enters either repository.

The whole book is now available through `lookup` on the research branch.
The catalog check passes for five editions, 5,720 pages, 361 records and two
segments. Eight focused tests passed (30 deselected, 122.55 seconds), covering
every adopted edge, independent atom agreement and the invalid-boundary
regression. Black and whitespace checks passed. Full suite and mega remain
deferred under the ordinary focused-check policy. Universal completion still
requires 26 ordinary-body books per edition, source-classification reconciliation,
strand handling and the deferred refresh/density work. Main integration and
deployment are separate from this research-branch adoption.

### Jeremiah completion, 2026-11-03

The three opening portions completed the whole-book census.
All **136 Jeremiah portions** are now available through `lookup` on the
isolated research branch, following explicit approval. Each edition covers
**1,364 verses / 21,833 canonical atoms**, from 1:1 atom 1 through 52:34
atom 17, with no gaps or overlaps.

| Edition | Adopted Jeremiah portions | First scan | Last scan |
|---|---:|---|---|
| JC | 56 | `425-Je.jpg` | `480-Je.jpg` |
| BHL | 80 | `0651-Je.jpg` | `0730-Je.jpg` |

The final opening pages are JC 425 (1:1 atom 1 through 2:8 atom 5),
BHL 651 (1:1 atom 1 through 1:19 atom 3) and BHL 652 (1:19 atom 4
through 2:20 atom 17). Their running Scripture, printed numbers and
continuations were inspected directly. Printed header ranges do not replace
body boundaries. Canonical cues retain the verified source-to-MAM atom
correspondences; source orthography or numbering can differ from the query.
Original scans and detailed source provenance remain private.

The exact one-written-word/two-reading-word mappings at 6:29 and 18:3
remain indivisible. Both atoms of each pair stay on the same source page;
an internal page start or stop is rejected. Selected Scripture targets,
ordinary one-word qere and read-without-written-word behavior retain their
existing maintained semantics. Unknown or ambiguous forms still refuse.
No projection or lookup implementation changed for adoption.

Whole-book partitions preserve every verified interval and pass **134 adjacent
joins / 120 split-verse checks**. Each atom belongs to exactly one page per
edition. Independent MAM-simple comparison agrees on the complete book.
Lookup supports unqualified verses, unique phrases and lone unique atoms;
ambiguous repeated-atom queries still refuse. For example:

```powershell
python py/main_scan_pages.py lookup Jeremiah 1:19 --edition jc1 --edition bhl
python py/main_scan_pages.py lookup Jeremiah 6:29 --edition jc1 --edition bhl
python py/main_scan_pages.py lookup Jeremiah 39:13 --edition jc1 --edition bhl
```

Accepted coverage is now **14 books / 3,687 verses per edition**. Across the
five catalogs there are **5,720 pages, 495 records, 367 completed portions,
128 unread seeds and two segments**. Nine focused tests passed (30 deselected),
including independent adopted-book atoms, every adopted edge query, guarded
mapping regressions and CLI wiring; the catalog check also passes. Full suite
and mega remain deferred under the focused-check policy. Universal completion still needs 25
ordinary-body books per edition, source-classification reconciliation,
strand handling and deferred refresh/density work. Other incomplete books
remain unavailable through lookup. Main integration and deployment are
separate from this research-branch adoption.

**Phase 0 - survey and tracked inventory. DONE, 2026-08-07.** The code is
`py/main_scan_pages.py` (`survey`, `check`) over `py/scan_pages/`, with the lint at
`py/tests/test_scan_pages_index.py`. Re-derive everything below with:

```
./.venv/Scripts/python.exe py/main_scan_pages.py survey
```

All **5,720** files classify, and the per-edition file counts match the ones this doc
recorded on 2026-08-06 exactly. Pages by kind, and the seeded records:

| edition | files | body | text out of lookup | seeded recs |
| --- | --- | --- | --- | --- |
| `jc1` | 927 | 861 | — | 39 |
| `koren` | 1332 | 1240 | — | 39 |
| `simanim-tanakh` | 1552 | 1401 | — | 39 |
| `simanim-tiqqun` | 614 | 0 | 444 unassigned, 60 unpointed | 0 |
| `bhl` | 1295 | 1162 | — | 39 |

Each of the four full-Tanakh editions has all 39 books present with body pages, and 39
seeded records on 39 distinct pages — the outcome the plan predicted. The rest of each
edition is front and back matter, covers, blanks, title pages and, in simanim-tiqqun,
apparatus; the full breakdown is in the survey's output and in the tracked JSONs.
simanim-tiqqun's 444 C pages are classified `body-unassigned`, awaiting Phase 3 to
identify their actual contents and verify their segments of running text.

`check` re-classifies all 5,720 pages and validates all 156 records against MAM-parsed:

```
./.venv/Scripts/python.exe py/main_scan_pages.py check
```

**What Phase 0 got wrong, and how.** Three claims failed when measured, which is the point
of measuring: the plan's book-code table turned out to be this repo's two functions
(above); simanim-tanakh's filename numbers are printed page numbers after all, Ben's
correction, and chasing why they had looked otherwise is what found the divider leaves; and
the first pass at the filename shapes missed simanim-tanakh's `3-*` run entirely — `survey`
refusing to classify those two files is the only reason they were not silently dropped,
which is the whole argument for making it refuse.

**Anomalies worth carrying forward.** Obadiah has a single body page in koren
(`CD-O-553.jpg`) and in simanim-tanakh (`CD-O-0952.jpg`), and none to itself in jc1 or bhl,
where it shares `544-A-O.jpg`/`545-O-Jn.jpg` and `0825-A-O.jpg`/`0826-O-Jn.jpg` — correct,
being 21 verses, but it makes Obadiah the sharpest test of the record model and a good
first census subject. And 18 books in koren and 17 in simanim-tanakh have no divider leaf
found, so their opening page is recorded as text unconfirmed; `survey` lists them by name
and the census reads those first.

**Phase 0 read 17 page images**, all with the `Read` tool and no viewer, to settle what
filenames do not say, and every one of them is cited at the finding it settles above and in
the tables that encode it in `py/scan_pages/classify.py`. In edition order: jc1
`876-02-Exod-Decalogue.jpg`; koren `V-001.jpg`, `V-030.jpg`, `V-038.jpg`, `V-039.jpg`,
`W-001.jpg`, `A2-E-081.jpg`; simanim-tanakh `3-1.jpg`, `3-2.jpg`, `A9-0349.jpg`,
`A2-E-0085.jpg`, `BB-2S-0505.jpg`, `D1-Ps-0993.jpg`, `V-1463.jpg`, `V-1500.jpg`,
`W-1552.jpg`; bhl `1227-Exod-Decalogue-Upper.jpg`. The list is here so a later phase can
see at a glance what has been looked at and what has only been inferred.

**Phase 1 — tooling, proven on one small book.** Implement
`lookup <bk39> <ch>:<v>[t|e] [<phrase>]` (exact-or-refuse) as a library resolution returning
records, behind a very short `main` printing one `file:///` link per edition on stdout, and
`census` (page-edge phrases in, atoms out,
contiguity checked against the previous record as each new one lands). Then census one
small book end to end in one edition and verify: `check` clean, and
spot-read several lookups against the page images, straddling verses included, confirming
the verse is really on the returned page(s). Record the spot results here. **Pause for
Ben:** he tries it and confirms the record shape before ~5100 pages get read into it.

Three things Phase 0 established that bear on how Phase 1 starts:

- **Census Obadiah, not Ruth.** Phase 0 wrote "Ruth in jc1, say" before knowing the shape of
  the data. Obadiah is the better first subject because it exercises every hard case at
  minimum cost: one body page in koren (`CD-O-553.jpg`) and in simanim-tanakh
  (`CD-O-0952.jpg`), and in jc1 and bhl no page to itself at all — it starts mid-page on
  `544-A-O.jpg` / `0825-A-O.jpg` and ends mid-page on `545-O-Jn.jpg` / `0826-O-Jn.jpg`. So it
  forces two records on one page, and a book whose every page is shared, before any of it is
  built at scale. Ruth in jc1 is four clean pages and would prove much less.
- **Verify a book's opening page before recording it.** A koren-family book opens with a
  divider leaf indistinguishable by filename from its text, and `survey` names the 18 books in
  koren and 17 in simanim-tanakh whose divider it could not find. Those seeded start records
  are the ones most likely to be a leaf early, and reading the page is what settles it.
- **A koren-family page can hold two books without saying so.** `BB-2S-0505.jpg` is named for
  2Samuel and has the whole of 1Samuel 31 first. So `census` must not assume the page's
  `bkids` is its complete contents, and the contiguity lint must tolerate two records on one
  page — which `check` already does, keying records by book rather than by page.

**Cost probe, 2026-09-10: ten koren pages took 29 seconds each of session wall-clock, and
all 20 page edges located exactly, every page meeting the next at adjacent atoms.** Ben's
ask that day: *"a test run of the analysis of perhaps 10 pages of Koren, to see how slow
this process is, where by 'process' I mean identifying what content each page starts and
stops with."* A worktree session running Claude Opus 5, at MAM-basics `f92c061c`, ran the
method below on koren's `A1-G-001.jpg` to `A1-G-010.jpg`, which have Genesis 1:1 to 8:11
between them, one page at a time and deliberately unpipelined, so that each part of a page's
cost could be timed apart. It built no Phase 1 tooling and wrote no record into
`in/scan-pages/koren.json`: these paragraphs and their two tables are its whole tracked
output. Its timing and locating scripts were throwaway, in that worktree's `.novc/`, and went
with it, so each figure is stated with what re-establishes it.

The method, per page, has three steps:

1. **Render the two edge bands** with the tracked renderer, one command per band, run from
   the repo root:
   ```
   ./.venv/Scripts/python.exe py/main_edition_transcription.py scan-page "Koren Classic Tanakh" A1-G-002 --width 1400 --crop 0.05 0.03 0.95 0.19 --name koren-probe-A1-G-002-top
   ./.venv/Scripts/python.exe py/main_edition_transcription.py scan-page "Koren Classic Tanakh" A1-G-002 --width 1400 --crop 0.05 0.80 0.95 0.96 --name koren-probe-A1-G-002-bottom
   ```
   Each band comes out 1400 × 364 pixels: the running head and about four text lines at the
   top, about four text lines and the footer at the bottom. The fractions were chosen once,
   from a full-page render of `A1-G-001.jpg`, and fit all ten pages; that render was setup
   and is in no figure below.
2. **Read both bands with the `Read` tool and transcribe six atoms at each edge**, letters
   only, the atoms of a maqaf compound taken separately.
3. **Locate each phrase among Genesis's 20,613 atoms, demanding a position unique in the
   book.** The atoms are the repo's: each verse's text cell, read by
   `mb_cmn/read_books_from_mam_parsed_plus.py` from `mb_cmn.paths.mam_parsed_path()`,
   flattened by `hkq_cmn/mam_plus_verse_data._collect_text_fragments`, split by
   `hkq_cmn/qere_projection.TOKEN_SPLIT_RE` and stripped to the letters alef to tav. That
   collector takes the qere at a ketiv/qere, so the probe matched the ketiv too, from a copy
   of each verse tree with every ketiv/qere choice flipped. Genesis's one ketiv/qere whose
   two sides differ in atom count, at 30:11, the ketiv בגד against the qere בא גד, is far
   outside these pages.

**Per page, in seconds**, from timestamps the probe's scripts logged at the start and end of
each render and each locate:

| page | cloud-only | render | read and transcribe | locate | turn between pages | wall |
| --- | --- | --- | --- | --- | --- | --- |
| `A1-G-001.jpg` | no | 0.7 | 13.4 | 0.2 | 7.3 | 21.6 |
| `A1-G-002.jpg` | yes | 1.4 | 19.1 | 0.2 | 6.7 | 27.3 |
| `A1-G-003.jpg` | yes | 1.3 | 11.8 | 0.2 | 6.3 | 19.6 |
| `A1-G-004.jpg` | yes | 1.5 | 15.0 | 0.2 | 6.0 | 22.7 |
| `A1-G-005.jpg` | yes | 1.2 | 14.5 | 0.2 | 7.3 | 23.1 |
| `A1-G-006.jpg` | yes | 1.1 | 17.9 | 0.2 | 7.4 | 26.6 |
| `A1-G-007.jpg` | yes | 1.0 | 22.3 | 0.2 | 14.4 | 37.9 |
| `A1-G-008.jpg` | yes | 1.1 | 17.4 | 18.9 | 9.2 | 46.6 |
| `A1-G-009.jpg` | yes | 1.2 | 17.4 | 0.2 | 11.3 | 30.1 |
| `A1-G-010.jpg` | yes | 1.2 | 67.7 | 0.2 | — | — |

The five timed columns:

1. **render**: the render step's run — a full read of the JPG's bytes, which on a cloud-only
   OneDrive placeholder is the download (0.2–0.6 s, mean 0.4 s over the nine cloud-only
   pages), then the two `scan-page` subprocesses (0.8 s together).
2. **read and transcribe**: from the render's end to the first locate's start — the two band
   reads and the transcription, with the model turns and tool-call round trips they take.
3. **locate**: from the first locate's start to the last locate's end. The script's run is
   0.2 s a round; `A1-G-008.jpg`'s 18.9 s is one lengthening round, almost all of it the
   model turn between its two rounds.
4. **turn between pages**: from the last locate's end to the next render's start — the model
   reading the locate result and issuing the next page's render.
5. **wall**: from one render's start to the next — the four above together.

Two rows stay out of every mean below: (1) `A1-G-001.jpg`, whose content had been seen in the
setup render before its timed run, and (2) `A1-G-010.jpg`, whose read-and-transcribe figure
includes the model writing the probe's analysis script in the same turn — a contamination the
probe session introduced and could not undo — and which has no successor to end its wall.

**The model's turns dominate, at about 95% of a page's cost; rendering is 4% of it.** Over
the eight clean pages, `A1-G-002.jpg` to `A1-G-009.jpg`, the wall averages 29.2 s (median
27.0 s, range 19.6–46.6 s): render 1.2 s (4%), read and transcribe 16.9 s (58%), locate
2.5 s (9%, nearly all of it `A1-G-008.jpg`'s lengthening turn) and the turn between pages
8.6 s (29%). The two scripts together run about 1.4 s a page, so making rendering or
locating faster buys almost nothing; a speed-up has to cut the number or the length of the
model's turns per page. Nine of the ten scans were cloud-only OneDrive placeholders when the
probe began, each downloaded by its first read and left local, and none failed. A census
therefore brings every page it reads onto the local disk: koren's 1,332 files total 2.2 GB,
measured 2026-09-10 with
`Get-ChildItem -LiteralPath "C:/Users/BenDe/OneDrive/Documents/ScansOfBooks/Koren Classic Tanakh" -File | Measure-Object -Property Length -Sum`.

**Accuracy, beside the speed — nothing wrong was found:**

1. **Every transcription was letter-exact.** All 20 phrases matched MAM as first
   transcribed: 124 atoms in all, and one wrong letter in any of them would have made its
   phrase match nowhere.
2. **All nine neighbouring pairs meet at adjacent atoms**, each shown in the last column of
   the table below.
3. **The seeded start record re-derived**: `A1-G-001.jpg`'s start phrase located at 1:1
   atom 1, the start `survey` had seeded.
4. **No page needed a second image read.** Letters were legible at 1400 pixels in all 20
   bands.
5. **One phrase of the 20 needed lengthening, and more atoms from the same band did it.**
   The six start atoms of `A1-G-008.jpg`, את שם את חם ואת יפת, are in Genesis at 6:10 as
   well as at 5:32; two more atoms pinned it, at the cost of one extra locate round and no
   second image read. Counted from a first try of three atoms instead of six, two of the 20
   would have needed lengthening — that one, to seven atoms, and the stop of
   `A1-G-009.jpg`, to four, its last three atoms אל נח אל being at 7:9 as well as at 7:15.
   The shortest unique phrase at the 20 edges was one atom 4 times, two 9 times, three 5
   times, four once and seven once. Book-wide uniqueness is a stricter demand than a start
   edge needs: the stop of `A1-G-007.jpg` already fixes the start of `A1-G-008.jpg` at the
   next atom, so a census that checks each start against the previous record's stop needs
   the start phrase only as verification.

**The ten records, for Phase 1 to re-derive.** Each phrase is as transcribed, letters only.
Once `census` exists, feeding it these phrases must give back these positions, and a mismatch
is a finding:

| page | start phrase | start | stop phrase | stop | atoms | meets the previous page |
| --- | --- | --- | --- | --- | --- | --- |
| `A1-G-001.jpg` | בראשית ברא אלהים את השמים ואת | 1:1 atom 1 | רקיע השמים ויברא אלהים את התנינם | 1:21 atom 4 | 247 | — |
| `A1-G-002.jpg` | הגדלים ואת כל נפש החיה הרמשת | 1:21 atom 5 | את האדמה ואד יעלה מן הארץ והשקה | 2:6 atom 5 | 261 | adjacent |
| `A1-G-003.jpg` | את כל פני האדמה וייצר יהוה | 2:6 atom 6 | עשה יהוה אלהים ויאמר אל האשה אף | 3:1 atom 14 | 268 | adjacent |
| `A1-G-004.jpg` | כי אמר אלהים לא תאכלו מכל | 3:1 atom 15 | אל האדמה כי ממנה לקחת כי | 3:19 atom 12 | 258 | adjacent |
| `A1-G-005.jpg` | עפר אתה ואל עפר תשוב ויקרא | 3:19 atom 13 | יקם וישם יהוה לקין אות לבלתי | 4:15 atom 14 | 263 | adjacent |
| `A1-G-006.jpg` | הכות אתו כל מצאו ויצא קין | 4:15 atom 15 | בנים ובנות ויהיו כל ימי אנוש | 5:11 atom 4 | 273 | adjacent |
| `A1-G-007.jpg` | חמש שנים ותשע מאות שנה וימת | 5:11 atom 5 | בן חמש מאות שנה ויולד נח | 5:32 atom 8 | 239 | adjacent |
| `A1-G-008.jpg` | את שם את חם ואת יפת ויהי כי | 5:32 atom 9 | רוח חיים מתחת השמים כל אשר | 6:17 atom 19 | 246 | adjacent |
| `A1-G-009.jpg` | בארץ יגוע והקמתי את בריתי אתך | 6:17 atom 20 | כל כנף ויבאו אל נח אל | 7:15 atom 4 | 270 | adjacent |
| `A1-G-010.jpg` | התבה שנים שנים מכל הבשר אשר | 7:15 atom 5 | היונה מן התבה ותבא אליו היונה | 8:11 atom 3 | 262 | adjacent |

Atoms per page run 239–273, mean 259: a first measurement for the atoms-per-page band that
the Design's last lint wants. Three of the nine page breaks fall inside a maqaf compound:
(1) between `A1-G-004.jpg` and `A1-G-005.jpg`, the compound כי־עפר; (2) between
`A1-G-008.jpg` and `A1-G-009.jpg`, אשר־בארץ; (3) between `A1-G-009.jpg` and `A1-G-010.jpg`,
אל־התבה. The records' atom-level positions express those three edges, where positions
counted in chanted words could not.

**Extrapolated at the clean mean of 29.2 s a page, koren's 1,240 body pages take 10.1 hours
of session wall-clock, and the five editions' ~5,100 pages take 41.4 hours** — about 9.3 and
38 hours at the median. So a census of koren alone is well past an afternoon and far short of
a month, and all five editions come to about a working week of session time. Three things
bound how far those figures travel:

1. **These ten pages are a best case.** They are one-column prose in koren's plainest
   layout, from Genesis 1–8, which a model knows about as well as any text, and the
   letter-exact result above may owe something to that. The layouts of the poetic verses and
   of the specially laid-out songs, pages holding two books, the Decalogue pages and the
   other four editions' layouts are all still to come, and each can only raise the figure.
2. **One session cannot hold a whole edition.** Each page put two band images into the
   session's context, about 680 tokens each by the width × height / 750 estimate for a
   1400 × 364 image, so koren's 1,240 pages would put some 1.7 million tokens of images
   alone into one session. Phase 2's book-sized chunks therefore also bound a session's
   context, and each chunk adds a session's start-up to the hours above.
3. **Two levers were not tried.** The turn between pages exists because the probe ran
   unpipelined for timing: rendering a whole book's bands up front, at about 1.2 s a page and
   off the critical path, and reading several pages' bands in each model turn would remove
   most of it. Parallel sessions divide the elapsed time, though not the total. Phase 1
   should time a batched loop before Phase 2 is planned around the hours above.

**Re-measure rather than trust any figure here.** Each depends on the model, the machine and
OneDrive's state on 2026-09-10. The timings are re-measured by running the three steps on any
ten pages with a timestamp at the start and end of each render and each locate; the
positions, by locating the records table's phrases under step 3's atom definition, or, once
`census` exists, by feeding it the phrases.

### OCR workflow for future censuses

Ben's decision, 2026-11-06: “use this workflow for all future work.” Apply it to
future scan-indexing batches in every edition, including the Simanim Tiqqun. Use a
scan-capable local checkout and the edition's known inventory. Resume from the latest
verified checkpoint for that edition.

1. Batch local OCR over the outer body lines on each side of a join. Choose body
   regions by edition, page parity and column order, and check the regions on a few
   representative pages before using them across a new layout. Keep raw text and
   coordinates in scratch space. The trial used Tesseract 5.5.3 via `tesserocr` 2.12.0
   and the official `tessdata_best` Hebrew model. It segmented lines by dark-pixel
   density, cropped each line around the bulk of the letter shapes, scaled to 65%,
   and recognized each band in single-line mode.
2. Compare letters from the two sides with the projected MAM text. Rank candidate
   joins using both edges, with the stop and start at adjacent reference atoms.
   Retain ties and the reference positions. OCR and approximate matching supply
   suggestions for review. Validate the production projection through the maintained
   scan-pages code and resolve unsupported forms explicitly.
3. Review both scan crops together for every join. Confirm the exact boundary cues
   against the visible running text. Check both ends of each book and the relevant
   text on any shared page. Read the wider scan when a crop misses a line, a repeated phrase
   is ambiguous, or the edition differs from MAM. Verify printed page numbers
   separately. Keep an unresolved join out of the census until the evidence supports
   an exact placement.
4. Give the verified cues and printed page numbers to `census`. Run `check` and the
   focused scan-pages tests from the repository root before committing the verified
   metadata. Inspect the catalog diff. Keep scans, crops, raw OCR and candidate lists
   in local scratch space.

The trial covered 30 scans and 23 joins in Koren, Jerusalem Crown and Dotan BHL.
It tuned the OCR settings on 22 scans and kept eight Psalms scans for a fresh check.
Only two joins met the strict exact-match rule. The approximate match ranked the
verified break uniquely first at 22 joins and tied first at Dotan BHL 941/942.
Visual review confirmed all 23. The six fresh joins took about 17 seconds for OCR,
matching, preparation and visual review after setup. The timing covers joins with
existing reference answers and excludes printed page-number verification and census
adoption. The trial used MAM-simple to match Genesis because the maintained
scan-pages projection rejects a template outside the sampled passage.

**Phase 2 — the censuses, edition by edition.** Ordinary lookup now covers all
39 books in Jerusalem Crown, Dotan BHL, Koren and Simanim Tanakh. The local
adoption sections below record the coverage and verification.

**Phase 3 — the Simanim Tiqqun.** The verified occurrence catalog entered the
local branch on 2026-11-13. The unpointed D section stays out of lookup under
Ben’s 2026-08-07 decision. The available strand requests and remaining scope are
recorded below.

### Local adoption on 2026-11-13

Ben authorized applying, verifying and committing the prepared patches on the
local branch `codex/scan-index-laptop-20261104` in GitRepos3. The checkout
started at `c81ddf9151ef46831ab8ef74c13cda92392038a0` with the reviewed
projection prerequisite already present. Adoption proceeded through Jerusalem
Crown and Dotan BHL, Koren and Simanim Tanakh, then the Simanim Tiqqun. The
table records the coverage at that checkpoint.

| Edition | Adopted coverage |
| --- | --- |
| Jerusalem Crown | 27 ordinary-body books on 440 scans, from `425-Je.jpg` to `874-2C.jpg` |
| Dotan BHL | 27 ordinary-body books on 540 scans, from `0651-Je.jpg` to `1225-2C.jpg` |
| Koren | 39 ordinary-body books on 1,240 scans |
| Simanim Tanakh | 39 ordinary-body books on 1,398 scans |
| Simanim Tiqqun | 496 body intervals on 396 scans and two appendix intervals, in 116 occurrences |

Jerusalem Crown `766-Es-Da.jpg` contains Esther. Daniel starts on `767-Da.jpg`.
Dotan BHL `0946-Pr.jpg` and `0974-Jb.jpg` are blank. The earlier completed
records and pre-Jeremiah unread seeds in both editions are preserved. Koren’s
`D1-Ps-107.jpg` is printed page 60. The catalog keeps filename order and the
census puts that scan between printed pages 59 and 61.

Ben’s 2026-11-12 decisions assign both printed forms of 2 Samuel 21:12 to
canonical atoms 22–24 on Koren p. 178 and Simanim Tanakh p. 545. For the four
split Simanim Tanakh pairs at 2 Kings 18:27, Jeremiah 49:39, Daniel 5:16 and
Ezra 2:1, the page with the pointed form owns the canonical interval. The
adjacent scan’s printed form links to that owner. The optional `--printed-form`
query exposes recorded edition spellings while ordinary phrase lookup keeps
its canonical behavior. Source verification found both instances of להם
on Simanim Tanakh p. 842 at Ezekiel 1:18, atoms 3 and 5. The first was missing
from the earlier transcription of the scan.

The Simanim Tiqqun rite selector `vayetze-sephardi` uses Hosea 11:7–12:12.
The printed table’s endpoint is 12:14 and both occurrences of 12:13–14
remain in ordinary lookup. The selector `shabbat-shuvah-joel-most-ashkenazi`
uses Joel 2:15–26. Joel 2:27 remains in ordinary lookup. A `t` suffix can
select the verified תחתון appendix on `C246.jpg` for Exodus or `C247.jpg`
for Deuteronomy. A bare reference uses ordinary body coverage. The named
עליון body ranges were verified separately, as recorded below.

Refresh the Simanim Tiqqun inventory with
`py/main_scan_pages.py survey --edition simanim-tiqqun`. The refresh
retains the portable occurrence, rite and nontext assignments and checks
them against the inventory before writing. It refuses missing assigned
scans and newly unassigned pointed scans. Scans, raw OCR, and source
receipts remain in local research storage.

The maintained checker passed on the adoption checkout with 5,720 scans,
4,188 records and 120 segments or occurrence groups. All 18 focused tests
passed, including ordinary page-edge lookup and the MAM-simple comparison.
The receipt replay checked 922 post-Psalms cues and 11,074 whole-verse lookups
in Jerusalem Crown and Dotan BHL. The Simanim Tiqqun replay covered all 498
intervals, 8,389 ordinary verse lookups, 50 rite cases, and 26 appendix phrase
queries. Refresh reproduced the catalog byte for byte and preserved it on
both inventory failures. The live Tiqqun inventory matched all 614 filenames.
Black and Git whitespace checks passed.

### Simanim Tiqqun main Decalogue lookup, 2026-11-13

The local branch adopted named `e` lookup from `94476fdb` under Ben’s
2026-11-13 authorization to continue local scan-index adoption. Both main
passages have printed-tradition עליון. The hand transcriptions record nine
chanted verses in each. In Exodus, the Simanim Tiqqun has separate chanted
words at ובנך ובתך and a maqaf in the opening לא־תחמד of 20:13. Its
Deuteronomy transcription agrees with the reference at all 164 accent tokens.
The source review checked the headings and the beginning, split and end of
each passage against the scan crops. [Exodus transcription](../in/accgram/edition_transcriptions/simtiq_ex_elyon.txt) · [Deuteronomy transcription](../in/accgram/edition_transcriptions/simtiq_dt_elyon.txt)

| Scan | Inclusive MAM atom range |
| --- | --- |
| `C083.jpg` | Exodus 20:2 atom 1 through 20:5 atom 4 |
| `C084.jpg` | Exodus 20:5 atom 5 through 20:13 atom 15 |
| `C208.jpg` | Deuteronomy 5:6 atom 1 through 5:13 atom 16 |
| `C209.jpg` | Deuteronomy 5:13 atom 17 through 5:17 atom 16 |

The `e` suffix selects these intervals. The lookup intersects the verified
passage bounds with the existing ordinary page ranges. A split verse
returns both scans, and a unique phrase selects the scan containing its
first atom. MAM-simple’s `cant-bet` agrees with the maintained canonical
atom coordinates for both ranges. The `t` suffix still selects the verified
appendices.

The checkout replay verified all 24 named verse queries, 358 unique atom
cues and eight CLI boundary cases. The existing Tiqqun replay covered all
498 occurrence intervals and both approved rites. The maintained checker,
Black and Git whitespace checks passed. The focused suite returned 200
passed and five skipped. Refresh preserved the catalog byte for byte on an
unchanged inventory and refused incomplete inventory before writing.

### Simanim Tanakh named Decalogue lookup, 2026-11-13

Ben authorized local adoption from `c620898f` under the existing
`t`/`e` policy. The six local edition scans matched the source hashes
and dimensions in the maintained editor exports. Both named atom
arrays in MAM-simple agreed with MAM-parsed in each passage.

The Simanim Tanakh body has manuscript-tradition תחתון and its appendices
have manuscript-tradition עליון. The Deuteronomy body’s transcribed qadma
on ויום differs from the reference’s pashta. The chanted-verse boundaries
and canonical atom coordinates agree. [Exodus body transcription](../in/accgram/edition_transcriptions/simtan_ex_taxton.txt) · [Deuteronomy body transcription](../in/accgram/edition_transcriptions/simtan_dt_taxton.txt)

| Named lookup | Scan | Inclusive MAM atom range |
| --- | --- | --- |
| Exodus `t` | `A2-E-0119.jpg` | 20:2 atom 1 through 20:12 atom 7 |
| Exodus `t` | `A2-E-0120.jpg` | 20:12 atom 8 through 20:13 atom 15 |
| Exodus `e` | `A9-A2-10C-0350.jpg` | 20:2 atom 1 through 20:13 atom 15 |
| Deuteronomy `t` | `A5-D-0297.jpg` | 5:6 atom 1 through 5:11 atom 1 |
| Deuteronomy `t` | `A5-D-0298.jpg` | 5:11 atom 2 through 5:17 atom 16 |
| Deuteronomy `e` | `A9-A5-10C-0351.jpg` | 5:6 atom 1 through 5:17 atom 16 |

The lookup uses the existing body partition for named body requests. The
appendix scans are assigned directly to the verified passage ranges.
[Exodus appendix transcription](../in/accgram/edition_transcriptions/simtan_ex_elyon.txt) · [Deuteronomy appendix transcription](../in/accgram/edition_transcriptions/simtan_dt_elyon.txt)

The checkout replay passed all 48 named verse requests, 716 unique
phrase cues and four CLI boundary cases. The maintained checker
passed across all five catalogs. The focused suite returned 200 passed
and five skipped. The Simanim Tiqqun replay covered all 498 occurrence
intervals and both approved rites, and its inventory refresh checks
passed.

### Jerusalem Crown and Dotan BHL named Decalogue appendices, 2026-11-13

The local continuation adopted six named ranges from four appendix scans.
The source review checked the running text and each chanted-verse
boundary against the MAM coordinates. The Jerusalem Crown has תחתון in
the right column and עליון in the left, with 12 and 10 chanted verses
respectively in each passage. Dotan BHL has 10 chanted verses of עליון
in each appendix.

| Edition and suffix | Scan | Inclusive MAM atom range |
| --- | --- | --- |
| Jerusalem Crown `t` or `e` | `876-02-Exod-Decalogue.jpg` | Exodus 20:2 atom 1 through 20:13 atom 15 |
| Jerusalem Crown `t` or `e` | `877-03-Deut-Decalogue.jpg` | Deuteronomy 5:6 atom 1 through 5:17 atom 16 |
| Dotan BHL `e` | `1227-Exod-Decalogue-Upper.jpg` | Exodus 20:2 atom 1 through 20:13 atom 15 |
| Dotan BHL `e` | `1228-Deut-Decalogue-Upper.jpg` | Deuteronomy 5:6 atom 1 through 5:17 atom 16 |

At Deuteronomy 5:9 atom 6 the three columns print ketiv מצותו in the
running text and give qere מצותי separately. The canonical phrase lookup
uses מצותי at that coordinate. Dotan BHL’s Deuteronomy appendix has
pashta on אנכי where the manuscript-tradition עליון reference has tipeḥa.
The chanted-verse boundaries agree.

At this checkpoint, the Jerusalem Crown’s named requests selected the
verified appendix columns. Ordinary body coverage in Exodus and
Deuteronomy was still uncensused in both editions, and Dotan BHL `t`
was unavailable.

The checkout replay passed 72 named verse requests, 1,074 phrase cues
and eight CLI cases. The maintained checker passed across all five
catalogs. All 18 scan-index tests passed using the existing scratch runner,
which caches repeated catalog validation in two differential tests.

### Koren named Decalogue lookup, 2026-11-13

After the stress-helper comparison finished, Ben released the Koren catalog
and authorized adopting the verified patch from `aa594dab`. Ben’s direct
transcriptions and their editor exports establish
printed-tradition תחתון on `A2-E-113.jpg` and `A2-E-114.jpg` in Exodus and
on `A5-D-280.jpg` and `A5-D-281.jpg` in Deuteronomy. The named body ranges
split at Exodus 20:11 between atoms 13 and 14 and at Deuteronomy 5:9 between
atoms 5 and 6. The printed-tradition עליון appendices `V-038.jpg` and
`V-039.jpg` each cover the whole corresponding Decalogue.
[Exodus body transcription](../in/accgram/edition_transcriptions/koren_ex_taxton.txt) · [Deuteronomy body transcription](../in/accgram/edition_transcriptions/koren_dt_taxton.txt) · [Exodus appendix transcription](../in/accgram/edition_transcriptions/koren_ex_elyon.txt) · [Deuteronomy appendix transcription](../in/accgram/edition_transcriptions/koren_dt_elyon.txt)

The Exodus appendix transcription has separate chanted words at יהיה לך
and ובנך ובתך, where the reference has maqaf. Both preserve the canonical
atom positions. Bare references use the ordinary body records. Named
`t` requests clip those records to the Decalogue, and `e` requests select
the appendix. Each starts at Exodus 20:2 atom 1 or Deuteronomy 5:6 atom 1
and runs through Exodus 20:13 atom 15 or Deuteronomy 5:17 atom 16.

The adopted catalog matched the verified scratch catalog byte for byte.
The checkout replay passed 48 named verse requests, 716 phrase cues,
48 ordinary regression queries and six CLI cases. The five-catalog
checker passed, and the focused transcription tests returned 199 passed
and five skipped.

### Census-preserving inventory refresh, 2026-11-13

`py/main_scan_pages.py survey` can now refresh all five inventories. For a
full-Tanakh edition with adopted lookup data, the command reclassifies
the complete filename listing and preserves all census records, unread
seeds, named ranges and recorded printed forms. It accepts changes to
nontext scans and refuses any addition, removal or reclassification of
a text page. The Simanim Tiqqun still validates the recorded occurrence
assignments against its refreshed inventory. All requested editions
are prepared before any catalog is written.

The survey entry point reproduced all five catalogs byte for byte from
the 5,720 saved filenames. Scratch replays added and removed a nontext
scan in each edition, refused missing and new text scans, and verified
that a refusal in the last edition left all catalogs byte-identical.

### Page-density advisory and local completion, 2026-11-13

The `check` command reports unusual atom counts on ordinary interior
pages that carry a single book. The advisory applies once an edition
and book have at least eight such pages. It flags counts below half
or above one and a half times the median for that edition and book.
The band is a review heuristic. All reported pages pass the exact cue
and partition checks. An independent calculation over 3,258 eligible
pages agreed with the five advisories. The six focused scan-index and
mega coverage tests passed.
The mega coverage lint now declares `census` and `lookup` as hand-run
commands, following their documented input and output contracts.

### Jerusalem Crown and Dotan BHL body coverage, 2026-11-13

Ben directed the local adoption of the existing verification records for
Genesis through Isaiah. The Jerusalem Crown added 422 book-page portions
on 420 scans, and Dotan BHL added 622 portions on 620 scans. Each edition
now has ordinary lookup for all 39 books. The new portions cover 11,451
verses and 166,527 canonical atoms per edition. MAM-parsed and MAM-simple
agree on the ordered atom sequence for all 12 added books.

The saved 2 Samuel source review establishes that Jerusalem Crown
`316-2S-blank.jpg` is blank. The catalog now classifies the scan as blank.
Both catalogs retain the completed records from Jeremiah onward.
The import used observed printed page numbers and shortened saved
selectors to the first or last unique sequence at each boundary. Six
boundaries use cues derived from MAM at the verified position. The scan
evidence remains in local research storage.

The replay verified all 2,088 new boundary cues and 22,902 whole-verse
lookups, including 914 split verses. The maintained checker passed
across all five catalogs and reported a new density advisory for
Jerusalem Crown Judges `234-Ju.jpg` at 187 atoms against a book median of
394. The saved boundaries for that scan pass the cue and partition
checks.

Bare Decalogue references now select the body scans in both editions.

### Jerusalem Crown and Dotan BHL named body lookup, 2026-11-13

The Jerusalem Crown prints both strands in the running text of Exodus and
Deuteronomy. At the opening אנכי, the running text has both pashta and
tipeḥa. The short prohibitions also carry marks from both strands.
Dotan BHL prints תחתון in the running text, with a single accent at
the opening אנכי and continuous cantillation across the short
prohibitions. Its notes on pp. 109 and 266 direct readers to the עליון
appendices on pp. 1227 and 1228.

| Edition and suffix | Body scan | Inclusive MAM atom range |
| --- | --- | --- |
| Jerusalem Crown `t` or `e` | `069-E.jpg` | Exodus 20:2 atom 1 through 20:9 atom 3 |
| Jerusalem Crown `t` or `e` | `070-E.jpg` | Exodus 20:9 atom 4 through 20:13 atom 15 |
| Jerusalem Crown `t` or `e` | `171-D.jpg` | Deuteronomy 5:6 atom 1 through 5:17 atom 16 |
| Dotan BHL `t` | `0109-E.jpg` | Exodus 20:2 atom 1 through 20:13 atom 15 |
| Dotan BHL `t` | `0266-D.jpg` | Deuteronomy 5:6 atom 1 through 5:16 atom 10 |
| Dotan BHL `t` | `0267-D.jpg` | Deuteronomy 5:16 atom 11 through 5:17 atom 16 |

The Jerusalem Crown catalog retains the separately verified appendix
locations. A range with `body: true` and `appendix` records both locations
and selects the body at lookup. Dotan BHL `e` selects its verified appendices.
The replay passed 96 named verse requests, 1,432 phrase requests and
35 CLI cases.

### Scan-page density source review, 2026-11-14

Direct review of the six flagged scans confirmed the first and last
Scripture atoms of each catalog interval. The low counts reflect the
printed layouts. All six intervals stand.

| Edition and scan | Inclusive MAM atom range | Atoms | Printed layout |
| --- | --- | ---: | --- |
| Jerusalem Crown `234-Ju.jpg` | Judges 5:12 atom 13 through 5:28 atom 11 | 187 | Spaced lines of the Song of Deborah |
| Koren `B1-Js-021.jpg` | Joshua 12:9 atom 1 through 12:22 atom 3 | 87 | List of kings, with the names and counts in widely separated columns |
| Simanim Tanakh `E4-Ec-1248.jpg` | Ecclesiastes 3:5 atom 2 through 3:15 atom 10 | 125 | Short paired clauses across two columns, followed by full-width text |
| Dotan BHL `1037-Ec.jpg` | Ecclesiastes 2:25 atom 4 through 3:7 atom 7 | 84 | Short paired clauses across two columns |
| Dotan BHL `1091-Er.jpg` | Ezra 2:37 atom 5 through 2:49 atom 3 | 84 | Full-width text followed by the entry-per-line list |
| Dotan BHL `1092-Er.jpg` | Ezra 2:49 atom 4 through 2:57 atom 8 | 54 | Entry-per-line list continued from the preceding scan |

## Local main integration, 2026-11-14

The completed scan indexes come from `7294eb46616bbd747b9cfadd1d20eef24f64fccc`.
The scoped integration applies the finished scan catalog and code changes to
`1c8a68e00c86b2c50930078cc4854af93139101d` and preserves upstream declarations
in the mega coverage lint. The original branch retains the interim research
checkpoints and the separate Job 16:6 TEI documentation correction in
`c81ddf9151ef46831ab8ef74c13cda92392038a0`.

## Word-level index of Koren, the Simanim Tanakh and the Simanim Tiqqun

This section is the plan that session 288 of the commander for Claude's forests wrote
and Ben approved on 2026-12-17 (288-6 A), recorded here by session 295, which executes
it, as its own section 9 asks. Two later changes, which session 295's brief applied
before execution began, are folded in: section 5.6 is session 293's amended text, and
the counts of Koren sites recorded as having the ketiv's letters follow Codex's recheck
(section 3, item 6, and 5.5). Ben's answers to session 293's 293-1 and 293-2, given while
the execution ran, are folded in too (section 1, 5.6 and section 10). The text is otherwise
the approved plan's. What the
execution has done stands in the requirement ledger, section 10, and in
[Status](#status); this document's State is unchanged.

### 1. Authority and provenance

Written by Claude (Opus 5.5), session 288 of the commander for Claude's forests, between 12:40 and 13:20 New York time on 2026-12-17. Ben did not
write this plan. Everything here except Ben's quoted words is session 288's reconstruction, from
the commander's brief (`.novc/commander-session/word-index-plan-288-brief-2026-12-17.md` in the
commander's checkout) and session 287's brief (`word-index-plan-brief-2026-12-17.md`, frozen in
`.novc/commander-session/frozen-word-index-plan-2026-12-17/`).

**Ben's instruction behind it**, in session 287 at 12:28 New York time on 2026-12-17:

> I concur with your recommendations for 287-1: option A

Option A of 287-1, as session 287's decision page put it to him: "a fresh session writes a plan
for your approval, building nothing first. The plan settles what a record holds (atom, page, line,
box, flags); which repository holds it ...; its size ...; its checks ...; the gaps ...; how flags
and the Simanim Tiqqun's qere font show; and how the lookup uses it."

**The same message set the priority:** "Right now the only goal is to get the comparison with
other editions into git-tracked form." The commander places this plan's execution with that
priority in view; this plan does not.

**Earlier decisions it builds on:**

- 257-2 A (Ben, 2026-12-15): the word locator records every word on each page it processes.
- 258-4 A (Ben, 2026-12-16), as MAM-private's
  `shadow/Sheva-dagesh-sidecar/full-check-2026-12-16/brief-claude-run.md` records it: "the run
  keeps its record of every word's place on its pages with the check, in MAM-private. No tracked
  index until a use for one appears." The use is now named: the `verse-links` skill's lookup
  across Ben's scanned editions, whose step 2 has an agent find the verse on each page by eye.
- The same brief, its last paragraph: "Nothing from MAM-private goes into MAM-basics, and no crop
  of Koren or the Simanim editions goes into MAM-basics' tracked files." This plan keeps both:
  under Ben's answer to 288-1, A, the tracked index is regenerated from the scans by
  MAM-basics' own code, and no crop enters any tracked tree.

**Koren's ketiv/qere** (section 5.6). Ben, in session 289 at 17:59 New York time on 2026-12-17,
answering 289-6, point 2 in part: "the hi-res indexing needs to be clear, if it has only indexed
the Koren body text, that what it has indexed, in k/q cases, is the accented ketiv, not the pointed
qere". Ben, to session 288 at about 18:10 New York time the same day: "the Koren part of this plan
likely needs to be informed by recent "revelations" regarding Koren's way of presenting ketiv/qere
cases, namely, accented ketiv in body and fully pointed qere in outer margin (where "outer" means
either left or right depending on whether the page is the left or right page of a spread)". Both
messages are whole in the commander's `.novc/commander-session/words/words-ben-289-6-raw-2026-12-17.txt`
and in `words-ben-to-288-2026-12-17.txt` beside this plan in the shared notes folder.

**Ben's answers to 293-1 and 293-2**, on session 293's decision page, in session 293 at 20:27
New York time on 2026-12-17: "293-1 A, both; 293-2 A, redo nothing". His message is whole in the
commander's `.novc/commander-session/words/words-ben-293-answers-raw-2026-12-17.txt`.

- **293-1 A:** "the hi-res indexing" means both the full check's word boxes and this plan's word
  index, so the lesson stands in both places: the word locator's docstring and 5.6's notice.
- **293-2 A:** no Koren box is redone and the marginal qere is not boxed. The index says what
  each box frames.

**Ben's answers to 296-1 and 296-2**, on session 296's page of the 71 sites, in session 296 at
22:24 New York time on 2026-12-17: "296-1A; 296-2A; 296-3A". Session 296's note
`page71-296/decisions-296-2026-12-17.md`, in the shared notes folder, records them. Added by
session 295's successor, which applies them here.

- **296-1 A:** the `verse-links` skill teaches that Koren's verse numbers say which line each
  verse begins on (section 11, item 5), and, once session 296 had checked a few pages of each,
  where the Simanim Tanakh and the Simanim Tiqqun have theirs (5.4).
- **296-2 A:** a box the word locator doubts is reported as doubtful. The index records such a
  word as on or near its line, within two lines, and keeps the box only as a hint; a check
  never takes the box as a find; and an agent who checks the word is shown its line with two
  lines above and two below. Ben's note on Ezra 10:9 raised it: "I would prefer an algorithm
  that "admitted" its uncertainty and for instance just said "I think it is only this line"
  rather than make such terrible/embarrassing guesses." 5.1 and 5.4 say how.
- **296-3 A** asks session 296 to measure, before any change to the locator, how many of
  Koren's lines disagree with its verse numbers. Nothing here changes for it.

**Ben's answers to 295-3 and 295-4**, on the decision page of session 295 and its successors,
in session 295c at about 07:34 New York time on 2026-12-18, his whole message: "295-3 A, 295-4
A". Added by session 295c, which applies them here.

- **295-3 A:** the Simanim Tanakh's word file notice says what its text has at the five
  ketiv/qere that step 6 looked at, and that nobody has looked at its other ketiv/qere (5.6).
- **295-4 A:** item 7 of the `verse-links` skill's section on Ben's scanned editions says that
  Koren's marginal qere can differ in its letters from MAM's qere, as at Joshua 18:19.

**Ben's answer to 296-7**, on session 296f's decision page, in session 296f at 11:12 New York time
on 2026-12-18, his whole message: "296-6 A, 296-7 A. but also please do some historical research
about how in the past we've used tesseract or other OCR to complement AI vision, and consider using
it here, as a complement to the "weird but usually effective, but sometimes dramatically wrong"
locator algorithm." The commander's addendum to session 295d's brief,
`.novc/commander-session/locator-295d-addendum-2026-12-18.md`, copies it from session 296f's
transcript. Added by session 295d, which applies 296-7 A here.

- **296-7 A:** a targeted change to the word locator, by the session that owns it, for the
  Simanim Tanakh's Psalms: expect the Simanim Tanakh's wide he in the divine name's two letters;
  find why a line that holds only the two words of "hallelujah", with or without a maqaf, gets no
  box; find why printed page 1097, in Psalm 119, fell apart; rerun the pages the change affects;
  and show Ben the boxes at the 26 Psalms sites of his review before and after. Everything else
  stays as his 296-4 D left it. Section 11 says what changed (5.5, item 1).
- **296-6 A** and the OCR research are session 296f's, in its review of the 71 sites; nothing here
  changes for them.

**Ben's answer to 296-8**, on session 296g's decision page, in session 296g at 12:47 New York time
on 2026-12-18, his whole message: "decision 296-8: Should OCR check the word locator's boxes?
yes". The commander copied it by script from session 296g's transcript into
`.novc/commander-session/words/words-ben-296-8-raw-2026-12-18.txt`. His "yes" chose option A,
which that page headed "OCR checks every box, and flags where the two disagree." Added by session
295e, which applies it here (5.7).

- **296-8 A:** the session that owns the word locator adds OCR as a second pass beside it:
  Tesseract reads each line, a script aligns its letters with MAM's, and every atom whose two
  boxes disagree gets a flag under 296-2 A, as does every line that OCR reads and the locator
  leaves without a box. The locator's boxes stay its own. Tesseract is a new dependency of
  MAM-basics' Python environment, added in a commit of its own, and an agent settles each flag by
  eye.

**Ben's answer to 295-5**, on the decision page of session 295 and its successors, in session
295e at about 17:50 New York time on 2026-12-18, his whole message: "295-5 A". Added by session
295e, which applies it here.

- **295-5 A:** OCR's Hebrew model, tessdata_best's `heb.traineddata`, is tracked in MAM-basics as
  `in/tessdata/heb.traineddata`, with its license and a README naming its source (5.7).

**Ben's answers to 313-3, 313-4 and 313-5**, on the decision page of session 313 and its
successor 313b. Added by session 313b, which applies them here (5.5, 5.8).

- **313-3 A and 313-4 A**, in session 313 at 09:52 New York time on 2026-12-20, in part: "313-3.
  Is each green box on its word? yes / 313-4. Should the index also get a correct box at the other
  10? yes". The 15 boxes are those of the 15 box verdicts that step 5 left: 5 drawn by eye on the
  scan and checked by Ben, and 10 made from OCR's boxes. The index takes each as its word's box,
  in box-verdicts.json (5.5). The same message asked for what 5.8 does: "I want a resulting, flat
  index of words in these editions, where by "flat" I mean either not bothering me with
  provenance info ("ink" algorithm vs OCR refinements to "ink" results) but retaining it, if you
  think it is useful, or just straight up getting rid of provenance info. What is useful is
  *uncertainty* info, particularly if it results in a small number for me to review, but also
  retained in general so that future uses of this index dont' rely too heavily on results known
  to be uncertain."
- **313-5 A**, in session 313b at 14:15 New York time on 2026-12-20, his whole message: "Decision
  313-5. Should the index carry one label per word, in place of today's codes?: yes please". The
  index gives each word one label, sure, likely, unsure or not found; an unsure word keeps up to
  two places; and the codes of how a box was found leave the index (5.8).
- **The issue**, in session 313b at 14:16 New York time on 2026-12-20: "also please record a
  github issue to continue work on this index, where remaining work includes (but mention if you
  think it is not limited to) addressing the unsure and not found words". Section 11 links it.

**The end of Ben's review of the 71 sites**, in session 296g at 13:26 New York time on 2026-12-18,
his whole message: "Oh wait, I see, to my pleasant surprise, that none of the 71 are now open, so
I am done, since there are none I either need or want to review!" The commander copied it by
script into `.novc/commander-session/words/words-ben-296g-review-done-raw-2026-12-18.txt`. Step 5
waited for it (5.5).

**Ben's answers to 288-1 to 288-6**, in session 288 at about 18:30 New York time on 2026-12-17,
his whole message, with his link to a private page replaced by its title in square brackets:

> 288-1 A, 288-2 A, 288-3 A, 288-4 A, 288-5 A, 288-6 A
>
> One further point regarding 288-4: work I'm doing regarding [session 289's page "The 71 sites
> where Codex could not find the letter"] overlaps with this. Not sure how to manage information
> flow between this general indexing task and improvements in general indexing that might come
> from fixing "can't find the word" problems in the course of the specific SD (sheva/dagesh)
> task. Maybe just reconcile once both are done, if it seems to hard to dynamically communicate
> bidirectionally?

The options he chose, as session 288's decision page put them: 288-1 A, MAM-basics, regenerated
from the scans by MAM-basics' own locator; 288-2 A, refreshes of MAM's text are exempt from the
hand-run rerun rule; 288-3 A, this plan also builds the crops for the `verse-links` lookup; 288-4
A, each candidate box is looked at on the scan and the verdict recorded in a public list; 288-5 A,
the census serves as a one-time comparison and its lost join files are not rebuilt; 288-6 A,
approval. The page that Ben's further point names shows the full check's 71 sites where Codex
found the locator's placement wrong and could not find the letter; 5.5 and step 5 say how this
plan reconciles with that work.

### 2. What the plan delivers

1. **The word index**: for each of Koren, the Simanim Tanakh and the Simanim Tiqqun, one tracked
   file that gives, for every atom slot on every text page that has a page record, its line on the
   page and its box in the scan's pixels, or says that the locator could not place it.
2. **A generator** that makes those files from the scans with MAM-basics' existing word locator,
   and **a lint** over them in the existing `check`.
3. **A consumer** (288-3 A): the lookup library returns lines and boxes, a `crops`
   subcommand writes crops of a verse or phrase, and the `verse-links` skill's step 2 uses it for
   the three editions.
4. **Box verdicts** (288-4 A): a small hand-made list of boxes checked on the scans.

**Not in scope:** Jerusalem Crown and Dotan BHL (no word boxes exist); the Decalogue appendix
pages that have only named ranges (Koren `V-038.jpg`, `V-039.jpg`; Simanim Tanakh
`A9-A2-10C-0350.jpg`, `A9-A5-10C-0351.jpg`), for which lookup stays page-level; the Simanim Tiqqun's
unpointed column and unpointed D section; any change to the page index's records; any change to
the SD check, its records in MAM-private, or the sidecar.

### 3. What exists: dated observations

Measured by session 288's subagents on 2026-12-17 at MAM-basics `b4870476` and MAM-private
`3e70aa11` (D:/GitRepos6 clones), with throwaway scripts kept only in the commander's notes folder,
`word-index-plan-288/`. These are dated observations for deciding; the executor re-measures what
it relies on in step 4.

1. **The tracked page index** (`in/scan-pages/<edition>.json`, `py/scan_pages/`,
   `doc/scan-pages.md`) is page level. `doc/scan-pages.md`, Decisions, bullet beginning "Ben's
   decision, 2026-08-07: no page error is ever acceptable", says the line and column fields are
   "deliberately out of scope here, at least for now". This plan lifts that for three editions.
   The only finer entries today are the Simanim Tiqqun's `tiqqun.type_spans`, 7 atoms in its qere
   font (8 since Genesis 33:4's seventh was added on 2026-12-18; section 10).
2. **The full check's word records** are tracked in MAM-private, added by `5a3c5dd7`:
   `shadow/Sheva-dagesh-sidecar/full-check-2026-12-16/page-words-koren.jsonl`, `-simtan`,
   `-simtiq` (27.5, 27.5 and 11.3 MB). **The best record** is those three files with the 17 pages
   of `turned-17/page-words.jsonl` substituted (the 17 scans were turned in place on 2026-12-16).
   `reread-simanim-dots-2026-12-16/`, `type-scale-280-1/` and the pilots change no box.
3. **Record shape** (written by `py/sd_editions/pilot.py`, `_write_page_words`): one line per
   page with `page`, `rotation_clockwise` (90 on Simanim Tiqqun `C272`, `C273`, `C304`, `C305`),
   `column` [x0, x1], `lines`, `atoms`, and `words`, each word `atom` [bkid, chapter, verse,
   atom-in-verse], `line`, `box` [x0, y0, x1, y1], `flags`. Atoms are exactly the page index's
   (`scan_pages.text.book_atoms`). `line` counts the lines `geometry.text_lines` detected, running
   heads included. Boxes are in the stored JPEG's pixels after `rotation_clockwise`, EXIF ignored;
   all words on a line share y0 and y1. Unplaced atoms are absent.
4. **Coverage of the best record:**

   | | Koren | Simanim Tanakh | Simanim Tiqqun |
   | --- | ---: | ---: | ---: |
   | Pages recorded / pages with a page record | 1,207 / 1,240 | 1,360 / 1,398 | 387 / 398 |
   | Boxes | 297,871 | 298,159 | 116,057 |
   | Unplaced atoms (pages) | 183 (71) | 199 (133) | 111 (58) |
   | Boxes with a flag | 2.6% | 2.4% | 13.3% |

   The run located only pages holding one of its 9,392 population words, so 82 text pages
   (17,240 atom slots) have no record. The flags are: width outside 0.8 to 1.25 of the
   prediction; the line has unmatched ink or an unplaced atom; merged with a neighbour that no
   maqaf joins; and, since `ce94ea21`, a page-level cost flag.
5. **The locator is deterministic.** Later runs at `3a5e35d7`, `ce94ea21` and `86d4953c`
   reproduced the boxes byte for byte on every shared page whose scan had not changed. It reads
   the scans, `in/scan-pages/` and MAM-parsed, and nothing in MAM-private; only its driver,
   `py/main_sd_editions.py run`, needs MAM-private's `sample.json`. The full run located 2,954
   pages in 7,663 s, 2.59 s a page, so all 3,036 pages with a page record would take about 2.2
   hours plus OneDrive downloads.
6. **Quality.** Codex judged 1,572 tiles chosen for cause: 1,298 right, 272 wrong, 2 unsure (132 on
   the upside-down pages, now superseded; 90 where the box or bar missed the letter; 52 at a ketiv/qere,
   judged as though Koren's text there had the ketiv's letters with nothing more). The
   full check recorded 57 Koren sites as having the ketiv's letters; Codex's recheck of
   2026-12-17 found the pointed qere in Koren's outer margin beside the line at all 57, 31
   in the right margin and 26 in the left (5.6). "Wrong" there mixes a wrong word box with a wrong letter bar. All 600
   random sites were right, drawn from agreeing sites. Session 274 found an unflagged wrong box at
   Numbers 23:27, Simanim Tiqqun `C183.jpg` line 31. Codex's verdicts are in MAM-private
   (`analysis.json`, "placement") and are private content.
7. **The census oracle** (`D:/codex-census-2026-11`, outside every clone, on the desktop's D:
   drive only; Tesseract OCR, independent of the locator's ink geometry): Koren word boxes for 16,693
   atoms (padded crop rectangles, median 493 by 207 px); line boxes for 16,507 Koren and 16,268
   Simanim Tanakh atoms; nothing for the Simanim Tiqqun. Against the best record, the box centre
   falls inside the census box for 16,220 of 16,320 Koren word boxes (100 outside, 46 unflagged)
   and for 16,099 of 16,132 Koren and 15,826 of 15,901 Simanim Tanakh line boxes (8 and 18
   unflagged outside). Which side is right in each case is undetermined. **The lost join files**
   are a pure merge of these sets and drop the OCR word boxes, so rebuilding them adds no boxes.
   Session 298 deleted the folder and its OneDrive copy on 2026-12-17, once step 4 had used it
   (a dated note of session 295c); step 5 reads the census's disagreements from step 4's output,
   `.novc/sd295/census-compare.json`, gitignored, in the clone that ran step 4.
8. **The Simanim Tiqqun specifics.** Only its pointed column is boxed. 2,262 atoms lie on more
   than one page (haftarot and other repeated readings), and on `C265.jpg` the page index lists
   Hosea 12:13 to 14 (17 atoms) twice, which the locator places but `_read_page`'s atom-keyed
   dictionary collapses. One box is degenerate: `C132.jpg`, Leviticus 16:11 atom 17, zero width.
9. **Two-book pages and two-column pages.** On 9 two-book pages the locator puts the continuing
   book first, which is reading order and differs from the page index's listing. Two-column pages
   are read across each line, so a line spans both columns.
10. **Size.** The best record is 66.2 MB as stored. With each word as an array of integers it is
    31.2 MB (Koren 13.1, Simanim Tanakh 13.0, Simanim Tiqqun 5.1), 7.1 MB gzipped. MAM-basics'
    pack is 513 MiB today.

### 4. Repositories, checkouts and owner

- **Repositories:** MAM-basics (writes, under 288-1 A); MAM-private (read only, for the one-time
  reproduction check in step 4). The commander chooses the clones, in a forest Claude owns. The
  work is worktree-compatible, but a full clone is the default.
- **Machine:** the generator reads the scans at `mb_cmn.paths.book_scans_root()`
  (`$HOME/OneDrive/Documents/ScansOfBooks`), so the run is on a machine of Ben's. Step 4's census
  comparison reads `D:/codex-census-2026-11`, which exists only on the desktop; on the laptop that
  comparison is skipped and the skip recorded. Session 298 deleted that folder on 2026-12-17,
  once step 4 had used it (a dated note of session 295c); step 5 reads step 4's output,
  `.novc/sd295/census-compare.json`, in its place.
- **Baseline:** the development clone's `HEAD` must contain MAM-basics `b4870476` (check with
  `git merge-base --is-ancestor b4870476 HEAD`), and MAM-private's `HEAD` must contain `5a3c5dd7`.
  Record both exact `HEAD`s before the first edit.
- **Interpreter:** the clone's own `./.venv/Scripts/python.exe`, run from the repository root; in a
  linked worktree, the home clone's interpreter by absolute path.
- **Skills and instructions:** MAM-basics `AGENTS.md`; `doc/review-trial.md`, "Focused work and
  nightly checks"; `iterative-document-editing`; `verse-links` (for step 6); `text-with-images`
  before showing Ben any box or crop; `github-issues` only if an issue comes up.
- **Owner of final integration:** the executing session the commander places. It commits and
  pushes MAM-basics `main`; the commander tracks it. Nothing waits on another session.

### 5. Design

#### 5.1 The files

`in/scan-pages/words/<edition-id>.jsonl` for `koren`, `simanim-tanakh` and `simanim-tiqqun`,
UTF-8, LF line endings, one JSON value per line:

1. **Line 1, the header:** `edition`; `description`; `consumer_notice`, saying that boxes are
   locator output, that a flagged or null box is not a statement about the print, and naming this
   section of `doc/scan-pages.md`; `generated_by` (the subcommand and the tool commit); and
   `column_dictionary`, naming each field below. This follows the entry indexes'
   `{header, body}` contract in `doc/scan-pages.md`, "Codex entry indexes", adapted to one page a
   line so that a regenerated page shows as one changed line.
2. **One line per page**, in the page index's `pages` order: `page`, `size` [width, height] of
   the image the boxes are in, `rotation_clockwise`, `column` [x0, x1], `lines`, `page_flags`
   (the cost flag or none), and `slots`.
3. **`slots`** lists every atom slot the page carries, in reading order, once each, including
   repeated slots such as `C265.jpg`'s, each as `[bkid, chapter, verse, atom, line, x0, y0, x1, y1,
   flags]`, with `line` and the four coordinates `null` for an unplaced atom. `flags` is a list of
   short codes: `width`, `line`, `merged`, `kq` (the slot is a ketiv/qere's; see 5.6), and
   `verdict-wrong` or `verdict-doubt` from 288-4. A degenerate box such as `C132.jpg`'s is written
   as unplaced with the code `degenerate`. Session 295 added, on 2026-12-17, that so is a box
   not inside the image: step 4 found ten such boxes on the Simanim Tanakh's `C3-Ee-0923.jpg`,
   the last page of Ezekiel, where the locator took a narrow column for two lines that run the
   page's full width.

Boxes keep the locator's frame: the stored JPEG's pixels, origin top-left, after rotating by
`rotation_clockwise`, EXIF orientation ignored. The header says so. Expected size: about 31 MB
for the three files, a few MB compressed per regeneration in Git's history.

**Doubtful boxes** (session 295's successor, 2026-12-17, for Ben's 296-2 A, section 1). A box
is doubtful where its slot has `width`, `line`, `merged`, `verdict-wrong` or `verdict-doubt`,
or its page has `cost`: the word is on its slot's line or within two lines of it, and the box
is only a hint, which no check takes as the word's place. 296-2 A names the locator's three
codes and its cost flag; the two verdict codes join them because a box judged wrong or
doubtful on the scan is no find either. `kq` says what a slot is, not that its box is in
doubt. The header's `consumer_notice` and `column_dictionary` say so; no slot changes. One
function, `scan_pages.words.doubtful`, decides it for the consumer and the generator's counts.
Since Ben's 296-8 A of 2026-12-18, `ocr` makes a box doubtful too, each page has `ocr_boxes`,
and the page codes include `ocr-line` and `ocr-error` (5.7).

**Labels in place of codes** (session 313b, 2026-12-20, for Ben's 313-5 A, section 1). The
files now give each slot one label, sure, likely, unsure or not found, with its box and, for an
unsure word, a second place; `page_flags`, `ocr_boxes` and the slots' codes are gone, and each
page has `line_bands` in their place. 5.8 gives the format and the rules. What this section, 5.3,
5.4 and 5.7 say of codes, doubtful boxes and hints describes the files before then.

#### 5.2 The generator

`py/main_scan_pages.py words <edition> [--page FILE ...]`, a new subcommand in the existing
entry point. It runs `sd_editions.word_locator.locate_page` unchanged on every page that has a page
record or a Simanim Tiqqun occurrence interval, or only on the named pages, and writes the
edition's file, replacing only the pages it ran when `--page` is given. It reads the scans,
`in/scan-pages/` and MAM-parsed, and **never MAM-private**: it must not call
`sd_editions.pilot.sidecar_shadow()` or anything that requires the sibling. It takes each slot
from the locator's page model by position, not through `_read_page`'s atom-keyed dictionary, so
repeated slots survive. It refuses an edition other than the three. It prints progress per page
and a final count of pages, slots, unplaced slots and flags.

Declare it in `py/tests/test_mega_coverage.py`'s `NOT_IN_MEGA` beside the other `scan_pages`
entries, with Ben's answer to 288-2, A, as its reason: refreshes of MAM's text are exempt, and a
change to the locator or to a scan owes a rerun of the pages it affects. `py/tests/test_entry_point_subcommands.py`,
`test_every_subcommand_is_documented_and_every_entry_registered`, then requires the subcommand to
be documented and registered; satisfy it, don't loosen it.

#### 5.3 The lint

Extend `py/scan_pages/check.py`'s `check_all` (run by `py/main_scan_pages.py check` and by
`py/tests/test_scan_pages_index.py`, `test_tracked_indexes_pass_every_lint`). It reads only the
tracked word files, the tracked page index and MAM-parsed, so it runs in any clone, the cloud's
included. For each edition with a word file:

1. Every page line names a text page of that edition's page index; no page appears twice.
2. **Slots:** each page's slots equal, in order, the atom slots that the page index assigns to that
   page, in reading order, derived by one function in `py/scan_pages/` that the generator also
   uses. Reading order is the locator's: on a two-book page the continuing book first.
3. **Boxes:** for each placed slot, `0 <= x0 < x1 <= width` and `0 <= y0 < y1 <= height`, and the
   box lies within the page's `column`; all boxes on one line share y0 and y1; along the slots,
   line numbers never decrease.
4. **Verdicts:** every entry of the verdict list names a slot that exists.
   **`kq`:** a slot has the flag exactly when the shared slot function says it stands for a
   ketiv/qere (5.6).
5. It prints, per edition, pages and slots checked and unplaced slots, so a green run that checked
   nothing is visible.

Before relying on rule 3's column and line rules, step 3 measures them over the generated data;
any breach is a finding to report, not a rule to loosen silently. Ben's 296-8 A adds the OCR
pass's rules (5.7). Ben's 313-5 A replaces rules 3 and 5 and the OCR pass's rules with the
labels' (5.8).

#### 5.4 The consumer

- `py/scan_pages/lookup.py`: the resolution returns, for each edition that has a word file, the
  line and box of each atom of the query (a verse, or a phrase-qualified verse), or says the atom
  is unplaced or its page unrecorded. It renders nothing and opens nothing. `lookup`'s CLI output
  is unchanged: still one link per scan.
- `py/main_scan_pages.py crops <book> <c:v> [<phrase>] --out <dir>`: for each page the resolution
  returns in the three editions, writes one PNG of the lines holding the query, padded 1.0 line
  height above and 0.5 below (the padding `py/accgram/zoom_line.py` uses), plus one line of
  context, after rotating as the boxes require, with the atoms' boxes outlined; and a small JSON
  beside them naming each crop's scan, printed page, lines and boxes. At a Koren slot flagged
  `kq`, the crop also takes in the page's outer margin beside the line and half a line above and
  below it, so that it shows the pointed qere where Koren has one (5.6). `--out` is required and
  must lie outside every tracked tree. It opens nothing. Declared in `NOT_IN_MEGA` as an
  interactive, on-demand command like `lookup`.
- **Doubtful boxes** (session 295's successor, 2026-12-17, for Ben's 296-2 A, section 1, as 5.1
  defines them). The resolution gives such an atom the status `doubtful`, with no `box`, its box
  as `hint`, and `lines`, the lines within two of its line. `crops` shows a doubtful atom's line
  with two lines above and two below, in place of one, outlines its hint dashed in orange and a
  placed box in red, and names in `crops.json` the lines each crop shows (`lines_shown`).
  Since Ben's 296-8 A of 2026-12-18, an atom whose slot has `ocr` also has OCR's box as
  `ocr_hint`, which `crops` takes in and outlines dashed in blue (5.7). Since Ben's 313-5 A of
  2026-12-20, an atom's status is its label, and an unsure word's places take the place of both
  hints (5.8).
- The `verse-links` skill's canonical copy, `dot-claude/skills/verse-links/SKILL.md`, "Showing a
  verse or word in Ben's scanned editions", step 2: for Koren, the Simanim Tanakh and the
  Simanim Tiqqun, run `crops`, read every crop, and fall back to opening the page where a slot is
  unplaced, flagged or unrecorded; Jerusalem Crown and Dotan BHL stay as today. Step 3's table
  says how each crop was found. Deploy with `./.venv/Scripts/python.exe py/main_repo_util.py
  --sync-user-config` from a full clone, after the commit is on `origin/main`. Session 295's
  successor added, on 2026-12-17, for Ben's 296-2 A: step 2 finds a doubtful atom's word by eye
  on the five lines its crop shows, never reports the hint as its place, and opens the page only
  where the word is on none of them. For 296-1 A, item 8 of that section says that Koren's verse
  numbers give the line each verse begins on. Session 295c added to item 8, on 2026-12-17,
  session 296c's paragraph on where the Simanim Tanakh and the Simanim Tiqqun have their verse
  numbers, which 296c checked on the Simanim Tanakh's printed pages 177, 380, 1050 and 1431 and
  the Simanim Tiqqun's 14, 89, 117, 168, 300 and 385; step 2 now finds a doubtful word with the
  verse numbers in all three editions. For Ben's 295-4 A of 2026-12-18 (section 1), session 295c
  added a bullet to item 7: Koren's marginal qere can differ in its letters from MAM's qere, as at
  Joshua 18:19, so an agent reads the qere's letters from the margin. The word index needs no
  change for it: nothing in it compares MAM's letters with Koren's margin.

#### 5.5 Box verdicts

`in/scan-pages/words/box-verdicts.json`, hand-made: a list of `{edition, page, slot address,
verdict, note}` where verdict is `wrong` or `doubt`, each judged by looking at the scan. The
generator applies it by adding `verdict-wrong` or `verdict-doubt` to the slot's flags; a wrong
box is kept, flagged, not redrawn. The candidates are Codex's 142 wrong or unsure tiles off the
upside-down pages, the Numbers 23:27 case at `C183.jpg`, and the census disagreements left
unflagged by the locator (step 4). The list records what the scan shows and never why a word was
chosen for a look, so nothing of the SD check's findings enters MAM-basics. Codex's 52 tiles
judged wrong at a ketiv/qere are not box errors: Codex's recheck found the pointed qere in
Koren's outer margin at every such site, and the box frames the accented ketiv, as 5.6 says
it should, so such a tile gets a verdict only if its box misses the accented ketiv.

**Boxes drawn by eye** (session 313b, 2026-12-20, for Ben's 313-3 A and 313-4 A, section 1). An
entry may also have `box`, [x0, y0, x1, y1], the word's box drawn on the scan; such a word is
sure at that box (5.8). The 15 verdicts that step 5 left have one each. Since Ben's 313-5 A, the
generator applies a verdict through the labels, not by adding a code: a box judged wrong is never
a place of its word, and one judged doubtful is no more than a candidate.

**Reconciling with the SD check's work on the 71 sites** (Ben's further point on 288-4, quoted in
section 1: "Maybe just reconcile once both are done"). Ben is separately working on the full
check's 71 sites where Codex found the locator's placement wrong and could not find the letter.
That work may change the locator, `py/sd_editions/word_locator.py`, or settle by eye where a word
stands. The two pieces of work meet at two points, and neither needs messages back and forth
while both run:

1. **The locator belongs to that work, not to this plan.** This plan runs the locator unchanged
   and never edits it. A locator change that lands before step 4 is in the index from the start.
   One that lands later owes a rerun of the pages it affects with `words --page`, with the diff
   read, as Ben's 288-2 A already requires of a locator change. Ben's 296-7 A of 2026-12-18
   (section 1) gave this plan's executor one such change, for the Simanim Tanakh; section 11 says
   what it changed and which pages were rerun.
2. **Step 5 comes after that work is done.** Its candidates include the 71 sites, and what that
   work found at each is read before looking. If that work is not done when step 4 is, step 6
   runs first and step 5 waits; the executor asks the commander when that work is done.

#### 5.6 Koren at a ketiv/qere

Session 293 wrote this section's text in
`koren-qere-293/plan-288-section-5.6-revision-2026-12-17.md` in the shared notes folder.
Session 288 folded an earlier version into the plan before Ben approved it; this is 293's
amended text, which the commander froze at 18:44 New York time on 2026-12-17, with its last
paragraph as session 293 amended it after Ben's answer to 293-2, at 20:27. It says what
Koren's space at a word read but not written holds, and words its notice so that
MAM-basics' prose lint accepts it.

**What Koren has.** Session 293 looked at Koren's scans on 2026-12-17, deciding each side from a
separate crop of each margin. Session 292's look at 57 sites, in
`sd-comparison-289/koren-findings-from-292.md` in the shared notes folder, agrees.

- **The text has the accented ketiv**, Ben's term: the ketiv's letters with their accents and
  no vowel points (1 Kings 8:26, Joshua 15:63, Genesis 30:11, Judges 16:25, and session 292's
  three).
- **The pointed qere**, with its points and accents, stands in the **outer margin** beside the
  ketiv's line: the right margin on an even printed page, the left on an odd one. The verse
  numbers stand in the inner margin. The printed page number stands at the outer foot corner
  (bottom right on page 206, bottom left on page 27). Odd pages are the left-hand pages of a
  book bound on the right, so this is the outer margin, as Ben said.
- **Two ketiv/qere on one line:** both qeres stand side by side beside the line, in the verse's
  order, the first on the right, sometimes with a vertical bar between them (Ezekiel 36:13 and
  36:14, page 506; the second of Jeremiah 51:34's two lines, page 446) and sometimes with only
  a space (2 Samuel 23:9, page 182; the first of Jeremiah 51:34's lines).
- **Three on one line:** the margin takes a second row, set just below the line's row (Jeremiah
  51:34, page 446; 2 Samuel 23:9, page 182) or, with the rows straddling the line, half a line
  above and half below (Jeremiah 50:11, page 442). Measured from the rows of ink in the margin,
  every qere at these places stands within about half a line of its own line.
- **Ben's "traffic jam"**, two or more on line N and one or more on line N+1, occurs at 13 places
  in the records (counts below). At the four looked at (Jeremiah 51:34 to 35, page 446;
  Jeremiah 50:11 to 12, page 442; Ezekiel 36:13 to 15, page 506; Daniel 2:42 to 43, page 207),
  line N+1's qeres stand beside line N+1, below line N's rows.
- **No marginal qere.** At some ketiv/qere, Koren's text has the ketiv's letters with the qere's
  points, and the margin has nothing: every one that MAM's data records with its
  mater-lectionis template (`TRIVIAL_QERE`), such as Genesis 49:11 (page 77) and Deuteronomy
  22:15 (page 306), and about one in twenty of the ordinary ones, mostly where the qere adds a
  letter at the word's end, such as Genesis 27:29 (page 39) and 1 Samuel 24:18 (page 130).
- **A word read but not written** leaves a space in the text that holds only the qere's accent
  (a tipḥa at Ruth 3:5, a zaqef qatan at Ruth 3:17, page 160), with its pointed qere in the
  margin. **A word written but not read** stands unpointed in the text,
  with nothing in the margin (Ruth 3:12, page 160).
- **Unequal ketiv/qere.** At Genesis 30:11 (page 44) the text has the one accented ketiv and the
  margin the two-word qere. At Judges 16:25 (page 75) the text has the two-word accented ketiv
  and the margin the one-word qere.
- **The outer margin holds more than qeres:** Hebrew numerals that are not verse numbers,
  perhaps the sedarim's (beside Ezekiel 33:16, page 501, and three other lines), and, in the
  Torah, aliyah notes such as מפטיר (session 292, page 304).

**What the index records.** The page index's atom projection, `py/scan_pages/text.py`, spells a
slot at a ketiv/qere as the qere, and gives the unequal kinds their slots as its module
docstring says; a word read but not written has no slot. The locator places each slot on ink in
Koren's text column, and the index boxes nothing in a margin. So **a Koren box at a ketiv/qere
frames the text: the accented ketiv where the qere is in the margin, and the ketiv's letters
with the qere's points where it is not; never the pointed qere.** At an unequal ketiv/qere the
slots and the ink disagree in number: at Genesis 30:11 the locator put the first of the qere's
two slots on the whole ketiv and left the second unplaced, and at Judges 16:25 the one slot's
box covers part of the two-word ketiv, flagged.

The generator marks every slot drawn from a ketiv/qere of any kind `kq` (5.1), from the shared
slot function that the lint also uses. The flag does not say whether Koren has a marginal qere
there: that follows from MAM's template only in part (the mater-lectionis template never has
one; an ordinary ketiv/qere usually does).

**The words for the notice.** The header's `consumer_notice` for Koren, and the new section of
`doc/scan-pages.md`, say:

> At a slot flagged `kq`, Koren's box frames the text, never the margin. Koren's text there has
> the accented ketiv, the ketiv's letters with their accents and no vowel points, and the
> pointed qere stands in the page's outer margin beside the line: the right margin on an even
> printed page and the left on an odd one, a second qere beside it in the verse's order, a third
> on a row just above or below. At some ketiv/qere, including every one in MAM's
> mater-lectionis template, Koren's text has the ketiv's letters with the qere's points, and the
> margin has nothing. A word read but not written has no slot: Koren's text has a space for it,
> holding only the qere's accent, and its pointed qere stands in the margin.

The Simanim Tanakh's and the Simanim Tiqqun's notices say only that a `kq` box frames what the
locator matched in the text column: nobody has looked at what either has at a ketiv/qere.
Session 295c added, on 2026-12-18, for Ben's 295-3 A (section 1): the Simanim Tanakh's notice now
says what its text has at the five ketiv/qere that step 6 looked at (section 11, step 6, item 3),
and that nobody has looked at its other ketiv/qere. The Simanim Tiqqun's notice is unchanged.
Since 2026-12-31 Koren's notice says "A word read aloud but not officially written", by Ben's
decision 111-1.

**The column rule of 5.3 stays as it is.**

**The measurement** (session 293, 2026-12-17, MAM-basics `e0f27e7f`, MAM-private `3a5b5eb5`;
the full check's Koren records with the 17 turned pages substituted, as section 3, item 2,
says). A throwaway script marked each slot by the template it came from and checked that its
atoms equal `scan_pages.text.book_atoms` in every verse of MAM's data.

| | Count |
| --- | ---: |
| Ketiv/qere in MAM's data that take a slot | 1,204 (1,233 slots) |
| … of which ordinary / mater-lectionis template / unequal and special / written but not read | 1,013 / 146 / 37 / 8 |
| Words read but not written (no slot) | 9 |
| Ketiv/qere slots on Koren's 1,207 recorded pages | 1,206 |
| … placed | 1,201 |
| Placed boxes at an ordinary ketiv/qere with a flag | 138 of 995 (all Koren boxes: 7,609 of 297,871) |
| Ketiv/qere whose slots are all placed | 1,172, on 1,094 lines |
| Lines with one / two / three / four ketiv/qere | 1,022 / 67 / 4 / 1 |
| Two or more on line N and one or more on N+1 | 13 places |
| Lines of ordinary ketiv/qere with ink in the outer margin beside them / without | 875 / 50 |
| Lines of mater-lectionis ketiv/qere with a marginal qere | 0 of 123 (11 have other ink: 7 running heads, 4 other numerals) |

**Not in this plan, by Ben's 293-2 A of 2026-12-17 ("redo nothing"):** boxing the marginal qere,
and redoing any Koren box.

#### 5.7 OCR beside the word locator

Added by session 295e on 2026-12-18, for Ben's 296-8 A (section 1).

**The pass.** `words` (5.2) runs `py/scan_pages/words_ocr.py` on each page after the locator.
It is session 296g's trial of 2026-12-18 unchanged, and its module docstring gives the method:
Tesseract reads the text column, from 60 pixels beyond it on each side, one line at a time,
from a scan turned black and white, and its letters are aligned with MAM's letters of the page's
slots, letters only, with no point or accent. Each slot whose letters it aligns gets OCR's own
box: the ink of those letters on the line that holds most of them, as tall as the band OCR read.
Run on the trial's 38 pages, the pass gave the trial's letters and boxes exactly, all 9,078 boxes.
Two rules are new, added by session 295e on 2026-12-18, when a look at OCR's flags on all pages
found many to be OCR's own mistakes (section 11). OCR's box counts only where at least two of
the atom's letters, and at least half of them, are aligned with the same letter
(`words_ocr.strong`). And OCR does not check the Simanim Tanakh's slots with `kq`
(`words_ocr.checked`): its text has the ketiv's letters unpointed in grey type beside the
pointed qere (5.6), and OCR, which reads letters only, often aligned the atom with the ketiv.

**What the files record.** A slot gets the code `ocr` where OCR placed its atom, by those rules,
and either the centre of OCR's box lies outside the locator's box or the locator left the slot
unplaced. The page's `ocr_boxes` gives OCR's box for each such slot, in the slots' order, as
`[k, x0, y0, x1, y1]`, with k counting the page's slots from 0. A page gets `ocr-line` where OCR
placed atoms, by the same rules, on a line on which the locator drew no box, and `ocr-error`
where OCR failed, so
that no slot was checked. The locator's lines, boxes and codes are unchanged, and `generated_by`
names the OCR engine, its binding and its model. Under 296-2 A, `ocr` makes a box doubtful
(5.1): the word is on its slot's line, within two lines of it, or at OCR's box. OCR's box is a
hint too, never a find: an agent settles each flag by eye when it looks at the word, and a box
verdict (5.5) can record what it saw.

**The lint** (5.3) adds: every page has `ocr_boxes`, which names exactly the slots with `ocr`, in
order, each box inside the image; a page with `error` or `ocr-error` has neither `ocr` nor
`ocr-line`; and no slot of the Simanim Tanakh with `kq` has `ocr`.

**The consumer** (5.4): `word_places` gives a slot with `ocr` its OCR box as `ocr_hint`, and
`crops` takes it into the crop, outlined dashed in blue.

**The dependency and the model.** tesserocr 2.13.0, whose wheels carry Tesseract 5.5.4, is in
`requirements.txt` and `constraints.txt` from a commit of its own. Its Hebrew model is
tessdata_best's `heb.traineddata`, 3.7 MB, Apache 2.0, Git blob `0fc27335` in
tesseract-ocr/tessdata_best, where it is unchanged since 2017; the pass checks its SHA-256 at
every run. By Ben's 295-5 A of 2026-12-18 (section 1) it is tracked as
`in/tessdata/heb.traineddata`, downloaded from tessdata_best's release 4.1.0, beside that
repository's `LICENSE` and a README that gives its exact source; the pass reads it there.

**Reruns.** A change to `words_ocr`, to tesserocr or to the model owes a rerun of every page with
`words`, with the diff read, as a change to the locator does (5.2).

**Since Ben's 313-5 A** of 2026-12-20 the files keep no code and no OCR box: OCR's box is one of
the two ways that 5.8's labels weigh, and OCR's letters are its letter test's. `words_ocr` reads
and aligns as before, with the same two rules.

#### 5.8 One label per word

Added by session 313b on 2026-12-20, for Ben's 313-5 A (section 1).
`py/scan_pages/words_settle.py` gives the labels; its docstring and code are the rules in full.
Session 313b measured them on all three editions with a scratch script, and the module gave that
script's labels and boxes on the 15 pages compared before the files were regenerated, apart from
the change that "What changed from the codes" below names (section 11).

**A page line** holds `page`, `size`, `rotation_clockwise`, `column`, `lines`, `line_bands` and
`slots`. `line_bands` gives, for each line on which the locator drew a box, `[line, y0, y1]`, the
band its boxes on that line share. On a page that the locator could not read, `size`, `column`,
`lines` and `line_bands` are null and every word is not found. Each slot is `[bkid, chapter,
verse, atom, label, line, box, other, kq]`: `box` is `[x0, y0, x1, y1]`; `other` is an unsure
word's second place; `line` is the line of `box`, the line whose band holds the box's centre or
else the nearest band's (`words.line_of`); and `kq` is true where the slot is drawn from a
ketiv/qere (5.6).

**The labels.** Two independent ways find a word: the word locator, from the ink, and OCR, from
the letters (5.7).

1. **sure:** the two put the word in the same place (the centre of OCR's box lies inside the
   locator's box, which is the box kept), unless that box was judged doubtful on the scan; or
   the box was drawn on the scan by eye (5.5).
2. **likely:** one place stands and nothing contradicts it. It is the locator's box, where OCR
   did not place the word and the locator has no doubt of its own (its codes `width`, `line` and
   `merged`, or its page's cost); or the one place that the order test lets stand; or the place
   that the letter test picks or confirms.
3. **unsure:** two places and nothing chooses between them, or one place that nothing confirms.
   `box` and `other` give them. Under 296-2 A the word may be at either, on their lines or within
   two lines of them, or elsewhere; neither box is its place.
4. **not found:** neither way placed the word, or its one box was judged wrong on the scan.

**The order test.** The nearest sure words before and after a word bound where it can stand,
right to left on a line and lines top to bottom, and a place whose centre lies in another word's
sure box is out. Where exactly one place passes, the word is likely there.

**The letter test,** at an unsure word and at one that the order test placed, scores OCR's letters
inside each place against MAM's letters of the atom: 1 less their edit distance, with letters
Tesseract confuses at half cost, over the longer length. A place wins with at least 0.5 and a lead
of 0.25; a lone place is confirmed at 0.6. Where the locator's box and OCR's overlap and each
holds part of the word, as at an עד whose locator box holds only the ayin, the word is likely at
their union. On a page where fewer than half the words are sure, a likely word that the letter
test did not support is unsure.

**What changed from the codes.** A box judged wrong on the scan is now never a place: where OCR
put the word elsewhere, OCR's box is its one candidate, and otherwise the word is not found,
where the scratch script had called it unsure with no place. A box judged doubtful on the scan
is a candidate beside OCR's box even where the two agree, so the order and letter tests choose
between them. A page where OCR failed is labelled from the locator alone.

**The lint** (5.3) checks that each slot has a label; that a word not found has no line and no
box, and every other word a box inside the image; that only an unsure word has `other`; that
`line` is its box's; that sure words never go back a line; that `kq` is the slot's; that a box
drawn by eye is its word's, as sure; and that `line_bands` run in order within the page's lines
and its image. It prints the count of each label per edition. The old rule that a box lies within
`column` is dropped: an OCR box can reach past it.

**The consumer** (5.4): `word_places` gives each atom its label as `status`, with `line`, `box`
and `kq`, and for an unsure word `other` and `other_line`. `crops` outlines a sure or likely box
in red with a line of context above and below, and each place of an unsure word dashed in orange
with two lines above and two below; a word not found is in `crops.json` only.

### 6. Steps

Each step ends with a commit unless it says otherwise, and the executor reports to the commander
at each step's end.

1. **Preconditions.** Verify the checkout (`git rev-parse --show-toplevel`, `git rev-parse HEAD`,
   the branch, `git status --porcelain`) and the baseline ancestry in section 4. Confirm
   `MAM-parsed/` is present and `py/main_scan_pages.py check` passes before any edit. Run the
   focused tests once and record their counts:
   `./.venv/Scripts/python.exe py/main_test.py py/tests/test_scan_pages_index.py py/tests/test_mega_coverage.py py/tests/test_entry_point_subcommands.py`.
   Check by script that no scan of the three editions carries an EXIF orientation other than 1
   (read the tag only); a scan that does is a finding to report before step 3.
2. **Record the plan.** Add this plan, with Ben's 288 answers, as a new section of
   `doc/scan-pages.md` (see "Where the plan is committed"). Amend the Decisions bullet that calls
   line depth out of scope so it points to the new section. Commit: "Plan the word index of three
   scanned editions (Ben's 288 answers)".
3. **The generator and the lint.** Write 5.1 to 5.3. Run `words` with `--page` on a trial set:
   Koren `A1-G-001.jpg` to `A1-G-010.jpg`; a two-book page (find one in the page index); Simanim
   Tiqqun `C265.jpg`, `C272.jpg` and `C132.jpg`; one of the 17 turned pages. Confirm by reading the
   output that repeated slots, rotation, the degenerate box and reading order come out as 5.1
   says. Run `check`. Commit the code and these trial pages' lines.
4. **Generate the three editions and compare.** Run `words` on each whole edition in the
   background, one edition at a time (about 2.2 hours in all). Then, with throwaway scripts in a
   gitignored scratch folder:
   1. **Reproduction:** on the 2,954 pages of the best record (section 3, item 2), every placed
      slot's line and box must equal the best record's, and the same atoms must be unplaced,
      apart from `C265.jpg`'s repeated slots and `C132.jpg`'s degenerate box. The page-level cost
      flag, added after the full run, may appear on 8 pages (section 3, item 5). Any other
      difference is a finding: stop and report it.
   2. **Census:** for every atom the census boxes, whether the index's box centre lies inside the
      census's word box (Koren) or line box (Koren and the Simanim Tanakh). List each
      disagreement that carries no locator flag. Expect about 46 + 8 + 18 at most, given section
      3, item 7, plus new pages.
   3. Read `check`'s counts, the 82 newly recorded pages' unplaced and flagged slots, and every
      diff of `in/scan-pages/`. The page index's five JSON files must be byte-identical.
   Commit one edition's file per commit. Record the counts of 1 and 2 in `doc/scan-pages.md` as a
   dated observation, stating only counts: MAM-private may be named but not its contents or path.
5. **Box verdicts**, once the SD check's work on the 71 sites is done (5.5). Read what that work
   found at each of the 71 sites. Then render tiles of each candidate with its box outlined, with
   `py/sd_editions/sheets.py` or a scratch script, into a gitignored folder, never a tracked tree.
   Look at each; write `box-verdicts.json`; rerun `words --page` on the affected pages; run
   `check`. Commit.
6. **The consumer.** It may run before step 5 (5.5). Write 5.4. Try `crops` on: Exodus 39:11 (Ben's example of
   2026-12-02); a verse across a page break; a verse on a two-book page; a haftarah verse that the
   Simanim Tiqqun prints on more than one page; a verse on `C272.jpg`; a verse with an unplaced
   atom; and, for 5.6, Koren at 1 Kings 8:26 (page 206, an even page), Joshua 15:63 (page 27, an
   odd page), Jeremiah 48:20 (page 438, two qeres on one line), Jeremiah 51:34 (page 446, three on
   one line and two on the next) and Genesis 49:11 (page 77, no marginal qere). Each crop must show
   the text's word boxed and, where Koren has one, the pointed qere in its outer margin. Read every
   crop before claiming it worked. Item 7 of the same skill section, on Koren's marginal qere, now
   exists (session 293, Ben's 289-6 A); keep it when rewriting step 2. Update the skill, commit,
   push, deploy, and check the deployed copy matches.
7. **Close.** Update `doc/scan-pages.md`'s "Using the index" with the new commands and its status
   list with a dated entry; reconcile every requirement of this plan as implemented, superseded,
   deferred or unresolved. Report to the commander.

### 7. Checks a commit owes

Under `doc/review-trial.md`, "Focused work and nightly checks", which controls during the trial:

- **Every commit:** `git diff --check`; Black at defaults on each changed Python file; `py/main_scan_pages.py
  check`; the three focused test files of step 1, with counts compared to step 1's.
- **Data commits (step 4 and 5):** the regenerated file's diff read and explained; the page
  index byte-identical.
- **Skill commit (step 6):** the deployed live copy compared with the canonical copy.
- **Broad checks:** the mega and the full suite are the nightly default; this work has no
  consequence that cannot wait for them. The last commit pushed states, as MAM-basics `AGENTS.md`
  requires, which broad checks were skipped and why: the word files are read by no mega step and
  by no product.

**Expected unchanged:** every product, every mega output, the five `in/scan-pages/<edition>.json`
files, MAM-private entirely. Any other diff is a finding.

### 8. Integration and commit discipline

The executor works on MAM-basics `main` in its full clone, commits each step as above, and before
each push fetches `origin`, merges `origin/main` if it moved, reruns step 1's focused checks, and
pushes normally. It never rewrites history. Data commits are separate from code commits. If the
clone is a linked worktree, the `linked-worktrees` skill governs its integration. No Pages
dispatch, no issue edits, no message to anyone outside these sessions.

### 9. Where the plan is committed

In MAM-basics `doc/scan-pages.md`, as a new section "Word-level index of
Koren, the Simanim Tanakh and the Simanim Tiqqun" just before "Scope beyond the five editions":
that document is "the single plan-and-findings document for the undertaking (per Ben's
one-tracked-plan rule)".

### 10. Requirement ledger

| Requirement | Source | State |
| --- | --- | --- |
| What a record holds | 287-1 A | implemented: 5.1 |
| Which repository | 287-1 A | implemented: MAM-basics, regenerated from the scans (288-1 A); 5.1, 5.2 |
| Size | 287-1 A | implemented: section 3 item 10, 5.1 |
| Checks: slot lint and census comparison | 287-1 A | implemented: 5.3; the census compared once (288-5 A), section 11, step 4 |
| Whether to rebuild the lost join files | 287-1 A | superseded: not rebuilt (288-5 A) |
| The gaps: unrecorded pages and the 17 turned pages | 287-1 A | implemented: step 4 regenerated all pages; turned pages as scanned now |
| How flags and the qere font show | 287-1 A | implemented: 5.1 flags; the qere font stays in `tiqqun.type_spans`, joined by atom |
| How the lookup uses it | 287-1 A | implemented: 5.4, step 6 (288-3 A) |
| Rerun obligation | AGENTS.md hand-run rule | implemented: refreshes of MAM's text exempt (288-2 A); 5.2, 5.7, and `words`' entry in `NOT_IN_MEGA` |
| Known-wrong boxes | quality record | implemented: 65 box verdicts (5.5, 288-4 A); section 11, step 5 |
| Reconcile with the SD check's work on the 71 sites | Ben's further point on 288-4 | implemented: step 5 looked at the 67 places that Ben's review of the 71 sites gives (section 11) |
| Koren at a ketiv/qere: say what the box frames and where the pointed qere stands | Ben's answer to 289-6, point 2; Ben to session 288, 2026-12-17 (section 1) | implemented: 5.6 as revised by session 293, 5.1 `kq`, 5.3 rule 4, 5.4 crop margin |
| Whether any Koren box is redone, or the marginal qere boxed | Ben's answer to 289-6, point 2 | decided: neither (Ben's 293-2 A, 2026-12-17, "redo nothing") |
| What the Simanim Tanakh's notice says at a ketiv/qere | 295-3, from step 6's trial crops | implemented: the five places looked at (Ben's 295-3 A, 2026-12-18); 5.6 |
| That Koren's marginal qere can differ in its letters from MAM's qere | 295-4, from session 297's finding at Joshua 18:19 | implemented: a bullet in item 7 of the `verse-links` skill's section (Ben's 295-4 A, 2026-12-18); 5.4 |
| The Simanim Tanakh's Psalms: the wide he, the lines with only "hallelujah", printed page 1097 | 296-7 A (Ben, 2026-12-18, section 1) | implemented: the locator changed for the Simanim Tanakh alone, and its 73 changed pages rerun; section 11 |
| The lesson that a Koren box at a ketiv/qere frames the accented ketiv, in both places | 293-1 A (Ben, 2026-12-17, section 1) | implemented: the word locator's docstring and 5.6's notice |
| Koren's verse numbers, and where the Simanim editions have theirs | 296-1 A (Ben, 2026-12-17, section 1) | implemented: item 8 of the `verse-links` skill's section (5.4) |
| A box the locator doubts is reported as doubtful | 296-2 A (Ben, 2026-12-17, section 1) | implemented: 5.1's doubtful boxes, 5.4's hints, the notice, the `verse-links` skill |
| Measure Koren's lines against its verse numbers | 296-3 A (Ben, 2026-12-17, section 1) | not this plan's: session 296's measurement; nothing here changed for it |
| OCR checks the locator's boxes, and flags where the two disagree | 296-8 A (Ben, 2026-12-18, section 1) | implemented: 5.7, with two rules found by looking at its flags; the three editions regenerated; section 11 |
| Where OCR's Hebrew model lives | 295-5, from 296-8 A | implemented: tracked in `in/tessdata/`, with tessdata_best's `LICENSE` and a README (Ben's 295-5 A, 2026-12-18, section 1); 5.7 |
| Genesis 33:4, atom 7, in the Simanim Tiqqun's qere font | session 306's finding of 2026-12-18 | implemented: the scan (`C038.jpg`, line 17) shows the atom in the qere font, and `tiqqun.type_spans` records it, with the commander's agreement of 2026-12-18, since the Sheva-dagesh comparison reads those spans; `words --page C038.jpg` rerun after it left that page's boxes unchanged |
| The 15 boxes that step 5 left: 5 drawn by eye, 10 made from OCR's boxes | 313-3 A and 313-4 A (Ben, 2026-12-20, section 1) | implemented: each a box verdict's `box`, sure in the index (5.5) |
| One label per word, in place of the codes | 313-5 A (Ben, 2026-12-20, section 1) | implemented: 5.8, the three editions regenerated; section 11 |
| The unsure and not found words, and what else is left of the index | Ben's request of 2026-12-20 (section 1) | open: #401 (section 11) |

### 11. What the execution measured

Dated observations of session 295, which executes this plan. They are counts from the word
files as committed and from throwaway scripts in a gitignored scratch folder; nothing here
regenerates them.

**Step 4, 2026-12-17.** `words` ran over the three editions at `2fc0df8e`, one edition after
another, in 66 minutes, 1.3 s a page; no page failed. The Simanim Tanakh's `C3-Ee-0923.jpg` was
then rerun at `082bd3ce`, which writes a box outside its image as unplaced (5.1).

| | Koren | Simanim Tanakh | Simanim Tiqqun |
| --- | ---: | ---: | ---: |
| Pages | 1,240 | 1,398 | 398 |
| Slots | 305,451 | 305,451 | 118,935 |
| Slots flagged `kq` | 1,233 | 1,233 | 237 |
| Unplaced (of them `degenerate`) | 191 (0) | 223 (12) | 155 (1) |
| Placed with a flag other than `kq`, or on a page with the cost flag | 8,358 | 7,460 | 16,046 |
| Pages with the cost flag | 5 | 8 | 2 |

1. **Reproduction.** On the 2,954 pages that the full check located (section 3, item 4), with
   its 17 turned pages taken from its later run, every box has the full check's line, box and
   locator flags, and the same atoms are unplaced: 297,871, 298,159 and 116,056 boxes, with
   183, 199 and 111 unplaced. The exceptions are those this plan names: `C132.jpg`'s
   zero-width box, now unplaced with `degenerate`; `C265.jpg`'s 17 earlier repeats, which now
   have boxes of their own; and the page cost flag, which the locator added after the full run,
   on 8 of these pages, 4 of Koren's and 4 of the Simanim Tanakh's.
2. **Census.** Against Codex's census of 2026-11, the index's box centre lies outside the
   census's line box for 17 of Koren's 16,495 atoms that have one, 11 of the 17 flagged, and for
   5 of the Simanim Tanakh's 16,268, 3 flagged. It lies outside the census's word box for 59 of
   Koren's 16,683, 22 flagged. So 6, 37 and 2 disagreements carry no flag, within the bound of
   step 4. Session 295's script took as word boxes the census's "cached OCR crop" locators and
   as line boxes any census box at least 2,000 px wide, and counts an atom outside when its
   centre is outside any one of them; section 3, item 7's counts, made by session 288's own
   selection, differ. Which side is right in each case is undetermined.
3. **The 82 pages the full check never located** (33, 38 and 11) hold 17,240 slots, as section 3
   counted: 75 of them unplaced (8, 24 and 43) and 1,123 placed with a flag (256, 309 and 558).
   Seven have the cost flag. On Koren's `B1-Js-021.jpg`, Joshua 12's list of kings, which
   stands in two columns, the locator's boxes stay in the right-hand column, so the words at
   the far left have wrong boxes. On the Simanim Tanakh's `C3-Ee-0923.jpg`, the last page of
   Ezekiel, the locator took a narrow column for two lines that run the page's full width and
   drew ten boxes partly outside the image; they are now unplaced, with the page's other three
   slots.
4. **The page index** (`in/scan-pages/<edition>.json`, five files) is unchanged.
5. **The locator does not read Koren's verse numbers.** Ben, on 2026-12-17, of the box for
   Psalms 74:5 on Koren's page 39, one line above its word: "The marginal verse number
   corresponds (or numbers plural correspond) to the verses that start on that line." The
   locator aligns MAM's letters with the ink line by line and reads no verse number, so a
   stretch of words can land on the wrong line, as there, where every box carries the `line`
   flag.

**Step 6, 2026-12-17.** `crops` was tried on the plan's ten trial verses, and session 295 and a
subagent read all 31 crops.

1. **The trials:** Exodus 39:11; Genesis 1:21, across Koren's pages 1 and 2; 2 Samuel 1:1, on
   pages that end 1 Samuel; Isaiah 54:1, on the Simanim Tiqqun's `C258.jpg` and `C321.jpg`;
   Isaiah 28:1, on the turned `C272.jpg`; Psalms 74:5; and Koren at 1 Kings 8:26 (page 206),
   Joshua 15:63 (27), Jeremiah 48:20 (438) and Jeremiah 51:34 (446), where the crop shows the
   pointed qeres in the outer margin, and Genesis 49:11 (77 and 78), where the margin is empty.
2. **The boxes:** every box sits on its word, apart from Koren's Psalms 74:5 on page 39, whose
   three placed boxes, each with the `line` flag, are on the line above the verse, beside verse
   4's number; its other three atoms are unplaced. Since 296-2 A those boxes are doubtful hints,
   and the crop shows the verse's own line, beside the numbers of verses 5 and 6, below them.
3. **The Simanim Tanakh at a ketiv/qere:** at the four ordinary ketiv/qere among the trials,
   its text has the pointed qere, which the box frames, and beside it the ketiv's letters
   unpointed in grey type, which no box frames: before the qere at 1 Kings 8:26, Jeremiah 48:20
   and Jeremiah 51:34, and after it at Joshua 15:63, where the qere is joined by maqaf to the
   atom before it. At Genesis 49:11, in MAM's mater-lectionis template, its text has the
   ketiv's letters with the qere's points and no grey ketiv. Its word file's notice says so,
   naming these five places, since Ben's 295-3 A of 2026-12-18 (5.6).

**296-7 A, 2026-12-18.** Session 295d changed the word locator for the Simanim Tanakh alone,
for Ben's 296-7 A (section 1), and reran that edition's pages that the change moves; Koren's
and the Simanim Tiqqun's boxes are as before.

1. **The faults.** On a line holding only the two words הללו יה, with or without a maqaf, the
   strongest rows of the row profile are the roofs of its few letters, the he's roof above
   all, so on printed page 1084 its band was 18 or 19 rows against the page's median of 86,
   and the line finder's test of height dropped it; the alignment then put the line's words on
   a line nearby. On printed page 1097, in Psalm 119, so many lines have a letter below the
   line that the median band rose to 109 rows against a median core of 74, and five lines, the
   page's first among them, were dropped; the alignment fell out of step on the whole page,
   which carried the cost flag, as printed page 1103 did. And the edition has the he of the
   divine name יה about twice as wide as an ordinary he: 2.54 ems for the yod, the he and the
   space between them in Psalms 150:6.
2. **The change.** `geometry.text_lines` keeps, below the ruled line under the running head
   (`geometry.head_rule`), a dropped line whose core is at least 0.9 of the page's median core,
   and a thin line whose band, measured again by the level of its own letters, is as tall as a
   line's (`geometry._rescue`). `word_locator.atom_em` takes the he of the divine name, alone or
   after a bet, as 2.0 ems in the Simanim Tanakh. The edition's running head is in letters
   about as tall as the text's and spaced apart, and a first trial kept it as a line on pages
   of Genesis to Psalms, renumbering every line below it; the ruled line keeps it out.
3. **The rerun.** A dry run over all 1,398 pages changed 73 of them, in 24 books, 26 of them in
   Psalms, and `words simanim-tanakh --page` reran those 73 at the code commit, giving each as
   the dry run did. Over the edition, doubtful boxes went from 7,460 to 6,352, unplaced atoms
   from 223 to 124, and pages with the cost flag from 8 to 5. No page changed only its count of
   lines, so no running head became a line. Of the edition's 49 atoms of the divine name, alone
   or after a bet, 38 had a doubtful box and 5 none before; now none is doubtful and 1 is
   unplaced.
4. **The 26 Psalms sites of Ben's review of the 71 sites.** 24 boxes are now sure and on their
   atom, and session 295d looked at each; one is on its atom but doubtful, and one is still off
   it.
5. **What remains.** One page has more doubtful boxes than before, printed page 1094, in
   Psalms, 29 against 28. Its text column takes in the margin notes beside some lines, whose
   ink then matches no word, so boxes there stay doubtful, one atom's box stays on the wrong
   line and the atom after it is unplaced. That is a fault of `geometry.text_column`, outside
   296-7 A.
6. **Not carried over.** In a trial on the Simanim Tiqqun's first 49 pages, the same rescue
   changed 6 pages, and on 4 of them more boxes were doubtful than before, 92 against 23 on
   `C007.jpg`; so it stays the Simanim Tanakh's alone.

**296-8 A, 2026-12-18.** Session 295e added OCR beside the word locator for Ben's 296-8 A
(section 1, 5.7) and regenerated the three editions with it at `0d46e109`, the three runs at
once, in 65 minutes: 3.2 s a page for Koren, 2.7 s for the Simanim Tanakh and 4.9 s for the
Simanim Tiqqun. No page failed, and OCR failed on none.

1. **The dry run and the two rules.** Before the code was committed, a scratch script ran the
   pass over all 3,036 pages beside the boxes as committed, and flagged 5,010 slots. Subagents
   of session 295e looked at tiles of samples of the flags on boxes that the locator did not
   doubt, each tile showing both boxes, and judged each box by what it holds.
   1. Of 20 flags drawn from those where fewer than half of the atom's letters matched MAM's
      exactly, OCR's box was on the atom at 1 and the locator's at 17, mostly where OCR put the
      atom on a word of the Simanim Tiqqun's notes or headings. Of 15 where only one letter of
      a two-letter atom matched, OCR's box was on the atom at 3 and the locator's at 11. Hence
      `words_ocr.strong`.
   2. A random sample of 45 flags, 15 from each edition, held 5 at a ketiv/qere of the Simanim
      Tanakh; at all 5, OCR's box was on the grey unpointed ketiv and the locator's on the
      pointed qere. Hence `words_ocr.checked`.
   3. Of the 20 flags of that sample that both rules keep, the locator's box was on the atom at
      9 and not at 11: OCR's alone was on it at 7, and neither at 4. At 9 of the 11 the
      locator's box still took in part of the atom, as where it holds a dalet's stem without
      its roof.
2. **What the pass flags.** The regenerated files have exactly the dry run's 3,658 flags under
   both rules. Every page's lines, boxes and locator codes are as before, as a scratch script
   checked.

   | | Koren | Simanim Tanakh | Simanim Tiqqun |
   | --- | ---: | ---: | ---: |
   | Slots with `ocr` | 813 | 656 | 2,189 |
   | of them on a box the locator did not doubt | 342 | 313 | 655 |
   | on a box the locator doubted | 293 | 244 | 1,385 |
   | on a slot the locator left unplaced | 178 | 99 | 149 |
   | Pages with `ocr-line` | 52 | 71 | 112 |
   | Doubtful boxes before the pass and the box verdicts | 8,358 | 6,352 | 16,046 |
   | Doubtful boxes after | 8,701 | 6,665 | 16,701 |

3. **The lines without a box.** On many of the Simanim Tiqqun's 112 pages with `ocr-line`,
   such as `C014.jpg`, `C018.jpg` and `C063.jpg`, OCR placed the atoms of the last text lines
   there, while the locator put them in the notes at the foot of the page. On Koren's page 36
   (`A1-G-036.jpg`), the last atom of Genesis 25 stands alone on a short line; the locator
   left it unplaced, and OCR found it there.
4. **What OCR finds among the known-wrong boxes.** 56 of the 65 slots with a box verdict (step
   5, below) have `ocr`. 24 of the 65 boxes were sure before, 2 of Koren's and 22 of the
   Simanim Tiqqun's, and OCR flags 23 of those 24.

**Step 5, 2026-12-18.** Session 295e and its subagents looked at 201 boxes on tiles cut from
the scans, 104 of Koren's, 39 of the Simanim Tanakh's and 58 of the Simanim Tiqqun's, each
named by one or more of these: Codex's 142 tiles judged wrong or unsure off the upside-down
pages; the census disagreements without a flag (37 word and 8 line disagreements, step 4); the
67 places that Ben's review of the 71 sites gives; the 20 places where session 296g's trial
found OCR and the locator apart; and two single boxes that earlier sessions found wrong, one of
them the Numbers 23:27 box on `C183.jpg` (5.5).

1. **What the scan shows.** 136 boxes hold their atom, 2 of them with a little more. 56 hold
   none of it, or almost none, and 9 hold only part of it, or take in much else with it. At the
   67 places of Ben's review, every look agreed with the place found there by eye.
2. **The verdicts.** `box-verdicts.json` records the 65, each with a note of what the box
   holds: Koren's 12 (7 wrong, 5 doubtful), the Simanim Tanakh's 3 (2 wrong, 1 doubtful) and
   the Simanim Tiqqun's 50 (47 wrong, 3 doubtful). `words` adds their codes.
3. **Where the wrong boxes are.** Of the Simanim Tiqqun's 47, 15 are on the notes at the foot
   of the page, 6 on the small note of the qere of the divine name beside the atom, 2 on a
   boxed label or a note in smaller type, 15 on another line of the text, two to five lines
   away as a rule, and 9 on another word of the atom's line. Koren's 7 and the Simanim
   Tanakh's 2 are on another line or another word of the same line.
4. **Koren's ketiv/qere.** The 49 of Koren's boxes with `kq` among Codex's tiles all frame the
   accented ketiv (5.6), so none has a verdict, as 5.5 foresaw.

**One label per word, 2026-12-20.** Session 313b, for Ben's 313-3 A, 313-4 A and 313-5 A
(section 1, 5.5, 5.8).

1. **The measurement.** Scratch scripts labelled every word of the three editions from the
   committed word files and a fresh OCR reading of every page, and their rules became
   `words_settle`. A look at 66 words on the scans, chosen at random from each kind of label
   and reason, found: sure, 7 of 7 on their words; likely from the locator alone, 12 of 12;
   likely by the order test, 7 of 7; likely where the letter test picked one of two places, 10
   of 11, the eleventh a Koren box at Leviticus 25:5 that holds ספיח and also the word before
   it, את; likely at the union of two overlapping boxes, 7 of 7. Of 22 words then left unsure
   with two places, 21 had their word at one of the places or across both, and the 22nd is on
   the Simanim Tiqqun's Decalogue pages, `C246.jpg` and `C247.jpg`, which print the Decalogue
   in both cantillations, so that a word stands there twice.
2. **The regeneration.** `words` ran over the three editions at once, Koren and the Simanim
   Tanakh at `44cdce25`, in 90 and 84 minutes, and the Simanim Tiqqun again at `3e9c6bab`,
   which keeps a box judged doubtful on the scan a candidate even where OCR agrees with it
   (5.8); no page failed. One page of each edition was then rerun at `b51d5391`, which only
   rewords the notice and the column dictionary, so the headers name that commit. Koren's
   labels and boxes equal the measurement's at every word; the Simanim Tanakh's do too, except
   one OCR box, now cut at the image's edge; the Simanim Tiqqun's do too, except two words whose
   one box was judged wrong on the scan, now not found rather than unsure (5.8).

   | | Koren | Simanim Tanakh | Simanim Tiqqun |
   | --- | ---: | ---: | ---: |
   | sure | 296,796 | 299,704 | 106,902 |
   | likely | 8,475 | 5,591 | 11,771 |
   | unsure | 167 | 131 | 254 |
   | not found | 13 | 25 | 8 |
   | Before: doubtful boxes and unplaced words | 8,892 | 6,789 | 16,856 |

3. **Where the unsure and not found words are.** Koren's 180 are on 113 pages, 36 of them on
   `B1-Js-021.jpg`, the list of kings in Joshua 12, set in two columns. The Simanim Tanakh's 156
   are on 59 pages, 73 of them on `D1-Ps-1111.jpg`, Psalm 136, set in two columns, 11 on
   `C3-Ee-0923.jpg` and 9 on `C1-I-0740.jpg`, the ends of Ezekiel and Isaiah, whose last lines
   run wider than the text column the locator took. On those pages the locator's column misses
   part of the text, which is the locator's to fix. The Simanim Tiqqun's 262 are on 131 pages,
   59 of them on its Decalogue pages, `C246.jpg` (38) and `C247.jpg` (21), and 25 on
   `C306.jpg`, where one haftarah ends and the next begins under its heading.
4. **The widest boxes.** No sure box, and no likely box in Koren or the Simanim Tiqqun, is more
   than four times as wide as its page's typical sure box. Two likely boxes of the Simanim
   Tanakh are, at Ezekiel 36:15 and Hosea 2:25: each holds the verse's last word, alone on a
   short line, and blank space beside it.
5. **Crops.** `crops` for Exodus 39:11 outlines its five words in red in all three editions;
   for Genesis 9:16, Koren's unsure word gets its two places dashed in orange, with two lines
   above and below.
6. **What remains** is in #401, filed at Ben's request: the unsure and not found words; the
   pages whose text column the locator takes wrongly; the Simanim Tiqqun's Decalogue pages,
   where a word stands twice; and a larger look at the likely words.

## Scope beyond the five editions

The Da'at Miqra subsection records the canonical holding for future work. The
JC2 Companion, JC3, readers and loose PDFs are outside the current index.
