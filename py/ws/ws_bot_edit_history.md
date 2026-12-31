# History of ws_bot_edit.py

The file `ws_bot_edit.py` is overwritten for each new Wikisource bot run.
This document records the distinct bot eras found in the git history of
the predecessor repo (`trope.old.use-mam-basics-instead`), since this
repo's history starts from a single squashed commit.

None of the old versions have been resurrected as files because the
infrastructure has changed enough to make them misleading examples:

- **Import paths changed.** Old bots import from `py.ws_bot_edit_wsf2_chap`
  or `py.bot_edit_wsf2_chap`, modules that no longer exist. The helper
  functions they provided (dispatcher, pass-thru, recurse-on-args) were
  consolidated into `ws_bot_edit.py` itself during the YBY era.
- **Package structure changed.** Old bots use `import py.ws_tmpl1`,
  `import py.hebrew_accents`, etc. Current code uses `from mb_cmn import ...`
  and `from ws import ...`.
- **Signature changed.** Some old bots have
  `edit_page_text(summary, he_chnu, page_text)` (summary as first arg).
  Current callers pass `(he_chnu, page_text)`.

## Bot eras (oldest first)

### Pass-through / newline standardization
- **Commit:** `4a5bb227`
- **Purpose:** No-op edit — ran the full parse-and-unparse pipeline to
  normalize newlines without changing content. Baseline for verifying the
  roundtrip.

### עלייה (aliyah) handling
- **Commits:** `2039cb08` .. `f23a13ac`
- **Purpose:** Rewrote how Torah reading divisions (עלייה) are represented
  in the `{{מ:פסוק}}` (verse) template. Removed the old `עלייה ראשונה`
  named parameter and replaced `עלייה` with a new `{{אןאןאן}}` template
  placeholder (later finalized as `{{מ:עלייה}}`).
- **Edit level:** Location templates (the `_VANDLERS["location"]` slot),
  not verse-body text.

### Legarmeh upgrade (groundwork only)
- **Commits:** `5bca7b05` .. `0d4ce058`
- **Purpose:** Preparatory work for upgrading legarmeh representation.
  Never reached a complete bot edit in this era.

### Trivial ketiv/qere
- **Commit:** `82f55adc`
- **Purpose:** Added explicit `2=` prefix to the second argument of
  `{{קו"כ-אם}}` (trivial ketiv/qere) templates, disambiguating
  positional from named parameters.
- **Edit level:** Verse-body templates via the wandler dispatch table.

### x-velo-y (ketiv-velo-qere / qere-velo-ketiv)
- **Commits:** `948dc89b` .. `dfb8744f`
- **Purpose:** Reformatted `{{כתיב ולא קרי}}` and `{{קרי ולא כתיב}}`
  templates to add an explicit stripped-punctuation argument (removing
  parentheses / brackets from the display text).
- **Edit level:** Verse-body templates.

### Dexnor (deḥi / tsinnor accent templates)
- **Commit:** `881408b6`
- **Purpose:** Handled `{{מ:דחי}}` and `{{מ:צינור}}` accent templates.
  When a template had only 2 elements (no explicit extra arg), unwrapped
  it to inline the content.
- **Edit level:** Verse-body templates.

### GLGL (galal template confinement)
- **Commit:** `e927225d`
- **Purpose:** Confined the `{{גלגל}}` template into `{{גלגל-2}}`, using
  the same confinement pattern later used for YBY. Essentially a precursor
  / sibling of the YBY bot.
- **Edit level:** Verse-body wikitext sequence (`_edit_wtseq_2`).

### YBY (yerah-ben-yomo template confinement)
- **Commit:** `a17ddd6d` (old repo), `d86e577` (this repo's initial import)
- **Purpose:** Confined `{{ירח בן יומו}}` into `{{ירח בן יומו-2}}`.
  The template is replaced by a new version whose single argument contains
  the preceding and following text that "belongs" to the accent.
- **Edit level:** Verse-body wikitext sequence (`_edit_wtseq_2`).
- **Preserved as:** `ws_bot_edit_old_yby_confine.py`

### Joshua meteg removal (48 edits)
- **Purpose:** Removed 48 meteg (U+05BD) marks from specific words in
  Joshua, aligning Wikisource with another edition where MAM-parsed-plus
  previously added a meteg that edition does not have (private annex §3).
- **Edit level:** Raw page text string replacement.
- **Preserved as:** `ws_bot_edit_old_joshua_meteg.py`

### JSON-driven meteg removal
- **Purpose:** Generalized the bot to read edit specifications from a JSON
  file rather than hard-coding them. The JSON file provides the edit summary,
  edit kind (e.g. "meteg-removal"), and per-book/chapter edit entries.
  First use: remove 7 meteg marks from Deuteronomy (private annex §3).
- **Edit level:** Raw page text string replacement (same as Joshua era).
- **JSON files:** `in/mam-ws-bot-edits/`
- **Preserved as:** `ws_bot_edit_old_deuter_meteg.py`

### Trivial k/q template upgrade
- **Purpose:** Replace all `{{קו"כ-אם}}` calls (old 2-param style) with
  `{{מ:קו"כ-אם-2}}` calls (new 5-param style), per MAM-basics#55.
  New params: pointed ketiv, unpointed ketiv, pointed qere, optional
  `מקורות=` (source), optional `סוג=` (type, deferred to follow-up).
- **Edit level:** Full cif2 AST traversal via candlers/vandlers/wandlers.
- **JSON files:** `in/mam-ws-bot-edits/kq-trivial-to-2.json`
- **Preserved as:** `ws_bot_edit_old_kq_triv_to_2.py`

### Trivial k/q subtype tagging
- **Purpose:** Add `סוג=` labels to `{{מ:קו"כ-אם-2}}` for five named
  trivial k/q subtypes (`QyV`, `extra-alef`, `hi-spelled-hu`,
  `n3rh-spelled-n3r`, `xolam-he`) while leaving subtype `misc` untagged,
  with fail-fast FOI concordance checks.
- **Edit level:** Full cif2 AST traversal via candlers/vandlers/wandlers.
- **JSON files:** `in/mam-ws-bot-edits/kq-trivial-2-add-type-tags.json`
- **Preserved as:** `ws_bot_edit_old_kq_triv_add_type.py`

### Rename extra-alef סוג label
- **Purpose:** Rename the trivial-k/q extra-alef סוג label from
  `אל"ף מיותרת` to `אל"ף נחה באמצע תיבה ולא נקראת` per MAM-basics#70.
- **Edit level:** Raw page text global replacement on
  `{{מ:קו"כ-אם-2|...|סוג=...}}` values.
- **JSON files:** `in/mam-ws-bot-edits/kq-trivial-2-rename-extra-alef-sug.json`

### Add rafeh to three יראו forms
- **Purpose:** Add rafeh (U+05BF) to the three remaining no-rafeh
  occurrences among the four issue-56 יראו words, leaving 2Sam 11:24 as-is
  because it already has rafeh.
- **Edit level:** Chapter-targeted raw page text string replacement.
- **JSON files:** `in/mam-ws-bot-edits/issue-56-add-rafeh-to-yireu.json`

### Issue 67: migrate deprecated כו"ק call sites to מ:כו"ק מיוחד
- **Purpose:** Migrate call sites of nine deprecated issue-67 כו"ק template
  names to `{{מ:כו"ק מיוחד|...|סוג=...}}`, where `סוג` is derived from the old
  template name without the `מ:` prefix.
- **Safety rule:** Hard preflight for `רווח=כן`; fail fast for manual handling.
- **Edit level:** Full cif2 AST traversal via candlers/vandlers/wandlers.
- **JSON files:**
  `in/mam-ws-bot-edits/issue-67-kuk-special-callsite-migration.json`

### Issue 260: replace the sigil ב2 with ת451
- **Purpose:** Replace the manuscript sigil ב2 with ת451 in Daniel's
  documentation notes. The two are two sigils for one manuscript: the MAM
  editor chose ב2 first, abandoned it, and switched to the number the
  manuscript had when Meir Benayahu held it, without updating the uses
  already written. 32 occurrences over six chapters of Daniel, measured
  2026-08-27: chapter 7 has 17, chapter 8 has 2, chapter 9 has 3, chapter 10
  has 3, chapter 11 has 6, and chapter 12 has 1.
- **Safety rule:** A per-chapter expected-count table doubles as a skip list,
  so a book or chapter it does not name passes through untouched; a chapter it
  does name must hold exactly the counted number of occurrences. Separately,
  a page carrying the aliyah template's `|ב2=` named parameter — the same two
  characters, 216 of them in the Torah, and never a sigil — is an error rather
  than a skip.
- **One-shot:** the count table describes the pre-edit corpus, so re-running
  after the live edit's re-download raises rather than doing nothing.
- **Edit level:** Raw page text global replacement, counted per chapter.
- **JSON files:** `in/mam-ws-bot-edits/sigil-b2-to-t451.json`
- **Plan:** `doc/PLAN-replace-sigil-b2-with-t451.md`

### Holman meteg rollout: 29 meteg marks removed, one added
- **Purpose:** Apply the thirty MAM suggestions Daniel Holman sent that differ
  from their Aleppo Codex comparison form in meteg marks alone. Twenty-nine take a
  meteg off an atom of MAM; one, M23 at Isaiah 23:12.11, puts one on. Ben
  accepted all thirty on 2026-09-03 and gave the go-ahead for the live save the
  same day. Run 2026-09-03: 23 chapters saved over seven book-sized slices —
  1 Kings 7, 11, 12, 15, 17, 18 and 22; Judges 1, 5, 6 and 21; 2 Chronicles 6,
  18, 24 and 32; 2 Samuel 11, 12, 15 and 18; 1 Samuel 18 and 27; 2 Kings 7; and
  Isaiah 23.
- **Two files, because `edit-kind` is file-level:** the 29 removals are
  `meteg-removal` and M23's addition is `explicit-replacement`, so one file
  cannot hold both.
- **Safety rule:** every `old` string is the wikitext's own bytes, located by
  the record rather than retyped from `mam_form`, which is in MAM-normal mark
  order where the wikitext is not. `edit_page_text` asserts each `old` occurs
  exactly once in its chapter, and the removal kind strips the FIRST U+05BD in
  `old` — which is what keeps the silluq of a verse-final ירושלם, whose
  `{{מ:ירושלם}}` call has a second U+05BD as its second parameter.
- **A selector is mandatory:** a bare `--book39` selects a whole book, and
  `assert_book_plans_within_target_set` then refuses every chapter the spec does
  not name, exiting before a page is fetched.
  `main_ws_bot.py holman-meteg-spec --selector-dir .novc` wrote the selector,
  one file per spec.
- **One record was already applied:** M18, 2 Kings 21:12, whose meteg was gone
  from Hebrew Wikisource before the files were built. `_ALREADY_APPLIED`
  excludes it by name, which is why the removal file has 29 entries for 28
  records — M13 being the one record with two, its `{{מ:קמץ}}` call's ד and ס
  parameters each holding the atom.
- **One-shot:** every `old` describes the pre-edit corpus, so
  `holman-meteg-spec` raised after the live edit's re-download rather than doing
  nothing. Confirmed 2026-09-03, immediately after the run: it raised on M1.
- **Edit level:** Raw page text string replacement, chapter-targeted.
- **JSON files:** `in/mam-ws-bot-edits/holman-meteg-removal.json`,
  `in/mam-ws-bot-edits/holman-meteg-add-isaiah-23-12.json`
- **Plan:** `doc/PLAN-holman-meteg-rollout-programme.md`, item 3
- **Removed 2026-09-10:** the `holman-meteg-spec` subcommand and
  `py/ws/holman_meteg_edit_spec.py`, by phase 6a of `doc/PLAN-mega-coverage.md`. The
  two JSON files stay as records, and
  `git show c3417599:py/ws/holman_meteg_edit_spec.py` recovers the builder.

### Note links: one link template renamed, four bare links templated
- **Purpose:** Fix five links in documentation notes that MAM-with-doc
  rendered wrongly. Leviticus 10:6 cited an archive.org page through the
  internal-link template `{{מ:קישור פנימי בהערה}}`, whose first parameter
  names a Wikisource page, so MAM-with-doc linked to
  `https://he.wikisource.org/wiki/https://archive.org/...`; the call became
  the external-link template `{{מ:קישור בהערה}}`. Four notes, at Exodus 26:7,
  1 Samuel 13:21 and Job 6:10 (two), used MediaWiki's bare `[URL text]`
  syntax, which MAM-parsed keeps as plain text, so MAM-with-doc showed the
  brackets and the URL; each became `{{מ:קישור בהערה|URL|text}}`. A Claude
  Code cloud session wrote both files on 2026-09-27, and Ben gave the
  go-ahead for each save the same day. Run 2026-09-27: 4 chapters saved —
  Leviticus 10, then Exodus 26, 1 Samuel 13 and Job 6.
- **Two files, one per problem,** each with its own edit summary; both are
  `explicit-replacement`.
- **Safety rule:** every `old` string was cut from the page text rebuilt from
  `in/mam-ws/` as refreshed by 97c4aff5, and `edit_page_text` asserts each
  occurs exactly once in its chapter. Each `--no-save` dry run's edited
  chapter equalled that capture with the file's replacements applied,
  codepoint for codepoint.
- **Parameter form:** the new calls give the URL and the text as parameters 1
  and 2 without `1=` and `2=`, as 13 of the 29 earlier calls did; none of the
  five URLs or texts contains `=` or `|`.
- **One-shot:** every `old` describes the pre-edit text, so a re-run raises
  on its first `old` rather than doing nothing.
- **Guard:** `_check_note_link_tmpl` in `py/py_misc/check_mpplus.py`, added
  the same day, stops parse-ws when a `{{מ:קישור בהערה}}` target is not an
  http(s) URL or a `{{מ:קישור פנימי בהערה}}` target is one.
- **Edit level:** Raw page text string replacement, chapter-targeted.
- **JSON files:** `in/mam-ws-bot-edits/lev-10-6-external-link-template.json`,
  `in/mam-ws-bot-edits/bare-links-to-external-link-template.json` and its
  selector, `bare-links-to-external-link-template.chapters.json`

### Post-maqaf ketiv/qere: four calls given the qere-first template
- **Purpose:** Give the template `קו"כ` to the four ketiv/qere whose qere directly
  follows a maqaf but whose call was `כו"ק`: 2 Samuel 20:23, Jeremiah 48:21,
  Ezekiel 39:25 and 2 Chronicles 13:19. MAM's introduction prescribes `קו"כ` where
  the qere directly follows a maqaf: `in/mam-ws-intro/ch2.mediawiki`, line 75, with
  line 64, and `appendices.mediawiki`, line 366. Both templates take the ketiv as
  parameter 1 and the qere as parameter 2, so each call kept its arguments and
  changed only its name, and MAM's rendered pages now have the qere first at the
  four. A read-only Claude Code session found the four on 2026-10-06 and wrote the
  prompt for the session that wrote the file and ran it the same day, after Ben's
  go-ahead for the save. Run 2026-10-06: 4 chapters saved — 2 Samuel 20, revision
  3008002 → 3087504; Jeremiah 48, 3010625 → 3087505; Ezekiel 39, 2988075 → 3087506;
  and 2 Chronicles 13, 2988488 → 3087507.
- **The four were an artifact of a 2015–16 automatic update,** according to the four
  pages' histories, read through the API on 2026-10-06. The 2011 import by Erel
  Import Bot wrote all four as `{{כתיב וקרי|…|אחרי מקף=1}}`, as it wrote the same
  ketiv/qere pair after a maqaf at Ezekiel 16:53. The same bot's automatic update
  gave the four `כו"ק`: 2 Samuel 20 on 2015-10-02, Ezekiel 39 and Jeremiah 48 on
  2015-11-08, and 2 Chronicles 13 on 2016-01-04. In the 2015-11-08 sweep it gave
  Ezekiel 16:53 the template `קו"כ` at 06:03:48 UTC and, 58 seconds later, gave
  Ezekiel 39:25 the template `כו"ק`, with 27 other Ezekiel chapters edited in
  between. No later edit touched the four calls.
- **Scope:** a call counted if its opening braces directly followed a maqaf, or if
  it began the first parameter of a `{{נוסח}}` call that directly followed one. By
  that definition, `in/mam-ws/` as of 298958d3 had these four `כו"ק` and no others.
  The two ketiv-first `{{מ:כו"ק מיוחד}}` calls between two maqaf marks, at Isaiah 26:20
  and 1 Chronicles 9:4, which the introduction prescribes, were left alone.
- **Safety rule:** a script cut each `old` string from the page text rebuilt from
  `in/mam-ws/`: the atom before the maqaf, the maqaf and the whole call, so
  `edit_page_text`'s exactly-once assertion also checked that the call still
  followed the maqaf. The `--no-save` dry run's edited chapters equalled that
  capture with the replacements applied, codepoint for codepoint. The saving run's
  chapters equalled the dry run's, and the post-run download equalled both.
- **One-shot:** every `old` describes the pre-edit text. Confirmed 2026-10-06,
  immediately after the run: a `--no-save` re-run raised on 2 Samuel 20.
- **Near-Aleppo seals:** `in/near-aleppo/frozen-pointed-ketiv.json` seals Jeremiah
  48:21, Ezekiel 39:25 and 2 Chronicles 13:19, and `reviewed-pointed-ketiv.json`
  seals 2 Samuel 20:23, each with digests of a target whose template name is part
  of what is hashed, and both pin every MAM-parsed plus book's file hash. Ben chose
  on 2026-10-06 to re-seal them mechanically, in a commit of its own after this
  run's record, which proves that each target changed in its name alone.
- **Edit level:** Raw page text string replacement, chapter-targeted.
- **JSON files:** `in/mam-ws-bot-edits/post-maqaf-ketiv-qere-to-qere-first.json` and
  its selector, `post-maqaf-ketiv-qere-to-qere-first.chapters.json`

### Explicit silluq position: two source annotations, 2026-10-12

- **Purpose:** Wrap the existing `נוסח` targets at 1 Kings 7:37 and Job 4:12
  with `מ:סילוק לפני געיה`. Parameter 1 preserves the full marked atom;
  parameter 2 gives its letters with one U+05BD identifying silluq. Sof pasuq
  remains outside both wrappers. The existing detailed source notes are unchanged.
- **Authorization and sequencing:** Ben told Codex to proceed on 2026-10-12,
  confirmed removing later meteg marks in Sefaria/AJF, and then confirmed that the
  post-stress-meteg survey should follow both explicit annotations. Public support
  was pushed at `efb2c407` before the template or chapter annotations were saved.
  The template and its documentation were created at revision 3088395; the
  introduction appendix's roster entry was added at revision 3088396. Exact live
  expansion of both calls equalled the original atoms, including marks and spacing.
- **Saving run:** 1 Kings 7, revision 3084789 → 3088397; Job 4, revision
  3084788 → 3088398. Each chapter has exactly one new call. The saving artifacts
  and downloaded chapter mirrors equal the two `--no-save` previews exactly.
- **Source scope:** The two existing notes identify the earlier stroke as silluq
  and the later stroke as meteg. This run encodes those source-note readings and
  makes no new manuscript judgment.
- **Post-run download:** Refetched the two chapters and all 36 declared special
  pages. The special-page mirror had no tracked difference. The observed-template
  documentation guard then required adding the new name to its actual corpus
  inventory; all 57 MAM-parsed claims passed after that update.
- **One-shot:** The exactly-once `old` guards describe the pre-edit text. Verify
  this run through its saved artifacts and mirror equality, rather than re-running
  the replacement specification after its targets have changed.
- **Specification:** `in/mam-ws-bot-edits/silluq-before-meteg.json`;
  run artifacts `.novc/mam-ws-bot-real-runs/20261012-155640-850657-0400/`.

### Exodus note links: 17:16 unbolded and given JSTOR's public address, 26:7 templated again, 2026-10-13

- **Purpose:** Let MAM-parsed read two notes that the Wikisource user Dovi had edited.
  Exodus 17:16's note, extended on 2026-10-12 with a paragraph citing Yuval Weiss's
  article in Leshonenu, gave that link's text as `'''לשוננו'''`. The template parser
  rejects raw `'''` (`py/ws/ws_tmpl_parser.py`), so that day's refresh stopped there. The
  parser's advice, `{{מודגש}}`, cannot be followed inside the link: both templates have
  rank 7 in the nesting normal form, which never nests one rank-7 template in another. So
  the bolding was removed. The same link went through a library proxy,
  `https://www-jstor-org.mgs.oranim.ac.il/journal/lesonenu`; it now gives JSTOR's public
  address, `https://www.jstor.org/journal/lesonenu`. Exodus 26:7's note, reworded on
  2026-09-29, had gone back to the bare `[URL text]` link that the note-link run of
  2026-09-27 templated. MAM-parsed keeps such a link as plain text, so MAM-with-doc would
  show its brackets and URL; the note is `{{מ:קישור בהערה|URL|text}}` again, exactly as
  that run's `new` wrote it.
- **Authorization:** Ben asked for all three changes, and for the bot to make them, on
  2026-10-13. A Claude Code session wrote the file and ran it the same day.
- **Saving run:** Exodus 17, revision 3088235 → 3088583; Exodus 26, revision 3085723 →
  3088584.
- **Safety rule:** each `old` string occurred exactly once in the page text that the
  stopped download had captured at revisions 3088235 and 3085723. The `--no-save` dry
  run's edited chapters equalled that capture with the replacements applied, codepoint
  for codepoint. The saving run's chapters equalled the dry run's, and the post-run
  download equalled both.
- **Post-run download:** Refetched the two chapters and all 36 declared special pages.
  The special-page mirror had no tracked difference, and the reparse of Exodus passed all
  59 MAM-parsed claims.
- **One-shot:** every `old` describes the pre-edit text. Confirmed 2026-10-13, immediately
  after the run: a `--no-save` re-run raised on Exodus 17.
- **Edit level:** Raw page text string replacement, chapter-targeted.
- **JSON files:** `in/mam-ws-bot-edits/exodus-17-26-note-links.json` and its selector,
  `exodus-17-26-note-links.chapters.json`; run artifacts
  `.novc/mam-ws-bot-real-runs/20261013-102232-324529-0400/`.

### Introduction note templates: every `נוסח` call given `2=`, 2026-10-18

- **Purpose:** Ben asked on 2026-10-18 for every `{{נוסח}}` call in MAM's introduction to
  take the form MAM's chapter pages use, the note as parameter 2 written `2=`, as a
  uniform policy "rather than be 'clever'" about which notes need it. The template reads
  only parameters 1 and 2, and shows parameter 2 only in the note-display edition; the
  chapter pages took this form in the note-display edits of May 2024, and the
  introduction's calls predated them. Of its six calls, four gave the note as one
  argument, two positional and two named `א=`. Two split one note over several
  arguments, chapter 2's Job 11:6 example and chapter 3's Genesis 35:22 example; the run
  joined their arguments in order with `{{ש}}`, the chapter pages' separator, and the
  joined Job 11:6 call equals MAM's own note at that verse.
- **New mode:** the chapter bot selects only chapters, so this run added
  `main_ws_bot.py intro` (`py/subcommands/ws_bot_intro.py`), which selects introduction
  pages by their `in/mam-ws-intro/manifest.json` keys and has the chapter bot's login
  check, dry run and post-run download (`fr-ws-intro`).
- **Saving run:** chapter 2, revision 3087893 → 3090585 (four calls); chapter 3, 3087744 →
  3090586 (one); chapter 4, 3088866 → 3090587 (one).
- **Safety rule:** a script cut each `old` from the live wikitext of all 13 pages, read
  just before the run; each occurs exactly once, and each `new` parses as exactly
  parameter 1 and `2=`. The `--no-save` dry run's pages equalled that capture with the
  replacements applied, codepoint for codepoint; the saving run's pages equalled the dry
  run's, and the refreshed mirror's pages equalled both.
- **Post-run download:** the refresh also brought in four of Avi's edits made since the
  previous mirror commit: a dagesh in a ketiv-list form at Ecclesiastes 9:4 (chapter 4,
  revision 3088866), nun's dagesh in the ketiv forms at Ezekiel 14:14 and 14:20, as
  MAM-basics#307 asked (chapter 5, revision 3088859), and a phrase after the Heidenheim
  Psalms entry (appendices, revision 3089143).
- **One-shot:** every `old` describes the pre-edit text. Confirmed 2026-10-18,
  immediately after the run: a `--no-save` re-run raised on chapter 2's first `old`.
- **Follow-up:** MAM-basics#323's before and after now show the `2=` form.
- **Edit level:** Raw page text string replacement, page-targeted.
- **JSON file:** `in/mam-ws-bot-edits/intro-nusach-2-prefix.json`; run artifacts
  `.novc/mam-ws-bot-intro-runs/20261018-121729-392296-0400/`, dry run
  `.novc/mam-ws-bot-intro-runs/20261018-121701-421342-0400/`.

### Ketiv forms with two vowels on one letter: a CGJ between the vowels, 2026-10-28

- **Purpose:** Give a CGJ (U+034F, COMBINING GRAPHEME JOINER) to nine atoms whose letter had
  two vowels with no CGJ between them: five ketiv forms in four documentation notes, and the
  four entries of chapter 5 of MAM's introduction that quote them. MAM's Scripture text has a
  CGJ between the two vowels of every such letter. At Ezekiel 14:14, 14:20 (two forms) and 28:3
  the notes' א-כתיב forms of דנאל and מדנאל have a ḥiriq and a tsere on the nun, and the notes
  give that order: "חיריק, צירה, ... בסדר הזה". At 2 Kings 18:27 the note's combined form has a
  sheva and a tsere on its yod. Each CGJ follows the ḥiriq or the sheva, and nothing else
  changed.
- **Framing:** Ben asked on 2026-10-28 that the change be framed "as making fragile words
  robust", not as a font fix. Normalization is not what reorders these four atoms: Unicode's
  combining classes already put sheva (10) and ḥiriq (14) before tsere (15), so NFC and NFD leave
  them as they are, and `is_fragile` in `py/mb_cmn/uni_norm_fragile.py` calls them robust.
  HarfBuzz's own order for Hebrew points puts tsere first, so Taamey D 1.1, adopted in
  `229ce922`, showed the tsere to the right of the ḥiriq, against the notes. A CGJ keeps the
  stated order under any normalization or shaping engine.
- **Authorization:** On 2026-10-28 Ben chose the CGJ, asked that BdencklaBot insert it from a
  top-level session, and accepted a literal CGJ with nothing else changed: "Yes, given your
  survey, that seems like the best course of (non-precedent-changing) action." A Claude Code
  session wrote the files and ran them the same day, after his go-ahead for the saves.
- **Literal code point:** every CGJ already in a documentation note, on five note lines of
  `in/mam-ws/`, and in the mirrored introduction is the literal code point; templates insert
  CGJs only into the Scripture text.
- **Saving runs:** 2 Kings 18, revision 3010616 → 3098808; Ezekiel 14, 2988050 → 3098809 (three
  CGJs); Ezekiel 28, 3001796 → 3098811; introduction chapter 5, 3088859 → 3098815 (four CGJs).
- **Safety rule:** a script cut each `old` from the live wikitext of the four pages, read before
  the dry runs and again, byte for byte the same, just before the saves; each `old` occurs
  exactly once, and each `new` is its `old` with one CGJ. The `--no-save` dry runs' pages
  equalled that capture with the replacements applied, code point for code point, and differed
  from it by the nine CGJs alone. The saving runs' pages equalled the dry runs', and the post-run
  downloads equalled both. In MAM-parsed the nun now has dagesh, ḥiriq, CGJ, tsere and its
  accent, and the yod sheva, CGJ and tsere.
- **Post-run downloads:** the chapter run refetched the three chapters and all 36 declared special
  pages, and the reparse of Kings and Ezekiel passed all 59 MAM-parsed claims. Three special
  pages, none of them saved by this run, brought in edits by others since the previous download:
  `decalogue`, revision 952886 → 3088871 (2026-10-15), which now points to the introduction's
  chapters 2 and 3, links the English page and changes six Onkelos link anchors; `decalogue-en`,
  2980688 → 3088722 (2026-10-14), which links the Hebrew page and drops three header links; and
  `deuteronomy-32`, 3079372 → 3092658 (2026-10-19), whose note at 32:34 now says the full
  spelling has a vav, not a yod. The chapter mirror of Deuteronomy 32 keeps the earlier note,
  since this run downloaded only the chapters it saved. The introduction run's refresh brought in
  five pages' edits by others: chapter 1, revision 3095761 (2026-10-23), which rewords the
  chapter's opening and corrects a Job reference and an mgketer link; chapters 2 and 3 and the
  Westminster page, 3092676, 3092677 and 3092678 (2026-10-19), which correct the spelling
  וסטמינסטר; and the appendices, 3092644 (2026-10-19), which correct a date.
- **One-shot:** every `old` describes the pre-edit text. Confirmed 2026-10-28, immediately after
  the runs: `--no-save` re-runs raised on 2 Kings 18 and on chapter 5's first `old`.
- **Near-Aleppo:** two near-Aleppo records quote these notes, so the refresh's mega stopped at
  its near-Aleppo build. `acbb7b5f` gave the three Ezekiel guards of `_REVIEWED_ORPHAN_VALUES`,
  in `py/near_aleppo/phase5_readings.py`, their source forms with the CGJ, and carried four
  reviewed rows of `in/near-aleppo/doc-note-review.json` across, those of 2 Kings 18:27's
  second note and the three Ezekiel notes, their quoted clauses gaining the CGJ. Ben's
  representations and the rows' dispositions are unchanged.
- **Left as they are:** `doc/near-aleppo-avi-ketiv-investigation.html`, which quotes the
  introduction's earlier forms verbatim; and chapter 5's six other letters with two vowels and
  no CGJ, outside the scope Ben confirmed: Proverbs 6:24's lamed, and five ḥataf-ḥiriq forms, a
  sheva then a ḥiriq, at 1 Kings 17:11, Psalms 14:1 (two) and Psalms 53:2 (two).
- **Edit level:** Raw page text string replacement, chapter- and page-targeted.
- **JSON files:** `in/mam-ws-bot-edits/note-ketiv-two-vowels-cgj.json` and its selector,
  `note-ketiv-two-vowels-cgj.chapters.json`, and
  `in/mam-ws-bot-edits/intro-ketiv-two-vowels-cgj.json`; run artifacts
  `.novc/mam-ws-bot-real-runs/20261028-153831-542909-0400/`, dry run
  `.novc/mam-ws-bot-real-runs/20261028-152208-478727-0400/`, and
  `.novc/mam-ws-bot-intro-runs/20261028-154221-003122-0400/`, dry run
  `.novc/mam-ws-bot-intro-runs/20261028-152218-893094-0400/`.

### A CGJ that separated no marks, removed from the note on Numbers 7:60, 2026-10-29

- **Purpose:** Remove one CGJ (U+034F, COMBINING GRAPHEME JOINER) that separated no marks.
  MAM's documentation note on Numbers 7:60 gives two forms of the atom בנימן. In the Leningrad
  Codex's form, after `ל!=`, the mem has an atnaḥ, a CGJ and a ḥiriq, and that CGJ keeps the
  order the note states. The next form, for the sigil ש, which the note says lacks the ḥiriq
  ("חסר חיריק"), had the same atnaḥ and CGJ followed directly by the final nun: a copy of the
  first form with its ḥiriq deleted. That CGJ stood between a mark and a letter, so it did
  nothing, and removing it changes nothing visible.
- **Framing:** a code point that does nothing. Ben, 2026-10-28, on hearing of it: "Is it about a
  dangling CGJ not separating any marks? If so, horrendous!" A census of the repository found
  it the only CGJ in MAM's text without a mark on each side. `py/tests/test_cgj_between_marks.py`,
  committed after this run's refresh, checks the mirrors and the products for any other.
- **Authorization:** Ben said on 2026-10-29 to carry out the plan that included this run ("Yes,
  after Phase 3"). He then chose to run this edit alone ("Numbers 7:60 only"), holding back a
  change to the note on Deuteronomy 3:22, which Dovi had revised that morning, and gave the
  go-ahead for the save: "Yes, save it". A Claude Code session wrote the files and ran them the
  same day.
- **Saving run:** Numbers 7, revision 2987710 → 3099098.
- **Safety rule:** a script cut `old` from the live wikitext of revision 2987710, checking that
  it occurs exactly once and holds exactly one CGJ, between HEBREW ACCENT ETNAHTA and HEBREW
  LETTER FINAL NUN; `new` is `old` without it. The `--no-save` dry run's page equalled that
  capture with the replacement applied, code point for code point, and differed from it on one
  line by the CGJ alone. Just before the save the live page was byte for byte the capture. The
  saved revision and the post-run download equal the dry run's page.
- **Post-run download:** refetched Numbers 7 and all 36 declared special pages, none of which
  had changed since the previous download, and the reparse of Numbers passed all 59 MAM-parsed
  claims. In the mirror, `out/mam-ws-parsed-fmt-2/` and MAM-parsed, the note's ש form lost the
  CGJ and nothing else changed. The note's Leningrad Codex form keeps its CGJ, now the only one
  in Numbers.
- **One-shot:** confirmed 2026-10-29, immediately after the run: a `--no-save` re-run raised
  "Expected 1 occurrence".
- **Near-Aleppo:** no record of `in/near-aleppo/doc-note-review.json` quotes this note.
- **Left as they are:** `doc/intro-doc-audit/notes.json`, a record pinned to its source commit,
  which quotes the note with the CGJ; and the held change to Deuteronomy 3:22's note.
- **Edit level:** Raw page text string replacement, chapter-targeted.
- **JSON files:** `in/mam-ws-bot-edits/note-numbers-7-60-dangling-cgj.json` and its selector,
  `note-numbers-7-60-dangling-cgj.chapters.json`; run artifacts
  `.novc/mam-ws-bot-real-runs/20261029-103358-664928-0400/`, dry run
  `.novc/mam-ws-bot-real-runs/20261029-100909-255431-0400/`, and the one-shot re-run
  `.novc/mam-ws-bot-real-runs/20261029-103519-818386-0400/`.

### The tav's ḥiriq before its sheva in the note on Deuteronomy 3:22, 2026-10-29

- **Purpose:** Clause 2 of MAM's documentation note on Deuteronomy 3:22 gives the Leningrad
  Codex's form of תיראום, after `ל?!=`, with a ḥataf-ḥiriq, its tav having a sheva and then a
  ḥiriq. Ben read the codex's page F100B on 2026-10-28, as the dangling-CGJ plan records him:
  "the xiriq comes before the sheva. So that is what MAM should have (with CGJ) in its note,
  and it should also express this in plus notation, and it should also mention it in Hebrew
  prose". The edit gives the form in plus notation, `תִּ+תְּירָא֑וּם`, and in a packed form
  whose tav has a ḥiriq, a dagesh, a CGJ and a sheva, and calls the mark a reversed
  ḥataf-ḥiriq, with the prose "דהיינו החיריק מימין לשווא". The rest of the clause is Dovi's
  revision 3099093 of that morning, unchanged, including his conclusion that the sheva-like
  mark is a blurred meteg stroke.
- **Authorization:** Ben held this edit back from the Numbers 7:60 run and then dropped it,
  having taken Dovi's revision to abandon the ḥataf-ḥiriq. Once he saw that clause 2 keeps it,
  he chose to revive the edit as prepared, and gave the go-ahead for the save: "Yes, complete
  the task, edit wikisource, then download it, whatever you need to do, get this task done!"
  A Claude Code session wrote the files and ran them the same day.
- **Saving run:** Deuteronomy 3, revision 3099093 → 3099130.
- **Safety rule:** the edit's `old` occurs exactly once in revision 3099093. Two `--no-save`
  dry runs, the second just before the save, gave the same page: the mirrored chapter with the
  replacement applied, differing from it on verse 22's line alone. The saving run's page and
  the post-run download equal the dry runs'.
- **Post-run download:** refetched Deuteronomy 3 and all 36 declared special pages, none of
  which had changed since the previous download, and the reparse of Deuteronomy passed all 59
  MAM-parsed claims.
- **Edit level:** Raw page text string replacement, chapter-targeted.
- **JSON files:** `in/mam-ws-bot-edits/note-deuteronomy-3-22-reversed-hataf-hiriq.json` and its
  selector, `note-deuteronomy-3-22-reversed-hataf-hiriq.chapters.json`; run artifacts
  `.novc/mam-ws-bot-real-runs/20261029-150031-401070-0400/`, dry runs
  `.novc/mam-ws-bot-real-runs/20261029-145140-988360-0400/` and
  `.novc/mam-ws-bot-real-runs/20261029-150007-117426-0400/`.

### Font-agnostic forms for letters with two vowels, in five notes and the Introduction, 2026-10-30

- **Purpose:** Give the six atoms of MAM's documentation notes whose letter had two vowels
  and no CGJ, and which chapter 5 of the Introduction quotes, a form that does not depend on
  how a font places two vowels on one letter, beside a form that keeps them on the letter,
  in the notes and in chapter 5; give the qubuts of 2 Kings 4:7's pointed ketiv the same
  treatment; and give the Introduction's entry for Deuteronomy 3:22 the two forms that its
  note has had since revision 3099130. Fifteen replacements in all, seven on five chapter
  pages and eight in the Introduction:
  - **Five atoms with a ḥataf-ḥiriq**, a sheva and a ḥiriq on one letter: at 1 Kings 17:11
    the first atom of the compound לִֽקְִחִי־נָ֥א, at Psalms 14:1 הִֽשְִׁחִ֗יתוּ and הִֽתְִעִ֥יבוּ, and
    at Psalms 53:2 הִֽ֝שְִׁחִ֗יתוּ and וְהִֽתְִעִ֥יבוּ. Each note's clause, and its entry on line 700 or 710 of
    the Introduction's chapter 5, now gives the plus form, the letter written twice and
    joined by a plus sign, first with its sheva and then with its ḥiriq, followed by the
    packed form, unchanged, in parentheses, as in `א=לִֽקְ+קִחִי־נָ֥א (לִֽקְִחִי־נָ֥א)`. Psalms 53:2's note
    keeps its later prose quotation of the packed form.
  - **Proverbs 6:24's lamed**, with a segol and a qamats: the note's clause and its entry
    on line 654 of chapter 5 now give `לָ«אֶ»שׁ֥וֹן (לָ͏ֶשׁ֥וֹן)`, the segol on an alef between
    double guillemets after the lamed's qamats, then, in parentheses, the lamed with its
    qamats, a CGJ and the segol. This is option 3 of MAM-basics#332, which Ben chose on
    2026-10-28.
  - **2 Kings 4:7's pointed ketiv**: the note's clause and its entry on line 424 of chapter
    5 now give `«אֻ»בָנַ֔יִכי`, the orphaned qubuts on an alef between double guillemets
    before the bet, as MAM-basics#333 proposed, where they gave `בֻ͏ָנַ֔יִכי`, whose bet
    had the qubuts, a CGJ and the qamats. It is the representation Ben chose for
    near-Aleppo's dataset on 2026-10-08.
  - **Deuteronomy 3:22's entry**, on line 1051 of chapter 3, now gives the note's plus form
    and packed form, `תִּ+תְּירָא֑וּם (תִּ͏ְירָא֑וּם)`, and calls the mark חטף-חיריק הפוך, as the note
    does.
- **Framing:** a notation that does not rely on the font, in Ben's words that
  MAM-basics#332's comment of 2026-10-29 quotes: "These notes need to be written in a way
  that is font-agnostic; in particular in a way that assumes that letters overburdened with
  marks may not be legible and therefore alternatives must always be present." The forms
  follow the notation policy he approved on 2026-10-29, the last element of
  `OVERALL_EXPLANATION` in `py/foi/doc_note_notation_explanations.py`: plus notation where
  a mark's owner is clear, and double guillemets where it is absent or unclear. As in
  Deuteronomy 3:22's note, `4d72e933`, the plus form comes first. The packed forms of the
  ḥataf-ḥiriq atoms need no CGJ: Unicode's combining classes already put the sheva (10)
  before the ḥiriq (14).
- **Authorization:** Ben approved the plan of the session "Plan: two-vowel letters in
  Introduction chapter 5" question by question on 2026-10-29, as the plan records his
  answers: to the plus form first, as at Deuteronomy 3:22, "Yes"; to the Introduction's
  entries following their notes, "I approve of all three bullets."; to MAM-basics#333
  joining the run, "yes"; and to the saves, the near-Aleppo record carry-across, the
  extractor change, the issue comments and closures and the push, "you have my go-ahead in
  advance." On 2026-10-30 he asked the session that commands Claude's forests to execute
  the plan, and a Claude Code session ran it that day from a frozen copy.
- **Saving runs:** Proverbs 6, revision 3008040 → 3099292; 1 Kings 17, 3080375 → 3099293;
  Psalms 14, 3007416 → 3099294 (two replacements); Psalms 53, 2988205 → 3099295 (two); 2
  Kings 4, 3023455 → 3099296; introduction chapter 3, 3099123 → 3099297; chapter 5,
  3099114 → 3099298 (seven).
- **Safety rule:** a script cut each `old` from the live wikitext of the seven pages, read
  before the dry runs and again, byte for byte the same, just before the saves. It built
  each `new` from that capture, from the bodies of MAM-basics#332 and #333 and from
  Deuteronomy 3's note at revision 3099130, and checked that each `old` occurs exactly once,
  that each `new` is unchanged by NFC, that every CGJ stands between two marks, and that
  each `new` differs from its `old` only as its group's rule says. The `--no-save` dry runs'
  pages equalled that capture with the replacements applied, code point for code point,
  and differed from it on the edited lines alone. The saving runs' pages equalled the dry
  runs', and the post-run downloads equalled both.
- **Rehearsal:** before any save, the replacements were applied to the local mirrors and a
  full mega run showed the diffs that this record and the dependent refresh reproduce; the
  local changes were then discarded.
- **Post-run downloads:** the chapter run refetched the five chapters and all 36 declared
  special pages, none of which had changed since the previous download, and the reparse of
  1 and 2 Kings, Psalms and Proverbs passed all 59 MAM-parsed claims. The introduction
  run's refresh rewrote all thirteen mirrored pages, of which only chapters 3 and 5 changed,
  with the manifest.
- **One-shot:** every `old` describes the pre-edit text. Confirmed 2026-10-30, immediately
  after the runs: `--no-save` re-runs raised on Proverbs 6 and on chapter 3's `old`.
- **Explicit ḥataf:** `fca780fc` taught `py/explicit_xataf/extract.py` the clause
  `<sigla>=<plus form> (<packed form>)`, whose packed form it returns under the match kind
  `sigla=plus-form`; without it the five ḥataf-ḥiriq notes would have failed extraction.
- **Near-Aleppo:** near-Aleppo's build reads two of the edited notes, and its note-review
  ledger quotes six, so the rehearsal's mega stopped at its near-Aleppo build. `e5fe4014`
  taught `py/near_aleppo/phase5_readings.py` to read a note form's carrier between double
  guillemets as the near-Aleppo dataset's rule-8 template, in the pointed-ketiv writer and
  in the in-place test, and retired the `_REVIEWED_ORPHAN_VALUES` guard of 2 Kings 4:7,
  whose note now gives Ben's representation itself; the pointed ketiv written there is
  unchanged. The same commit carried six rows of `in/near-aleppo/doc-note-review.json`
  across. 2 Kings 4:7 note 2 and 1 Kings 17:11 note 1 keep their reviews. The four Psalms
  rows had recast reviews, which need a clause whose form begins with the near target; the
  clause now opens with the plus form, so each takes the framed-MAM review that the 311
  reviewed rows without such a clause share, and near-Aleppo now frames those four notes as
  MAM context. Phase 5 counts the five ḥataf-ḥiriq readings as pending, a "+" being in the
  form, where it counted them in place (`3a55eeb4`).
- **Left as they are:** the packed forms of the five ḥataf-ḥiriq atoms, which keep the sheva
  and the ḥiriq on one letter beside each plus form, as the policy asks; two more letters
  with two vowels and no CGJ in MAM's notes on Deuteronomy 14 and 29, and eight on the
  Introduction's Westminster page, none of which the plan named; and
  `doc/intro-doc-audit/`, records pinned to their source commit, and `hbce-psalms/out/`, a
  frozen record of one run, both of which quote notes as they were.
- **Edit level:** Raw page text string replacement, chapter- and page-targeted.
- **JSON files:** `in/mam-ws-bot-edits/note-two-vowel-letters-font-agnostic.json` and its
  selector, `note-two-vowel-letters-font-agnostic.chapters.json`, and
  `in/mam-ws-bot-edits/intro-two-vowel-letters-font-agnostic.json`; run artifacts
  `.novc/mam-ws-bot-real-runs/20261030-144728-486890-0400/`, dry run
  `.novc/mam-ws-bot-real-runs/20261030-144623-647569-0400/`, and
  `.novc/mam-ws-bot-intro-runs/20261030-144933-673654-0400/`, dry run
  `.novc/mam-ws-bot-intro-runs/20261030-144635-376992-0400/`.

### Mechon Mamre's name in full in 30 notes, and four misspellings in the Introduction, 2026-11-02

- **Purpose:** Write Mechon Mamre's name in full, מכון ממרא, in the 30 documentation notes
  that did not, as MAM-basics#342 asked. About 300 notes already wrote the name, which is the one
  the Introduction's appendices give the edition. 22 notes cited it by the siglum ממ, as the X of
  an `X=Y` or `X!=Y` clause, alone, in a comma-joined list (`הקלדה!,ממ!=`, `דפוסים,ממ=`,
  `ממ,הקלדה=`) or after גם. Seven wrote the abbreviation מ"מ, as the X of a clause in three and
  in prose in four (`וסימנים ומ"מ`). Leviticus 10:10's note listed the edition as ממכון ממרא, with
  one mem too many. A 23rd ממ, at 2 Kings 19:25, went in Avi's revision 3099301 of 2026-10-31,
  which rewrote that clause for MAM-basics#345. The same day the bot corrected two misspellings
  of the name in the Introduction's chapter 3, ממון ממרא and וממכון ממרא, and the misspelling
  במהודרתנו, for במהדורתנו, in chapters 2 and 3.
- **Authorization:** Avi on MAM-basics#342, 2026-11-01, answering Ben's offer to make the
  changes by bot: "Yes, thanks. Please feel free to fix them via bot." Ben, 2026-11-02, to the
  session that commands Claude's forests: "Ask the commander to spawn or queue a session that
  will use BdencklaBot to implement #342", and, of the seven abbreviations and Leviticus 10:10's
  misspelling, "Yes include those, too." Asked whether the run should also correct the
  Introduction's two misspellings of the name, which the issue does not list, he answered "Yes,
  include them"; asked the same of במהודרתנו, "Yes, fix both". A Claude Code session wrote the
  files and ran them the same day, from `1e04139e`, after the Wikisource refresh `35c60966` had
  taken Avi's edits of 2026-10-30 to 2026-11-02.
- **Why explicit replacements:** the counted global replacement of the ב2 run above could not be
  used. ממ begins ממרא, so a plain replacement would also have rewritten every מכון ממרא, 298
  of them in the chapter mirror, besides ordinary words. Each `old` is instead the shortest
  whitespace-delimited run around the form that occurs exactly once in its chapter, cut by a
  script from the refreshed mirror's bytes, and each `new` differs from it by the form alone.
  The script's census of every ממ standing alone, every מ"מ and every ממכון in the chapter
  mirror found #342's list less 2 Kings 19:25: two in each of Jeremiah 3 and Psalms 37 and 51,
  and one in each of the other 24 chapters.
- **Saving runs:** Leviticus 10, revision 3099305 → 3101072; Deuteronomy 26, 2987765 → 3101073;
  Joshua 9, 2997905 → 3101074; 1 Samuel 1, 3079730 → 3101075; 11, 2987827 → 3101076; 14,
  2987830 → 3101077; 23, 3007994 → 3101078; 29, 3007996 → 3101079; 2 Samuel 22, 3008003 →
  3101080; Jeremiah 2, 3008013 → 3101081; 3, 2987987 → 3101082 (two); 8, 3008014 → 3101083; 37,
  2988021 → 3101084; Psalms 24, 2988176 → 3101085; 31, 2995849 → 3101086; 37, 2988189 → 3101087
  (two); 51, 2988203 → 3101088 (two); 67, 2988219 → 3101089; 86, 2997830 → 3101090; 88, 2988240
  → 3101091; 119, 2988271 → 3101092; 127, 2988279 → 3101093; 140, 2988292 → 3101094; Job 12,
  2990830 → 3101095; 17, 2988350 → 3101096; Daniel 4, 3009299 → 3101097; Ezra 5, 3009300 →
  3101098; introduction chapter 2, 3099100 → 3101099; chapter 3, 3099319 → 3101100 (three).
- **Safety rule:** the chapters' `--no-save` dry run listed exactly the 27 chapters, and each of
  its chapters equalled the mirror's with the replacements applied, code point for code point.
  The saving run's chapters equalled the dry run's, and the post-run download equalled both. The
  introduction's mirror held chapter 3 at revision 3099297, before Avi's revisions 3099313 to
  3099319 of 2026-10-31, so a script read chapters 2 and 3 live through the API after the dry
  run and again, byte for byte the same, just before the save. The dry run's pages equalled that
  capture with the replacements applied, the saving run's pages equalled the dry run's, and the
  refreshed mirror's pages equal both.
- **Post-run downloads:** the chapter run refetched the 27 chapters and all 36 declared special
  pages. Of the special pages only `2-samuel-22` changed, the chapter page שמואל ב כב/טעמים that
  the run saved, and the reparse of the ten books passed all 59 MAM-parsed claims. The
  introduction run's refresh rewrote all thirteen mirrored pages with the manifest. Five
  changed: chapters 2 and 3 with this run's replacements; chapter 3 also with Avi's seven
  revisions of 2026-10-31, which give its comparison of the Leningrad Codex with the Torah
  scrolls of Yemen, Sepharad and Ashkenaz a list of the nine places where they differ, each with
  its forms, add an anchor that the list links to, and reword two entries of a list of the
  Leningrad Codex's forms, at Genesis 2:6 and 46:13; chapter 1, with
  Avi's revisions 3099411 to 3099431 of 2026-11-01, rewording its passages on midrash, targum and
  Mishnah; chapter 4, with his revision 3101065 of 2026-11-02, after which its Lamentations 4:7
  entry's ל?! form has a qamats on the shin rather than a segol, the change MAM-basics#357 asked
  about; and the appendices, with his revisions 3100992 and 3100994 of 2026-11-02, rewording the
  Aleppo Codex's and the Leningrad Codex's index entries and adding links.
- **One-shot:** every `old` describes the pre-edit text. Confirmed 2026-11-02, immediately after
  the runs: `--no-save` re-runs raised on Leviticus 10 ("Expected 1 occurrence of 'ממכון
  ממרא'") and on chapter 2's `old`.
- **Near-Aleppo:** its note-review ledger quotes seven of the edited notes, note 1 at each of
  Leviticus 10:10, 1 Samuel 1:23, Psalms 37:36, 51:11, 88:3 and 140:4, and Job 17:3, so the
  refresh's mega stopped at its near-Aleppo build. `39406178` carried the seven reviews across
  unchanged, their quoted MAM clauses recomputed. The ledger's literal-candidate rule takes no
  clause whose sigla contain a space, so a clause headed מכון ממרא can never be a recast's
  candidate; no edited clause was the candidate of its row.
- **Other records:** `4efd95ef` moved ממ and מ"מ to "Retired sigla" in `doc/sigil-decoding.md`,
  and `out/sigil-inventory.json` lost both. Record 35 of `py/uxlc_amb_early_mtg/amb_early_mtg.py`
  quoted Jeremiah 3:12's note with ממ!=; `59f42ac1` gave it the note's new text. The FOI Unicode
  page quotes the whitespace-delimited token around each feature, so its Psalms 88:3 row now
  begins with ממרא= where it began with ממ=.
- **Left as they are:** `doc/intro-doc-audit/` and `hbce-psalms/out/`, a record pinned to its
  source commit and a frozen record of one run, which quote the notes as they were;
  `py/py_misc/true_gershayim.py`'s entry for מ"מ, which no note now needs; and the comment on
  ממ! in `py/sigils/inventory.py`, a dated record of Ben's choice of 2026-10-30.
- **Edit level:** Raw page text string replacement, chapter- and page-targeted.
- **JSON files:** `in/mam-ws-bot-edits/mechon-mamre-full-name.json` and its selector,
  `mechon-mamre-full-name.chapters.json`, and
  `in/mam-ws-bot-edits/intro-mechon-mamre-full-name.json`; run artifacts
  `.novc/mam-ws-bot-real-runs/20261102-095504-617946-0500/`, dry run
  `.novc/mam-ws-bot-real-runs/20261102-095244-343604-0500/`, one-shot re-run
  `.novc/mam-ws-bot-real-runs/20261102-100120-658600-0500/`, and
  `.novc/mam-ws-bot-intro-runs/20261102-100144-977161-0500/`, dry run
  `.novc/mam-ws-bot-intro-runs/20261102-095333-353554-0500/`.

### Rafeh over alef in four Leningrad Codex forms of the word Reuveni, 2026-11-02

- **Purpose:** Give the Leningrad Codex's form of the word Reuveni, Reubenite, in four doc-notes
  a rafeh (HEBREW POINT RAFE, U+05BF) over its alef, as MAM-basics#361 suggested: at Numbers
  26:7, Deuteronomy 3:12 and 3:16, and Deuteronomy 4:43, whose clause gives the form for ל,ק3.
  At Numbers 26:7, for example, ל=הָרֻֽאוּבֵנִ֑י became ל=הָרֻֽאֿוּבֵנִ֑י. MAM's own text
  already had the rafeh at all four places.
- **Authorization:** Avi on MAM-basics#361, 2026-11-02: "Feel free to add all four. In terms of
  the fourth item, I checked and C3 has rafe too." A Codex session made the edits that day at
  Ben's request, as its closing comment on the issue says; this record does not have his words
  to that session.
- **Recorded after the fact:** the run added no entry here and committed no post-run download.
  Ben, 2026-11-03, on hearing so: "Okay then please record it "posthumously"". A Claude Code
  session wrote this entry that day from the run's artifacts, the saved revisions and the issue.
- **Saving runs:** one per edit, each with its own summary, such as "Numbers 26:7 doc-note: add
  rafeh over alef in the Leningrad transcription (MAM-basics#361; Codex, 2026-11-02)": Numbers
  26, revision 2995289 → 3101101; Deuteronomy 3, 3099130 → 3101102 (3:12) → 3101103 (3:16);
  Deuteronomy 4, 3099409 → 3101104.
- **Safety rule:** each saving run followed a `--no-save` dry run of its edit, and each dry
  run's chapter differed from the mirror on that note's line alone. The session's closing
  comment on #361 says that each saved revision's comparison showed one U+05BF and nothing else.
  Checked on 2026-11-03: each saving run's chapter differs from the mirror at `fa92c11f` by
  U+05BF insertions alone, one for each edit, and the last run on each chapter equals the mirror
  at `5f20811b`, which took the saved revisions.
- **Post-run download:** none was committed. The four chapters reached the mirror in `5f20811b`,
  the refresh of 2026-11-03, whose message describes them, and their products were regenerated
  in `337195ff`, where the FOI Unicode page's rafeh on alef in a doc-part went from 6 to 10.
- **Edit level:** Raw page text string replacement, chapter-targeted, by `py/main_ws_bot.py
  real`. The edit files were not committed.
- **Run artifacts:** in Codex's GitRepos4/MAM-basics, under `.novc/mam-ws-bot-real-runs/`: dry
  runs `20261102-100817-676937-0500/`, `20261102-100818-413823-0500/`,
  `20261102-100819-474312-0500/` and `20261102-100820-755783-0500/`; saving runs
  `20261102-100941-161360-0500/`, `20261102-101024-673504-0500/`, `20261102-101138-794535-0500/`
  and `20261102-101217-673677-0500/`.

### Varika marks at Deuteronomy 15:22 and 32:10, and the letter's name in the note on Psalms 25:3, 2026-11-03

- **Purpose:** Give a varika to the three atoms in MAM's text that lacked one among the atoms of
  the Introduction's chapter 3 list of ḥataf vowels on non-guttural letters in the Torah, as
  MAM-basics#348 and #352 asked; and make the words of a clause in the note on Psalms 25:3 agree
  with its form. Chapter 2 of the Introduction says that where a manuscript has such a ḥataf to
  mark vocal shewa, MAM's text has a plain sheva with a varika above the letter. The varika is
  HEBREW POINT JUDEO-SPANISH VARIKA (U+FB1E), written straight after the sheva, as in the atoms
  that already had one.
  - **Deuteronomy 15:22**, תֹּאכְלֶ֑נּוּ became תֹּאכְﬞלֶ֑נּוּ: the varika is on the kaf, where
    the note's ל,ק3 form, תֹּאכֲלֶ֑נּוּ, has the ḥataf. 15:20's atom, תֹאכְﬞלֶ֙נּוּ֙, whose note
    gives the same evidence, already had it.
  - **Deuteronomy 32:10**, יְסֹבְבֶ֙נְהוּ֙ יְב֣וֹנְנֵ֔הוּ
    became יְסֹבְﬞבֶ֙נְהוּ֙ יְב֣וֹנְﬞנֵ֔הוּ: a varika is on the first bet of the first atom and
    on the first nun of the second, where the note's א forms, יְסֹבֲבֶ֙נְהוּ֙ יְב֣וֹנֲנֵ֔הוּ,
    have the ḥataf vowels. 32:18's atom, מְחֹלְﬞלֶֽךָ, whose note also gives the ḥataf to the
    Aleppo Codex alone, already had one.
  - **Psalms 25:3**, clause 2 of the note on כׇּל־קֹ֭וֶיךָ: after the Leningrad Codex's form and
    its remark `(הסגול כנראה באות יו"ד)`, Avi's revision 3101155 had
    appended `לפי דותן בנספח למהדורתו יש לשייך את נקודת החולם לאות יו"ד, וכך ל!=כָּל־ק֭וֹיֶךָ.`
    Its words gave Dotan's ḥolam dot to the yod, `לאות יו"ד`, while the form after
    them, ל!=כָּל־ק֭וֹיֶךָ, has it on the vav, as BHL's Appendix A does by the UXLC's account in
    change 2023.03.25-22. The words now say `לאות וי"ו`. The form, which equals the one
    MAM-basics#356 proposed, stays, and so does the remark about the segol. Before this run
    MAM's notes spelled the vav's name `וי"ו` 667 times in the chapter mirror.
- **Authorization:** Avi on MAM-basics#348, 2026-11-03: "Both of them should have varika. Feel
  free to implement. Won't have a screen for this until evening."; on #352: "Yes, they should
  have varika. Feel free to implement." Ben, 2026-11-03, in the session that closes Avi's
  issues: "Queue a bot run for 348 and 352, and also just fix the contradiction "The new clause
  also contradicts itself: its words assign the ḥolam to the yod, but the form it quotes puts it
  on vav."" and "Fix it by fixing its "words" (Hebrew prose describing the pointed Hebrew) and
  leaving the (pointed Hebrew) form it "quotes" (presents) alone (since that form is the form I
  suggested, right?)". He then answered "Yes, start it" in the session that commands Claude's
  forests. A Claude Code session wrote the files and ran them the same day, from `5f20811b`, the
  refresh that took Avi's revision 3101155.
- **Saving run:** Deuteronomy 15, revision 2987754 → 3101191; Deuteronomy 32, 3092658 → 3101192;
  Psalms 25, 3101155 → 3101193.
- **Safety rule:** a script built each `old` and `new` from the refreshed mirror. Each
  Deuteronomy `old` is a note's opening through its lemma, and Psalms 25's is the two words
  around the letter's name; each occurs exactly once in its chapter. The script put each varika
  on the letter at which the note's form with the ḥataf has HEBREW POINT HATAF PATAH, required
  that letter to have a lone sheva, and checked that 15:20's and 32:18's atoms have their varika
  on the corresponding letter. The `--no-save` dry run listed exactly the three chapters, and
  each of its chapters equalled the mirror's with the replacements applied, code point for code
  point, and differed from it on the edited verse's line alone. Just before the save, each
  page's live revision was still the mirror's. The saving run's chapters equal the dry run's,
  and the post-run download equals both.
- **Post-run download:** refetched the three chapters and all 36 declared special pages. Of the
  special pages only `deuteronomy-32` changed, the chapter page דברים לב/טעמים that the run
  saved, by its two varika marks. The shell cut the run's output off during the reparse's claims
  check, by a `Select-Object -First 30` on its pipe, after the downloaded files had been written
  whole. An unforced `py/main_download.py fr-wikisource --book-chapters-json` over the run's
  `misc/modified-chapters.json` then fetched nothing, reparsed Deuteronomy and Psalms, passed
  all 59 MAM-parsed claims and regenerated the documentation and the claims index unchanged.
- **One-shot:** every `old` describes the pre-edit text. Confirmed 2026-11-03, immediately after
  the run: a `--no-save` re-run raised "Expected 1 occurrence" at Deuteronomy 15.
- **Not edited by this run:** the Song of Ha'azinu's layout page, שירת האזינו/צורת השיר, kept
  its own copy of 32:10's two atoms without a varika, though its copies of 32:18's and 32:36's
  atoms have theirs, and no bot mode selects the page. Ben, 2026-11-03: "We should keep this
  page in sync with the chapter sources, at least for the ways it isn't supposed to vary
  (presumably there are some ways it is supposed to vary: whitespace? other?). Varika is not a
  way it is supposed to vary. Make this change by bot please."
- **Near-Aleppo:** its ḥataf policy restores a ḥataf at every varika in a note's target, so its
  text now has the Aleppo Codex's form at 32:10, as before, and the Leningrad Codex's ḥataf at
  15:22, where the Aleppo Codex is lost. The mega's ledger refresh marked the two notes' rows
  pending, among four; `dee8fd9d` kept 32:10's recast review, its change cause now the
  representation policies rather than the note-derived readings, and gave 15:22's new row the
  recast review of 15:20's note, which has the same clauses and evidence.
- **Explicit ḥataf:** `out/explicit-xataf.json` maps 32:10's two atoms, and
  `out/explicit-xataf-extras.json` no longer lists the verse. 15:22 became that file's only
  failure: its `sigla=word` pattern needs a parenthesis or angle bracket after the form, which
  15:20's note has and 15:22's lacks; `337195ff` records the deviation. Ben chose the note's
  wording as the fix, on 2026-11-03: "Let's change Wikisource to have the standard wording, the
  one in which חטף appears in parens. Doc-notes are semi-structured data and we want to keep
  them as structured as possible."
- **Left as they are:** `doc/intro-doc-audit/deuter-hataf-scope.md`, a record pinned to its
  source commit, which noted the three atoms without a varika; and 32:10's entry in
  `in/explicit-xataf-extras-annotations.json`, now unused, like the two entries for Psalms 14:1
  before it.
- **Edit level:** Raw page text string replacement, chapter-targeted.
- **JSON files:** `in/mam-ws-bot-edits/deut-varika-and-ps-25-3-note.json` and its selector,
  `deut-varika-and-ps-25-3-note.chapters.json`; run artifacts
  `.novc/mam-ws-bot-real-runs/20261103-094120-316824-0500/`, dry run
  `.novc/mam-ws-bot-real-runs/20261103-094018-108619-0500/`, and the one-shot re-run
  `.novc/mam-ws-bot-real-runs/20261103-094407-857140-0500/`.

### Miqra Mevoar's pilot: the bot's first base chapter, Joshua 2, 2026-11-03

- **Purpose:** Create the base-chapter pages of Rabbi David Kokhav's Miqra Mevoar, his paraphrase
  of the Bible, on Hebrew Wikisource from the Word files that Avi keeps in a pCloud folder, as
  `doc/PLAN-miqra-mevoar.md` plans: Joshua 1 and 2 first, as a pilot, then the other 54 pages of
  the six books there. Avi had created Joshua 1 himself, early on 2026-11-03, from the page
  attached to Ben's reply (revision 3101153, by Dovi), and it equalled the generated text, so the
  run left it alone and created Joshua 2.
- **Authorization:** Ben, 2026-11-02, answering "Which route should the pages take to
  Wikisource?": "Bot, after a pilot". Avi's email of 2026-11-03, which Ben relayed, asks that the
  bot work quietly, without cluttering Wikisource's recent changes, and gives its edit summary:
  פרק חדש במקרא מבואר. Ben, 2026-11-03, answering "On your word here, I'll ask the commander for
  the clone, run a fresh dry run, then the save, and write Stage 7's history entry.": "yes go
  ahead and do that".
- **New mode:** the chapter bot edits MAM's chapters, so this run's plan added
  `main_ws_bot.py miqra-mevoar` (`py/subcommands/ws_bot_miqra_mevoar.py`). It reads no edit
  file: it generates each selected chapter's page from the tracked JSON in `in/miqra-mevoar/`,
  which `py/main_miqra_mevoar.py` extracts from the Word files, with the converter's own
  function. It creates a page that does not exist, with `createonly`; leaves alone a page whose
  text equals the generated text; updates, with `nocreate`, only a page whose every revision is
  BDencklaBot's, pinned since PR 366 to the newest revision it checked; and refuses any other.
- **Saving run:** Joshua 2, `מקרא מבואר/פרקי בסיס/ספר יהושע/ב`, created as revision 3101196,
  8,112 bytes, with the summary פרק חדש במקרא מבואר; Joshua 1 unchanged.
- **Safety rule:** before the run, a download of Joshua's Word file from the folder equalled, by
  SHA-256, the file the tracked JSON was extracted from. The folder also held a LibreOffice lock
  file for it, created at 00:31 New York time, two minutes after Avi's revision. The `--no-save`
  dry run gave one create and one unchanged page. The saving run's pages equalled the dry run's,
  and both equal the Phase 1 prototype's byte for byte. The saving run read revision 3101196 back
  through the API, uncached, and its bytes equalled the generated text. Its creation and its
  category entry in the recent changes carry the bot flag, which hides them by default.
- **One-shot:** no. Confirmed 2026-11-03, immediately after the run: a `--no-save` rerun found
  both pages unchanged and exited zero
  (`.novc/mam-ws-bot-miqra-mevoar-runs/20261103-100923-278924-0500/`).
- **Edit level:** Whole page text, generated; page-targeted by book and chapter.
- **JSON file:** `in/miqra-mevoar/yehoshua.json`; run artifacts
  `.novc/mam-ws-bot-miqra-mevoar-runs/20261103-100801-090980-0500/`, dry run
  `.novc/mam-ws-bot-miqra-mevoar-runs/20261103-100625-873410-0500/`.

### The remark on the ḥataf in the note on Deuteronomy 15:22, 2026-11-03

- **Purpose:** Give clause 2 of the doc-note on Deuteronomy 15:22, which quotes the form of the
  Leningrad Codex and ק3, the remark (חטף) after the form, as the same clause of 15:20's note on
  the same word has it: `ל,ק3=תֹּאכֲלֶ֑נּוּ וכמו כן בקורן`
  became `ל,ק3=תֹּאכֲלֶ֑נּוּ (חטף) וכמו כן בקורן`. The varika run above had found that
  py/main_explicit_xataf.py could not read the ḥataf form of 15:22's note, since its
  `sigla=word` pattern needs a parenthesis or angle bracket after the form.
- **Authorization:** Ben, 2026-11-03, choosing among a manual mapping, the note's wording and
  the extractor: "Let's change Wikisource to have the standard wording, the one in which חטף
  appears in parens. Doc-notes are semi-structured data and we want to keep them as structured
  as possible. I think in this case it helps both human and machine readers, but there may be
  other cases where what is good for human is not good for a machine, and we'll have to make a
  judgment call as to which to prioritize." The varika run's Claude Code session wrote the files
  and ran them the same day.
- **Saving run:** Deuteronomy 15, revision 3101191 → 3101198.
- **Safety rule:** a script cut `old` from the mirror at `90157408`, from the end of the
  clause's form through the note's closing braces, and copied the remark from 15:20's clause,
  whose prose after the remark equals 15:22's; `old` occurs exactly once in the chapter. The
  `--no-save` dry run listed exactly Deuteronomy 15, and its chapter equalled the mirror with
  the replacement applied, code point for code point, differing from it on verse 22's line
  alone. Just before the save the page's live revision was still the mirror's. The saving run's
  chapter equals the dry run's, and the post-run download equals both.
- **Post-run download:** refetched Deuteronomy 15 and all 36 declared special pages, none of
  which had changed, and the reparse of Deuteronomy passed all 59 MAM-parsed claims.
- **One-shot:** `old` describes the pre-edit text. Confirmed 2026-11-03, immediately after the
  run: a `--no-save` re-run raised "Expected 1 occurrence".
- **Not saved:** the Song of Ha'azinu's layout page, שירת האזינו/צורת השיר, which Ben had asked
  the same day to have the varika marks of 32:10 by bot. A one-off script modeled on
  `py/subcommands/ws_bot_intro.py`, selecting the page by its key in
  `in/mam-ws-special/manifest.json`, found in its dry run that the live page, revision 2808225,
  equalled the mirror byte for byte, and that the edit changed its line 47 alone. Its save was
  refused: the page is protected, for editing and moving, at the sysop level with no expiry, and
  BDencklaBot is not an administrator. Nothing changed there, and the script and its edit file
  are not committed.
- **Edit level:** Raw page text string replacement, chapter-targeted.
- **JSON files:** `in/mam-ws-bot-edits/note-deuteronomy-15-22-hataf-remark.json` and its
  selector, `note-deuteronomy-15-22-hataf-remark.chapters.json`; run artifacts
  `.novc/mam-ws-bot-real-runs/20261103-110232-051401-0500/`, dry run
  `.novc/mam-ws-bot-real-runs/20261103-110049-583141-0500/`, and the one-shot re-run
  `.novc/mam-ws-bot-real-runs/20261103-110318-866152-0500/`; the layout page's dry run
  `.novc/mam-ws-bot-special-runs/20261103-110053-062417-0500/` and refused save
  `.novc/mam-ws-bot-special-runs/20261103-110140-044503-0500/`.

### Miqra Mevoar's base-chapter index: links to all 929 chapters, 2026-11-03

- **Purpose:** Complete the index of Miqra Mevoar's base chapters, the page
  `מקרא מבואר/פרקי בסיס`, so that it links every one of MAM's 929 chapters, as Avi asked on
  2026-11-03; most of the links stay red until their pages exist. This is Stage 9 of
  `doc/PLAN-miqra-mevoar.md`. The bot rewrote only the page's book sections: eleven books gained
  a section, and the Twelve's section gained the runs of ten prophets. The 13 old sections, the
  framing above them and the category line below them kept their bytes.
- **Authorization:** Ben, 2026-11-03, on the index that Avi asked to have finished: "I think this
  is a great task for a bot"; of Avi's count of 972 chapters, "Let's assume he meant 929"; and,
  answering "For Samuel, Kings, Ezra–Nehemiah and Chronicles: one section per book, or one per
  part?", "One per book". Answering "Stage 9, the index of all 929 chapters: only your word to
  execute it. I'll then send the commander a standalone prompt for a fresh session. The edit
  summary gets your approval when its save comes.": "Please do this, and then compose an email to
  Avi describing what we've done and asking for his approval and anything else that seems like it
  should be part of the process he outlines." For this run, answering "Save the index with
  --base-revid 3084327 and the proposed Hebrew summary?": "Yes, save it".
- **New mode:** `main_ws_bot.py miqra-mevoar-index` (`py/subcommands/ws_bot_miqra_mevoar_index.py`).
  It reads no edit file. It reads the index's latest revision through the API, byte for byte, and
  generates the new text with `py/miqra_mevoar/index_page.py`, whose closed parser requires every
  old section to reappear. A save needs `--base-revid`, the reviewed revision, and refuses unless
  that revision is still the latest; it saves with `nocreate`, `baserevid` and `basetimestamp`.
- **Saving run:** the index, revision 3084327 → 3101215, 22,242 → 71,895 bytes, with the summary
  השלמת רשימת פרקי הבסיס לכל ספרי המקרא, "completing the list of base chapters for all the books
  of the Bible", which Ben approved with the run.
- **Safety rule:** the reviewed dry run's old text equalled Phase 1's capture of revision 3084327,
  Dovi's of 2026-09-23, then the page's latest revision. Its new text has 929 links in 24
  sections, against 267 in 13, and its unified diff adds 34 lines and removes one, the Twelve's
  line, whose old runs for Obadiah and Jonah reappear unchanged in the new line. A fresh dry run
  just before the save, from `5eab0965`, gave the same old text, new text and diff byte for byte,
  and so did the saving run. It read revision 3101215 back through the API, uncached, and its
  bytes equalled the generated text. A read after the run found 3101215 the page's latest
  revision, by BDencklaBot, not minor, with the approved summary, and with the bot flag in the
  recent changes.
- **One-shot:** no. Confirmed 2026-11-03, immediately after the run, without a further bot run:
  the generator, given revision 3101215, returns its text unchanged, so a `--no-save` rerun would
  find nothing to change.
- **Edit level:** Whole page text, generated from the live text; page-targeted by title.
- **Input:** `MAM-simple/json-vtrad-mam/`; run artifacts
  `.novc/mam-ws-bot-miqra-mevoar-index-runs/20261103-125326-032449-0500/`, with the read after
  the run in its `misc/post-save-check.txt`; dry runs
  `.novc/mam-ws-bot-miqra-mevoar-index-runs/20261103-113936-837559-0500/`, the one Ben reviewed,
  and `.novc/mam-ws-bot-miqra-mevoar-index-runs/20261103-125252-950458-0500/`.

### Miqra Mevoar's base chapters: the other 54 chapters of the six books, 2026-11-03

- **Purpose:** Create the rest of the base chapters of Rabbi David Kokhav's Miqra Mevoar from the
  six Word files in Avi's pCloud folder: Joshua 3–24 and all of Hosea, Joel, Amos, Obadiah and
  Jonah, 54 pages. This is Stage 8 of `doc/PLAN-miqra-mevoar.md`. With Joshua 1, which Avi
  created, and Joshua 2, which the pilot above created, every chapter of the six books now has
  its base chapter.
- **Authorization:** Avi's email of 2026-11-03, which Ben relayed to the session that commands
  Claude's forests at 14:52 New York time: Joshua 2 "looks fine", and "let's finish the available
  chapters" of Miqra Mevoar as base chapters. The commanding session read Avi's "the available
  chapters" as Avi's confirmation that the Word files in the folder are final. Ben's word, the
  first line of that message: "Launch a session that will act upon the following email from Avi
  (notably, I think this unblocks some Miqra Mevoar work):". The summary is the one Avi gave for
  new chapters, as in the pilot.
- **Mode:** `main_ws_bot.py miqra-mevoar`, as in the pilot, over all six books.
- **Saving run:** 54 pages created, from 15:00 to 15:09 New York time, 335,826 bytes in all, with
  the summary פרק חדש במקרא מבואר: Joshua 3–24 as revisions 3101229 to 3101250, Hosea 1–14 as
  3101251 to 3101264, Joel 1–4 as 3101265 to 3101268, Amos 1–9 as 3101269 to 3101277, Obadiah as
  3101278, and Jonah 1–4 as 3101279 to 3101282. Joshua 1 and 2 unchanged.
- **Safety rule:** before the run, a fresh fetch of the folder
  (`.novc/miqra-mevoar/pcloud/20261103-145602-860752-0500/`) gave a manifest byte-identical to the
  pilot's, so each Word file equalled, by SHA-256, the one the tracked JSON came from, and `check`
  passed again. The LibreOffice lock file beside Joshua's Word file was the one the pilot found,
  unchanged since 00:31 New York time. The commander confirmed before the dry run, and again
  before the save, that no other BDencklaBot run was in progress. The `--no-save` dry run gave 54
  creates, no refusal, and Joshua 1 and 2 unchanged, and its 56 pages equal the Phase 1
  prototype's byte for byte; the saving run's pages equal the dry run's. The saving run read each
  new revision back through the API, uncached, and its bytes equalled the generated text; one
  read-back waited out a `maxlag` refusal and retried. In the recent changes every creation, and
  its entry in the category, carries the bot flag, and every creation has the approved summary
  and is not minor.
- **One-shot:** no. Confirmed 2026-11-03, immediately after the run: a `--no-save` rerun found all
  56 pages unchanged and exited zero
  (`.novc/mam-ws-bot-miqra-mevoar-runs/20261103-151144-642996-0500/`). An earlier rerun,
  `20261103-151107-829032-0500`, found the same, but its exit code went unrecorded: its output was
  piped into `Select-Object -First 2`.
- **Edit level:** Whole page text, generated; page-targeted by book and chapter.
- **JSON files:** `in/miqra-mevoar/`, the files of `yehoshua`, `hoshea`, `yoel`, `amos`, `ovadya`
  and `yona`; run artifacts `.novc/mam-ws-bot-miqra-mevoar-runs/20261103-150012-160259-0500/`, dry
  run `.novc/mam-ws-bot-miqra-mevoar-runs/20261103-145749-000351-0500/`.

### Miqra Mevoar's display pages: Joshua's two parts and five books of the Twelve, 2026-11-04

- **Purpose:** Create seven of the display pages that the main page of Miqra Mevoar links, each
  setting MAM's verses beside Rabbi David Kokhav's paraphrase in the form of Avi's pages for the
  five megillot: Joshua's two parts, chapters 1–12 and 13–24, as Avi divided the book, and all of
  Hosea, Joel, Amos, Obadiah and Jonah, the five books of the Twelve whose base chapters exist.
  This is Stage 10 of `doc/PLAN-miqra-mevoar.md`. The main page has no link for Amos, but Avi's
  email named it among the titles, so the bot made its page too. The other seven books of the
  Twelve wait for their base chapters.
- **Authorization:** Avi's answer, which Ben relayed on 2026-11-04, asked the bot to "use the
  currently red links for the Twelve Prophets to create full-book-pages, one per book", and
  divided Joshua into two parts. Ben, 2026-11-04, answering "Do you give your word to execute
  Stage 10 as written, in a fresh session?": "Yes, execute it". For this run, answering "Save the
  seven display pages with the proposed Hebrew summary?": "Yes, save them".
- **New mode:** `main_ws_bot.py miqra-mevoar-display` (`py/subcommands/ws_bot_miqra_mevoar_display.py`).
  It reads no edit file: `py/miqra_mevoar/display_page.py` generates each page from MAM-simple,
  for its verses and their petuhot and setumot, and from the tracked JSON in `in/miqra-mevoar/`,
  for the places of the headings, which each page transcludes from its base chapter. The mode
  only creates pages, with `createonly`; a page that exists with another text is refused.
- **Saving run:** seven pages created, at 11:29 and 11:30 New York time, 64,131 bytes in all, with
  the summary דף תצוגה חדש במקרא מבואר, "a new display page in Miqra Mevoar", which Ben approved with the run:
  Joshua 1–12 as revision 3101357, Joshua 13–24 as 3101358, Hosea as 3101359, Joel as 3101360,
  Amos as 3101361, Obadiah as 3101362 and Jonah as 3101363.
- **Safety rule:** before the dry run and again before the save, a `miqra-mevoar --no-save` run
  over the six books found all 56 base chapters unchanged, so the places of the headings, which
  come from the tracked JSON, still match the base chapters. The commander confirmed before each
  bot run that no other BDencklaBot run was in progress. The `--no-save` dry run gave seven
  creates, each page with exactly the counts of Stage 10's table, and its parse check found no
  missing link or transcluded page. The saving run's pages equal the dry run's byte for byte, and
  it read each new revision back through the API, uncached, and its bytes equalled the generated
  text. A read after the run found each page with one revision, BDencklaBot's, not minor, with the
  approved summary and the dry run's bytes, and each creation and its entry in the category with
  the bot flag in the recent changes.
- **One-shot:** no. Confirmed 2026-11-04, immediately after the run: a `--no-save` rerun found all
  seven pages unchanged, with no missing link or transcluded page, and exited zero
  (`.novc/mam-ws-bot-miqra-mevoar-display-runs/20261104-113055-061561-0500/`).
- **Edit level:** Whole page text, generated; page-targeted by key.
- **Input:** `MAM-simple/json-vtrad-mam/` and `in/miqra-mevoar/`; run artifacts
  `.novc/mam-ws-bot-miqra-mevoar-display-runs/20261104-112907-174971-0500/`, with the read after
  the run in its `misc/post-save-check.txt`; dry run
  `.novc/mam-ws-bot-miqra-mevoar-display-runs/20261104-112021-866392-0500/`; the precondition's
  runs `.novc/mam-ws-bot-miqra-mevoar-runs/20261104-111943-509759-0500/`, before the dry run, and
  `.novc/mam-ws-bot-miqra-mevoar-runs/20261104-112830-348954-0500/`, before the save.

### The Leningrad Codex index: a link to each page's image page on Commons, 2026-11-05

- **Purpose:** Give each of the 999 lines of the Leningrad Codex index, the introduction page
  mirrored as `in/mam-ws-intro/index-leningrad.mediawiki`, a link to its page's image page on
  Wikimedia Commons. Each of the codex's 982 pages, F001A to F491B, has exactly one image in
  Commons' `Category:Leningrad Codex, color JPG images`, named in the form
  `Leningrad Codex Folio 001b.jpg`; the Commons user Colohisto made them from Sefaria's or the
  Internet Archive's color photographs and uploaded them from 2024-11-24 to 2025-05-10. The
  link is written as Avi already wrote Commons links on the page, with his label, the Hebrew name
  of Wikimedia Commons:
  `[[:COMMONS:File:Leningrad Codex Folio 001b.jpg|ויקישיתוף]]`. It goes between the line's range
  link, to the Internet Archive, and its Sefaria link, joined by the index's separator ` / `, so
  that the page label still comes last; the 17 pages listed under two books, where one ends and
  the next begins, have it on both lines. This was BDencklaBot's first edit of the page, whose
  179 earlier revisions are all Avi's.
- **Authorization:** Avi's email, which Ben relayed on 2026-11-05, asked for "the Commons image
  page links", placed before Sefaria's, "not after", since this collection is "both better
  cropped and more complete than the Sefaria images". Asked about that form and place, Avi's
  label, the separator, BDencklaBot as the saver and the summary below, Ben answered "Yes, as
  recommended". For this run, having sent Avi a reply, he wrote "Sent; save it now".
- **Mapping:** by name alone: page F001B is `Leningrad Codex Folio 001b.jpg`. A scoping session
  that morning compared each index line's range with the uploader's description of the page's
  image and found no misnamed image: 874 pages agree exactly, and the 62 colophon, masorah and
  carpet pages have no range on either side. The other 46 differ only where one book ends and
  another begins (30), by typos in the descriptions (3), in the Decalogue's verse numbers (5), by
  MAM's verse numbers at Jeremiah 31 and 1 Samuel 24 (`py/py_misc/vtrad_data.py`; 4), or where a
  description starts a verse early (4), as Sefaria's photographs show.
- **Safety rule:** a script read the page's latest revision, Avi's 3083919 of 2026-09-20,
  through the API, uncached, just before the dry run; it equalled the mirror. A closed dispatch
  recognized every line of the page: a preamble; 25 sections, each a heading, at most one prose
  line, the three-column opener, index lines and the closer; then the notes. Each index line has
  one shape, a range link to the Internet Archive, ` / `, the Sefaria link and the page label, and
  one of five tails: none on 943 lines, an asterisk on 35, a link to a song's page on 16, the word
  for colophon on 4 and a footnote on F001A's. On every line the Internet Archive page number and
  the page label agree with the Sefaria image's name, and the pages run in the codex's order. The
  Commons listing, read the same way, gave exactly one image per page and none left over, with
  titles, page ids and latest revisions unchanged since the scoping session's listing. Each `old`
  is a line of revision 3083919 with its newline, cut from it by the script, and occurs once. The
  generated page is that revision with 999 insertions, each between a range link and the Sefaria
  link to the same page, and removing them restores it byte for byte. The `--no-save` dry run's
  page equalled the generated page byte for byte. Just before the save the page was still
  revision 3083919, and the saving run's page equalled the dry run's. The commander confirmed
  before each bot run that no other BDencklaBot run was in progress.
- **Saving run:** revision 3083919 → 3101676, at 14:02 New York time, 233,157 → 303,087 bytes, with
  the summary "Link each page's image page on Wikimedia Commons, before its Sefaria link, as Dovi
  asked", which Ben approved with the run; the recent changes show the edit with the bot and minor
  flags.
- **Read after the run:** revision 3101676 is BDencklaBot's, with the approved summary and parent
  3083919, and its bytes equal the generated page's. Its parse through the API gives no warnings;
  982 interwiki links to Commons image pages, whose URLs are exactly the 982 image pages' own; a
  post-expand include size of 300,039 and a template argument size of 291,300, each against a
  limit of 2,097,152 (230,109 and 221,370 before the edit); and no expensive function.
- **Post-run download:** the refresh rewrote all thirteen mirrored pages with the manifest. Two
  changed: the index, with this run's edit, and the appendices, with Avi's revisions 3101120 and
  3101121 of 2026-11-02, made after that day's refresh. In the section on the templates for
  ketiv and qere, the entry for the template for a qere without a ketiv drops 2 Samuel 8:3, its
  count going from 10 to 9, and its Jeremiah 31 entry moves from verse 38 to verse 37; MAM
  numbers Jeremiah 31 one lower than BHS from verse 2 on (`py/py_misc/vtrad_data.py`).
- **One-shot:** yes. No `old` occurs in the saved text, checked on the refreshed mirror's bytes,
  so a `--no-save` re-run would raise at the first edit; none was run, since that check needs no
  bot login.
- **Edit level:** Raw page text string replacement, page-targeted.
- **JSON file:** `in/mam-ws-bot-edits/intro-leningrad-commons-links.json`, 999 edits, each
  `comment` naming its line of revision 3083919 and its page; run artifacts
  `.novc/mam-ws-bot-intro-runs/20261105-140150-342254-0500/`, dry run
  `.novc/mam-ws-bot-intro-runs/20261105-134356-447583-0500/`.

### The UXLC's name and site in the Introduction: UXCL corrected, hcanat.us links moved to tanach.us, 2026-11-06

- **Purpose:** Correct the UXLC's name where the Introduction spelled it UXCL, and link the UXLC
  at its public site, tanach.us, rather than at hcanat.us, its development host. A search of the
  whole wiki through the API, `exturlusage` for `hcanat.us` and `*.hcanat.us` over http and https
  and `insource:` searches for `UXCL` and `hcanat` in every namespace, found 52 links to
  hcanat.us on 17 pages, and 3 UXCLs, all three in the Introduction. This run edits the seven
  Introduction pages that had either: 19 links, 15 to `https://hcanat.us/` and 4 to
  `https://www.hcanat.us/`, and the 3 UXCLs, two of them a link's label and one in the prose of
  chapter 5. Of the other 33 links, 24 are on four main-namespace pages that no mode could select,
  the English Decalogue page and the index pages of the Torah, the Prophets and the Writings, for
  which Ben chose a new mode, `main_ws_bot.py pages`. The other 9 are on six talk and user pages,
  which Ben chose to leave as they are: 3 on Avi's own user page, 5 in comments that Avi signed on
  four talk pages, and 1 in a comment that another editor signed, on the talk page of the textual
  notes to Genesis 26 (page id 1734717). This bullet first said, as the message of commit
  `7f43a3c8` still does, that all 9 are in Avi's signed comments or on his own user page.
- **Authorization:** Ben, on 2026-11-06, in the session "Leningrad index: record Avi's edit
  3101783": "Use BDencklaBot to fix all UXCL typos to UXLC and to fix all hcanat.us to
  tanach.us." He had written earlier that hcanat.us is the development server and tanach.us the
  production one, so he doubted that the links were intended. Shown the dry run's changes with
  five recommendations, that the `www.` links also become `https://tanach.us/`, that a new mode
  edit the four main-namespace pages, that the talk and user pages stay as they are, that the save
  go ahead and Avi hear of it afterwards, and the summary below, he answered "Yes, as
  recommended". The commander confirmed before each bot run that no other BDencklaBot run was in
  progress.
- **Mapping:** `https://hcanat.us/` and `https://www.hcanat.us/` to `https://tanach.us/`, keeping
  each link's path and query, and UXCL to UXLC. The three paths linked, `/Tanach.xml`,
  `/License.html` and `/Supplements/Decalogues.html`, each resolved on tanach.us that day with no
  redirect, read once each with its robots.txt obeyed. None of the Introduction's 29 links to
  tanach.us before the run had `www.`. The repository's own downloads still fetch from hcanat.us,
  `py/uxlc_misc/my_uxlc.py`'s `UXLC_DOWNLOAD_HOST`, which this run leaves alone.
- **Safety rule:** a script read each page's latest revision through the API, uncached; each
  equalled the mirror. Each `old` is a whole line of that revision with its newline, cut from it
  by the script. Lines 41, 78 and 93 of the appendices are identical, so each is cut with the line
  or lines after it, and every `old` occurs once. The generated pages are those revisions with 18
  lines changed; undoing the edits restores each revision byte for byte, no generated page holds
  hcanat or UXCL in either case, and each page's counts of `https://tanach.us/` and of UXLC rose by
  exactly the numbers replaced. The `--no-save` dry run's pages equalled the generated pages byte
  for byte, and just before the save no page had a newer revision.
- **Saving run:** seven revisions from 15:45:57 to 15:46:57 New York time, with the summary
  "Correct UXCL to UXLC, and link the UXLC at its public site, tanach.us, rather than at its
  development host, hcanat.us", which Ben approved with the run: summary 3085154 → 3101870, ch1
  3099431 → 3101871, ch2 3101099 → 3101872, ch3 3101100 → 3101873, ch5 3099298 → 3101874,
  appendices 3101789 → 3101875 and index-leningrad 3101815 → 3101876. ch2 went from 418,318 to
  418,314 bytes and the appendices from 221,398 to 221,386, four bytes for each `www.` link; the
  other five pages keep their sizes, since the replacements have the lengths of what they replace.
- **Read after the run:** each new revision is BDencklaBot's, marked minor, with the approved
  summary and its base revision as its parent, and its bytes equal the generated page's.
- **Post-run download:** the refresh rewrote all thirteen mirrored pages with the manifest.
  Exactly the seven saved pages changed, each now equal to its generated page, and the manifest
  records their new revisions; the other six are unchanged.
- **One-shot:** yes. None of the seven pages holds hcanat or UXCL now, so no `old` occurs in the
  saved text and a `--no-save` re-run would raise at the first edit; none was run.
- **Edit level:** Raw page text string replacement, page-targeted.
- **JSON file:** `in/mam-ws-bot-edits/intro-uxlc-name-and-host.json`, 18 edits, each `comment`
  naming its line of the base revision and what changes on it; run artifacts
  `.novc/mam-ws-bot-intro-runs/20261106-154548-738017-0500/`, dry run
  `.novc/mam-ws-bot-intro-runs/20261106-124152-048978-0500/`.

### The UXLC's site on the index pages of the Torah, the Prophets and the Writings: hcanat.us links moved to tanach.us, 2026-11-06

- **Purpose:** Link the UXLC at tanach.us on the four main-namespace pages that the Introduction's
  run, in the entry above, could not select: the English Decalogue page, whose line 9 has 2 links
  to `https://hcanat.us/`, and the index pages of the Torah, the Prophets and the Writings, whose
  22 links to `https://www.hcanat.us/Tanach.xml` are on 5, 10 and 7 lines. These are the first
  edits made through `main_ws_bot.py pages`, the mode Ben chose for these pages. Only the three
  index pages were saved: the Decalogue page may be edited only by administrators, so its two links
  remain.
- **Authorization:** Ben's instruction and his answer "Yes, as recommended", both quoted in the
  entry above, one of whose recommendations was a new mode for these four pages. Shown the mode's
  dry run, he answered "Yes, save them". When MediaWiki refused the save at the Decalogue page, he
  chose to have the four pages' protection read and the three index pages saved if BDencklaBot may
  edit all three: "Check, then save three". The commander confirmed before each bot run that no
  other BDencklaBot run was in progress.
- **Mapping:** as in the entry above, `https://hcanat.us/` and `https://www.hcanat.us/` to
  `https://tanach.us/`, keeping each link's path. Each link on the three index pages becomes
  `https://tanach.us/Tanach.xml`, and its label, the same on all 22, is unchanged.
- **Safety rule:** a script read each page's latest revision through the API, uncached; the
  Decalogue page's equalled its mirror, `in/mam-ws-special/decalogue-en.mediawiki`. Each `old` is a
  whole line of that revision with its newline, cut from it by the script, and occurs once. The
  generated pages are those revisions with 23 lines changed; undoing the edits restores each
  revision byte for byte, no generated page holds hcanat in either case, and each page's count of
  `https://tanach.us/`, zero before, rose by exactly the number of links replaced. The mode refuses
  a redirect, a chapter page, an Introduction page and any page whose latest revision is not its
  `base-revid`. Its `--no-save` dry run, at 15:58 New York time with all four pages, produced the
  generated pages byte for byte.
- **Refused run:** the first saving run, at 17:10 New York time with all four pages, passed every
  base-revision check, and MediaWiki refused its first save, the Decalogue page's, as protected
  (`protectedpage`, which pywikibot raises as `LockedPageError`). The mode stops at its first
  failure, so the run saved nothing. Two anonymous API requests, which Ben approved with his
  choice, then read the protection. The Decalogue page may be edited and moved only by
  administrators, indefinitely, a protection that moved with the page when Dovi moved it from the
  title `Decalogue` on 2025-01-02. The index pages of the Torah and the Prophets are semi-protected
  (`autoconfirmed`), which BDencklaBot meets, and that of the Writings is unprotected. No page had a
  newer revision.
- **Saving run:** three revisions from 17:41:42 to 17:42:02 New York time, with the summary "Link
  the UXLC at its public site, tanach.us, rather than at its development host, hcanat.us", which
  Ben approved with the run: Torah 2904789 → 3101877, Prophets 3018553 → 3101878 and Writings
  3020401 → 3101879. They went from 28,065 to 28,045, 64,507 to 64,467 and 64,335 to 64,307 bytes,
  four bytes for each `www.`.
- **Read after the run:** each new revision is BDencklaBot's, marked minor, with the approved
  summary and its base revision as its parent, and its bytes equal the generated page's.
- **Post-run download:** none, since the mode has none. No mirror holds the three index pages, and
  the Decalogue page, which `in/mam-ws-special/` mirrors, is still at revision 3088722.
- **Left as it is:** the Decalogue page's two links to `https://hcanat.us/`, on its line 9, which an
  administrator can change. Ben emailed Avi on 2026-11-06, from a draft that told him of this save
  and the Introduction's and asked him to change these two links.
- **One-shot:** yes. A re-run, with or without `--no-save`, refuses at once, since no page's latest
  revision is its `base-revid` any longer; and no `old` occurs in the saved text, which holds no
  hcanat.
- **Edit level:** Raw page text string replacement, page-targeted.
- **JSON file:** `in/mam-ws-bot-edits/pages-uxlc-host.json`, 22 edits to the three index pages,
  each `comment` naming its line of the base revision and what changes on it. A script wrote it
  from the file of the dry run and the refused run by removing the Decalogue page's entry, leaving
  the other three unchanged. Run artifacts
  `.novc/mam-ws-bot-pages-runs/20261106-174131-961722-0500/`, refused run
  `.novc/mam-ws-bot-pages-runs/20261106-171009-267831-0500/`, dry run
  `.novc/mam-ws-bot-pages-runs/20261106-155850-573136-0500/`.

### The UXLC's link label in the Leningrad Codex index's footnote: "LC fascimile" replaced by the current label, 2026-11-07

- **Purpose:** Make the footnote on line 13 of the Leningrad Codex index quote the label that the
  UXLC's site, tanach.us, now gives its link to the codex's page images. The footnote tells the
  reader that on that site one can choose any verse, chapter or run of verses and then see and
  download its page of the codex by clicking "Go" beside "LC fascimile". That label misspelled
  "LC facsimile", a name that the site's scripts still use in their comments but that none of its
  seven link names contains; the link is now named "Sefaria: Color image of Leningrad Codex".
  Only the quoted English label changes, and the Hebrew sentence around it is as it was.
- **Authorization:** Ben, on 2026-11-06, in the session "Leningrad index: record Avi's edit
  3101783": "Just to be clear, the only question is whether to say 'fascimile [sic]' or correct
  to 'facsimile'. In no world do we keep, silently, 'fascimile'." Asked which label the footnote
  should quote, the link's current label or the corrected spelling "LC facsimile", he answered
  "Current label". Shown the dry run's change and the summary below, he answered "Yes, save it"
  on 2026-11-07. The commander gave its go-ahead before each bot run, the dry run and the save.
- **Mapping:** the quoted label `LC fascimile` to `Sefaria: Color image of Leningrad Codex`,
  inside the quotation marks already there. The session "Leningrad index: record Avi's edit
  3101783" read four of tanach.us's files once each on 2026-11-06, each after the host's
  robots.txt, with Ben's word. The new label is the first of the seven link names in
  `XSL/Links.xml`, and `Javascript/TanachBook.js` opens the page image when that name is selected;
  none of the four files, the others being `XSL/Tanach.xsl.xml` and `Javascript/LCFacsimile.js`,
  spells fascimile. The Introduction's two other fascimiles, in the names of Internet Archive items
  on line 16 of the appendices and line 7 of the Aleppo Codex index, and three in Commons file
  names on the mirrored special pages `song-deborah-alternates`, `song-david-alternates` and
  `song-asaph-alternates`, are parts of addresses and stay as they are.
- **Safety rule:** a script read the page's latest revision through the API, uncached:
  BDencklaBot's 3101876, the save of the Introduction's run two entries above, which equalled the
  mirror. The `old` is line 13 of that revision with its newline, cut from it by the script, and
  occurs once. The generated page is that revision with that line changed: undoing the edit
  restores the revision byte for byte, the page's count of fascimile goes from 1 to 0 and of the
  new label from 0 to 1, and the page grows by 27 bytes, the difference in the labels' lengths.
  The `--no-save` dry run's page equalled the generated page byte for byte, and just before the
  save the page was still revision 3101876, its bytes still the mirror's.
- **Saving run:** revision 3101876 → 3101880, at 08:06:43 New York time, 304,083 → 304,110 bytes,
  with the summary `Quote the current label of the UXLC site's link to the Leningrad Codex page
  images, "Sefaria: Color image of Leningrad Codex", rather than "LC fascimile"`, which Ben
  approved with the run.
- **Read after the run:** the new revision is BDencklaBot's, marked minor, with the approved
  summary and parent 3101876, and its bytes equal the generated page's.
- **Post-run download:** the refresh rewrote all thirteen mirrored pages with the manifest. Only
  the index changed, on line 13 alone, and it now equals the generated page; the manifest records
  its new revision, timestamp and size, and the other twelve pages are unchanged.
- **One-shot:** yes. The saved page holds no fascimile, so the `old` occurs nowhere in it and a
  `--no-save` re-run would raise at the edit; none was run.
- **Edit level:** Raw page text string replacement, page-targeted.
- **JSON file:** `in/mam-ws-bot-edits/intro-uxlc-image-link-label.json`, 1 edit, its `comment`
  naming line 13 of revision 3101876 and what changes on it; run artifacts
  `.novc/mam-ws-bot-intro-runs/20261107-080633-460011-0500/`, dry run
  `.novc/mam-ws-bot-intro-runs/20261106-231954-754862-0500/`.

### Miqra Mevoar's base chapters: Micah, Nahum, Habakkuk, Haggai and Zechariah, 29 chapters, 2026-11-16

- **Purpose:** Create the base chapters of Rabbi David Kokhav's Miqra Mevoar for the five books
  whose Word files reached Avi's pCloud folder on 2026-11-15 and whose text has been tracked
  since `b3eab6bc`: all of Micah, Nahum, Habakkuk, Haggai and Zechariah, 29 pages. This is the
  first part of round 1 of Ben's decisions of 2026-11-16 in `doc/PLAN-miqra-mevoar.md`, which
  carries out its section “Later Word files” for these books.
- **Authorization:** Ben, 2026-11-16, in the session that carried out the update, answering the
  six decisions of its decision page: "ask the commander for a fresh session that will follow
  all your recommendations". The first recommendation was one saving run of the 29 pages with
  the summary that Avi gave for new chapters (the plan's decisions ledger, entry 15, item 1).
  Avi had asked on 2026-11-03 to "finish the available chapters".
- **Mode:** `main_ws_bot.py miqra-mevoar`, as in Stage 8, over the five books.
- **Saving run:** 29 pages created, from 11:42 to 11:47 New York time, 146,775 bytes in all,
  with the summary פרק חדש במקרא מבואר: Micah 1–6 as revisions 3102993 to 3102998 and Micah 7 as 3103000,
  Nahum 1–3 as 3103001 to 3103003, Habakkuk 1–3 as 3103004 to 3103006, Haggai 1–2 as 3103007
  and 3103008, and Zechariah 1–14 as 3103009 to 3103022. Revision 3102999 is not this run's.
  The summary was copied from the plan by script and given to the run without passing through
  a shell.
- **Safety rule:** before the run, a fresh fetch of the folder
  (`.novc/miqra-mevoar/pcloud/20261116-113743-667491-0500/`) gave a manifest byte-identical to
  that of the morning's fetch, so each of the five Word files equalled, by SHA-256, the one its
  tracked JSON came from. Before the dry run, and again before the save, no `main_ws_bot.py`
  process was running on the machine and no session of the commander's family was busy. The
  `--no-save` dry run gave 29 creates and no refusal, and its pages equal byte for byte those
  of the dry run that the update's decision page put to Ben
  (`.novc/mam-ws-bot-miqra-mevoar-runs/20261116-100925-652046-0500/`); the saving run's pages
  equal the dry run's. The saving run read each new revision back
  through the API, uncached, and its bytes equalled the generated text. A read after the run,
  without the bot's login, found each page with one revision, the new one, BDencklaBot's, not
  minor, with the approved summary, and with the SHA-1 and size of the generated page; in the
  recent changes every creation, and its entry in the category, carries the bot flag.
- **One-shot:** no. Confirmed 2026-11-16, immediately after the run: a `--no-save` rerun found all
  29 pages unchanged and exited zero
  (`.novc/mam-ws-bot-miqra-mevoar-runs/20261116-114919-069381-0500/`).
- **Edit level:** Whole page text, generated; page-targeted by book and chapter.
- **JSON files:** `in/miqra-mevoar/`, the files of `mikha`, `nahum`, `havaquq`, `hagay` and
  `zekharya`; run artifacts `.novc/mam-ws-bot-miqra-mevoar-runs/20261116-114224-993270-0500/`, dry
  run `.novc/mam-ws-bot-miqra-mevoar-runs/20261116-114055-576581-0500/`; the read after the run
  in `.novc/miqra-mevoar-round-1-2026-11-16/read-after-save-29/`.

### Miqra Mevoar's base chapters: Zephaniah, 3 chapters, 2026-11-16

- **Purpose:** Create the base chapters of Rabbi David Kokhav's Miqra Mevoar for Zephaniah,
  whose Word file reached Avi's pCloud folder on 2026-11-15 and whose text has been tracked
  since `2a82085e`, when the converter learned to read past the two pictures beside the numbers
  of 2:13 and 2:14, which hold no text and are not on the pages: 3 pages. Daniel's 12 base
  chapters wait for Avi's word that his file is final.
- **Authorization:** Ben, 2026-11-16, in the round 1 session, answering its decision page,
  https://claude.ai/artifact/JxV9X7eRsyPm8DxQRmZD8a: "Do the saves recommended in 1a and 2a".
  Recommendation 1a was to save Zephaniah's three base chapters now, with the summary that Avi
  gave for new chapters, and Daniel's twelve once Avi says his file is final.
- **Mode:** `main_ws_bot.py miqra-mevoar`, as in Stage 8, over `tzefanya`.
- **Saving run:** 3 pages created, at 12:21 New York time, 16,727 bytes in all, with the summary
  פרק חדש במקרא מבואר: Zephaniah 1–3 as revisions 3103032 to 3103034. The summary was copied from the
  plan by script and given to the run without passing through a shell.
- **Safety rule:** before the run, a fresh fetch of the folder
  (`.novc/miqra-mevoar/pcloud/20261116-121956-152507-0500/`) gave a manifest byte-identical to
  that of the fetch at 11:37, so Zephaniah's Word file equalled, by SHA-256, the one its tracked
  JSON came from. Before the dry run, and again before the save, no `main_ws_bot.py` process was
  running on the machine. The `--no-save` dry run gave 3 creates and no refusal, and its pages
  equal byte for byte those of the dry run that the decision page put to Ben
  (`.novc/mam-ws-bot-miqra-mevoar-runs/20261116-115613-777573-0500/`); the saving run's pages
  equal the dry run's. The saving run read each new revision back through the API, uncached,
  and its bytes equalled the generated text. A read after the run, without the bot's login,
  found each page with one revision, the new one, BDencklaBot's, not minor, with the approved
  summary, and with the SHA-1 and size of the generated page; in the recent changes every
  creation, and its entry in the category, carries the bot flag.
- **One-shot:** no. Confirmed 2026-11-16, immediately after the run: a `--no-save` rerun found all
  3 pages unchanged and exited zero
  (`.novc/mam-ws-bot-miqra-mevoar-runs/20261116-122215-610758-0500/`).
- **Edit level:** Whole page text, generated; page-targeted by book and chapter.
- **JSON file:** `in/miqra-mevoar/tzefanya.json`; run artifacts
  `.novc/mam-ws-bot-miqra-mevoar-runs/20261116-122110-637716-0500/`, dry run
  `.novc/mam-ws-bot-miqra-mevoar-runs/20261116-122057-026096-0500/`; the read after the run in
  `.novc/miqra-mevoar-round-1-2026-11-16/read-after-save-zephaniah/`.

### Miqra Mevoar's display pages: Micah, Nahum, Habakkuk, Haggai and Zechariah, 2026-11-16

- **Purpose:** Create the display pages of Micah, Nahum, Habakkuk, Haggai and Zechariah, which
  the main page of Miqra Mevoar links, each setting MAM's verses beside Rabbi David Kokhav's
  paraphrase in the form of Stage 10's seven pages, now that the five books' base chapters
  exist (the entry of the 29 base chapters above). The display mode's table took the five pages
  in `4136d08c`. Zephaniah's page waits for a change to that table, and Malachi's for its base
  chapters.
- **Authorization:** Ben, 2026-11-16, in the round 1 session, answering its decision page,
  https://claude.ai/artifact/JxV9X7eRsyPm8DxQRmZD8a: "Do the saves recommended in 1a and 2a".
  Recommendation 2a was to save all five pages with Stage 10's summary.
- **Mode:** `main_ws_bot.py miqra-mevoar-display`, as in Stage 10, with `--page` naming the five
  pages.
- **Saving run:** five pages created, at 12:23 New York time, 26,545 bytes in all, with the
  summary דף תצוגה חדש במקרא מבואר, "a new display page in Miqra Mevoar": Micah as revision 3103035,
  Nahum as 3103036, Habakkuk as 3103037, Haggai as 3103038 and Zechariah as 3103039. One
  read-back waited out a `maxlag` refusal and retried. The summary was copied from the plan by
  script and given to the run without passing through a shell.
- **Safety rule:** before the dry run, and again before the save, a `miqra-mevoar --no-save` run
  over the five books found all 29 base chapters unchanged, so the places of the headings,
  which come from the tracked JSON, still match the base chapters; and the main page was still
  at revision 3101507, whose links the pages' titles equal. No `main_ws_bot.py` process was
  running on the machine before either bot run. The `--no-save` dry run gave five creates, each
  page with the counts that the plan's ledger records, and its parse check found no missing link
  or transcluded page; a dry run of Joshua's two keys found part one refused and part two
  unchanged. The saving run's pages equal the dry run's byte for byte, and it read each new
  revision back through the API, uncached, and its bytes equalled the generated text. A read
  after the run, without the bot's login, found each page with one revision, BDencklaBot's, not
  minor, with the approved summary and with the SHA-1 and size of the generated page, and each
  creation and its entry in the category with the bot flag in the recent changes.
- **One-shot:** no. Confirmed 2026-11-16, immediately after the run: a `--no-save` rerun found all
  five pages unchanged, with no missing link or transcluded page, and exited zero
  (`.novc/mam-ws-bot-miqra-mevoar-display-runs/20261116-122435-132797-0500/`).
- **Edit level:** Whole page text, generated; page-targeted by key.
- **Input:** `MAM-simple/json-vtrad-mam/` and `in/miqra-mevoar/`; run artifacts
  `.novc/mam-ws-bot-miqra-mevoar-display-runs/20261116-122258-667972-0500/`; dry run
  `.novc/mam-ws-bot-miqra-mevoar-display-runs/20261116-120302-349946-0500/`; the precondition's
  runs `.novc/mam-ws-bot-miqra-mevoar-runs/20261116-120237-571476-0500/`, before the dry run,
  and `.novc/mam-ws-bot-miqra-mevoar-runs/20261116-122231-819251-0500/`, before the save; the
  read after the run in `.novc/miqra-mevoar-round-1-2026-11-16/read-after-save-display/`.

### Miqra Mevoar's display page: Zephaniah, 2026-11-16

- **Purpose:** Create the display page of Zephaniah, which the main page of Miqra Mevoar links,
  in the form of the five pages above, now that Zephaniah's base chapters exist (two entries
  above). The display mode's table took the page in `68f8ad55`. Of the Twelve, only Malachi's
  page is still to come, after its base chapters.
- **Authorization:** Ben, 2026-11-16, in the round 1 session, answering decision 3 of its
  decision page, https://claude.ai/artifact/JxV9X7eRsyPm8DxQRmZD8a: "Do the save recommended in
  3a". Recommendation 3a was to save the page with Stage 10's summary.
- **Mode:** `main_ws_bot.py miqra-mevoar-display`, as in Stage 10, with `--page tzefanya`.
- **Saving run:** one page created, at 12:47 New York time, 2,872 bytes, with the summary
  דף תצוגה חדש במקרא מבואר, "a new display page in Miqra Mevoar", as revision 3103041. The summary was
  copied from the plan by script and given to the run without passing through a shell.
- **Safety rule:** before the dry run, and again before the save, a `miqra-mevoar --no-save` run
  found Zephaniah's 3 base chapters unchanged, and the main page was still at revision 3101507,
  whose link the page's title equals. No `main_ws_bot.py` process was running on the machine
  before either bot run. The `--no-save` dry run gave one create, with no missing link or
  transcluded page. The saving run's page equals the dry run's byte for byte, and it read the
  new revision back through the API, uncached, and its bytes equalled the generated text. A
  read after the run, without the bot's login, found the page with one revision,
  BDencklaBot's, not minor, with the approved summary and with the SHA-1 and size of the
  generated page, and the creation and its entry in the category with the bot flag in the
  recent changes.
- **One-shot:** no. Confirmed 2026-11-16, immediately after the run: a `--no-save` rerun found the
  page unchanged, with no missing link or transcluded page, and exited zero
  (`.novc/mam-ws-bot-miqra-mevoar-display-runs/20261116-124738-548385-0500/`).
- **Edit level:** Whole page text, generated; page-targeted by key.
- **Input:** `MAM-simple/json-vtrad-mam/` and `in/miqra-mevoar/`; run artifacts
  `.novc/mam-ws-bot-miqra-mevoar-display-runs/20261116-124707-546748-0500/`; dry run
  `.novc/mam-ws-bot-miqra-mevoar-display-runs/20261116-123948-889773-0500/`; the precondition's
  runs `.novc/mam-ws-bot-miqra-mevoar-runs/20261116-123944-251638-0500/`, before the dry run,
  and `.novc/mam-ws-bot-miqra-mevoar-runs/20261116-124654-178558-0500/`, before the save; the
  read after the run in `.novc/miqra-mevoar-round-1-2026-11-16/read-after-save-zephaniah-display/`.

### Miqra Mevoar's base chapters: Daniel, 12 chapters, 2026-11-16

- **Purpose:** Create the base chapters of Rabbi David Kokhav's Miqra Mevoar for Daniel, whose
  Word file reached Avi's pCloud folder on 2026-11-16 and whose text has been tracked since
  `2a82085e`, when the converter learned to read past the table of contents that Word built as
  a field after the book's table: 12 pages. They waited for Avi's word that the file was final.
- **Authorization:** Ben, 2026-11-16, in the round 1 session, answering its decision page,
  https://claude.ai/artifact/JxV9X7eRsyPm8DxQRmZD8a: "Do the saves recommended in 1a and 2a".
  Recommendation 1a was to save Zephaniah's three base chapters now, with the summary that Avi
  gave for new chapters, and Daniel's twelve once Avi says his file is final. Avi said so in
  his reply to Ben's email of 2026-11-16, which Ben pasted into the commander session at 15:16
  New York time: "Yes, Daniel is good to go (#3)."
- **Mode:** `main_ws_bot.py miqra-mevoar`, as in Stage 8, over `daniyel`.
- **Saving run:** 12 pages created, from 15:26 to 15:28 New York time, 124,819 bytes in all,
  with the summary פרק חדש במקרא מבואר: Daniel 1–4 as revisions 3103073 to 3103076, Daniel 5–9 as
  3103078 to 3103082, and Daniel 10–12 as 3103084 to 3103086. Revisions 3103077 and 3103083
  are not this run's. The summary was copied from the plan by script and given to the run
  without passing through a shell.
- **Safety rule:** before the run, a fresh fetch of the folder
  (`.novc/miqra-mevoar/pcloud/20261116-152406-317227-0500/`) found Daniel's Word file
  byte-identical to that of the fetch at 12:19, and its SHA-256 equal to the source that its
  tracked JSON records. Before the dry run, and again before the save, no `main_ws_bot.py`
  process was running on the machine, and no other session of the commander's family was
  doing bot work. The `--no-save` dry run gave 12 creates and no refusal, and its pages equal
  byte for byte those of the dry run that round 1's decision page put to Ben
  (`.novc/mam-ws-bot-miqra-mevoar-runs/20261116-115613-777573-0500/`); the saving run's pages
  equal the dry run's. The saving run read each new revision back through the API, uncached,
  and its bytes equalled the generated text. A read after the run, without the bot's login,
  found each page with one revision, the new one, BDencklaBot's, not minor, with the approved
  summary, and with the SHA-1 and size of the generated page; in the recent changes every
  creation, and its entry in the category, carries the bot flag.
- **One-shot:** no. Confirmed 2026-11-16, immediately after the run: a `--no-save` rerun found all
  12 pages unchanged and exited zero
  (`.novc/mam-ws-bot-miqra-mevoar-runs/20261116-152940-197883-0500/`).
- **Edit level:** Whole page text, generated; page-targeted by book and chapter.
- **JSON file:** `in/miqra-mevoar/daniyel.json`; run artifacts
  `.novc/mam-ws-bot-miqra-mevoar-runs/20261116-152620-303377-0500/`, dry run
  `.novc/mam-ws-bot-miqra-mevoar-runs/20261116-152525-435088-0500/`; the read after the run in
  `.novc/miqra-mevoar-round-2-2026-11-16/read-after-save-daniel/`.

### Miqra Mevoar's base chapters: Judges and Malachi, 24 chapters, 2026-11-16

- **Purpose:** Create the base chapters of Rabbi David Kokhav's Miqra Mevoar for Judges and
  Malachi, whose Word files Avi corrected on 2026-11-16, Judges' verse cell of 6:23 and
  Malachi's chapter cell of 2:16, and whose text has been tracked since `9b2d8909`, when the
  converter learned the style names with which the corrected files were saved: 24 pages.
  Judges' two pictures, in the paraphrase cells of 8:7 and 9:14, hold no text and are not on
  the pages.
- **Authorization:** Ben, 2026-11-16, in the round 2 session, answering its decision page,
  https://claude.ai/artifact/QVrERyj3zqyDacRCCr81YD: "Do 1a, 2a and 3a". Recommendation 1a was
  to save all 24 now, in one run, with the summary that Avi gave for new chapters, after a
  fresh fetch finds both files unchanged and a fresh dry run gives the pages put to him.
- **Mode:** `main_ws_bot.py miqra-mevoar`, as in Stage 8, over `sephershoftim` and `malakhi`.
- **Saving run:** 24 pages created, from 16:02 to 16:07 New York time, 222,580 bytes in all,
  with the summary פרק חדש במקרא מבואר: Judges 1–19 as revisions 3103109 to 3103127, Judges 20 and 21
  as 3103129 and 3103130, and Malachi 1–3 as 3103131 to 3103133. Revision 3103128 is not this
  run's. The summary was copied from the plan by script and given to the run without passing
  through a shell.
- **Safety rule:** before the run, a fresh fetch of the folder
  (`.novc/miqra-mevoar/pcloud/20261116-160109-118981-0500/`) gave a manifest byte-identical to
  that of the fetch at 15:24, so each of the two Word files equalled, by SHA-256, the one its
  tracked JSON came from. Before the dry run, and again before the save, no `main_ws_bot.py`
  process was running on the machine, and no other session of the commander's family was
  doing bot work. The `--no-save` dry run gave 24 creates and no refusal, and its pages equal
  byte for byte those of the dry run that the decision page put to Ben
  (`.novc/mam-ws-bot-miqra-mevoar-runs/20261116-154317-514447-0500/`); the saving run's pages
  equal the dry run's. The saving run read each new revision back through the API, uncached,
  and its bytes equalled the generated text. A read after the run, without the bot's login,
  found each page with one revision, the new one, BDencklaBot's, not minor, with the approved
  summary, and with the SHA-1 and size of the generated page; in the recent changes every
  creation, and its entry in the category, carries the bot flag.
- **One-shot:** no. Confirmed 2026-11-16, immediately after the run: a `--no-save` rerun found all
  24 pages unchanged and exited zero
  (`.novc/mam-ws-bot-miqra-mevoar-runs/20261116-160747-019991-0500/`).
- **Edit level:** Whole page text, generated; page-targeted by book and chapter.
- **JSON files:** `in/miqra-mevoar/sephershoftim.json` and `in/miqra-mevoar/malakhi.json`; run
  artifacts `.novc/mam-ws-bot-miqra-mevoar-runs/20261116-160232-388676-0500/`, dry run
  `.novc/mam-ws-bot-miqra-mevoar-runs/20261116-160214-376731-0500/`; the read after the run in
  `.novc/miqra-mevoar-round-2-2026-11-16/read-after-save-judges-malachi/`.

### Miqra Mevoar's display page: Malachi, 2026-11-16

- **Purpose:** Create the display page of Malachi, which the main page of Miqra Mevoar links,
  in the form of the other books of the Twelve, now that Malachi's base chapters exist (the
  entry above). The display mode's table took the page in `a5df0ffc`. With it, each of the
  Twelve has its display page.
- **Authorization:** Ben, 2026-11-16, in the round 2 session, answering its decision page,
  https://claude.ai/artifact/QVrERyj3zqyDacRCCr81YD: "Do 1a, 2a and 3a". Recommendation 2a was
  to save the page with Stage 10's summary right after the base chapters' save, if a fresh run
  finds Malachi's base chapters unchanged, the main page still links the title, and a fresh
  dry run finds no missing link.
- **Mode:** `main_ws_bot.py miqra-mevoar-display`, as in Stage 10, with `--page malakhi`.
- **Saving run:** one page created, at 16:08 New York time, 3,399 bytes, with the summary
  דף תצוגה חדש במקרא מבואר, "a new display page in Miqra Mevoar", as revision 3103136. The summary was
  copied from the plan by script and given to the run without passing through a shell.
- **Safety rule:** before the dry run, the `--no-save` rerun of the entry above found
  Malachi's 3 base chapters unchanged, and the main page, read again at 16:04 and at 16:08,
  was still at revision 3103065, whose link the page's title equals. No `main_ws_bot.py`
  process was running on the machine before either bot run. The `--no-save` dry run gave one
  create, with no missing link or transcluded page, and its page equals byte for byte the
  preview that the decision page put to Ben
  (`.novc/mam-ws-bot-miqra-mevoar-display-runs/20261116-154353-296615-0500/`). The saving
  run's page equals the dry run's, and it read the new revision back through the API,
  uncached, and its bytes equalled the generated text. A read after the run, without the
  bot's login, found the page with one revision, BDencklaBot's, not minor, with the approved
  summary and with the SHA-1 and size of the generated page, and the creation and its entry in
  the category with the bot flag in the recent changes.
- **One-shot:** no. Confirmed 2026-11-16, immediately after the run: a `--no-save` rerun found the
  page unchanged, with no missing link or transcluded page, and exited zero
  (`.novc/mam-ws-bot-miqra-mevoar-display-runs/20261116-160905-171221-0500/`).
- **Edit level:** Whole page text, generated; page-targeted by key.
- **Input:** `MAM-simple/json-vtrad-mam/` and `in/miqra-mevoar/`; run artifacts
  `.novc/mam-ws-bot-miqra-mevoar-display-runs/20261116-160830-640150-0500/`; dry run
  `.novc/mam-ws-bot-miqra-mevoar-display-runs/20261116-160805-558860-0500/`; the read after the
  run in `.novc/miqra-mevoar-round-2-2026-11-16/read-after-save-malachi-display/`.

### Miqra Mevoar's display pages: Daniel's two parts, 2026-11-16

- **Purpose:** Create the display pages of Daniel's two parts, chapters 1 to 6 and 7 to 12,
  which the main page of Miqra Mevoar links from its section of the Writings (revision
  3103065), in the form of the display pages above. The display mode's table took the pages
  in `4c0d5efc`, in Stage 11 of `doc/PLAN-miqra-mevoar.md`. Daniel's base chapters exist (the
  entry of Daniel's 12 base chapters above).
- **Authorization:** Ben, 2026-11-16, in the Stage 11 session, answering its decision page,
  https://claude.ai/artifact/WfkABxxnxSCqKmtGsu1PUS: "Do 1a and 2a". Recommendation 1a was to
  save both pages in one run with Stage 10's summary, after a fresh check of the
  preconditions and a fresh dry run that gives the same pages.
- **Mode:** `main_ws_bot.py miqra-mevoar-display`, as in Stage 10, with `--page daniyel-1
  --page daniyel-2`.
- **Saving run:** two pages created, at 17:26 New York time, 18,059 bytes in all, with the
  summary דף תצוגה חדש במקרא מבואר, "a new display page in Miqra Mevoar": Daniel 1 to 6 as revision
  3103153 and Daniel 7 to 12 as 3103154. The summary was copied from the plan by script and
  given to the run without passing through a shell.
- **Safety rule:** before the dry run, a `miqra-mevoar --no-save` run found the 33 base
  chapters of Judges and Daniel unchanged, so the places of the headings, which come from the
  tracked JSON, still match the base chapters; and the main page was still at revision
  3103065, whose links the pages' titles equal. No `main_ws_bot.py` process was running on
  the machine, and no other session of the commander's family was doing bot work, before
  either bot run. The `--no-save` dry run gave two creates, with no missing link or
  transcluded page, and its pages equal byte for byte those that the decision page put to Ben
  (`.novc/mam-ws-bot-miqra-mevoar-display-runs/20261116-170945-588565-0500/`). The saving
  run's pages equal the dry run's, and it read each new revision back through the API,
  uncached, and its bytes equalled the generated text. A read after the run, without the
  bot's login, found each page with one revision, BDencklaBot's, not minor, with the approved
  summary and with the SHA-1 and size of the generated page, and each creation and its entry
  in the category with the bot flag in the recent changes.
- **One-shot:** no. Confirmed 2026-11-16, immediately after the run: a `--no-save` rerun found
  both pages unchanged, with no missing link or transcluded page, and exited zero
  (`.novc/mam-ws-bot-miqra-mevoar-display-runs/20261116-172656-360408-0500/`).
- **Edit level:** Whole page text, generated; page-targeted by key.
- **Input:** `MAM-simple/json-vtrad-mam/` and `in/miqra-mevoar/`; run artifacts
  `.novc/mam-ws-bot-miqra-mevoar-display-runs/20261116-172612-032440-0500/`; dry run
  `.novc/mam-ws-bot-miqra-mevoar-display-runs/20261116-172556-318807-0500/`; the
  precondition's run `.novc/mam-ws-bot-miqra-mevoar-runs/20261116-172530-530303-0500/`; the
  read after the run in `.novc/miqra-mevoar-stage-11-2026-11-16/read-after-save-daniel/`.

### Miqra Mevoar's display pages: Judges' three parts, 2026-11-16

- **Purpose:** Create the display pages of Judges' three parts, 1:1 to 2:5, 2:6 to 16:31 and
  chapters 17 to 21, which the main page of Miqra Mevoar links from its section of the
  Prophets (revision 3103065), in the form of the display pages above. The display mode's
  table took the pages in `4c0d5efc`, in Stage 11 of `doc/PLAN-miqra-mevoar.md`, which also
  let a page begin inside a chapter: the second part's first verse line, that of 2:6, numbers
  its chapter with the verse template's chapter parameter, as the first verse line of Avi's
  page of parashat Noah does. Judges' base chapters exist (the entry of Judges' and Malachi's
  24 base chapters above).
- **Authorization:** Ben, 2026-11-16, in the Stage 11 session, answering its decision page,
  https://claude.ai/artifact/WfkABxxnxSCqKmtGsu1PUS: "Do 1a and 2a". Recommendation 2a was to
  save all three pages in one run with Stage 10's summary, on the same conditions as
  Daniel's.
- **Mode:** `main_ws_bot.py miqra-mevoar-display`, as in Stage 10, with `--page
  sephershoftim-1 --page sephershoftim-2 --page sephershoftim-3`.
- **Saving run:** three pages created, from 17:27 to 17:28 New York time, 37,217 bytes in all,
  with the summary of the entry above: Judges 1:1 to 2:5 as revision 3103155, 2:6 to 16:31 as
  3103156, and chapters 17 to 21 as 3103157. The summary was copied from the plan by script
  and given to the run without passing through a shell.
- **Safety rule:** before the dry run, a `miqra-mevoar --no-save` run found Judges' 21 base
  chapters unchanged, and the main page was still at revision 3103065, whose links the pages'
  titles equal. No `main_ws_bot.py` process was running on the machine, and no other session
  of the commander's family was doing bot work, before either bot run. The `--no-save` dry run
  gave three creates, with no missing link or transcluded page, and its pages equal byte for
  byte those that the decision page put to Ben
  (`.novc/mam-ws-bot-miqra-mevoar-display-runs/20261116-171004-529582-0500/`). The saving
  run's pages equal the dry run's, and it read each new revision back through the API,
  uncached, and its bytes equalled the generated text. A read after the run, without the
  bot's login, found each page with one revision, BDencklaBot's, not minor, with the approved
  summary and with the SHA-1 and size of the generated page, and each creation and its entry
  in the category with the bot flag in the recent changes.
- **One-shot:** no. Confirmed 2026-11-16, immediately after the run: a `--no-save` rerun found
  all three pages unchanged, with no missing link or transcluded page, and exited zero
  (`.novc/mam-ws-bot-miqra-mevoar-display-runs/20261116-172839-500392-0500/`).
- **Edit level:** Whole page text, generated; page-targeted by key.
- **Input:** `MAM-simple/json-vtrad-mam/` and `in/miqra-mevoar/`; run artifacts
  `.novc/mam-ws-bot-miqra-mevoar-display-runs/20261116-172748-157042-0500/`; dry run
  `.novc/mam-ws-bot-miqra-mevoar-display-runs/20261116-172733-004691-0500/`; the
  precondition's run `.novc/mam-ws-bot-miqra-mevoar-runs/20261116-172722-680784-0500/`; the
  read after the run in `.novc/miqra-mevoar-stage-11-2026-11-16/read-after-save-judges/`.

### Miqra Mevoar's display pages: the Torah's 15 parts, 2026-11-23

- **Purpose:** Create the display pages of the five books of the Torah, three parts to a book,
  which the main page of Miqra Mevoar links from its section of the Torah (revision 3104053),
  in the form of the display pages above, each beginning with a block of title and navigation
  in the very same style as the block that Dovi added to Joshua's first part in revision
  3103803: the part's name, its topics, each transcluding its heading from its base chapter,
  and its chapters, each linked to its first verse on the page. The display mode's table took
  the pages in Stage 12 of `doc/PLAN-miqra-mevoar.md` (`f910d8b3` and `a65a91d1`), and their
  blocks in its Stage 13 (`6986c023`). The places of their headings come from
  `in/miqra-mevoar-base-headings/`, the records of the headings in the Torah's 187 base
  chapters.
- **Authorization:** Ben, 2026-11-23, in the Stage 13 session, answering decision 10 of its
  decision page, https://claude.ai/artifact/XYchLEVJdwMQh5FM3wDJHN: "yes, proceed to create the 15 pages in one saving run now". Recommendation
  10a was to save the 15 pages in one run with Stage 10's summary, after a fresh check of the
  preconditions and a fresh dry run that gives the same pages.
- **Mode:** `main_ws_bot.py miqra-mevoar-display`, as in Stage 10, with `--page` for each of
  `gen-1` to `deut-3`.
- **Saving run:** fifteen pages created, from 05:15 to 05:18 New York time, 386,857 bytes in
  all, with the summary of the entries above: Genesis' three parts as revisions 3104108 to
  3104110, Exodus' as 3104111 to 3104113, Leviticus' as 3104114 to 3104116, Numbers' as
  3104117 to 3104119, and Deuteronomy's as 3104120 to 3104122. The summary was copied from the
  plan by script and given to the run without passing through a shell.
- **Safety rule:** before the dry run, `py/main_miqra_mevoar.py base-headings --check` found
  every heading of the Torah's 187 base chapters where the records have it, with no revision
  changed; the main page was still at revision 3104053, whose 15 links and labels give the
  pages' titles and their blocks' names; and Joshua's first part, the blocks' model, was still
  at revision 3103803. No `main_ws_bot.py` process was running on the machine, and no other
  session of the commander's family was doing bot work, before either bot run. The
  `--no-save` dry run gave fifteen creates, with no missing link or transcluded page, and its
  pages equal byte for byte those that the decision page put to Ben
  (`.novc/mam-ws-bot-miqra-mevoar-display-runs/20261123-050616-088631-0500/`). The saving run's pages equal the dry run's, and it
  read each new revision back through the API, uncached, and its bytes equalled the generated
  text. A read after the run, without the bot's login, found each page with one revision,
  BDencklaBot's, not minor, with the approved summary and with the SHA-1 and size of the
  generated page, and each creation and its entry in the category with the bot flag in the
  recent changes.
- **Finding:** Genesis' second part, chapters 12 to 36, is over MediaWiki's limit of
  2,097,152 bytes on the post-expand include size, as its page without the block already
  was, so MediaWiki omits the page's last 69 templates: Genesis 35:9 to 36:43, 64 verses,
  show as links to the verse template, and the page is in the category of pages over the
  limit. The other 14 pages use at most 77% of the limit. Put to Ben as decision 11 of the
  decision page.
- **One-shot:** no. Confirmed 2026-11-23, immediately after the run: a `--no-save` rerun found
  all fifteen pages unchanged, with no missing link or transcluded page, and exited zero
  (`.novc/mam-ws-bot-miqra-mevoar-display-runs/20261123-051917-041542-0500/`).
- **Edit level:** Whole page text, generated; page-targeted by key.
- **Input:** `MAM-simple/json-vtrad-mam/` and `in/miqra-mevoar-base-headings/`; run artifacts
  `.novc/mam-ws-bot-miqra-mevoar-display-runs/20261123-051542-873501-0500/`; dry run
  `.novc/mam-ws-bot-miqra-mevoar-display-runs/20261123-051215-978688-0500/`; the precondition's log
  `.novc/miqra-mevoar-torah-2026-11-22/stage13/logs/base-headings-check-2.txt`; the read after the run in
  `.novc/miqra-mevoar-torah-2026-11-22/stage13/read-after-save-torah-2/`; the measurement of the include size in
  `.novc/miqra-mevoar-torah-2026-11-22/stage13/include-size/`.

### Miqra Mevoar's display pages: Genesis' second and third parts, 2026-11-23

- **Purpose:** Create the display pages of Genesis' new second and third parts, 12:1 to 25:18
  and 25:19 to 36:43, into which Avi divided the second part of the entry above on the main
  page of Miqra Mevoar (revision 3104126; the latest, 3104162, links them alike), since that
  part was over MediaWiki's include-size limit. Dovi deleted the old second part, revision
  3104109, and moved the old third part to the fourth part's title. Each new page begins with
  the block of title and navigation of the entry above. The display mode's table took the
  pages in Stage 14 of `doc/PLAN-miqra-mevoar.md` (`b27b3e77`).
- **Authorization:** Ben, 2026-11-23, at 11:44 New York time, in the session that took his
  answers to decisions 13 to 17 of the decision page,
  https://claude.ai/artifact/XYchLEVJdwMQh5FM3wDJHN: "I concur with all of your
  recommendations on the decision page". Recommendation 15a was to save the 2 pages with Stage
  10's summary, after a fresh check of the preconditions and a fresh dry run that gives the
  same pages.
- **Mode:** `main_ws_bot.py miqra-mevoar-display`, as in Stage 10, with `--page gen-2 --page
  gen-3`.
- **Saving run:** two pages created, at 11:51 New York time, 49,674 bytes in all, with the
  summary of the entries above: Genesis 12:1 to 25:18 as revision 3104169, and 25:19 to 36:43
  as 3104170. The summary was copied from the plan by script and given to the run without
  passing through a shell.
- **Safety rule:** before the dry run, `py/main_miqra_mevoar.py base-headings --check` found
  every heading of the Torah's 187 base chapters where the records have it, with no revision
  changed; anonymous reads found the 40 pages of the two stages' survey at their surveyed
  revisions, the titles of the second and third parts missing, and the main page still at
  revision 3104162, whose links and labels give the pages' titles and their blocks' names. No
  `main_ws_bot.py` process was running on the machine, and no other session of the
  commander's family was doing bot work, before either bot run. The `--no-save` dry run gave
  two creates, at 52.5% and 55.2% of the include-size limit, with no missing link or
  transcluded page, and its pages and outcomes equal byte for byte those that the decision
  page put to Ben (`.novc/mam-ws-bot-miqra-mevoar-display-runs/20261123-111317-927016-0500/`). The saving run's pages equal the
  dry run's, and it read each new revision back through the API, uncached, and its bytes
  equalled the generated text. A read after the run, without the bot's login, found each page
  with one revision, BDencklaBot's, not minor, with the approved summary and with the SHA-1
  and size of the generated page, and each creation and its entry in the category with the
  bot flag in the recent changes.
- **One-shot:** no. Confirmed 2026-11-23, immediately after the run: a `--no-save` rerun found
  both pages unchanged and exited zero, and the live texts that it read equal the saved pages
  byte for byte (`.novc/mam-ws-bot-miqra-mevoar-display-runs/20261123-115221-542436-0500/`).
- **Edit level:** Whole page text, generated; page-targeted by key.
- **Input:** `MAM-simple/json-vtrad-mam/` and `in/miqra-mevoar-base-headings/`; run artifacts
  `.novc/mam-ws-bot-miqra-mevoar-display-runs/20261123-115110-757048-0500/`; dry run
  `.novc/mam-ws-bot-miqra-mevoar-display-runs/20261123-115012-773854-0500/`; the preconditions'
  reports in `.novc/miqra-mevoar-avi-saves-2026-11-23/preconditions/` and `.novc/miqra-mevoar-avi-saves-2026-11-23/logs/`; the read
  after the run in `.novc/miqra-mevoar-avi-saves-2026-11-23/read-after/run1/`.

### Miqra Mevoar's display page: Genesis' fourth part, 2026-11-23

- **Purpose:** Update the display page of Genesis' fourth part, chapters 37 to 50, which the
  entry of the Torah's 15 parts created as the third part, revision 3104110, and which Dovi
  moved unchanged to the fourth part's title, the move's revision being 3104127. The update
  gives the page's block the name of the main page's new label for it (revision 3104126; the
  latest, 3104162, labels it alike), with the ordinal for fourth in place of the one for
  third, and makes its category line sort it under its own name; it changes no other line.
  Stage 14 of `doc/PLAN-miqra-mevoar.md` (`b27b3e77`) gave the display mode the part and its
  update outcome: a page that exists is updated only if its text, without a block at its top
  and without its category line, equals the generated text without its block and its
  category line.
- **Authorization:** Ben, 2026-11-23, at 11:44 New York time, in the session that took his
  answers to decisions 13 to 17 of the decision page,
  https://claude.ai/artifact/XYchLEVJdwMQh5FM3wDJHN: "I concur with all of your
  recommendations on the decision page". Recommendation 16a was to save the update with the
  summary below, after fresh checks.
- **Mode:** `main_ws_bot.py miqra-mevoar-display`, with `--page gen-4` and the summary "Part 4
  after its move from part 3: the block's name and the category's sort key, as the main page
  names it", in English as decisions ledger entry 9 of the plan makes the default.
- **Saving run:** one page updated, at 11:55 New York time, 28,108 bytes, as revision 3104171,
  whose parent is 3104127: of its 491 lines, line 1, the block's, and line 491, the category
  line, changed. The summary was copied from the plan by script and given to the run without
  passing through a shell.
- **Safety rule:** before the dry run, `py/main_miqra_mevoar.py base-headings --check` found
  every heading of the Torah's 187 base chapters where the records have it, with no revision
  changed; anonymous reads found the 40 pages of the two stages' survey at their surveyed
  revisions but for Genesis' second and third parts, at the revisions of the entry above, and
  the main page still at revision 3104162. No `main_ws_bot.py` process was running on the
  machine, and no other session of the commander's family was doing bot work, before either
  bot run. The `--no-save` dry run gave one update, of lines 1 and 491 alone, comparing
  revision 3104127, at 63.3% of the include-size limit, with no missing link or transcluded
  page, and its page and outcome equal byte for byte those that the decision page put to Ben
  (`.novc/mam-ws-bot-miqra-mevoar-display-runs/20261123-111317-927016-0500/`). The saving run saved with `nocreate`, with the
  compared revision as its base revision, read the new revision back through the API,
  uncached, and its bytes equalled the generated text. A read after the run, without the
  bot's login, found the new revision BDencklaBot's, not minor, with the approved summary,
  its parent the compared revision and its text the generated page's byte for byte, and its
  edit with the bot flag in the recent changes.
- **One-shot:** no. Confirmed 2026-11-23, immediately after the run: a `--no-save` rerun found
  the page unchanged and exited zero (`.novc/mam-ws-bot-miqra-mevoar-display-runs/20261123-115618-122780-0500/`).
- **Edit level:** Whole page text, generated, saved only over a text that differs from it in
  the block and the category line alone; page-targeted by key.
- **Input:** `MAM-simple/json-vtrad-mam/` and `in/miqra-mevoar-base-headings/`; run artifacts
  `.novc/mam-ws-bot-miqra-mevoar-display-runs/20261123-115541-074057-0500/`; dry run
  `.novc/mam-ws-bot-miqra-mevoar-display-runs/20261123-115457-491465-0500/`; the preconditions'
  reports in `.novc/miqra-mevoar-avi-saves-2026-11-23/preconditions/` and `.novc/miqra-mevoar-avi-saves-2026-11-23/logs/`; the read
  after the run in `.novc/miqra-mevoar-avi-saves-2026-11-23/read-after/run2/`.

### Miqra Mevoar's display pages: the block on 20 more pages, 2026-11-23

- **Purpose:** Put the block of title and navigation of the entries above at the top of the
  19 display pages that the bot made without one, Joshua's second part, Judges' three parts,
  the Twelve's twelve pages and Daniel's two parts, and at the top of Avi's page of
  Lamentations, made in 2020, above its opening note; and on Joshua's first part, Avi's
  model, replace Dovi's block with the generator's, whose 18 topics transclude their
  headings, as the other blocks' topics do. Avi asked for the block on every part of Joshua,
  Judges, the Twelve, the Five Megillot and Daniel (decisions ledger entry 22 of
  `doc/PLAN-miqra-mevoar.md`); Stage 15 of the plan gave the display mode those pages, their
  blocks' names and a table of the megillot's pages, to which the bot only adds a block
  (`b27b3e77`). The bot changed no other line of any page. The other four megillot, which
  have no heading, wait on the block without topics.
- **Authorization:** Ben, 2026-11-23, at 11:44 New York time, in the session that took his
  answers to decisions 13 to 17 of the decision page,
  https://claude.ai/artifact/XYchLEVJdwMQh5FM3wDJHN: "I concur with all of your
  recommendations on the decision page". Recommendation 17a was to save the 20 pages with
  the summary below, after fresh checks.
- **Mode:** `main_ws_bot.py miqra-mevoar-display`, with `--page` for each of
  `yehoshua-1`, `yehoshua-2`, `sephershoftim-1` to `sephershoftim-3`, the Twelve's keys
  from `hoshea` to `malakhi`, `daniyel-1`, `daniyel-2` and `lament`, and the summary "Block of
  title and navigation, as Avi asked", in English as decisions ledger entry 9 of the plan
  makes the default.
- **Saving run:** twenty pages updated, from 11:58 to 12:02 New York time, 186,603 bytes in all,
  as revisions 3104173 to 3104192, each over the revision that the run compared: Joshua's first
  part 3104173, over 3103803; Joshua's second part 3104174, over 3101500; Judges' first part
  3104175, over 3103155; Judges' second part 3104176, over 3104129; Judges' third part 3104177,
  over 3103157; Hosea 3104178, over 3101359; Joel 3104179, over 3101360; Amos 3104180, over
  3101361; Obadiah 3104181, over 3101362; Jonah 3104182, over 3101363; Micah 3104183, over
  3103035; Nahum 3104184, over 3103036; Habakkuk 3104185, over 3103037; Zephaniah 3104186, over
  3103041; Haggai 3104187, over 3103038; Zechariah 3104188, over 3103039; Malachi 3104189, over
  3103136; Daniel's first part 3104190, over 3103153; Daniel's second part 3104191, over
  3103154; Lamentations 3104192, over 961348. Each page but Joshua's first part gained the
  block's four lines at its top; on Joshua's first part, line 1, the block's, was replaced. The
  summary was copied from the plan by script and given to the run without passing through a
  shell.
- **Safety rule:** before the dry run, anonymous reads found the 40 pages of the two stages'
  survey at their surveyed revisions but for Genesis' second to fourth parts, at the
  revisions of the entries above, and the main page still at revision 3104162, whose labels
  give the blocks' names. No `main_ws_bot.py` process was running on the machine, and no
  other session of the commander's family was doing bot work, before either bot run. The
  `--no-save` dry run gave twenty updates, each comparing the revision that the survey found,
  at 3.0% to 68.1% of the include-size limit, with no missing link or transcluded page, and
  its pages and outcomes equal byte for byte those that the decision page put to Ben
  (`.novc/mam-ws-bot-miqra-mevoar-display-runs/20261123-111327-523737-0500/`). The saving run saved each update with `nocreate`,
  with the compared revision as its base revision, read each new revision back through the
  API, uncached, and its bytes equalled the generated text. A read after the run, without
  the bot's login, found each new revision BDencklaBot's, not minor, with the approved
  summary, its parent the compared revision and its text the generated page's byte for byte,
  and each edit with the bot flag in the recent changes.
- **Finding:** one of Micah's 12 topics shows the heading as revised on its base chapter
  after the Word file, not the Word file's, since each topic transcludes its heading.
- **One-shot:** no. Confirmed 2026-11-23, immediately after the run: a `--no-save` rerun found
  all twenty pages unchanged and exited zero (`.novc/mam-ws-bot-miqra-mevoar-display-runs/20261123-120424-678076-0500/`).
- **Edit level:** Whole page text, generated, or for Lamentations its live text with the
  block added, saved only over a text that differs from it in the block alone; page-targeted
  by key.
- **Input:** `MAM-simple/json-vtrad-mam/` and `in/miqra-mevoar/`, and Lamentations' live
  text; run artifacts `.novc/mam-ws-bot-miqra-mevoar-display-runs/20261123-115834-510984-0500/`; dry run
  `.novc/mam-ws-bot-miqra-mevoar-display-runs/20261123-115757-275850-0500/`; the preconditions' reports in
  `.novc/miqra-mevoar-avi-saves-2026-11-23/preconditions/`; the read after the run in
  `.novc/miqra-mevoar-avi-saves-2026-11-23/read-after/run3/`.

### Miqra Mevoar's display pages: the block on the four megillot without a heading, 2026-11-23

- **Purpose:** Put a block of title and navigation without topics at the top of Avi's pages of
  Song of Songs, Ruth, Ecclesiastes and Esther, made in 2020, above Esther's opening note: the
  page's name, and its chapters, each linked to its first verse, with no line of topics,
  since these pages have no headings. Decision 14a of `doc/PLAN-miqra-mevoar.md` chose that
  block (decisions ledger entry 23), and `e4a49579` coded it. The bot changed no other line.
- **Authorization:** Ben, 2026-11-23, at 13:07 New York time, in the session that made the
  saves of the entries above, answering decision 18 of the decision page,
  https://claude.ai/artifact/XYchLEVJdwMQh5FM3wDJHN, which asked whether the bot should add
  such a block to the four pages with the summary of the entry above: "yes, go ahead"
  (decisions ledger entry 24).
- **Mode:** `main_ws_bot.py miqra-mevoar-display`, with `--page song --page ruth --page
  qohelet --page esther` and the summary of the entry above, "Block of title and navigation,
  as Avi asked".
- **Saving run:** four pages updated, at 13:09 and 13:10 New York time, 28,329 bytes in all,
  as revisions 3104206 to 3104209, each over the revision that the run compared: Song of
  Songs 3104206, over 957437; Ruth 3104207, over 957455; Ecclesiastes 3104208, over 961349;
  and Esther 3104209, over 961350. Each gained the block's four lines at its top. The summary
  was copied from the plan by script and given to the run without passing through a shell.
- **Safety rule:** before the dry run, anonymous reads found the 40 pages of the two stages'
  survey at their surveyed revisions or at the revisions of the entries above, and the main
  page still at revision 3104162, whose labels give the blocks' names. No `main_ws_bot.py`
  process was running on the machine, and no other session of the commander's family was
  doing bot work, before either bot run. The `--no-save` dry run gave four updates, each
  comparing the revision that the survey found, at 13% to 30% of the include-size limit, with
  no missing link or transcluded page, and its pages and outcomes equal byte for byte those
  that the decision page put to Ben (`.novc/mam-ws-bot-miqra-mevoar-display-runs/20261123-122555-033260-0500/`). The saving run
  saved each update with `nocreate`, with the compared revision as its base revision, read
  each new revision back through the API, uncached, and its bytes equalled the generated
  text. A read after the run, without the bot's login, found each new revision BDencklaBot's,
  not minor, with the approved summary, its parent the compared revision and its text the
  generated page's byte for byte, and each edit with the bot flag in the recent changes.
- **One-shot:** no. Confirmed 2026-11-23, immediately after the run: a `--no-save` rerun found
  all four pages unchanged and exited zero, and the live texts that it read equal the saved
  pages byte for byte (`.novc/mam-ws-bot-miqra-mevoar-display-runs/20261123-131041-160450-0500/`).
- **Edit level:** Each page's live text with the block added, saved only over a text that
  differs from it in the block alone; page-targeted by key.
- **Input:** each page's live text, from whose verses `display_page.block_only_page_text`
  builds the block; run artifacts `.novc/mam-ws-bot-miqra-mevoar-display-runs/20261123-130925-454293-0500/`; dry run
  `.novc/mam-ws-bot-miqra-mevoar-display-runs/20261123-130858-113407-0500/`; the preconditions'
  reports in `.novc/miqra-mevoar-avi-saves-2026-11-23/preconditions/`; the read after the run in
  `.novc/miqra-mevoar-avi-saves-2026-11-23/read-after/run4/`.

### Miqra Mevoar's base chapters: Isaiah 40 to 66, 27 chapters, 2026-11-25

- **Purpose:** Create the base chapters of Rabbi David Kokhav's Miqra Mevoar for Isaiah's fifth
  part, chapters 40 to 66, which Avi asked for on 2026-11-25, for Rabbi Kokhav, while chapters 1
  to 39 are unfinished: 27 pages. Their text has been tracked since `b523af61`, in Stage 16 of
  `doc/PLAN-miqra-mevoar.md`, when the converter learned to read a Word file of several tables
  and a book whose tracked text begins at a declared chapter. The file's two pictures, beside
  the number of 41:15 and in the paraphrase cell of 58:5, hold no text and are not on the pages.
- **Authorization:** Ben, 2026-11-25, at 09:16 New York time, in the session that executed
  Stage 16, answering decision 4 of the stage's decision page,
  https://claude.ai/artifact/V7yeTrJ1ZNd7Qu9JumfGrm, which asked whether to make saving run A
  now, the 27 base chapters, and saving run B, the display page, once its dry run checks out:
  "Yes, go ahead, and do both, as you recommend." (the plan's decisions ledger, entry 27).
  Recommendation (a) was to create the 27 base chapters with the summary that Avi gave for new
  chapters.
- **Mode:** `main_ws_bot.py miqra-mevoar`, as in Stage 8, over `yeshayahu`.
- **Saving run:** 27 pages created, from 09:17 to 09:22 New York time, 164,961 bytes in all,
  with the summary פרק חדש במקרא מבואר: Isaiah 40–66 as revisions 3104473 to 3104499,
  consecutive, page ids 1757543 to 1757569. The summary was copied from the plan by script and
  given to the run without passing through a shell.
- **Safety rule:** before the dry run, and again before the save, the fetch directory's Word file
  had the SHA-256 that `in/miqra-mevoar/yeshayahu.json` records as its source; the main page was
  at revision 3104257, and the base-chapter index at revision 3101312, with its links to the 27
  base chapters red, so that none of the pages existed; and no `main_ws_bot.py` process was
  running on the machine. The `--no-save` dry run gave 27 creates, chapters 40 to 66 in order,
  and no refusal, and its pages equal byte for byte those that `pages --out` wrote; the saving
  run's pages equal the dry run's. The saving run read each new revision back through the API,
  uncached, and its bytes equalled the generated text. The read after the run, anonymous, went
  to each page's `/wiki/` address, 5 seconds apart, and not to the API: Wikisource's robots.txt
  disallows `/w/` and `/api/`, and since `286dcfd7` and `995e71ab` the user-level instructions
  require an agent's own requests to obey it. It found each page's current revision and page
  id the run's. It could not check the bot flag in the recent changes, since robots.txt also
  disallows `/wiki/Special:` pages.
- **One-shot:** no. Confirmed 2026-11-25, immediately after the run: a `--no-save` rerun found all
  27 pages unchanged and exited zero
  (`.novc/mam-ws-bot-miqra-mevoar-runs/20261125-092551-221021-0500/`).
- **Edit level:** Whole page text, generated; page-targeted by book and chapter.
- **JSON file:** `in/miqra-mevoar/yeshayahu.json`; run artifacts
  `.novc/mam-ws-bot-miqra-mevoar-runs/20261125-091740-252276-0500/`, dry run
  `.novc/mam-ws-bot-miqra-mevoar-runs/20261125-085705-182055-0500/`; the preconditions' reports
  in `.novc/miqra-mevoar-isaiah-2026-11-25/exec/preconditions/`; the read after the run in
  `.novc/miqra-mevoar-isaiah-2026-11-25/exec/read-after/runA.txt`.

### Miqra Mevoar's display page: Isaiah's fifth part, 2026-11-25

- **Purpose:** Create the display page of Isaiah's fifth part, chapters 40 to 66, which the main
  page of Miqra Mevoar links from its section of the Prophets (revision 3104257), in the form of
  the display pages above, with the block of title and navigation at its top: the part's name,
  as the link's label gives it without its chapter range, its 33 topics and its 27 chapters.
  The display mode's table took the page in `b523af61`, in Stage 16 of
  `doc/PLAN-miqra-mevoar.md`. Its base chapters exist (the entry above).
- **Authorization:** Ben, 2026-11-25, at 09:16 New York time, in the session that executed
  Stage 16, answering decision 4 of the stage's decision page,
  https://claude.ai/artifact/V7yeTrJ1ZNd7Qu9JumfGrm, as the entry above quotes him: "Yes, go
  ahead, and do both, as you recommend." (the plan's decisions ledger, entry 27).
  Recommendation (a) was to create the page with Stage 10's summary, without asking again, if
  its dry run showed the stage's counts, 525 verses, 33 headings and 103 break lines, no red
  link and an include size under 90% of the limit, and otherwise to stop and ask.
- **Mode:** `main_ws_bot.py miqra-mevoar-display`, as in Stage 10, with `--page yeshayahu-5`.
- **Saving run:** one page created, at 09:27 New York time, 36,398 bytes, with the summary
  דף תצוגה חדש במקרא מבואר, "a new display page in Miqra Mevoar", as revision 3104504, page id
  1757570. The summary was copied from the plan by script and given to the run without passing
  through a shell.
- **Safety rule:** before the dry run, and again before the save, the fetch directory's Word file
  still had the SHA-256 that `in/miqra-mevoar/yeshayahu.json` records; the main page was still
  at revision 3104257, whose link and label give the page's title and its block's name, with
  that link red; and the base-chapter index, still at revision 3101312, linked all 27 base
  chapters in blue. No `main_ws_bot.py` process was running on the machine before either bot
  run. The `--no-save` dry run gave one create with the stage's counts, 525 verse lines, 34
  petuhot, 69 setumot, 33 headings and 103 break lines, with no missing link or transcluded
  page, at 49.0% of the include-size limit, and its page equals byte for byte the one generated
  after the code change. The saving run's page equals the dry run's, and it read the new
  revision back through the API, uncached, and its bytes equalled the generated text. The read
  after the run, anonymous, went to the page's `/wiki/` address, for the reason that the entry
  above gives, and found revision 3104504 current, with the run's page id; a read at 09:28 New
  York time found the main page, still at revision 3104257, linking the page in blue. It could
  not check the bot flag in the recent changes.
- **One-shot:** no. Confirmed 2026-11-25, immediately after the run: a `--no-save` rerun found the
  page unchanged, with no missing link or transcluded page and at the same include size, and
  exited zero, and the live text that it read equals the saved page byte for byte
  (`.novc/mam-ws-bot-miqra-mevoar-display-runs/20261125-092735-325831-0500/`).
- **Edit level:** Whole page text, generated; page-targeted by key.
- **Input:** `MAM-simple/json-vtrad-mam/` and `in/miqra-mevoar/`; run artifacts
  `.novc/mam-ws-bot-miqra-mevoar-display-runs/20261125-092705-224906-0500/`; dry run
  `.novc/mam-ws-bot-miqra-mevoar-display-runs/20261125-092633-102413-0500/`; the preconditions'
  reports in `.novc/miqra-mevoar-isaiah-2026-11-25/exec/preconditions/`; the read after the run
  in `.novc/miqra-mevoar-isaiah-2026-11-25/exec/read-after/runB.txt`.

### The Aleppo Codex index's verse numbers, and chapter 2's 1 Samuel 24 row, after Avi's reply, 2026-12-10 — current

- **Purpose:** Correct the two errors that Ben's email to Avi, "Jeremiah 31:34 is numbered 31:35
  in the Aleppo Codex index", found in the Introduction. In the Aleppo Codex index, the entry for
  page 148r began its range at Jeremiah 31:35, the number that BHS, and J. David Stark's index
  from which the index takes its numbers, give the verse that MAM numbers 31:34. That entry now
  gives MAM's number, and it and the entries for pages 51r and 51v, which meet partway through
  the verse that MAM numbers 1 Samuel 24:19 and BHS 24:20 and already gave MAM's number, each gain
  a footnote that gives the other editions' range and links the table of chapter 2's section on
  differences in chapter division and verse numbering. No other entry of the index begins or
  ends at a verse whose number differs in BHS, by the places that `py/py_misc/vtrad_data.py`
  maps. In that table's 1 Samuel 24 row, the last column, the editions that number as MAM does,
  listed four editions that the fourth column, the other editions, also lists: Leeser,
  Bamberger–Hildesheimer–Lehmann, BHS, and the WLC and UXLC transcriptions. All four begin
  chapter 24 with the verse that MAM numbers 23:29: Leeser–Jaquett's printings of 1849 and 1878
  and Bamberger–Hildesheimer–Lehmann's of 1870, by their scans on archive.org; WLC and UXLC by
  `in/wlc422/` and `in/UXLC-39/`; and BHS by section 4.1 of WLC's manual,
  `in/wlc422/michigan.man`, which says that WLC records BHS's verse numbers. So the run removes
  them from the last column, and the stray comma between Leeser's name and his footnote in the
  fourth column. No other row of the table names an edition in both columns.
- **Authorization:** Avi's reply, as Ben gave it on 2026-12-10: "Thanks for finding these :-)
  Please feel free to make the corrections. If there's an unobtrusive way to note both, that's
  fine." Ben's answers to the three decisions of the plan that sessions 185 and 189 wrote, in
  session 189 on 2026-12-10: "1a:  treat the row as covered and correct both columns."; "2b: (I
  think I already "accidentally" answered this before even noticing that it was an open
  decision.", having framed that choice as "always use MAM vtrad c:v values for the index but put
  a footnote where that c:v value would be different in BSH"; and "3a BDencklaBot". Shown the dry
  runs' changed lines and the two summaries below, he answered, in session 192 the same day, "D1
  and D2: yes, save both as shown". Ben sends Avi the reply himself.
- **Mapping:** in the index, line 359 of revision 3101811, the entry for page 148r: its link's
  text, a parameter of the link template, from 31:35 to 31:34, one letter; and lines 137, 138
  and 359, the entries for pages 51r, 51v and 148r: after each link, a footnote in the page's own
  footnote template, which the page's list of notes collects. Each footnote gives the range in
  the other editions' numbers, in the words of the table's third column's heading, and links the
  table. In chapter 2, lines 1171 and 1172 of revision 3105712, the row's fourth and last columns.
  The link's archive.org page comes from the template's page and side parameters, which no edit
  touches.
- **Safety rule:** each `old` is a whole line of the base revision with its newline, which a
  script copied from the mirror, and occurs once. The generated pages are those revisions with
  three and two lines changed; undoing the edits restores each revision byte for byte. A refresh
  of the mirror at 12:48 New York time found all thirteen pages unchanged, and the `--no-save` dry
  runs at 12:51 produced the generated pages byte for byte. Just before the first save, at 13:13,
  a second refresh found no page changed; the first save's refresh then found chapter 2 unchanged
  just before its save. No `main_ws_bot.py` process was running on the machine before any of the
  four bot runs.
- **Saving runs:** the index, 3101811 → 3106384, at 13:13:55 New York time, 107,092 → 107,841
  bytes, with the summary "Number the verse that begins page 148r as MAM does, 31:34, and give
  the other editions' numbers in a footnote there and at pages 51r and 51v, as Dovi agreed"; and
  chapter 2, 3105712 → 3106385, at 13:14:23, 420,877 → 420,826 bytes, with the summary "1 Samuel
  24 row: remove from the last column the four editions that the fourth column also lists, since
  they begin chapter 24 one verse earlier, and a stray comma, as Dovi agreed". Ben approved both
  summaries with the runs. Pywikibot saved each as BDencklaBot, with its defaults of a minor edit
  and the bot flag, and with the base revision's timestamp, so that an edit made since would have
  made MediaWiki detect a conflict.
- **Read after the run:** each refreshed page equals its generated page byte for byte, and the
  two new revisions are consecutive on the wiki. The pages' `/wiki/` addresses, read after
  Wikisource's robots.txt, showed each run's revision current; the entry for page 148r still
  linking archive.org's page n294, and those for pages 51r and 51v pages n100 and n101; each of
  the three footnotes giving the other editions' range and linking chapter 2's table, whose
  section exists; and the row's new last column. The read could not check the revisions'
  author, summary or flags: only the API, the history and the Special: pages show them, and
  robots.txt disallows all three to an agent's own requests.
- **Post-run download:** each saving run's refresh rewrote all thirteen mirrored pages with the
  manifest. The first changed only the index, and the second only chapter 2, each now equal to
  its generated page; the manifest records their new revisions, timestamps and sizes. Both
  printed "Drift list: no mapped Hebrew section changed in this refresh.", as did the two
  refreshes before them.
- **Left as they are:** chapter 4's paragraph on the lost leaves of Jeremiah, which the index
  includes and which already gives 31:34; and the frozen records that still give 31:35,
  `doc/intro-doc-audit/claims.json` (`index-aleppo:L359`) and line 355 of
  `aleppo/aleppo-wiki/Wikisource-manual-final.txt`. MAM-basics' own corrected Aleppo index already
  gives both numbers, and nothing compares it with the page.
- **One-shot:** yes. No `old` occurs in the saved pages, so a `--no-save` re-run would raise at
  its first edit; none was run.
- **Edit level:** Raw page text string replacement, page-targeted.
- **JSON files:** `in/mam-ws-bot-edits/intro-aleppo-index-mam-verse-numbers.json`, 3 edits, and
  `in/mam-ws-bot-edits/intro-1-samuel-24-row-editions.json`, 2 edits, each `comment` naming its
  line of the base revision and what changes on it; run artifacts
  `.novc/mam-ws-bot-intro-runs/20261210-131346-746403-0500/` and
  `.novc/mam-ws-bot-intro-runs/20261210-131413-835322-0500/`, dry runs
  `.novc/mam-ws-bot-intro-runs/20261210-125106-387785-0500/` and
  `.novc/mam-ws-bot-intro-runs/20261210-125112-402616-0500/`.

## 2026-12-14 — Use ordinary ketiv/qere at Jeremiah 51:9, Ezekiel 27:6 and Psalms 18:51

- **Decision:** Ben approved option 1A for [MAM-basics issue 382](https://github.com/bdenckla/MAM-basics/issues/382). The ordinary ketiv-first template keeps the unpointed ketiv and pointed qere in its existing positional fields. The two named fields record the pointed ketiv and the qere source.
- **Template:** [Revision 3108299](https://he.wikisource.org/w/index.php?title=%D7%AA%D7%91%D7%A0%D7%99%D7%AA%3A%D7%9B%D7%95%22%D7%A7&diff=3108299&oldid=418657) declared the optional fields in TemplateData. The bot verified the saved source byte for byte. The transcluded wikitext is identical to the base.
- **Chapter edits:** [Jeremiah 51:9](https://he.wikisource.org/w/index.php?title=%D7%99%D7%A8%D7%9E%D7%99%D7%94%D7%95_%D7%A0%D7%90%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3108304&oldid=3007125), [Ezekiel 27:6](https://he.wikisource.org/w/index.php?title=%D7%99%D7%97%D7%96%D7%A7%D7%90%D7%9C_%D7%9B%D7%96%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3108306&oldid=3007130), [Psalms 18:51](https://he.wikisource.org/w/index.php?title=%D7%AA%D7%94%D7%9C%D7%99%D7%9D_%D7%99%D7%97%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3108307&oldid=3007144). Each edit moved the three exact forms and the existing source label into their new fields. Ezekiel 27:6 still has the sof pasuq outside the template.
- **Verification:** The two dry runs found the intended template and the three intended chapters. The chapter run produced the same edited texts as its dry run. The automatic download confirmed the three new chapter revisions and regenerated their parser-stage and MAM-parsed plus files. All 36 special pages were fetched and their tracked mirror had no diff.
- **JSON files:** [Template edit](../../in/mam-ws-bot-edits/issue-382-ketiv-first-template.json), [chapter edits](../../in/mam-ws-bot-edits/issue-382-ordinary-ketiv-qere.json) and [chapter selector](../../in/mam-ws-bot-edits/issue-382-chapter-selector.json).

## 2026-12-23 — Chapter 4 of the introduction: issue 407's basic corrections

- **Purpose:** Make the corrections of three sections of
  [MAM-basics issue 407](https://github.com/bdenckla/MAM-basics/issues/407), which the English
  translation of Chapter 4 turned up: "Six mistakes" (6), "Links that miss their verse" (14) and
  "Typing slips" (13).
- **Authorization:** Avi's comment on the issue, 2026-12-23: "All of the basic corrections look correct
  to me, with the exception of "Signs and list items" which require decisions. Could the basic
  corrections be implemented automatically?" Ben, the same day, asked for a session to "implement the
  basic corrections but leave "Signs and list items" alone", and named the three sections as what he
  took Avi to mean.
- **Mapping:** 33 edits of revision 3109984, one for each correction, and each `comment` names its line.
  1. **The mistakes.** Three verse numbers: Nehemiah 9:14 for 9:5 and Daniel 12:2 for 12:12, each in its
     label and its link, and, in the footnote to Daniel 3:5, 3:7 for 3:6. One item removed from the list
     of Ecclesiastes, since its word is in Lamentations 4:16, where the same item stands. In the list of
     doubts, the asterisk of Daniel 7:9 moved to the second spelling, which MAM has, and the second form
     at Daniel 7:15 given the munaḥ that the word has in its verse, instead of merkha.
  2. **The links.** Fourteen addresses, each now naming its label's chapter and verse. No label changed.
  3. **The slips.** Thirteen Hebrew words or phrases, in the issue's suggested wording.
- **Checked first:** the issue's description had not changed since Ben wrote. In MAM's text, the verse
  that each corrected number or address names has the word that its item quotes, and the verses that the
  wrong numbers named do not have it.
- **Safety rule:** a script cut each `old` from the refreshed mirror, and each occurs once. The `--no-save`
  dry run, at 09:15 New York time, produced byte for byte the page that a separate script had computed,
  and every changed line was read against the issue. No other `main_ws_bot.py` process was running on the
  machine before either run.
- **Saving run:** [3109984 → 3110034](https://he.wikisource.org/w/index.php?title=%D7%95%D7%99%D7%A7%D7%99%D7%98%D7%A7%D7%A1%D7%98%3A%D7%9E%D7%91%D7%95%D7%90%20%D7%9C%D7%9E%D7%A7%D7%A8%D7%90%20%D7%A2%D7%9C%20%D7%A4%D7%99%20%D7%94%D7%9E%D7%A1%D7%95%D7%A8%D7%94%2F%D7%A4%D7%A8%D7%A7%20%D7%93&diff=3110034&oldid=3109984),
  at 09:20:24 New York time, 101,598 → 101,383 bytes, with the summary "Correct six mistakes, 14 link
  addresses and 13 typing slips, listed in https://github.com/bdenckla/MAM-basics/issues/407, as Dovi
  agreed".
- **Post-run download:** all thirteen mirrored pages were rewritten, and only Chapter 4 changed. It equals
  the dry run's page byte for byte. The run printed "Drift list: no mapped Hebrew section changed in this
  refresh." A refresh at 09:11, before the edits were cut, had brought in Avi's own edits of the contents
  page and of Chapters 1 to 4, which have a commit of their own.
- **The English edition:** eleven sections of Chapter 4 were brought up to date with this run and with
  Avi's edits, so the English no longer has a note on any of the six mistakes.
- **Left as they are:** every item of the issue's "Signs and list items", which wait for Avi. In his edit
  of 10:29 UTC that day he had himself given the items on Daniel 1:13, 1:15 and 1:16 their remark.
- **One-shot:** yes. A `--no-save` re-run would raise at its first edit; none was run.
- **Edit level:** Raw page text string replacement, page-targeted.
- **JSON file:** `in/mam-ws-bot-edits/intro-ch4-basic-corrections.json`; run artifacts
  `.novc/mam-ws-bot-intro-runs/20261223-092013-746104-0500/`, dry run
  `.novc/mam-ws-bot-intro-runs/20261223-091514-525104-0500/`.

## 2026-12-24 — Two typing slips in doc-notes: Deuteronomy 14:21 and Lamentations 4:16

- **Purpose:** Correct one character in the second clause of each of two notes.
  1. **Deuteronomy 14:21.** The clause quotes the printed tradition and Koren, which have a maqaf after
     לא. In that quotation the lamed of לא had two ḥolam points in a row, and the edit deletes the second.
     [MAM-basics issue 217](https://github.com/bdenckla/MAM-basics/issues/217) traces the slip to revision
     655688, of 2015-10-19. MAM's text of the verse does not have it.
  2. **Lamentations 4:16.** The clause begins with the sigla of two ketivs, Sassoon 1053's and Cambridge
     Add. 1753's. The first was ש1=כתיב, and the edit gives it a hyphen for the equals sign, as the
     second, ק-מ-כתיב, has.
- **Checked first:** issue 217 wanted a look at Koren before the first edit. A scan of Koren's printed page
  295 has one ḥolam point on the lamed of לא, a maqaf after לא, and the meteg under the tav of the next
  atom, as the corrected clause has.
- **Authorization:** issue 217 had advised against using the bot, since the pages are Avi's edition. On
  2026-12-24 Ben had that advice before him on a decision page, with the Koren crop, both edits, both
  summaries, and the options of asking Avi first and of leaving both slips. He chose both edits now, and a
  comment on issue 217 after them: "1A 2A". A Claude Code session wrote the files and ran them that evening.
- **Saving runs:** Deuteronomy 14, revision [2987753 → 3110650](https://he.wikisource.org/w/index.php?title=%D7%93%D7%91%D7%A8%D7%99%D7%9D%20%D7%99%D7%93%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3110650&oldid=2987753), and Lamentations 4,
  revision [3101000 → 3110651](https://he.wikisource.org/w/index.php?title=%D7%90%D7%99%D7%9B%D7%94%20%D7%93%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3110651&oldid=3101000), at 22:29 New York time.
- **Safety rule:** a script cut each `old` from the mirror, and each occurs exactly once in its chapter. Each
  `--no-save` dry run listed exactly its own chapter, and its page equalled the mirror with the replacement
  applied, code point for code point, differing from it on the verse's line by the one character. Each saving
  run's page equals its dry run's. The two live pages, downloaded into a scratch copy of the repository
  after the saves, equal the saving runs' pages.
- **No post-run download:** both runs had `--no-post-download`, since a refresh was not part of the task. So
  `in/mam-ws/` and what is made from it keep both slips until the next refresh. Both entries
  of `in/doc-notes-en/` fall behind then: the English of Deuteronomy 14:21 copies the doubled point, and
  the English of Lamentations 4:16 already has the hyphen, as a marked correction that can then go.
- **Near-Aleppo:** the record of Deuteronomy 14:21 in `in/near-aleppo/doc-note-review.json` quotes the
  clause in three places, for that refresh to carry along.
- **Left as they are:** `doc/intro-doc-audit/notes.json`, a record pinned to its source commit, which quotes
  the clause of Deuteronomy 14:21 with both points; and issue 217's other question, the note on Proverbs
  2:11, which is Avi's to decide.
- **One-shot:** confirmed 2026-12-24, immediately after the saves: a `--no-save` re-run of each raised
  "Expected 1 occurrence".
- **Edit level:** Raw page text string replacement, chapter-targeted.
- **JSON files:** `in/mam-ws-bot-edits/note-deuteronomy-14-21-doubled-xolam.json` and
  `in/mam-ws-bot-edits/note-lamentations-4-16-siglum-hyphen.json`, each with its `.chapters.json` selector;
  run artifacts `.novc/mam-ws-bot-real-runs/20261224-222929-666074-0500/` and
  `.novc/mam-ws-bot-real-runs/20261224-222942-849272-0500/`, dry runs
  `.novc/mam-ws-bot-real-runs/20261224-222859-711961-0500/` and
  `.novc/mam-ws-bot-real-runs/20261224-222903-727830-0500/`, and the one-shot re-runs
  `.novc/mam-ws-bot-real-runs/20261224-223028-527518-0500/` and
  `.novc/mam-ws-bot-real-runs/20261224-223031-880642-0500/`.

## 2026-12-25 — Two corrections in doc-notes: 2 Kings 17:13 and 2 Chronicles 35:9

- **Purpose:** Correct one detail in each of two doc-notes.
  1. **2 Kings 17:13.** The first doc-part quotes MAM's word, שֻׁ֜֠בוּ, and names its two accents, a geresh and
     a telisha gedolah. The quotation had a geresh muqdam and a telisha qetannah, שֻׁ֝֩בוּ, and the edit gives it
     the two accents that the doc-part names.
  2. **2 Chronicles 35:9.** The doc-note quotes a note of Breuer's and cites it as note 6 on page [28] at the
     end of the Jerusalem Crown. The note is on page [23], and the edit corrects the page number.
- **Checked first:** in a scan of the Jerusalem Crown, page [23] has the list's line on 2 Chronicles 35:9 and
  its note 6, the one quoted. Page [28] has a table of haftarot.
- **Authorization:** on 2026-12-25 Ben had both edits and both summaries before him on a decision page, with
  the scans and the options of leaving each edit to Avi and of leaving the Hebrew as it is. He answered
  "55-1A, 55-3A". A Claude Code session wrote the files and ran them that evening. He had not yet decided
  55-2, a third edit on that page: whether to delete בכתר, "in the Aleppo Codex", from the same doc-part of
  2 Kings 17:13.
- **Saving runs:** 2 Kings 17, revision [3079725 → 3110717](https://he.wikisource.org/w/index.php?title=%D7%9E%D7%9C%D7%9B%D7%99%D7%9D%20%D7%91%20%D7%99%D7%96%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3110717&oldid=3079725), and 2 Chronicles 35,
  revision [3101784 → 3110718](https://he.wikisource.org/w/index.php?title=%D7%93%D7%91%D7%A8%D7%99%20%D7%94%D7%99%D7%9E%D7%99%D7%9D%20%D7%91%20%D7%9C%D7%94%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3110718&oldid=3101784), at 20:17 New York time.
- **Safety rule:** a script cut each `old` from the mirror, and each occurs exactly once in its chapter. Each
  `--no-save` dry run listed exactly its own chapter, and its page equalled the mirror with the replacement
  applied, code point for code point. It differed from the mirror in one line, by the two accents in
  2 Kings 17 and by one digit in 2 Chronicles 35. Each saving run's page equals its dry run's. The two live
  pages, downloaded into a scratch copy of the repository after the saves, equal the saving runs' pages.
- **No post-run download:** both runs had `--no-post-download`, since a refresh was not part of the task. So
  `in/mam-ws/` and what is made from it keep both slips until the next refresh. The English of both doc-notes
  already has the corrections, each with a hover that says what the Hebrew had. Both entries fall behind at
  that refresh, and these two hovers can then go.
- **Near-Aleppo:** nothing in `in/near-aleppo/` quotes either slip.
- **Left as it is:** `doc/intro-doc-audit/notes.json`, a record pinned to its source commit, which quotes the
  word of 2 Kings 17:13 with the old accents.
- **One-shot:** confirmed 2026-12-25, immediately after the saves: a `--no-save` re-run of each raised
  "Expected 1 occurrence".
- **Edit level:** Raw page text string replacement, chapter-targeted.
- **JSON files:** `in/mam-ws-bot-edits/note-2-kings-17-13-quoted-accents.json` and
  `in/mam-ws-bot-edits/note-2-chronicles-35-9-breuer-page.json`, each with its `.chapters.json` selector;
  in the clone `GitRepos/MAM-basics`, run artifacts
  `.novc/mam-ws-bot-real-runs/20261225-201741-766070-0500/` and
  `.novc/mam-ws-bot-real-runs/20261225-201755-318527-0500/`, and dry runs
  `.novc/mam-ws-bot-real-runs/20261225-201721-814149-0500/` and
  `.novc/mam-ws-bot-real-runs/20261225-201725-970760-0500/`. The one-shot re-runs raised before they
  wrote any.

## 2026-12-26 — A word deleted from the doc-note on 2 Kings 17:13

- **Purpose:** Delete בכתר, "in the Aleppo Codex", from the first doc-part. The doc-part had the geresh and
  the telisha gedolah at the beginning of the word בכתר כשיטת הכתר, "in the Aleppo Codex, in keeping with
  the method of the Aleppo Codex". That codex has lost this verse: it breaks off in 2 Kings 14:21 and
  resumes in 18:13. The edit keeps the method, as the introduction's line on this word does, in Chapter 4.
- **Checked first:** Chapter 2 of the introduction explains the method, from the two words with this pair of
  accents that survive in the codex, at Ezekiel 48:10 and Zephaniah 2:15. The introduction describes five
  such words, and has בכתר only at those two. The three words בכתר כשיטת הכתר stand together in no other
  doc-note.
- **Authorization:** on 2026-12-25 Ben had the edit and its summary before him on a decision page, and was
  undecided, "partially because you provide no English translation of the doc-note for me". He suggested
  that the three words together might mean what one would expect in the codex, by its method. The page then
  gave him the whole doc-note in Hebrew and English and what the introduction says of the method, with the
  options of asking Avi, of leaving the Hebrew as it is and of expanding it. On 2026-12-26 he answered
  "55-2A". A Claude Code session wrote the files and ran them that day.
- **Saving run:** 2 Kings 17, revision [3110717 → 3110726](https://he.wikisource.org/w/index.php?title=%D7%9E%D7%9C%D7%9B%D7%99%D7%9D%20%D7%91%20%D7%99%D7%96%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3110726&oldid=3110717), at 11:41 New York time.
- **Safety rule:** the replaced phrase occurs exactly once in the chapter. The `--no-save` dry run listed
  only this chapter, and its page equalled the mirror with the edit of 2026-12-25 and this one applied, code
  point for code point. This edit changes one line, by the one word. The saving run's page equals the dry
  run's. The live page, downloaded into a scratch copy of the repository after the save, equals the saving
  run's.
- **No post-run download:** the run had `--no-post-download`, since a refresh was not part of the task. So
  `in/mam-ws/` and what is made from it keep the word until the next refresh. The English of the doc-note
  already leaves it out, with a hover that says so. The entry falls behind at that refresh, and the hover
  can then go.
- **Near-Aleppo:** nothing in `in/near-aleppo/` quotes the phrase.
- **Left as it is:** `doc/intro-doc-audit/notes.json`, a record pinned to its source commit, which quotes
  the phrase.
- **One-shot:** confirmed 2026-12-26, immediately after the save: a `--no-save` re-run raised "Expected 1
  occurrence".
- **Edit level:** Raw page text string replacement, chapter-targeted.
- **JSON files:** `in/mam-ws-bot-edits/note-2-kings-17-13-lost-in-aleppo.json` and its selector,
  `note-2-kings-17-13-lost-in-aleppo.chapters.json`; in the clone `GitRepos2/MAM-basics`, run artifacts
  `.novc/mam-ws-bot-real-runs/20261226-114136-381601-0500/`, and dry run
  `.novc/mam-ws-bot-real-runs/20261226-114123-494086-0500/`. The one-shot re-run raised before it wrote
  any.

## 2026-12-26 — Chapter 4 of the introduction: three words, as in their doc-notes

- **Purpose:** Correct what the chapter says of the Leningrad Codex at three verses where MAM's doc-note on
  the word says otherwise. The check of Avi's work on
  [MAM-basics issue 407](https://github.com/bdenckla/MAM-basics/issues/407) turned them up.
  1. **Ecclesiastes 9:11**, in the list of unusual letters. The full spelling is the codex's, so its siglum
     moves to the first of the two spellings, and the slash that the other items have goes between them. The
     chapter's list of doubts already had both. The siglum stood at the second spelling because issue 407
     itself had asked for that, wrongly.
  2. **Daniel 5:7**, in the list of unusual letters and in the list of doubts. The codex's ketiv has no yod
     after the nun, and the edits delete it from both.
  3. **Nehemiah 6:19**, in the section on the book of Ezra. The remark now asks about a ḥataf pataḥ, the
     vowel of the word that it quotes, and not about a pataḥ.
- **Mapping:** four edits of revision 3110679, and each `comment` names its line.
- **Checked first:** in its photographs the codex has the full spelling at Ecclesiastes 9:11 (page F428B)
  and no yod at Daniel 5:7 (page F442A), and Breuer's lists and Dotan's BHL agree. At Nehemiah 6:19 Breuer
  gives the codex a ḥataf pataḥ, and Dotan's BHLA gives it one with a question mark. The photograph (page
  F457B) shows the two dots of a shewa and no clear stroke, so the item keeps both of its question marks.
- **Authorization:** on 2026-12-26 Ben had the four lines, the summary and this evidence before him on a
  decision page, with the options of asking Avi for the corrections and of naming only some of the verses.
  The page recommended all three verses, and he answered "follow all your recommendations in the decision
  document". A Claude Code session wrote the file and ran it that day.
- **Safety rule:** a script cut each `old` from the mirror, and each occurs once. The `--no-save` dry run, at
  12:58 New York time, produced byte for byte the page that the same script had computed from the mirror,
  with four changed lines, and each was read. No other `main_ws_bot.py` process was running on the machine.
- **Saving run:** [3110679 → 3110734](https://he.wikisource.org/w/index.php?title=%D7%95%D7%99%D7%A7%D7%99%D7%98%D7%A7%D7%A1%D7%98%3A%D7%9E%D7%91%D7%95%D7%90%20%D7%9C%D7%9E%D7%A7%D7%A8%D7%90%20%D7%A2%D7%9C%20%D7%A4%D7%99%20%D7%94%D7%9E%D7%A1%D7%95%D7%A8%D7%94%2F%D7%A4%D7%A8%D7%A7%20%D7%93&diff=3110734&oldid=3110679),
  at 12:59:00 New York time, 102,977 → 102,982 bytes, with the summary "Correct the spelling given for ל at
  Ecclesiastes 9:11, its ketiv at Daniel 5:7 in two lists, and the vowel named at Nehemiah 6:19, to agree
  with the documentation notes on the three words; see https://github.com/bdenckla/MAM-basics/issues/407".
- **Post-run download:** all thirteen mirrored pages were rewritten, and only Chapter 4 changed. It equals
  the dry run's page byte for byte. The run printed "Drift list: no mapped Hebrew section changed in this
  refresh."
- **The English edition:** it already had the four corrections, each with a hover that said what the Hebrew
  had. The hovers are gone, and three sections of Chapter 4 now follow the new revision.
- **The audit of the introduction against the doc-notes:** its ledger, `doc/intro-doc-audit/`, takes the
  three verses in a commit of its own.
- **One-shot:** yes. A `--no-save` re-run would raise at its first edit; none was run.
- **Edit level:** Raw page text string replacement, page-targeted.
- **JSON file:** `in/mam-ws-bot-edits/intro-ch4-agree-with-doc-notes.json`; in the clone
  `GitRepos/MAM-basics`, run artifacts `.novc/mam-ws-bot-intro-runs/20261226-125850-287597-0500/`, and dry
  run `.novc/mam-ws-bot-intro-runs/20261226-125825-443493-0500/`.

## 2026-12-27 — Seven corrections in doc-notes: versions of WLC, two accents and a spelling

- **Purpose:** Correct one detail in each of seven doc-notes.
  1. **Genesis 40:1 and 46:19, Numbers 15:38 and 32:20.** The second doc-part of each says that WLC has the
     word with a gaʿya from version 4.12. WLC has the gaʿya from version 4.14, and the edits change 4.12 to
     4.14.
  2. **Zephaniah 3:10.** The third doc-part cites WLC's note in version 4.14. The note came with 4.16, and
     the edit says so.
  3. **2 Kings 20:11.** The first doc-part names the two accents of MAM's words, וַיִּקְרָ֛א יְשַׁעְיָ֥הוּ, as a
     merkha and a tevir. The words have a tevir and then a merkha, and the edit puts the names in that order.
  4. **Daniel 3:24.** The second doc-part quotes a word of the Leningrad Codex that ends in an alef, and says
     that it is spelled with a he. The edit names the alef.
- **Checked first:** each word in WLC's own files, from `in/wlc412/` to `in/wlc422/`.
  - At Genesis 40:1 and at both verses of Numbers, 4.12 has a merkha where 4.14 has the gaʿya. At Genesis
    46:19, 4.12 has neither. The list of the changes from 4.12 to 4.14 in
    `in/mam-ws-intro/westminster-typing.mediawiki` has all four words. One more doc-note names 4.12, at
    Genesis 6:16, and it is right: the list of the changes from 4.10 to 4.12 has it.
  - At Zephaniah 3:10, 4.12 and 4.14 have no note, and 4.16 has two.
  - At Daniel 3:24, WLC's word ends in an alef in every version. The manuscript was not consulted.
  - Three more doc-notes name a merkha and a tevir in the same words as 2 Kings 20:11, at Leviticus 15:28,
    Numbers 11:18 and Ecclesiastes 6:2. Their words have the accents in that order.
- **Authorization:** on 2026-12-27 Ben had the seven edits and their summaries before him on a decision page,
  with each doc-note in Hebrew and English. The page had 14 verses with a mistake, and recommended that his
  bot make the seven corrections that need no judgment, and that the other seven verses go to Avi, in
  [MAM-basics issue 425](https://github.com/bdenckla/MAM-basics/issues/425) and
  [issue 426](https://github.com/bdenckla/MAM-basics/issues/426). The other options were to send Avi all 14,
  and to have the bot correct all 14. He answered "Follow all your recommendations in the decision document."
  A Claude Code session wrote the files and ran them that morning.
- **Safety rule:** a script cut each `old` from the mirror, and each occurs exactly once in its chapter. The
  seven live chapters, downloaded into a scratch copy of the repository before the runs, equalled the mirror.
  Each `--no-save` dry run listed exactly its own chapter, and its page equalled the live one with the
  replacement applied, code point for code point, with one changed line. Each saving run's page equals its dry
  run's. The live pages, downloaded again after the saves, equal the saving runs' pages.
- **No post-run download:** the runs had `--no-post-download`, since a refresh was not part of the task. So
  `in/mam-ws/` and what is made from it keep the seven slips until the next refresh. The English of the seven
  doc-notes already has the corrections, each with a hover that says what the Hebrew had. The entries fall
  behind at that refresh, and these hovers can then go.
- **Near-Aleppo:** the record of 2 Kings 20:11 in `in/near-aleppo/doc-note-review.json` quotes the first
  doc-part in three places, for that refresh to carry along.
- **Left as it is:** `doc/intro-doc-audit/notes.json`, a record pinned to its source commit, which quotes the
  old words.
- **One-shot:** confirmed 2026-12-27, immediately after the saves: a `--no-save` re-run of each raised
  "Expected 1 occurrence".
- **Edit level:** Raw page text string replacement, chapter-targeted.
- **Runs:** the saves were at 10:56 to 10:58 New York time. Each edit file is in `in/mam-ws-bot-edits/`,
  with its `.chapters.json` selector. The run artifacts are in the clone `GitRepos2/MAM-basics`, under
  `.novc/mam-ws-bot-real-runs/`. The one-shot re-runs raised before they wrote any.

| Chapter | Revision | Edit file | Saving run | Dry run |
|---|---|---|---|---|
| Genesis 40 | [2987627 → 3110998](https://he.wikisource.org/w/index.php?title=%D7%91%D7%A8%D7%90%D7%A9%D7%99%D7%AA%20%D7%9E%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3110998&oldid=2987627) | `note-genesis-40-1-wlc-version.json` | `20261227-105655-831173-0500` | `20261227-105615-764892-0500` |
| Genesis 46 | [3099312 → 3110999](https://he.wikisource.org/w/index.php?title=%D7%91%D7%A8%D7%90%D7%A9%D7%99%D7%AA%20%D7%9E%D7%95%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3110999&oldid=3099312) | `note-genesis-46-19-wlc-version.json` | `20261227-105709-254460-0500` | `20261227-105619-513697-0500` |
| Numbers 15 | [2987718 → 3111000](https://he.wikisource.org/w/index.php?title=%D7%91%D7%9E%D7%93%D7%91%D7%A8%20%D7%98%D7%95%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111000&oldid=2987718) | `note-numbers-15-38-wlc-version.json` | `20261227-105722-783204-0500` | `20261227-105623-012034-0500` |
| Numbers 32 | [2987735 → 3111001](https://he.wikisource.org/w/index.php?title=%D7%91%D7%9E%D7%93%D7%91%D7%A8%20%D7%9C%D7%91%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111001&oldid=2987735) | `note-numbers-32-20-wlc-version.json` | `20261227-105736-161835-0500` | `20261227-105626-776639-0500` |
| 2 Kings 20 | [3082890 → 3111002](https://he.wikisource.org/w/index.php?title=%D7%9E%D7%9C%D7%9B%D7%99%D7%9D%20%D7%91%20%D7%9B%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111002&oldid=3082890) | `note-2-kings-20-11-accent-order.json` | `20261227-105749-580990-0500` | `20261227-105630-612268-0500` |
| Zephaniah 3 | [3079739 → 3111003](https://he.wikisource.org/w/index.php?title=%D7%A6%D7%A4%D7%A0%D7%99%D7%94%20%D7%92%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111003&oldid=3079739) | `note-zephaniah-3-10-wlc-version.json` | `20261227-105802-808800-0500` | `20261227-105634-574374-0500` |
| Daniel 3 | [3079373 → 3111004](https://he.wikisource.org/w/index.php?title=%D7%93%D7%A0%D7%99%D7%90%D7%9C%20%D7%92%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111004&oldid=3079373) | `note-daniel-3-24-alef-spelling.json` | `20261227-105816-081334-0500` | `20261227-105638-308218-0500` |

## 2026-12-28 — Slips in the doc-notes on the Torah and the Prophets

- **Purpose:** Correct 66 small slips in the doc-notes of 56 chapters, such as a misspelled word, a missing
  parenthesis or a siglum without its comma. They are in three edit files, and the tables below give the
  number of each item:
  1. `issue-428-doc-note-slips-torah.json`: 46 of the 51 items of
     [MAM-basics issue 428](https://github.com/bdenckla/MAM-basics/issues/428), and a second slip at Genesis
     41:45, “11b” in the table, which that issue does not list.
  2. `issue-429-doc-note-slips-prophets.json`: 18 of the 23 items of
     [MAM-basics issue 429](https://github.com/bdenckla/MAM-basics/issues/429).
  3. `issue-429-item-1-joshua-1-7.json`: item 1 of issue 429.
- **Not in the runs:** Avi Kadish had made eight of the changes by hand on 2026-12-27. They are items 3, 8, 30
  and 45 of issue 428, at Genesis 6:16 and 27:46, Leviticus 25:10 and Deuteronomy 2:10, and items 2, 3, 7 and
  9 of issue 429, two at Joshua 21:22 and one each at 1 Samuel 14:49 and 2 Samuel 7:22. Item 6 of issue 428, at
  Genesis 13:16, needs no change: the doc-note quotes the manuscript there, as Avi wrote.
- **Checked first:** whether a correction changes words that a doc-note quotes. Two do, both at Genesis 41:45,
  in a quotation of note 43 on page 7 of Breuer's *The Biblical Text in the Jerusalem Crown Edition*. Ben's scan
  of the page has שהטעים and הטעים, where the doc-note had שהטעמים and הטעמים. So the corrections restore
  Breuer's words.
- **Authorization:** Avi ticked 47 items of issue 428 and 20 of issue 429, and wrote on 2026-12-27, “As before,
  whatever I have checked can be corrected automatically”
  ([on 428](https://github.com/bdenckla/MAM-basics/issues/428#issuecomment-8116127703)) and “All the items here
  that I checked may be fixed automatically”
  ([on 429](https://github.com/bdenckla/MAM-basics/issues/429#issuecomment-8114990005)). Avi left Joshua 1:7
  without a tick, as already corrected by hand, but the page still had the slip. Ben had the corrections and
  the three edit summaries before him on a decision page, where decisions 76-1 to 76-3 asked whether his bot
  may make them. He answered on 2026-12-28: “Please follow all your recommendations and carry out the plan”.
  A Claude Code session wrote the files on 2026-12-27, and the same session ran them on 2026-12-28.
- **Safety rule:** each `old` occurs exactly once in its live chapter, and in its own verse. The live
  chapters were downloaded into a scratch copy of the repository before the runs, and nine of them differed
  from the mirror, by edits that were already known: Genesis 41:50 and Exodus 21:35, which Avi edited on
  2026-12-25; the siglum at Genesis 43:28, which Avi corrected on 2026-12-24; Numbers 15:38, which the bot
  corrected on 2026-12-27; and Leviticus 26:28, Numbers 10:8 and 33:9, and Deuteronomy 1:33 and 4:40, which
  Avi edited on 2026-12-28 for [MAM-basics issue 423](https://github.com/bdenckla/MAM-basics/issues/423).
  Each `--no-save` dry run changed exactly the chapters of its selector, and every page equalled the live
  one with its corrections applied, code point for code point. So did every page of the saving runs, and
  every live page, downloaded again after the saves.
- **No post-run download:** the runs had `--no-post-download`, since a refresh was not part of the task. So
  `in/mam-ws/` and what is made from it keep the slips until the next refresh.
  `doc/waiting-on-wikisource-refresh.md` says what that refresh has to do in the English.
- **Near-Aleppo:** `in/near-aleppo/doc-note-review.json` quotes a slip at 14 verses, for that refresh to carry
  along: Genesis 8:13 and 43:28, Exodus 21:11 and 34:7, Leviticus 26:35, Numbers 5:19, Deuteronomy 16:2, Joshua
  1:7 and 24:8, 1 Samuel 11:3 and 25:11, 2 Samuel 8:16 and 21:12, and Isaiah 27:5. The work on the near-Aleppo
  page on Genesis 43:28 is an item of `doc/waiting-on-wikisource-refresh.md`.
- **Left as it is:** what quotes a slip as a record. These are `doc/intro-doc-audit/`,
  `doc/meteg-after-silluq-search-in-mam-documentation.md` on Numbers 1:10, `doc/PLAN-english-doc-notes.md` on a
  phase that is done, and the pages in `gh-pages/sheva-dagesh-editions/` on Numbers 5:19 and 15:14 and on
  Haggai 1:1.
- **One-shot:** confirmed 2026-12-28, immediately after the saves: a `--no-save` re-run of each raised
  "Expected 1 occurrence".
- **Edit level:** Raw page text string replacement, chapter-targeted.
- **Runs:** the saves were at 2:02 PM to 2:12 PM New York time. Each edit file is in
  `in/mam-ws-bot-edits/`, with its `.chapters.json` selector. The run artifacts are in the clone `GitRepos/MAM-basics`,
  under `.novc/mam-ws-bot-real-runs/`. The one-shot re-runs raised before they wrote any.

`issue-428-doc-note-slips-torah.json`, 47 corrections; saving run `20261228-140553-071991-0500`, dry run `20261228-140120-145998-0500`:

| Chapter | Revision | Verses, with the numbers of their items |
|---|---|---|
| Genesis 2 | [2987588 → 3111204](https://he.wikisource.org/w/index.php?title=%D7%91%D7%A8%D7%90%D7%A9%D7%99%D7%AA%20%D7%91%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111204&oldid=2987588) | 2:10 (1), 2:18 (2) |
| Genesis 8 | [2987594 → 3111205](https://he.wikisource.org/w/index.php?title=%D7%91%D7%A8%D7%90%D7%A9%D7%99%D7%AA%20%D7%97%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111205&oldid=2987594) | 8:13 (4) |
| Genesis 10 | [2987596 → 3111206](https://he.wikisource.org/w/index.php?title=%D7%91%D7%A8%D7%90%D7%A9%D7%99%D7%AA%20%D7%99%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111206&oldid=2987596) | 10:7 (5) |
| Genesis 22 | [2987609 → 3111207](https://he.wikisource.org/w/index.php?title=%D7%91%D7%A8%D7%90%D7%A9%D7%99%D7%AA%20%D7%9B%D7%91%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111207&oldid=2987609) | 22:12 (7) |
| Genesis 35 | [2987622 → 3111208](https://he.wikisource.org/w/index.php?title=%D7%91%D7%A8%D7%90%D7%A9%D7%99%D7%AA%20%D7%9C%D7%94%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111208&oldid=2987622) | 35:22 (9) |
| Genesis 41 | [3110652 → 3111209](https://he.wikisource.org/w/index.php?title=%D7%91%D7%A8%D7%90%D7%A9%D7%99%D7%AA%20%D7%9E%D7%90%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111209&oldid=3110652) | 41:33 (10), 41:45 (11), 41:45 (11b) |
| Genesis 42 | [2987629 → 3111210](https://he.wikisource.org/w/index.php?title=%D7%91%D7%A8%D7%90%D7%A9%D7%99%D7%AA%20%D7%9E%D7%91%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111210&oldid=2987629) | 42:6 (12) |
| Genesis 43 | [3110544 → 3111211](https://he.wikisource.org/w/index.php?title=%D7%91%D7%A8%D7%90%D7%A9%D7%99%D7%AA%20%D7%9E%D7%92%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111211&oldid=3110544) | 43:3 (13), 43:28 (14) |
| Exodus 9 | [3011232 → 3111212](https://he.wikisource.org/w/index.php?title=%D7%A9%D7%9E%D7%95%D7%AA%20%D7%98%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111212&oldid=3011232) | 9:23 (15), 9:35 (16) |
| Exodus 11 | [2987648 → 3111213](https://he.wikisource.org/w/index.php?title=%D7%A9%D7%9E%D7%95%D7%AA%20%D7%99%D7%90%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111213&oldid=2987648) | 11:10 (17) |
| Exodus 21 | [3110657 → 3111214](https://he.wikisource.org/w/index.php?title=%D7%A9%D7%9E%D7%95%D7%AA%20%D7%9B%D7%90%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111214&oldid=3110657) | 21:11 (18) |
| Exodus 34 | [2990927 → 3111215](https://he.wikisource.org/w/index.php?title=%D7%A9%D7%9E%D7%95%D7%AA%20%D7%9C%D7%93%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111215&oldid=2990927) | 34:7 (19), 34:19 (20) |
| Exodus 36 | [3087537 → 3111216](https://he.wikisource.org/w/index.php?title=%D7%A9%D7%9E%D7%95%D7%AA%20%D7%9C%D7%95%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111216&oldid=3087537) | 36:4 (21) |
| Leviticus 4 | [2987680 → 3111217](https://he.wikisource.org/w/index.php?title=%D7%95%D7%99%D7%A7%D7%A8%D7%90%20%D7%93%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111217&oldid=2987680) | 4:24 (22), 4:31 (23) |
| Leviticus 8 | [3003876 → 3111218](https://he.wikisource.org/w/index.php?title=%D7%95%D7%99%D7%A7%D7%A8%D7%90%20%D7%97%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111218&oldid=3003876) | 8:28 (24) |
| Leviticus 10 | [3101072 → 3111219](https://he.wikisource.org/w/index.php?title=%D7%95%D7%99%D7%A7%D7%A8%D7%90%20%D7%99%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111219&oldid=3101072) | 10:6 (25) |
| Leviticus 11 | [2987687 → 3111220](https://he.wikisource.org/w/index.php?title=%D7%95%D7%99%D7%A7%D7%A8%D7%90%20%D7%99%D7%90%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111220&oldid=2987687) | 11:4 (26) |
| Leviticus 13 | [2987689 → 3111221](https://he.wikisource.org/w/index.php?title=%D7%95%D7%99%D7%A7%D7%A8%D7%90%20%D7%99%D7%92%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111221&oldid=2987689) | 13:6 (27) |
| Leviticus 20 | [2987696 → 3111222](https://he.wikisource.org/w/index.php?title=%D7%95%D7%99%D7%A7%D7%A8%D7%90%20%D7%9B%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111222&oldid=2987696) | 20:17 (28), 20:27 (29) |
| Leviticus 26 | [3111151 → 3111223](https://he.wikisource.org/w/index.php?title=%D7%95%D7%99%D7%A7%D7%A8%D7%90%20%D7%9B%D7%95%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111223&oldid=3111151) | 26:35 (31) |
| Numbers 1 | [2990905 → 3111224](https://he.wikisource.org/w/index.php?title=%D7%91%D7%9E%D7%93%D7%91%D7%A8%20%D7%90%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111224&oldid=2990905) | 1:10 (32) |
| Numbers 5 | [2987708 → 3111225](https://he.wikisource.org/w/index.php?title=%D7%91%D7%9E%D7%93%D7%91%D7%A8%20%D7%94%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111225&oldid=2987708) | 5:19 (33) |
| Numbers 8 | [2987711 → 3111226](https://he.wikisource.org/w/index.php?title=%D7%91%D7%9E%D7%93%D7%91%D7%A8%20%D7%97%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111226&oldid=2987711) | 8:18 (34) |
| Numbers 10 | [3111156 → 3111227](https://he.wikisource.org/w/index.php?title=%D7%91%D7%9E%D7%93%D7%91%D7%A8%20%D7%99%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111227&oldid=3111156) | 10:36 (35) |
| Numbers 14 | [2987717 → 3111228](https://he.wikisource.org/w/index.php?title=%D7%91%D7%9E%D7%93%D7%91%D7%A8%20%D7%99%D7%93%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111228&oldid=2987717) | 14:25 (36) |
| Numbers 15 | [3111000 → 3111229](https://he.wikisource.org/w/index.php?title=%D7%91%D7%9E%D7%93%D7%91%D7%A8%20%D7%98%D7%95%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111229&oldid=3111000) | 15:14 (37) |
| Numbers 19 | [2987722 → 3111230](https://he.wikisource.org/w/index.php?title=%D7%91%D7%9E%D7%93%D7%91%D7%A8%20%D7%99%D7%98%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111230&oldid=2987722) | 19:21 (38) |
| Numbers 22 | [3108088 → 3111231](https://he.wikisource.org/w/index.php?title=%D7%91%D7%9E%D7%93%D7%91%D7%A8%20%D7%9B%D7%91%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111231&oldid=3108088) | 22:5 (39) |
| Numbers 23 | [2987726 → 3111232](https://he.wikisource.org/w/index.php?title=%D7%91%D7%9E%D7%93%D7%91%D7%A8%20%D7%9B%D7%92%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111232&oldid=2987726) | 23:29 (40) |
| Numbers 33 | [3111161 → 3111233](https://he.wikisource.org/w/index.php?title=%D7%91%D7%9E%D7%93%D7%91%D7%A8%20%D7%9C%D7%92%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111233&oldid=3111161) | 33:9 (41) |
| Numbers 35 | [2987738 → 3111234](https://he.wikisource.org/w/index.php?title=%D7%91%D7%9E%D7%93%D7%91%D7%A8%20%D7%9C%D7%94%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111234&oldid=2987738) | 35:28 (42), 35:28 (43) |
| Deuteronomy 1 | [3111155 → 3111235](https://he.wikisource.org/w/index.php?title=%D7%93%D7%91%D7%A8%D7%99%D7%9D%20%D7%90%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111235&oldid=3111155) | 1:29 (44) |
| Deuteronomy 3 | [3101103 → 3111236](https://he.wikisource.org/w/index.php?title=%D7%93%D7%91%D7%A8%D7%99%D7%9D%20%D7%92%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111236&oldid=3101103) | 3:25 (46) |
| Deuteronomy 4 | [3111158 → 3111237](https://he.wikisource.org/w/index.php?title=%D7%93%D7%91%D7%A8%D7%99%D7%9D%20%D7%93%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111237&oldid=3111158) | 4:42 (47) |
| Deuteronomy 13 | [3007984 → 3111238](https://he.wikisource.org/w/index.php?title=%D7%93%D7%91%D7%A8%D7%99%D7%9D%20%D7%99%D7%92%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111238&oldid=3007984) | 13:15 (48) |
| Deuteronomy 16 | [3015947 → 3111239](https://he.wikisource.org/w/index.php?title=%D7%93%D7%91%D7%A8%D7%99%D7%9D%20%D7%98%D7%96%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111239&oldid=3015947) | 16:2 (49) |
| Deuteronomy 25 | [2987764 → 3111240](https://he.wikisource.org/w/index.php?title=%D7%93%D7%91%D7%A8%D7%99%D7%9D%20%D7%9B%D7%94%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111240&oldid=2987764) | 25:19 (50) |
| Deuteronomy 33 | [3102691 → 3111241](https://he.wikisource.org/w/index.php?title=%D7%93%D7%91%D7%A8%D7%99%D7%9D%20%D7%9C%D7%92%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111241&oldid=3102691) | 33:19 (51) |

`issue-429-doc-note-slips-prophets.json`, 18 corrections; saving run `20261228-140247-092650-0500`, dry run `20261228-140139-550696-0500`:

| Chapter | Revision | Verses, with the numbers of their items |
|---|---|---|
| Joshua 24 | [3079005 → 3111186](https://he.wikisource.org/w/index.php?title=%D7%99%D7%94%D7%95%D7%A9%D7%A2%20%D7%9B%D7%93%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111186&oldid=3079005) | 24:8 (4) |
| Judges 7 | [3079008 → 3111187](https://he.wikisource.org/w/index.php?title=%D7%A9%D7%95%D7%A4%D7%98%D7%99%D7%9D%20%D7%96%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111187&oldid=3079008) | 7:22 (5) |
| 1 Samuel 11 | [3101076 → 3111188](https://he.wikisource.org/w/index.php?title=%D7%A9%D7%9E%D7%95%D7%90%D7%9C%20%D7%90%20%D7%99%D7%90%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111188&oldid=3101076) | 11:3 (6) |
| 1 Samuel 25 | [2987841 → 3111189](https://he.wikisource.org/w/index.php?title=%D7%A9%D7%9E%D7%95%D7%90%D7%9C%20%D7%90%20%D7%9B%D7%94%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111189&oldid=2987841) | 25:11 (8) |
| 2 Samuel 8 | [3010613 → 3111190](https://he.wikisource.org/w/index.php?title=%D7%A9%D7%9E%D7%95%D7%90%D7%9C%20%D7%91%20%D7%97%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111190&oldid=3010613) | 8:16 (10) |
| 2 Samuel 21 | [3101197 → 3111191](https://he.wikisource.org/w/index.php?title=%D7%A9%D7%9E%D7%95%D7%90%D7%9C%20%D7%91%20%D7%9B%D7%90%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111191&oldid=3101197) | 21:12 (11) |
| 2 Samuel 22 | [3101080 → 3111192](https://he.wikisource.org/w/index.php?title=%D7%A9%D7%9E%D7%95%D7%90%D7%9C%20%D7%91%20%D7%9B%D7%91%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111192&oldid=3101080) | 22:6 (12) |
| 1 Kings 3 | [2987874 → 3111193](https://he.wikisource.org/w/index.php?title=%D7%9E%D7%9C%D7%9B%D7%99%D7%9D%20%D7%90%20%D7%92%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111193&oldid=2987874) | 3:20 (13) |
| 1 Kings 8 | [3088450 → 3111194](https://he.wikisource.org/w/index.php?title=%D7%9E%D7%9C%D7%9B%D7%99%D7%9D%20%D7%90%20%D7%97%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111194&oldid=3088450) | 8:11 (14) |
| 1 Kings 19 | [2987890 → 3111195](https://he.wikisource.org/w/index.php?title=%D7%9E%D7%9C%D7%9B%D7%99%D7%9D%20%D7%90%20%D7%99%D7%98%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111195&oldid=2987890) | 19:20 (15) |
| 2 Kings 15 | [2987908 → 3111196](https://he.wikisource.org/w/index.php?title=%D7%9E%D7%9C%D7%9B%D7%99%D7%9D%20%D7%91%20%D7%98%D7%95%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111196&oldid=2987908) | 15:13 (16), 15:30 (17) |
| 2 Kings 19 | [3099301 → 3111197](https://he.wikisource.org/w/index.php?title=%D7%9E%D7%9C%D7%9B%D7%99%D7%9D%20%D7%91%20%D7%99%D7%98%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111197&oldid=3099301) | 19:25 (18) |
| Isaiah 27 | [2987945 → 3111198](https://he.wikisource.org/w/index.php?title=%D7%99%D7%A9%D7%A2%D7%99%D7%94%D7%95%20%D7%9B%D7%96%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111198&oldid=2987945) | 27:5 (19) |
| Isaiah 45 | [3087311 → 3111199](https://he.wikisource.org/w/index.php?title=%D7%99%D7%A9%D7%A2%D7%99%D7%94%D7%95%20%D7%9E%D7%94%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111199&oldid=3087311) | 45:1 (20) |
| Haggai 1 | [2988134 → 3111200](https://he.wikisource.org/w/index.php?title=%D7%97%D7%92%D7%99%20%D7%90%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111200&oldid=2988134) | 1:1 (21) |
| Zechariah 8 | [2988143 → 3111202](https://he.wikisource.org/w/index.php?title=%D7%96%D7%9B%D7%A8%D7%99%D7%94%20%D7%97%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111202&oldid=2988143) | 8:23 (22) |
| Zechariah 9 | [2988144 → 3111203](https://he.wikisource.org/w/index.php?title=%D7%96%D7%9B%D7%A8%D7%99%D7%94%20%D7%98%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111203&oldid=2988144) | 9:15 (23) |

`issue-429-item-1-joshua-1-7.json`, 1 correction; saving run `20261228-140214-066645-0500`, dry run `20261228-140149-899277-0500`:

| Chapter | Revision | Verses, with the numbers of their items |
|---|---|---|
| Joshua 1 | [2997899 → 3111185](https://he.wikisource.org/w/index.php?title=%D7%99%D7%94%D7%95%D7%A9%D7%A2%20%D7%90%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111185&oldid=2997899) | 1:7 (1) |

## 2026-12-28 — Nine corrections on six pages of the introduction

- **Purpose:** Correct nine places. They came of a pilot that gathered outside evidence, such as printed books and
  the change records of UXLC, for nine cases of the audit in `doc/intro-doc-audit/`.
  1. **Psalm 17:14**, in chapter 2's list of words that should have a maqaf. The Leningrad Codex has a maqaf after
     the verse's first atom, as chapter 4 and the doc-note say. The edit adds it to both forms that the item quotes
     for the codex, and deletes the remark that there is none.
     [MAM-basics issue 411](https://github.com/bdenckla/MAM-basics/issues/411) had asked about it.
  2. **Exodus 14:5**, in chapter 3's explanation of a doc-note. The remark on the missing shewa is WLC's, up to
     version 4.12, and not UXLC's, so the link to UXLC goes too.
  3. **Deuteronomy 12:30**, in chapter 3's list. The codex has revia on לאמר, and the item no longer asks
     whether it has revia or qadma.
  4. **Deuteronomy 20:1**, in chapter 3's note 118. Dotan marked the seder as doubtful, not as an error.
     [MAM-basics issue 410](https://github.com/bdenckla/MAM-basics/issues/410) had asked which of the two it is.
  5. **Esther 9:2**, in chapter 4's table on Esther. The row named and linked 9:3.
  6. **Three links** to headings that do not exist: two in the guide to the data sheet, to the list of templates in
     the appendices, and one in the index of the Leningrad Codex, to the Twelve in the index of the Aleppo Codex.
  7. **WLC's notes.** The page on WLC has two lists of them, and introduced both as version 4.14's. The second is
     version 4.16's.
- **Mapping:** nine edits, and each `comment` names its line and the revision that it was cut from.
- **Checked first:**
  - At Psalm 17:14 Breuer gives the codex the maqaf in Da'at Miqra (Psalms, page [36]) and in the Jerusalem Crown's
    supplement (page [19]). Dotan has it in BHL (page 871), and Daniel Holman, who examined the place for UXLC,
    calls it “clear and dark” (change 2026.08.05-49). No version of WLC in MAM-basics has it.
  - At Exodus 14:5 only version 4.12 of the six versions of WLC in MAM-basics has a note, and UXLC 1.0 and 2.6 have
    none.
  - At Deuteronomy 12:30 Ben's article on the qadma, UXLC's change 2019.09.01-1, WLC 4.22, Dotan and Breuer all
    have revia.
  - At Deuteronomy 20:1 the foreword of Dotan's BHL says, on page xviii: “Two questionable divisions, with
    contradictory testimony, are enclosed in curly brackets {ס} (Deut 20:1; 2 Kgs 20:8).” Dotan's Hebrew editions were
    not checked.
  - The second list's counts of WLC's notes are those of version 4.16's file and of no other version's.
- **Authorization:** on 2026-12-28 Ben had the nine corrections before him on a decision page, each with its passage
  in Hebrew and in English. The other options were to make none of them, only some, or to leave one to Avi. The
  page recommended all nine, and he answered: “I concur with all your recommendations on the decisions page and
  authorize you to do all that bot work.” A Claude Code session wrote the files and ran them that day.
- **Safety rule:** the mirror was refreshed first, and that brought Avi's edit of the same day on Genesis 7:11 in
  chapter 3. A script cut each `old` from the refreshed mirror, and each occurs once. Each file's `--no-save` dry
  run listed exactly its own page, and gave byte for byte the page that the script had computed. A second dry run,
  just before each save, gave the same. Every changed line was read. No other `main_ws_bot.py` process was running
  on the machine.
- **Post-run download:** all thirteen mirrored pages were rewritten, and only these six changed. Each equals its dry
  run's page byte for byte. The “Drift list” names two sections of the English page on Hebrew Wikisource's data
  sheet, for columns C and E. That page has no such link, so nothing in it changes.
- **The English edition:** five sections follow the new revisions, one of chapter 2, three of chapter 3 and one of
  chapter 4. The other three pages have no English there.
- **The audit of the introduction against the doc-notes:** its ledger takes these decisions in a commit of its own.
- **One-shot:** yes. A `--no-save` re-run would raise at its first edit; none was run.
- **Edit level:** Raw page text string replacement, page-targeted.
- **Runs:** the saves were at 3:19 PM to 3:21 PM New York time. Each edit file is in `in/mam-ws-bot-edits/`, and has
  its summary. The run artifacts are in the clone `GitRepos2/MAM-basics`, under
  `.novc/mam-ws-bot-intro-runs/`.

| Page | Revision | Bytes | Edit file | Saving run | First dry run |
|---|---|---|---|---|---|
| Chapter 2 | [3110676 → 3111257](https://he.wikisource.org/w/index.php?title=%D7%95%D7%99%D7%A7%D7%99%D7%98%D7%A7%D7%A1%D7%98%3A%D7%9E%D7%91%D7%95%D7%90%20%D7%9C%D7%9E%D7%A7%D7%A8%D7%90%20%D7%A2%D7%9C%20%D7%A4%D7%99%20%D7%94%D7%9E%D7%A1%D7%95%D7%A8%D7%94%2F%D7%A4%D7%A8%D7%A7%20%D7%91&diff=3111257&oldid=3110676) | 421,717 → 421,703 | `intro-ch2-psalm-17-14-maqaf.json` | `20261228-151918-052998-0500` | `20261228-151636-812953-0500` |
| Chapter 3 | [3111246 → 3111258](https://he.wikisource.org/w/index.php?title=%D7%95%D7%99%D7%A7%D7%99%D7%98%D7%A7%D7%A1%D7%98%3A%D7%9E%D7%91%D7%95%D7%90%20%D7%9C%D7%9E%D7%A7%D7%A8%D7%90%20%D7%A2%D7%9C%20%D7%A4%D7%99%20%D7%94%D7%9E%D7%A1%D7%95%D7%A8%D7%94%2F%D7%A4%D7%A8%D7%A7%20%D7%92&diff=3111258&oldid=3111246) | 321,492 → 321,451 | `intro-ch3-three-corrections.json` | `20261228-151943-712329-0500` | `20261228-151642-867747-0500` |
| Chapter 4 | [3110734 → 3111259](https://he.wikisource.org/w/index.php?title=%D7%95%D7%99%D7%A7%D7%99%D7%98%D7%A7%D7%A1%D7%98%3A%D7%9E%D7%91%D7%95%D7%90%20%D7%9C%D7%9E%D7%A7%D7%A8%D7%90%20%D7%A2%D7%9C%20%D7%A4%D7%99%20%D7%94%D7%9E%D7%A1%D7%95%D7%A8%D7%94%2F%D7%A4%D7%A8%D7%A7%20%D7%93&diff=3111259&oldid=3110734) | 102,982, as before | `intro-ch4-esther-9-2.json` | `20261228-152009-622754-0500` | `20261228-151648-116887-0500` |
| The guide to the data sheet | [3085151 → 3111260](https://he.wikisource.org/w/index.php?title=%D7%95%D7%99%D7%A7%D7%99%D7%98%D7%A7%D7%A1%D7%98%3A%D7%9E%D7%91%D7%95%D7%90%20%D7%9C%D7%9E%D7%A7%D7%A8%D7%90%20%D7%A2%D7%9C%20%D7%A4%D7%99%20%D7%94%D7%9E%D7%A1%D7%95%D7%A8%D7%94%2F%D7%9E%D7%93%D7%A8%D7%99%D7%9A%20%D7%98%D7%9B%D7%A0%D7%99%20%D7%9C%D7%92%D7%99%D7%9C%D7%99%D7%95%D7%9F%20%D7%94%D7%A0%D7%AA%D7%95%D7%A0%D7%99%D7%9D&diff=3111260&oldid=3085151) | 10,063, as before | `intro-data-sheet-guide-template-links.json` | `20261228-152033-637699-0500` | `20261228-151655-633209-0500` |
| The index of the Leningrad Codex | [3101880 → 3111261](https://he.wikisource.org/w/index.php?title=%D7%95%D7%99%D7%A7%D7%99%D7%98%D7%A7%D7%A1%D7%98%3A%D7%9E%D7%91%D7%95%D7%90%20%D7%9C%D7%9E%D7%A7%D7%A8%D7%90%20%D7%A2%D7%9C%20%D7%A4%D7%99%20%D7%94%D7%9E%D7%A1%D7%95%D7%A8%D7%94%2F%D7%9E%D7%A4%D7%AA%D7%97%20%D7%9C%D7%9B%D7%AA%D7%99%22%D7%9C&diff=3111261&oldid=3101880) | 304,110 → 304,117 | `intro-index-leningrad-link-to-the-twelve.json` | `20261228-152059-039706-0500` | `20261228-151700-373850-0500` |
| The page on WLC | [3092678 → 3111262](https://he.wikisource.org/w/index.php?title=%D7%95%D7%99%D7%A7%D7%99%D7%98%D7%A7%D7%A1%D7%98%3A%D7%9E%D7%91%D7%95%D7%90%20%D7%9C%D7%9E%D7%A7%D7%A8%D7%90%20%D7%A2%D7%9C%20%D7%A4%D7%99%20%D7%94%D7%9E%D7%A1%D7%95%D7%A8%D7%94%2F%D7%9E%D7%99%D7%93%D7%A2%20%D7%98%D7%9B%D7%A0%D7%99%20%D7%A2%D7%9C%20%D7%94%D7%A7%D7%9C%D7%93%D7%AA%20%D7%95%D7%A1%D7%98%D7%9E%D7%99%D7%A0%D7%A1%D7%98%D7%A8&diff=3111262&oldid=3092678) | 128,665, as before | `intro-westminster-typing-second-list.json` | `20261228-152124-098368-0500` | `20261228-151705-734496-0500` |

## 2026-12-29 — The doc-note on Leviticus 26:35, corrected again after a later save undid the correction

- **Purpose:** Correct נשראה to נראה in the second doc-part of the doc-note on Leviticus 26:35, item 31 of
  [MAM-basics issue 428](https://github.com/bdenckla/MAM-basics/issues/428). The bot first corrected it on
  2026-12-28, as the entry “Slips in the doc-notes on the Torah and the Prophets” records, and the next save of
  the page undid the correction.
- **How it was undone:** that save, revision 3111337, is Avi Kadish's, at 10:47 PM New York time on 2026-12-28, for
  26:28 and [MAM-basics issue 423](https://github.com/bdenckla/MAM-basics/issues/423). Its text is exactly Avi's
  version of that morning, revision 3111151, with the change at 26:28. The sizes in the page's history, which Ben
  copied from the site, agree with that to the byte. So that save was most likely made on top of the older version.
  Avi has not been asked.
- **Why the wiki did not stop it:** an edit form records the page's latest revision, and a save is merged, or
  stopped as an edit conflict, only if the page has a newer one by then. When an older revision is opened for
  editing, the form records the latest revision all the same, so a save from it counts as up to date, and undoes
  every change made since. The only precaution is a warning above the text. The source is MediaWiki's code at version
  1.48.0-wmf.9, which the site ran on 2026-12-29: `initialiseForm` in `includes/EditPage/EditPage.php`, and
  `hasConflict` in `includes/PageEdit/PageEdit.php`. A form left open since the morning's version was the latest would
  have kept the correction: the wiki merges changes to different lines, and a replay of this case with its merge
  program did so.
- **No other correction of the bot's was undone:** on 2026-12-29, before this run, the edit files in
  `in/mam-ws-bot-edits/` were compared with the live pages. Of 182 edits to chapter pages, the old text was back
  only here. It was back at none of the 1,091 edits to the introduction's pages, nor of the 23 to the index pages
  of the Torah, the Prophets and the Writings and to one template's page. Miqra Mevoar's pages were not compared.
- **Authorization:** on 2026-12-29 Ben had the doc-note, the evidence and the edit summary before him on a decision
  page, https://claude.ai/artifact/Hab5XW618vz3LAagx8FCf1. Decision 86-2 asked whether to ask Avi first if the
  correction had been undone on purpose, and the page recommended asking. Ben answered “86-2C”: by option C the bot
  corrects the slip again at once, without asking, and the save is taken for an accident. A Claude Code session wrote
  the edit file and ran it that day.
- **Safety rule:** `old` occurs exactly once in the live chapter. The chapter was downloaded into a scratch copy of
  the repository shortly before the runs, and was still revision 3111337. The `--no-save` dry run listed exactly this
  chapter, and its page equalled the live one with the correction applied, code point for code point. So did the
  saving run's page, and the live page, downloaded again after the save. That page keeps Avi's change at 26:28.
- **No post-run download:** the run had `--no-post-download`, since a refresh was not part of the task. The mirror
  has had the slip since before the first correction. So what the entry of 2026-12-28 says of the next refresh, of
  the English and of near-Aleppo still holds.
- **One-shot:** confirmed 2026-12-29, immediately after the save: a `--no-save` re-run raised
  "Expected 1 occurrence".
- **Edit level:** Raw page text string replacement, chapter-targeted.
- **Runs:** the save was at 6:18 PM New York time. The edit file is in `in/mam-ws-bot-edits/`, with its
  `.chapters.json` selector. The run artifacts are in the clone `GitRepos/MAM-basics`, under
  `.novc/mam-ws-bot-real-runs/`. The one-shot re-run raised before it wrote any.

| Chapter | Revision | Edit file | Saving run | Dry run |
|---|---|---|---|---|
| Leviticus 26 | [3111337 → 3111497](https://he.wikisource.org/w/index.php?title=%D7%95%D7%99%D7%A7%D7%A8%D7%90%20%D7%9B%D7%95%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111497&oldid=3111337) | `issue-428-item-31-leviticus-26-35-again.json` | `20261229-181826-097270-0500` | `20261229-181749-884512-0500` |

## 2026-12-29 — Eight small slips that no issue listed, in six doc-notes and in chapter 3 of the introduction

- **Purpose:** Correct eight small slips that two sessions found that day, and that no issue listed as something to
  correct. The table below has them.
- **Checked first:** how MAM's chapters and introduction have the same words elsewhere.
  1. **Numbers 26:23.** Two letters were swapped in the name Ben Naphtali. The bot had corrected the same slip at
     Numbers 15:14 on 2026-12-28, for [MAM-basics issue 428](https://github.com/bdenckla/MAM-basics/issues/428).
  2. **Numbers 8:18, and chapter 3 at two places.** An abbreviation had a curly apostrophe. These were the only
     curly apostrophes in the mirrors of the chapters and of the introduction. The same two abbreviations have a
     straight one there about 430 times.
  3. **Ezekiel 40:26.** The word כמו was typed twice.
  4. **Zechariah 12:11.** The word ועקבותיהם, “and following them”, lacked the letter ב, which it has in its five
     other places.
  5. **Psalms 118:25.** The name Hildesheimer lacked the letter ד, which it has in its three other places.
  6. **Daniel 3:25.** An equals sign stood between the word מסורת and the sigla ל,ד. The four other places that have
     these sigla after the word, one of them in the same doc-note, have a hyphen.

  None of the eight stands in words that a doc-note or the introduction quotes.
- **Authorization:** on 2026-12-29 Ben had the eight before him on a decision page,
  https://claude.ai/artifact/VNb97PnJZxL1ZzuNE2NrU2, each with what MAM has and what it should have. Where more than an
  apostrophe changes, the page had the doc-note whole, in Hebrew and in English. Decision 92-3 asked where the slips
  should go, and the page recommended adding them to
  [MAM-basics issue 433](https://github.com/bdenckla/MAM-basics/issues/433). By its option D, his answer would approve
  the corrections, for the bot's next run. He answered: “Regarding 92-3, just fix all 8 now.” So the bot made them at
  once. The page did not have the two edit summaries, and nobody has asked Avi Kadish about the corrections. A Claude
  Code session wrote the edit files and ran them that evening.
- **Safety rule:** each `old` occurs exactly once in its live page. The six chapters and the introduction were
  downloaded into a scratch copy of the repository just before the runs. They equalled the mirrors, but for the bot's
  own earlier corrections at Numbers 8:18 and Daniel 3:24. Each `--no-save` dry run listed exactly the pages of its
  edit file. Every page equalled the live one with its corrections applied, code point for code point, with one
  changed line in each chapter and two in chapter 3 of the introduction. So did every page of the saving runs, and
  every live page, downloaded again after the saves. No other `main_ws_bot.py` process was running on the machine.
- **The chapters' mirror:** their run had `--no-post-download`, since a refresh was not part of the task. So
  `in/mam-ws/` and what is made from it keep the six slips until the next refresh. The English of the six doc-parts
  has the right sense already, without a hover, so its words stay at that refresh.
- **The introduction's mirror:** its run refreshed it. All thirteen mirrored pages were rewritten, and only chapter 3
  changed. The “Drift list” names two sections of chapter 3 of the English page on Wikisource, for the footnote that
  cites page 67 of Breuer. An apostrophe's shape does not reach the English, so nothing in it changes.
- **The English edition of the introduction:** two sections of chapter 3 follow the new revision, and their English
  stays. The page had a true geresh at both places already, so only the revision and its date change there.
- **Near-Aleppo:** the record of Ezekiel 40:26 in `in/near-aleppo/doc-note-review.json` quotes the doc-part with its
  slip in three places, for the next refresh of the chapters to carry along.
- **Left as it is:** `doc/intro-doc-audit/`, a record pinned to its source commit, and `hbce-psalms/out/`, a frozen
  record of one run. Both quote some of these slips.
- **One-shot:** confirmed 2026-12-29, immediately after the saves: a `--no-save` re-run of each raised
  "Expected 1 occurrence".
- **Edit level:** Raw page text string replacement, chapter-targeted, and page-targeted for the introduction.
- **Runs:** the saves were at 8:03 PM to 8:05 PM New York time. The edit files are in `in/mam-ws-bot-edits/`:
  `doc-note-slips-in-no-issue.json`, with its `.chapters.json` selector, and `intro-ch3-two-curly-apostrophes.json`.
  The run artifacts are in the clone `GitRepos/MAM-basics`. Under `.novc/mam-ws-bot-real-runs/`, the saving run is
  `20261229-200325-230492-0500` and the dry run `20261229-200252-006293-0500`. Under `.novc/mam-ws-bot-intro-runs/`,
  the saving run is `20261229-200429-264672-0500` and the dry run `20261229-200258-322365-0500`. The one-shot re-runs
  raised before they wrote any.

| Page | Revision | Where | It had | It has |
|---|---|---|---|---|
| Numbers 8 | [3111226 → 3111498](https://he.wikisource.org/w/index.php?title=%D7%91%D7%9E%D7%93%D7%91%D7%A8%20%D7%97%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111498&oldid=3111226) | 8:18, doc-part 2 | עמ’ 46 | עמ' 46 |
| Numbers 26 | [3101101 → 3111499](https://he.wikisource.org/w/index.php?title=%D7%91%D7%9E%D7%93%D7%91%D7%A8%20%D7%9B%D7%95%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111499&oldid=3101101) | 26:23, doc-part 1 | בן נפלתי | בן נפתלי |
| Ezekiel 40 | [3008026 → 3111500](https://he.wikisource.org/w/index.php?title=%D7%99%D7%97%D7%96%D7%A7%D7%90%D7%9C%20%D7%9E%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111500&oldid=3008026) | 40:26, doc-part 1 | כמו כמו | כמו |
| Zechariah 12 | [2988147 → 3111501](https://he.wikisource.org/w/index.php?title=%D7%96%D7%9B%D7%A8%D7%99%D7%94%20%D7%99%D7%91%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111501&oldid=2988147) | 12:11, doc-part 3 | ועקבותיהם | ובעקבותיהם |
| Psalms 118 | [2988270 → 3111502](https://he.wikisource.org/w/index.php?title=%D7%AA%D7%94%D7%9C%D7%99%D7%9D%20%D7%A7%D7%99%D7%97%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111502&oldid=2988270) | 118:25, doc-part 2 | הילסהיימר | הילדסהיימר |
| Daniel 3 | [3111004 → 3111503](https://he.wikisource.org/w/index.php?title=%D7%93%D7%A0%D7%99%D7%90%D7%9C%20%D7%92%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111503&oldid=3111004) | 3:25, doc-part 2 | מסורת=ל,ד | מסורת-ל,ד |
| Chapter 3 of the introduction | [3111258 → 3111504](https://he.wikisource.org/w/index.php?title=%D7%95%D7%99%D7%A7%D7%99%D7%98%D7%A7%D7%A1%D7%98%3A%D7%9E%D7%91%D7%95%D7%90%20%D7%9C%D7%9E%D7%A7%D7%A8%D7%90%20%D7%A2%D7%9C%20%D7%A4%D7%99%20%D7%94%D7%9E%D7%A1%D7%95%D7%A8%D7%94%2F%D7%A4%D7%A8%D7%A7%20%D7%92&diff=3111504&oldid=3111258) | a footnote that cites page 67 of Breuer | עמ’ 67 | עמ' 67 |
| Chapter 3 of the introduction | [3111258 → 3111504](https://he.wikisource.org/w/index.php?title=%D7%95%D7%99%D7%A7%D7%99%D7%98%D7%A7%D7%A1%D7%98%3A%D7%9E%D7%91%D7%95%D7%90%20%D7%9C%D7%9E%D7%A7%D7%A8%D7%90%20%D7%A2%D7%9C%20%D7%A4%D7%99%20%D7%94%D7%9E%D7%A1%D7%95%D7%A8%D7%94%2F%D7%A4%D7%A8%D7%A7%20%D7%92&diff=3111504&oldid=3111258) | before the name of Israel Yeivin | פרופ’ ישראל | פרופ' ישראל |

## 2026-12-29 — Three wrong apostrophes, at Genesis 43:12, at Jeremiah 31:34 and in chapter 3 of the introduction

- **Purpose:** Correct two apostrophes that stood for one double mark, and two that stood for nothing. The table below
  has them.
- **Checked first:**
  1. **Genesis 43:12.** The doc-note quotes *Meʾorot Natan*, Jacob Saphir's list of questions about the Aleppo Codex.
     After the ג, which is a number there, the list's manuscript and Rafael Zer's edition of it both have a double mark
     (`doc/angle-brackets-in-doc-notes.md`, “The marks at single letters in the list”). MAM had two apostrophes for
     it, and the wiki takes those for the start of italics. So the page of Hebrew Wikisource that shows the doc-notes
     had the end of the doc-note and the rest of the verse in italics. After the save it has neither in italics.
  2. **Jeremiah 31:34, and chapter 3.** One apostrophe stood after the last of the pointed words that the doc-note
     quotes, and the other after the name of the weekly portion ואתחנן, both before a closing quotation mark. Neither
     abbreviates or quotes anything. A session had judged by eye every apostrophe of MAM's doc-notes and of its
     introduction (`doc/geresh-typed-as-apostrophe.md`). The one in chapter 3 is the last row of “Typing slips” in
     [MAM-basics issue 410](https://github.com/bdenckla/MAM-basics/issues/410).
- **Authorization:** on 2026-12-29 Ben had the three places before him on a decision page,
  https://claude.ai/artifact/DGRqKj6yKmyJNxm9GQFJPo, with the three edits and their edit summaries. Decision 96-1 asked
  whether his bot may make them, and the page recommended it. He answered “96-1A”. By that answer the row in issue 410
  now says that his bot has made the change. A Claude Code session wrote the edit files and ran them that evening.
  Nobody has asked Avi Kadish about the corrections.
- **Safety rule:** each `old` occurs exactly once in its live page. The two chapters and the introduction were
  downloaded into a scratch copy of the repository just before the runs. Jeremiah 31 and the introduction equalled their
  mirrors, and Genesis 43 was the bot's own revision of 2026-12-28. Each `--no-save` dry run listed exactly the one page
  of its edit file. Every page equalled the live one with its correction applied, code point for code point, with one
  changed line. So did every page of the saving runs, and every live page, downloaded again after the saves. No other
  `main_ws_bot.py` process was running on the machine.
- **The chapters' mirror:** their runs had `--no-post-download`, since a refresh was not part of the task. So
  `in/mam-ws/` and what is made from it keep the two slips until the next refresh.
  `doc/waiting-on-wikisource-refresh.md` says what the English then needs.
- **The introduction's mirror:** its run refreshed it. All thirteen mirrored pages were rewritten, and only chapter 3
  changed. The “Drift list” was empty.
- **The English edition of the introduction:** the section of chapter 3 on the aliyah portions follows the new revision,
  and its English stays, since it never had the mark.
- **Near-Aleppo:** `py/near_aleppo/aleppo_availability.py` has the doc-note on Jeremiah 31:34 word for word, so the
  near-Aleppo build stops at the next refresh until that copy is corrected too. `doc/waiting-on-wikisource-refresh.md`
  has the item.
- **Left as it is:** `doc/intro-doc-audit/`, a record pinned to its source commit, which quotes all three places as they
  were.
- **One-shot:** confirmed 2026-12-29, immediately after the saves: a `--no-save` re-run of each raised
  "Expected 1 occurrence".
- **Edit level:** Raw page text string replacement, chapter-targeted, and page-targeted for the introduction.
- **Runs:** the saves were at 9:02 PM and 9:03 PM New York time. The edit files are in `in/mam-ws-bot-edits/`:
  `note-genesis-43-12-double-mark.json` and `note-jeremiah-31-34-stray-apostrophe.json`, each with its `.chapters.json`
  selector, and `intro-ch3-stray-apostrophe.json`. The run artifacts are in the clone `GitRepos/MAM-basics`. Under
  `.novc/mam-ws-bot-real-runs/`, the saving runs are `20261229-210219-860185-0500` and `20261229-210236-684631-0500`,
  and the dry runs `20261229-210101-893472-0500` and `20261229-210113-284617-0500`. Under
  `.novc/mam-ws-bot-intro-runs/`, the saving run is `20261229-210300-561979-0500` and the dry run
  `20261229-210125-382068-0500`. The one-shot re-runs raised before they wrote any.

| Page | Revision | Where | It had | It has |
|---|---|---|---|---|
| Genesis 43 | [3111211 → 3111507](https://he.wikisource.org/w/index.php?title=%D7%91%D7%A8%D7%90%D7%A9%D7%99%D7%AA%20%D7%9E%D7%92%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111507&oldid=3111211) | 43:12, doc-part 1 | `ונמסר עליו ג''` | `ונמסר עליו ג"` |
| Jeremiah 31 | [3092656 → 3111508](https://he.wikisource.org/w/index.php?title=%D7%99%D7%A8%D7%9E%D7%99%D7%94%D7%95%20%D7%9C%D7%90%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111508&oldid=3092656) | 31:34, the only doc-part | `'" (ל"ב כ"ה)` | `" (ל"ב כ"ה)` |
| Chapter 3 of the introduction | [3111504 → 3111509](https://he.wikisource.org/w/index.php?title=%D7%95%D7%99%D7%A7%D7%99%D7%98%D7%A7%D7%A1%D7%98%3A%D7%9E%D7%91%D7%95%D7%90%20%D7%9C%D7%9E%D7%A7%D7%A8%D7%90%20%D7%A2%D7%9C%20%D7%A4%D7%99%20%D7%94%D7%9E%D7%A1%D7%95%D7%A8%D7%94%2F%D7%A4%D7%A8%D7%A7%20%D7%92&diff=3111509&oldid=3111504) | a footnote on the aliyah portions | `"ואתחנן"'` | `"ואתחנן"` |

## 2026-12-29 — Square and round brackets in the doc-notes: 26 pairs that broke the pattern, and one left open

- **Purpose:** Give 26 pairs of brackets, in 19 doc-parts, the type that the doc-notes almost always have in such a
  place. Square brackets stand right after a siglum around a remark on that source, inside round brackets, and inside
  a quotation around what MAM adds. Round brackets stand in MAM's own sentences. So 15 pairs became square, and 11
  became round. A second run closed a round bracket that was left open, in the note on the seder at Numbers 18:25. The
  table below has the chapters. `doc/square-and-round-brackets-in-doc-notes.md` has each pair, and the findings.
- **Checked first:** the live chapters of 2026-12-29 had the same 26 pairs that break the pattern as the mirror, and no
  others. The record says why the brackets at Jeremiah 11:10 and Nehemiah 7:67 hold MAM's words, and not those of the
  books that MAM quotes there.
- **Authorization:** on 2026-12-29 Ben had two questions before him on a decision page,
  https://claude.ai/artifact/GZQbVRuc9151wtXrCYMPvj, and answered “93-1A 93-2B”: both types of bracket stay, the pairs
  that break the pattern are corrected, and no issue is filed. The page then had all of the corrections, 20 of them,
  each doc-part whole in Hebrew and in English, with the two edit summaries. Decision 93-3 asked whether his bot may
  make them, and the page recommended it. He answered “93-3A”. A Claude Code session wrote the edit files and ran them
  that night. Nobody has asked Avi Kadish about the corrections.
- **Safety rule:** each `old` occurs exactly once in its live page. The live chapters were downloaded into a scratch
  copy of the repository just before the runs. Each `--no-save` dry run listed exactly the chapters of its selector.
  Every page equalled the live one with its corrections applied, code point for code point: one bracket in place of
  another at 52 places, in 19 lines, and one bracket added at Numbers 18:25. So did every page of the saving runs, and
  every live page, downloaded again after the saves. No other `main_ws_bot.py` process was running on the machine.
- **The chapters' mirror:** the runs had `--no-post-download`, since a refresh was not part of the task. So
  `in/mam-ws/` and what is made from it keep the old brackets until the next refresh.
  `doc/waiting-on-wikisource-refresh.md` says what the English then needs.
- **Near-Aleppo:** the records of 1 Samuel 14:49, Jeremiah 11:10, Daniel 3:5 and Daniel 7:4 in
  `in/near-aleppo/doc-note-review.json` quote their doc-parts with the old brackets, for that refresh to carry along.
- **Left as it is:** `doc/intro-doc-audit/`, a record pinned to its source commit, which quotes some of these doc-parts
  as they were.
- **One-shot:** confirmed 2026-12-29, immediately after the saves: a `--no-save` re-run of each raised
  "Expected 1 occurrence".
- **Edit level:** Raw page text string replacement, chapter-targeted.
- **Runs:** the saves were at 11:48 PM to 11:50 PM New York time. The edit files are in `in/mam-ws-bot-edits/`:
  `doc-note-bracket-types.json` and `note-numbers-18-25-round-bracket.json`, each with its `.chapters.json` selector.
  The run artifacts are in the clone `GitRepos/MAM-basics`. Under `.novc/mam-ws-bot-real-runs/`, the saving runs are
  `20261229-234759-182102-0500` and `20261229-235032-898146-0500`, and the dry runs `20261229-234722-073680-0500` and
  `20261229-234718-022898-0500`. The one-shot re-runs raised before they wrote any.

| Chapter | Revision | Where, and what changed |
|---|---|---|
| Genesis 2 | [3111204 → 3111520](https://he.wikisource.org/w/index.php?title=%D7%91%D7%A8%D7%90%D7%A9%D7%99%D7%AA%20%D7%91%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111520&oldid=3111204) | 2:8, doc-part 1: 1 pair to square |
| Genesis 7 | [3111247 → 3111521](https://he.wikisource.org/w/index.php?title=%D7%91%D7%A8%D7%90%D7%A9%D7%99%D7%AA%20%D7%96%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111521&oldid=3111247) | 7:11, doc-part 1: 1 pair to square |
| Genesis 41 | [3111209 → 3111522](https://he.wikisource.org/w/index.php?title=%D7%91%D7%A8%D7%90%D7%A9%D7%99%D7%AA%20%D7%9E%D7%90%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111522&oldid=3111209) | 41:35, doc-part 1: 1 pair to square; 41:50, doc-part 1: 1 pair to square |
| Genesis 45 | [2987632 → 3111523](https://he.wikisource.org/w/index.php?title=%D7%91%D7%A8%D7%90%D7%A9%D7%99%D7%AA%20%D7%9E%D7%94%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111523&oldid=2987632) | 45:15, doc-part 1: 1 pair to square |
| Leviticus 20 | [3111222 → 3111524](https://he.wikisource.org/w/index.php?title=%D7%95%D7%99%D7%A7%D7%A8%D7%90%20%D7%9B%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111524&oldid=3111222) | 20:27, doc-part 1: 1 pair to round |
| Numbers 18 | [2987721 → 3111535](https://he.wikisource.org/w/index.php?title=%D7%91%D7%9E%D7%93%D7%91%D7%A8%20%D7%99%D7%97%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111535&oldid=2987721) | 18:25, the note on the seder: a closing round bracket added |
| Numbers 32 | [3111001 → 3111525](https://he.wikisource.org/w/index.php?title=%D7%91%D7%9E%D7%93%D7%91%D7%A8%20%D7%9C%D7%91%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111525&oldid=3111001) | 32:16, doc-part 2: 1 pair to square |
| 1 Samuel 14 | [3110881 → 3111526](https://he.wikisource.org/w/index.php?title=%D7%A9%D7%9E%D7%95%D7%90%D7%9C%20%D7%90%20%D7%99%D7%93%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111526&oldid=3110881) | 14:49, doc-part 1: 1 pair to round |
| Jeremiah 11 | [3102676 → 3111527](https://he.wikisource.org/w/index.php?title=%D7%99%D7%A8%D7%9E%D7%99%D7%94%D7%95%20%D7%99%D7%90%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111527&oldid=3102676) | 11:10, doc-part 3: 1 pair to square |
| Psalms 18 | [3108307 → 3111528](https://he.wikisource.org/w/index.php?title=%D7%AA%D7%94%D7%9C%D7%99%D7%9D%20%D7%99%D7%97%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111528&oldid=3108307) | 18:46, doc-part 2: 1 pair to square |
| Job 5 | [3008044 → 3111529](https://he.wikisource.org/w/index.php?title=%D7%90%D7%99%D7%95%D7%91%20%D7%94%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111529&oldid=3008044) | 5:27, doc-part 2: 1 pair to square |
| Song of Songs 3 | [2988378 → 3111530](https://he.wikisource.org/w/index.php?title=%D7%A9%D7%99%D7%A8%20%D7%94%D7%A9%D7%99%D7%A8%D7%99%D7%9D%20%D7%92%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111530&oldid=2988378) | 3:11, doc-part 2: 1 pair to square |
| Esther 9 | [3008248 → 3111531](https://he.wikisource.org/w/index.php?title=%D7%90%D7%A1%D7%AA%D7%A8%20%D7%98%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111531&oldid=3008248) | 9:9, doc-part 2: 6 pairs to round; 9:16, doc-part 2: 1 pair to round |
| Daniel 3 | [3111503 → 3111532](https://he.wikisource.org/w/index.php?title=%D7%93%D7%A0%D7%99%D7%90%D7%9C%20%D7%92%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111532&oldid=3111503) | 3:5, doc-part 1: 1 pair to round; 3:25, doc-part 1: 1 pair to square |
| Daniel 7 | [3111166 → 3111533](https://he.wikisource.org/w/index.php?title=%D7%93%D7%A0%D7%99%D7%90%D7%9C%20%D7%96%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111533&oldid=3111166) | 7:4, doc-part 1: 3 pairs to square; 7:9, doc-part 1: 1 pair to round |
| Nehemiah 7 | [2988441 → 3111534](https://he.wikisource.org/w/index.php?title=%D7%A0%D7%97%D7%9E%D7%99%D7%94%20%D7%96%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111534&oldid=2988441) | 7:67, doc-part 1: 1 pair to square |

## 2026-12-30 — A sigil at Psalms 80:16, and the number of a manuscript in chapter 4 of the introduction

- **Purpose:** Call Cambridge Add. 1753 ק-מ at Psalms 80:16 too, where the doc-note had ת, which other doc-notes have
  for another manuscript. And correct the number of the manuscript that has Seligman Baer's copy of the Masorah quires of
  the Aleppo Codex. The table below has both.
- **Checked first:**
  1. **Psalms 80:16.** In the doc-notes on Psalms 18:46 and 49:15, ת is Yeivin's sigil, for a manuscript of Psalms from
     the Cairo Genizah (`doc/sigil-decoding.md`, “Accordance Y / Hebrew ת / Cambridge Add. 1753”). At 80:16 it was
     Cambridge Add. 1753: MAM's Accordance edition has `Y` there, and its list of sigils gives `Y` for that
     manuscript. Five other doc-notes on Psalms, at 17:12, 24:4, 27:13, 84:4 and 144:15, had ת for it at the start of
     2023, and had ק-מ by October of that year. The manuscripts do not decide it: the doc-note says that ת has no large
     letter there, and neither of the two has one.
  2. **Chapter 4.** The manuscript itself has the number 1500, which a session read in a photograph of the first leaf of
     Baer's copy. MAM-private's `doc/reference-sources.md` says where.
- **Authorization:** on 2026-12-30 Ben had both edits and their edit summaries before him on a decision page,
  https://claude.ai/artifact/SHszUBfVkd3eygnBJpoE1t. Decisions 99-2 and 99-3 asked whether his bot may make them, and the
  page recommended both. He answered “I concur with both of your recommendations in the decision document.” A Claude Code
  session wrote the edit files and ran them that night. Nobody has asked Avi Kadish about either correction.
- **Safety rule:** each `old` occurs exactly once in its live page. Psalms 80 and the introduction were downloaded into a
  scratch copy of the repository just before the runs, and equalled their mirrors. Each `--no-save` dry run listed exactly
  the one page of its edit file. Both pages equalled the live ones with the correction applied, code point for code point,
  with one changed line. So did both pages of the saving runs, and both live pages, downloaded again after the saves. No
  other `main_ws_bot.py` process was running on the machine.
- **The chapter's mirror:** its run had `--no-post-download`, since a refresh was not part of the task. So `in/mam-ws/` and
  what is made from it have ת at 80:16 until the next refresh. `doc/waiting-on-wikisource-refresh.md` says what the
  English and near-Aleppo's review of the doc-note then need.
- **The introduction's mirror:** its run refreshed it. All thirteen mirrored pages were rewritten, and only chapter 4
  changed. The “Drift list” was empty.
- **The English edition of the introduction:** its section on the Masorah quires follows the new revision, and has the
  number 1500 too.
- **One-shot:** confirmed 2026-12-30, immediately after the saves: a `--no-save` re-run of each raised
  "Expected 1 occurrence".
- **Edit level:** Raw page text string replacement, chapter-targeted, and page-targeted for the introduction.
- **Runs:** both saves were at 12:35 AM New York time. The edit files are in `in/mam-ws-bot-edits/`:
  `note-psalms-80-16-siglum.json`, with its `.chapters.json` selector, and `intro-ch4-baer-manuscript-number.json`. The run
  artifacts are in the clone `GitRepos/MAM-basics`. Under `.novc/mam-ws-bot-real-runs/`, the saving run is
  `20261230-003452-641959-0500` and the dry run `20261230-003417-609782-0500`. Under `.novc/mam-ws-bot-intro-runs/`, the
  saving run is `20261230-003517-485295-0500` and the dry run `20261230-003421-964315-0500`. The one-shot re-runs raised
  before they wrote any.

| Page | Revision | Where | It had | It has |
|---|---|---|---|---|
| Psalms 80 | [3099195 → 3111536](https://he.wikisource.org/w/index.php?title=%D7%AA%D7%94%D7%9C%D7%99%D7%9D%20%D7%A4%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111536&oldid=3099195) | 80:16, doc-part 2 | `א,ל,ש1,ת=` | `א,ל,ש1,ק-מ=` |
| Chapter 4 of the introduction | [3111259 → 3111537](https://he.wikisource.org/w/index.php?title=%D7%95%D7%99%D7%A7%D7%99%D7%98%D7%A7%D7%A1%D7%98%3A%D7%9E%D7%91%D7%95%D7%90%20%D7%9C%D7%9E%D7%A7%D7%A8%D7%90%20%D7%A2%D7%9C%20%D7%A4%D7%99%20%D7%94%D7%9E%D7%A1%D7%95%D7%A8%D7%94%2F%D7%A4%D7%A8%D7%A7%20%D7%93&diff=3111537&oldid=3111259) | the footnote on Baer's archive | `(כ"י מוסקבה 1550)` | `(כ"י מוסקבה 1500)` |

## 2026-12-30 — Small slips in the doc-notes on Genesis 49:30, Numbers 31:16 and Ezekiel 40:24, one in each

- **Purpose:** Correct three slips that came up while a session studied MAM's two sorts of quotation marks
  (`doc/quotation-marks-in-doc-notes.md`). The table below has them.
- **Checked first:**
  1. **Genesis 49:30.** The second doc-part quotes the printed tradition and Koren, where the word אשר is joined by
     maqaf. The quotation had a merkha there too, as MAM's own words have. Koren has only the maqaf, on page 78 of its
     Torah. No other printed edition was looked at. The record named above argues that the merkha can hardly be right in
     them either: the doc-part gives each word one mark, and none of the chanted words in MAM's prose verses has two
     merkha accents.
  2. **Numbers 31:16.** The double quotes around על were curly, and the wrong way round for Hebrew. MAM's double quotes
     are the straight ones of the keyboard. This was item 19 of
     [MAM-basics issue 433](https://github.com/bdenckla/MAM-basics/issues/433).
  3. **Ezekiel 40:24.** The second doc-note gives the last ketiv/qere word as the Aleppo Codex has it, with two Masorah
     circles. It had a yod before the last letter, as the qere has. A session looked at page 184 verso of the codex,
     which has no yod there.
- **Authorization:** on 2026-12-30 Ben had the three before him on a decision page,
  https://claude.ai/artifact/VNb97PnJZxL1ZzuNE2NrU2, with the two doc-notes on Genesis and Ezekiel whole, in Hebrew and
  in English. Decision 92-5 asked what should happen with the slips, and the page recommended that his bot correct all
  three at once. He answered “92-5A”. The page did not have the edit summary, and nobody has asked Avi Kadish about the
  corrections. A Claude Code session wrote the edit file and ran it that morning.
- **Safety rule:** each `old` occurs exactly once in its live page. The three chapters were downloaded into a scratch
  copy of the repository just before the run. Genesis 49 and Numbers 31 equalled the mirror, and Ezekiel 40 had only
  the bot's own correction of 2026-12-29 besides. The `--no-save` dry run listed exactly the three pages of the
  selector. Every page equalled the live one with its correction applied, code point for code point, with one changed
  line. So did every page of the saving run, and every live page, downloaded again after the saves. Only this session
  had the turn to save to Wikisource at that time.
- **The chapters' mirror:** the run had `--no-post-download`, since a refresh was not part of the task. So `in/mam-ws/`
  and what is made from it keep the three slips until the next refresh. `doc/waiting-on-wikisource-refresh.md` says what
  the English and near-Aleppo's reviews then need.
- **Near-Aleppo:** its text of Ezekiel 40:24 followed the doc-note, so it had the yod too. By the same decision it lost
  the yod on 2026-12-30, without waiting for the refresh, in the commit “near-Aleppo: the last ketiv/qere word of
  Ezekiel 40:24 loses a yod that a slip gave it”.
- **Left as it is:** `doc/intro-doc-audit/`, a record pinned to its source commit, which quotes these doc-parts as they
  were.
- **One-shot:** confirmed 2026-12-30, immediately after the saves: a `--no-save` re-run raised "Expected 1 occurrence".
- **Edit level:** Raw page text string replacement, chapter-targeted.
- **Runs:** the saves were at 9:33 AM New York time. The edit file is
  `in/mam-ws-bot-edits/doc-note-slips-genesis-49-numbers-31-ezekiel-40.json`, with its `.chapters.json` selector. The
  run artifacts are in the clone `GitRepos2/MAM-basics`, under `.novc/mam-ws-bot-real-runs/`: the saving run is
  `20261230-093315-070941-0500` and the dry run `20261230-093255-400538-0500`. The one-shot re-run raised before it
  wrote any.

| Page | Revision | Where | It had | It has |
|---|---|---|---|---|
| Genesis 49 | [3007972 → 3111638](https://he.wikisource.org/w/index.php?title=%D7%91%D7%A8%D7%90%D7%A9%D7%99%D7%AA%20%D7%9E%D7%98%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111638&oldid=3007972) | 49:30, doc-part 2 | `דפוסים וקורן=<אֲשֶׁ֥ר־` | `דפוסים וקורן=<אֲשֶׁר־` |
| Numbers 31 | [2987734 → 3111639](https://he.wikisource.org/w/index.php?title=%D7%91%D7%9E%D7%93%D7%91%D7%A8%20%D7%9C%D7%90%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111639&oldid=2987734) | 31:16, doc-part 2 | `“על”` | `"על"` |
| Ezekiel 40 | [3111500 → 3111640](https://he.wikisource.org/w/index.php?title=%D7%99%D7%97%D7%96%D7%A7%D7%90%D7%9C%20%D7%9E%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111640&oldid=3111500) | 40:24, doc-note 2 | `(וְאֵ֣֯ילַמָּ֔יו֯)` | `(וְאֵ֣֯ילַמָּ֔ו֯)` |

## 2026-12-30 — A template for the sigils in quotations from scholars' books, and a word at Daniel 3:5

- **Purpose:** Say in the wikitext what certain letters are, not how they look. Yeivin's and Breuer's books set the
  sigils of manuscripts and printed editions in a type of their own. In the five doc-notes of MAM that quote such a
  passage, 9 of the 26 sigils imitated that with wiki italics, 6 with the template `מודגש`, bold, and 11 had nothing.
  Now each is in a new template, as in `{{מ:כינוי בציטוט|ל}}`. Hebrew Wikisource shows it in italics, and every other
  edition can show it in its own way. The bot also corrected one word of the quotation from Breuer at Daniel 3:5. The
  table below has the pages, and the edit files have every edit.
- **Checked first:**
  1. **The doc-notes.** A session searched all of MAM's doc-notes for sigils inside quotations and compared the
     quotations with photographs of the books. Song of Songs 2:7 and 5:2 quote Yeivin's book on the Aleppo Codex, and
     Genesis 41:45 and Daniel 3:5 quote Breuer's book on the text of the Jerusalem Crown. Jeremiah 46:23 names no book
     of Breuer's, and the session did not find its passage.
  2. **The word at Daniel 3:5.** Breuer's book has `שתיקת המסורה מורה` on p. 330, where MAM had `שתיקת מסורה מורה`.
  3. **Our programs.** Every program that keeps a closed list of templates learned the new one before the run, in
     commit 6dce1805f.
- **Authorization:** on 2026-12-30 Ben had the template's name and page, the line of the introduction, the edits and
  the edit summaries before him on a decision page, https://claude.ai/artifact/DGRqKj6yKmyJNxm9GQFJPo. Decision 96-2
  asked whether his bot may make the template and put the sigils into it, and 96-7 whether it may correct words that
  differ from Breuer's book. He answered “96-2A 96-6B 96-7B”. A Claude Code session wrote the edit files and ran them
  that morning. Nobody has asked Avi Kadish about either.
- **The page named three words, and one was left:** the other two, at Genesis 41:45, had been corrected by the run of
  2026-12-28 on the Torah and the Prophets, as its items 11 and 11b. The page had compared the older mirror. So the
  edit summary that Ben had approved was cut down to Daniel 3:5.
- **Safety rule:** each `old` occurs exactly once in its live page. The five chapters were downloaded into a scratch
  copy of the repository before the runs. Each `--no-save` dry run listed exactly the pages of its edit file. Every
  page of the dry and of the saving runs equalled the live one with its edits applied, code point for code point, and
  the template's page equalled the text that Ben had approved. So did the live pages, downloaded again after the
  saves. The rendered pages then showed all 26 sigils in italics. No other `main_ws_bot.py` process was running on the
  machine.
- **The chapters' mirror:** the chapters' runs had `--no-post-download`, since a refresh was not part of the task. So
  `in/mam-ws/` and what is made from it keep the old wikitext until the next refresh, and
  `doc/waiting-on-wikisource-refresh.md` says what that refresh then needs.
- **The introduction's mirror:** its run refreshed it, and only the appendices changed. The “Drift list” was empty.
- **The English edition of the introduction:** its list of technical templates follows the new revision and has the
  new template too.
- **One-shot:** confirmed 2026-12-30, after the saves: a `--no-save` re-run of the page's file was refused, since the
  page exists, and one of each other file raised "Expected 1 occurrence".
- **Edit level:** Creation of a page; and raw page text string replacement, page-targeted for the introduction and
  chapter-targeted for the doc-notes.
- **Runs:** the saves were from 9:34 AM to 9:37 AM New York time. The edit files are in `in/mam-ws-bot-edits/`:
  `template-quoted-sigil-page.json`, `intro-appendices-quoted-sigil-template.json`, and
  `doc-notes-quoted-sigil-template.json` and `doc-note-daniel-3-5-word-of-breuer.json`, each of these two with its
  `.chapters.json` selector. The run artifacts are in the clone `GitRepos/MAM-basics`. Under
  `.novc/mam-ws-bot-pages-runs/`, the saving run is `20261230-093440-673338-0500` and the dry run
  `20261230-093354-687681-0500`. Under `.novc/mam-ws-bot-intro-runs/`, they are `20261230-093518-998463-0500` and
  `20261230-093505-818319-0500`. Under `.novc/mam-ws-bot-real-runs/`, the saving runs are
  `20261230-093601-425032-0500` for the sigils and `20261230-093720-053192-0500` for the word, and the dry runs
  `20261230-093544-850502-0500` and `20261230-093702-055821-0500`.

| Page | Revision | Where | What it has now |
|---|---|---|---|
| `תבנית:מ:כינוי בציטוט` | [created, 3111641](https://he.wikisource.org/w/index.php?title=%D7%AA%D7%91%D7%A0%D7%99%D7%AA%3A%D7%9E%3A%D7%9B%D7%99%D7%A0%D7%95%D7%99%20%D7%91%D7%A6%D7%99%D7%98%D7%95%D7%98&diff=3111641&oldid=prev) | the page of the template | it shows its one parameter in italics |
| Appendices of the introduction | [3110681 → 3111642](https://he.wikisource.org/w/index.php?title=%D7%95%D7%99%D7%A7%D7%99%D7%98%D7%A7%D7%A1%D7%98%3A%D7%9E%D7%91%D7%95%D7%90%20%D7%9C%D7%9E%D7%A7%D7%A8%D7%90%20%D7%A2%D7%9C%20%D7%A4%D7%99%20%D7%94%D7%9E%D7%A1%D7%95%D7%A8%D7%94%2F%D7%A0%D7%A1%D7%A4%D7%97%D7%99%D7%9D&diff=3111642&oldid=3110681) | the list of technical templates | three more templates, not two, and a line for the new one |
| Song of Songs 2 | [3108090 → 3111643](https://he.wikisource.org/w/index.php?title=%D7%A9%D7%99%D7%A8%20%D7%94%D7%A9%D7%99%D7%A8%D7%99%D7%9D%20%D7%91%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111643&oldid=3108090) | 2:7, the doc-part that quotes Yeivin | 7 sigils in the template: 1 was in italics, and 6 had nothing |
| Song of Songs 5 | [2988380 → 3111644](https://he.wikisource.org/w/index.php?title=%D7%A9%D7%99%D7%A8%20%D7%94%D7%A9%D7%99%D7%A8%D7%99%D7%9D%20%D7%94%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111644&oldid=2988380) | 5:2, the doc-part that quotes Yeivin | 8 sigils in the template: all were in italics |
| Daniel 3 | [3111532 → 3111645](https://he.wikisource.org/w/index.php?title=%D7%93%D7%A0%D7%99%D7%90%D7%9C%20%D7%92%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111645&oldid=3111532) | 3:5, the doc-part that quotes Breuer | 7 sigils in the template: 6 were in bold, and 1 had nothing |
| Genesis 41 | [3111522 → 3111646](https://he.wikisource.org/w/index.php?title=%D7%91%D7%A8%D7%90%D7%A9%D7%99%D7%AA%20%D7%9E%D7%90%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111646&oldid=3111522) | 41:45, the doc-part that quotes Breuer | 1 sigil in the template, which had nothing |
| Jeremiah 46 | [2988030 → 3111647](https://he.wikisource.org/w/index.php?title=%D7%99%D7%A8%D7%9E%D7%99%D7%94%D7%95%20%D7%9E%D7%95%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111647&oldid=2988030) | 46:23, the doc-part that quotes Breuer | 3 sigils in the template, which had nothing |
| Daniel 3 | [3111645 → 3111648](https://he.wikisource.org/w/index.php?title=%D7%93%D7%A0%D7%99%D7%90%D7%9C%20%D7%92%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111648&oldid=3111645) | 3:5, the same doc-part | `שתיקת המסורה מורה`, where it had `שתיקת מסורה מורה` |

## 2026-12-30 — A template for a letter that a doc-note draws attention to

- **Purpose:** Say in the wikitext what certain letters are, not how they look, as in the entry on sigils above. Some
  doc-notes draw attention to one letter of a word, and set it in bold with the template `מודגש`. Now seven such
  letters, in the doc-notes on Hosea 6:11 and Esther 8:11 and 9:2, are in a new template, as in
  `{{מ:אות לתשומת לב|ו}}להרג`. Hebrew Wikisource shows it in bold, so nothing looks different there, and every other
  edition can show it in its own way. Our editions show it in a color. The table below has the pages, and the edit
  files have every edit.
- **Checked first:** a session sorted by eye all 19 uses of `מודגש` that MAM's doc-notes had in our mirror. Eleven were
  such letters. Four stood around sigils at Daniel 3:5, which the entry above has. Four stand around whole words, at
  Leviticus 25:10 and at Job 6:10, 7:5 and 41:26, and they keep their bold. Every program that keeps a closed list of
  templates learned the new one before the run, in commit 34277ffc6.
- **Left out:** the other four letters, which stand in quotations from *Meʾorot Natan*, at Genesis 4:23 and 13:16 and
  Deuteronomy 23:2. Ben decided that their bold goes instead, with edits to those quotations that another session
  prepared.
- **Authorization:** Ben asked for the template on 2026-12-30: “please introduce a new template, called (in Hebrew)
  something like "letter-attention" or "letter-emphasis" and implement it on wikisource as bold (for no change in
  appearance there)”. He then had its name and page, the line of the introduction, the edits and the edit summaries
  before him on the decision page of the entry above, as decision 96-8, and answered “96-8A”. Of the quotations from
  *Meʾorot Natan* he wrote “actually I think we should remove the bold in the quotations from Meʾorot Natan because the
  other changes I have there make it not needed”. A Claude Code session wrote the edit files and ran them that morning.
  Nobody has asked Avi Kadish about the template.
- **Safety rule:** as in the entry above. The rendered pages showed the seven letters in bold, as before.
- **The chapters' mirror, the introduction's mirror and its English edition:** as in the entry above.
- **One-shot:** confirmed 2026-12-30, after the saves, as in the entry above.
- **Edit level:** as in the entry above.
- **Runs:** the saves were from 10:04 AM to 10:06 AM New York time. The edit files are in `in/mam-ws-bot-edits/`:
  `template-attention-letter-page.json`, `intro-appendices-attention-letter-template.json`, and
  `doc-notes-attention-letter-template.json` with its `.chapters.json` selector. The run artifacts are in the clone
  `GitRepos/MAM-basics`. Under `.novc/mam-ws-bot-pages-runs/`, the saving run is `20261230-100449-979616-0500` and the
  dry run `20261230-100353-021488-0500`. Under `.novc/mam-ws-bot-intro-runs/`, they are `20261230-100504-259177-0500`
  and `20261230-100356-241298-0500`. Under `.novc/mam-ws-bot-real-runs/`, they are `20261230-100530-578587-0500` and
  `20261230-100400-355215-0500`.

| Page | Revision | Where | What it has now |
|---|---|---|---|
| `תבנית:מ:אות לתשומת לב` | [created, 3111649](https://he.wikisource.org/w/index.php?title=%D7%AA%D7%91%D7%A0%D7%99%D7%AA%3A%D7%9E%3A%D7%90%D7%95%D7%AA%20%D7%9C%D7%AA%D7%A9%D7%95%D7%9E%D7%AA%20%D7%9C%D7%91&diff=3111649&oldid=prev) | the page of the template | it shows its one parameter in bold |
| Appendices of the introduction | [3111642 → 3111650](https://he.wikisource.org/w/index.php?title=%D7%95%D7%99%D7%A7%D7%99%D7%98%D7%A7%D7%A1%D7%98%3A%D7%9E%D7%91%D7%95%D7%90%20%D7%9C%D7%9E%D7%A7%D7%A8%D7%90%20%D7%A2%D7%9C%20%D7%A4%D7%99%20%D7%94%D7%9E%D7%A1%D7%95%D7%A8%D7%94%2F%D7%A0%D7%A1%D7%A4%D7%97%D7%99%D7%9D&diff=3111650&oldid=3111642) | the list of technical templates | four more templates, not three, and a line for the new one |
| Hosea 6 | [2988090 → 3111651](https://he.wikisource.org/w/index.php?title=%D7%94%D7%95%D7%A9%D7%A2%20%D7%95%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111651&oldid=2988090) | 6:11, the doc-part on the Aleppo Codex | `{{מ:אות לתשומת לב\|כְּ}}שׁוּבִ֖י` |
| Esther 8 | [3008239 → 3111652](https://he.wikisource.org/w/index.php?title=%D7%90%D7%A1%D7%AA%D7%A8%20%D7%97%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111652&oldid=3008239) | 8:11, the doc-part on the Ashkenazic scrolls | `{{מ:אות לתשומת לב\|ב}}פניהם` once, `{{מ:אות לתשומת לב\|ו}}להרג` twice, `{{מ:אות לתשומת לב\|ל}}פניהם` twice |
| Esther 9 | [3111531 → 3111653](https://he.wikisource.org/w/index.php?title=%D7%90%D7%A1%D7%AA%D7%A8%20%D7%98%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111653&oldid=3111531) | 9:2, the doc-part on the Venice printing | `{{מ:אות לתשומת לב\|בִּ}}פְנֵיהֶ֔ם` |

## 2026-12-30 — One word corrected in each of five quotations from *Meʾorot Natan*

- **Purpose:** Correct one word in each of five doc-notes that quote *Meʾorot Natan*, Jacob Saphir's list of questions
  and answers about the Aleppo Codex. At Genesis 12:8 and 26:15, MAM had another word than the list. At Exodus 32:2,
  32:3 and 33:11, it had a misspelled one. The table below has them.
- **Checked first:** a session compared all 124 of MAM's quotations from the list with Rafael Zer's edition of it, and
  each one that differs with the list's manuscript too. `doc/angle-brackets-in-doc-notes.md`, “Where MAM's quotations
  differ from the list”, has everything that it found.
  1. **Genesis 12:8.** The edition and the manuscript both have `נע`, “vocal”, of a shewa. MAM had `נא`.
  2. **Genesis 26:15.** Both have `והואו`, “and the vav”. MAM had `והוא`, “and it”. MAM's own words after the quotation
     fit the list's: they say that the letter ו has no gaʿya.
  3. **Exodus 32:2, 32:3 and 33:11.** MAM had `חתף` for `חטף`, “ḥataf”. The list has only the abbreviation `ח״פ`, which
     MAM writes out. In its other doc-notes, nearly 800 times, MAM has `חטף`.
- **Not in these runs:** the quotations at Genesis 4:23 and 13:16 and Deuteronomy 23:2, whose bold letters the entry
  above leaves to another session. Ben decided on 2026-12-30 how they change, and then asked for one look for all such
  letters and all numbers in the quotations. That is still open, as `doc/angle-brackets-in-doc-notes.md`, “What Ben
  decided, and what is open”, says.
- **Authorization:** on 2026-12-30 Ben had the five before him on a decision page,
  https://claude.ai/artifact/Qp5mVRUtWFc4sVSea59fXV, each doc-part whole, in Hebrew and in English, with the five edits
  and their edit summaries. Decision 101-3 asked whether his bot may make them, and the page recommended it. He answered
  “101-3A”. A Claude Code session wrote the edit files and ran them that morning. Nobody has asked Avi Kadish about the
  corrections.
- **Safety rule:** each `old` occurs exactly once in its live page. The four chapters were downloaded into a scratch
  copy of the repository just before the runs, and equalled their mirrors. Each `--no-save` dry run listed exactly the
  one page of its edit file. Every page equalled the live one with its correction applied, code point for code point,
  with one changed line. So did every page of the saving runs, and every live page, downloaded again after the saves. No
  other `main_ws_bot.py` process was running on the machine.
- **The chapters' mirror:** the runs had `--no-post-download`, since a refresh was not part of the task. So `in/mam-ws/`
  and what is made from it keep the old words until the next refresh. `doc/waiting-on-wikisource-refresh.md` says what
  the English and the list of doc-notes on ḥataf vowels then need.
- **Near-Aleppo:** it has no review of these five doc-notes, and a rehearsal built it with the corrections.
- **Left as it is:** what quotes the old words as a record. These are `doc/intro-doc-audit/` and the pages in
  `gh-pages/sheva-dagesh-editions/` on Exodus 32:2, 32:3 and 33:11.
- **One-shot:** confirmed 2026-12-30, immediately after the saves: a `--no-save` re-run of each raised
  "Expected 1 occurrence".
- **Edit level:** Raw page text string replacement, chapter-targeted.
- **Runs:** the saves were at 10:22 AM and 10:23 AM New York time. The edit files are in `in/mam-ws-bot-edits/`, each
  with its `.chapters.json` selector: `note-genesis-12-8-vocal-shewa.json`, `note-genesis-26-15-vav.json`,
  `note-exodus-32-2-xataf-spelling.json`, `note-exodus-32-3-xataf-spelling.json` and
  `note-exodus-33-11-xataf-spelling.json`. The run artifacts are in the clone `GitRepos7/MAM-basics`, under
  `.novc/mam-ws-bot-real-runs/`. In the same order, the saving runs are `20261230-102242-533998-0500`,
  `20261230-102257-147449-0500`, `20261230-102311-290902-0500`, `20261230-102325-243596-0500` and
  `20261230-102339-182304-0500`, and the dry runs `20261230-102203-747885-0500`, `20261230-102209-354250-0500`,
  `20261230-102214-625448-0500`, `20261230-102219-746085-0500` and `20261230-102224-832834-0500`. The one-shot re-runs
  raised before they wrote any.

| Page | Revision | Where | It had | It has |
|---|---|---|---|---|
| Genesis 12 | [2987598 → 3111659](https://he.wikisource.org/w/index.php?title=%D7%91%D7%A8%D7%90%D7%A9%D7%99%D7%AA%20%D7%99%D7%91%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111659&oldid=2987598) | 12:8, the quotation | `שוא נא ותיבה אחת` | `שוא נע ותיבה אחת` |
| Genesis 26 | [2987613 → 3111660](https://he.wikisource.org/w/index.php?title=%D7%91%D7%A8%D7%90%D7%A9%D7%99%D7%AA%20%D7%9B%D7%95%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111660&oldid=2987613) | 26:15, the quotation | `כן והוא בלי מתג` | `כן והואו בלי מתג` |
| Exodus 32 | [3007976 → 3111661](https://he.wikisource.org/w/index.php?title=%D7%A9%D7%9E%D7%95%D7%AA%20%D7%9C%D7%91%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111661&oldid=3007976) | 32:2, the quotation | `חתף פתח` | `חטף פתח` |
| Exodus 32 | [3111661 → 3111662](https://he.wikisource.org/w/index.php?title=%D7%A9%D7%9E%D7%95%D7%AA%20%D7%9C%D7%91%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111662&oldid=3111661) | 32:3, the quotation | `חתף פתח` | `חטף פתח` |
| Exodus 33 | [2987669 → 3111663](https://he.wikisource.org/w/index.php?title=%D7%A9%D7%9E%D7%95%D7%AA%20%D7%9C%D7%92%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111663&oldid=2987669) | 33:11, the quotation | `חתף פתח` | `חטף פתח` |

The number 3111661, of the first save on Exodus 32, was not looked up. It is the only one between those of the saves
before and after it.

## 2026-12-30 — Small slips in the doc-notes on Deuteronomy 25:19, Esther 8:11, Lamentations 4:3 and Daniel 5:10

- **Purpose:** Correct slips in four doc-notes: the title of an article by Mordechai Breuer, the link to it in two
  doc-notes, and two adjectives. They came up while a session judged Codex's review of the doc-notes' English, and no
  issue had any of them. The table below has them.
- **Checked first:**
  1. **Deuteronomy 25:19 and Esther 8:11.** Both doc-notes link to the same article, in *Megadim* 10. Its own first
     page has `מקראות`, “verses”, in the title, as the doc-note on Esther 8:11 has. The one on Deuteronomy 25:19
     had `ספקות`, “doubts”. The address that both had gave an error on 2026-12-30. The new one opens the same
     article.
  2. **Lamentations 4:3.** The noun is definite, `בכתבי־היד`, so its adjective needs the article too.
  3. **Daniel 5:10.** The noun, `גלגל`, is masculine, and its adjective was feminine.
- **Authorization:** on 2026-12-30 Ben had the corrections before him on a decision page,
  https://claude.ai/artifact/SKp8W2iPYkxa92sLADpvxt, each of the four doc-notes whole, in Hebrew and in English, with
  the edit summary. Decision 106-2 asked whether his bot may make them, and the page recommended it. He answered “I
  concur with all of your recommendations on the decision page.” A Claude Code session wrote the edit file and ran it
  that afternoon. Nobody has asked Avi Kadish about the corrections.
- **Safety rule:** each `old` occurs exactly once in its live page. The four chapters were downloaded into a scratch
  copy of the repository just before the run. Daniel 5 equalled the mirror. The other three had only the bot's own
  earlier corrections besides, those of 2026-12-28 in Deuteronomy 25, of 2026-12-30 in Esther 8 and of 2026-12-24 in
  Lamentations 4. The `--no-save` dry run listed exactly the four pages of the selector. Every page equalled the live
  one with its correction applied, code point for code point, with one changed line. So did every page of the saving
  run, and every live page, downloaded again after the saves. No other `main_ws_bot.py` process was running on the
  machine.
- **The chapters' mirror:** the run had `--no-post-download`. Another session was working on a refresh then, whose
  download had ended an hour before. So `in/mam-ws/` and what is made from it keep the slips until the refresh after
  that one. `doc/waiting-on-wikisource-refresh.md` says what the English and near-Aleppo's reviews then need.
- **Left as it is:** `doc/intro-doc-audit/`, a record pinned to its source commit, which quotes these doc-parts as
  they were.
- **One-shot:** confirmed 2026-12-30, immediately after the saves: a `--no-save` re-run raised
  "Expected 1 occurrence".
- **Edit level:** Raw page text string replacement, chapter-targeted.
- **Runs:** the saves were at 5:47 PM and 5:48 PM New York time. The edit file is
  `in/mam-ws-bot-edits/doc-note-slips-deuteronomy-25-esther-8-lamentations-4-daniel-5.json`, with its `.chapters.json`
  selector. The run artifacts are in the clone `GitRepos/MAM-basics`, under `.novc/mam-ws-bot-real-runs/`: the saving
  run is `20261230-174741-084057-0500` and the dry run `20261230-174718-364247-0500`. The one-shot re-run raised
  before it wrote any.

| Page | Revision | Where | It had | It has |
|---|---|---|---|---|
| Deuteronomy 25 | [3111240 → 3111766](https://he.wikisource.org/w/index.php?title=%D7%93%D7%91%D7%A8%D7%99%D7%9D%20%D7%9B%D7%94%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111766&oldid=3111240) | 25:19, the last doc-part, in the title | `ספקות שיש להם הכרע` | `מקראות שיש להם הכרע` |
| Deuteronomy 25 | the same | 25:19, the last doc-part, in the link | `https://www.herzog.ac.il/` | `https://kitveyet.herzog.ac.il/` |
| Esther 8 | [3111652 → 3111767](https://he.wikisource.org/w/index.php?title=%D7%90%D7%A1%D7%AA%D7%A8%20%D7%97%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111767&oldid=3111652) | 8:11, the doc-part on the Ashkenazic scrolls, in the link | `https://www.herzog.ac.il/` | `https://kitveyet.herzog.ac.il/` |
| Lamentations 4 | [3110651 → 3111768](https://he.wikisource.org/w/index.php?title=%D7%90%D7%99%D7%9B%D7%94%20%D7%93%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111768&oldid=3110651) | 4:3, doc-part 2 | `בכתבי־היד ספרדים` | `בכתבי־היד הספרדים` |
| Daniel 5 | [2988417 → 3111769](https://he.wikisource.org/w/index.php?title=%D7%93%D7%A0%D7%99%D7%90%D7%9C%20%D7%94%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111769&oldid=2988417) | 5:10, doc-part 2 | `גלגל המסורה קרובה` | `גלגל המסורה קרוב` |

## 2026-12-30 — The single letters and the corrections in eight quotations from *Meʾorot Natan*

- **Purpose:** Make eight of the doc-notes that quote *Meʾorot Natan*, Jacob Saphir's list of questions and answers
  about the Aleppo Codex, easier to understand. The table below has them.
  1. **Six letters that stand for themselves get one look.** The gershayim stands after the letter, as in Rafael Zer's
     edition of the list, and the whole word follows in square brackets, with the letter's name written out. The bold,
     which three of the six had, is gone, and so is that of the number ג at Deuteronomy 23:2.
  2. **At Genesis 22:13,** `[=3]` says that the ג is a number. An explanation follows the quotation, since the edition
     has the ג in parentheses.
  3. **At Numbers 10:35,** the quotation keeps only the two corrected words, in square brackets. What the manuscript has
     in their places follows the quotation.
- **Checked first:** a session consulted the edition and the manuscript at each of these places.
  `doc/angle-brackets-in-doc-notes.md`, “How MAM types them” and “What the edition's parentheses and square brackets
  mean”, has what they have. In MAM's chapters, all 2,027 names of three or more letters that have a gershayim have it
  before the last letter, as in `קו"ף`.
- **Authorization:** on 2026-12-30 Ben decided how each of the eight is to look, in decisions 101-1 and 101-4 to 101-7.
  The same document, “What Ben decided”, has them. He then had the eight edits before him on a decision page,
  https://claude.ai/artifact/Qp5mVRUtWFc4sVSea59fXV, each doc-part whole, in Hebrew and in English, with the edits and
  their edit summaries. Decision 101-8 asked whether his bot may save them, and the page recommended it. He answered
  “yes.” A Claude Code session wrote the edit files and ran them that evening. Nobody has asked Avi Kadish about the
  edits.
- **Safety rule:** each `old` occurs exactly once in its live page. The eight chapters were downloaded into a scratch
  copy of the repository just before the runs. Each `--no-save` dry run listed exactly the one page of its edit file.
  Every page equalled the live one with its edit applied, code point for code point, with one changed line. So did every
  page of the saving runs, and every live page, downloaded again after the saves. No other `main_ws_bot.py` process was
  running on the machine.
- **The chapters' mirror:** the runs had `--no-post-download`. Another session was working on a refresh then, whose
  download had ended nearly two hours before. So `in/mam-ws/` and what is made from it keep the old text until the
  refresh after that one. `doc/waiting-on-wikisource-refresh.md` says what the English then needs.
- **Gershayim on our pages:** they turned a typed double quote into gershayim only before the last letter of a word. The
  rule, in `py/mam_intro/gershayim.py`, now knows these places too, as in `בק" [בקו"ף]` and `<הפ">`.
- **Near-Aleppo:** it has no review of these eight doc-notes.
- **Left as it is:** what quotes the old text as a record, in `doc/intro-doc-audit/` and
  `gh-pages/sheva-dagesh-editions/`.
- **One-shot:** confirmed 2026-12-30, immediately after the saves: a `--no-save` re-run of each raised
  "Expected 1 occurrence".
- **Edit level:** Raw page text string replacement, chapter-targeted.
- **Runs:** the saves were from 6:33 PM to 6:35 PM New York time. The edit files are in `in/mam-ws-bot-edits/`, each with
  its `.chapters.json` selector: `note-genesis-4-23-alef-name.json`, `note-genesis-13-16-zayin-name.json`,
  `note-genesis-22-13-gimel-number.json`, `note-genesis-43-26-alef-name.json`, `note-numbers-10-35-corrections.json`,
  `note-numbers-22-17-qof-name.json`, `note-deuteronomy-2-10-kaf-name.json` and `note-deuteronomy-23-2-alef-name.json`.
  The run artifacts are in the clone `GitRepos2/MAM-basics`, under `.novc/mam-ws-bot-real-runs/`. In the same order, the
  saving runs are `20261230-183301-106452-0500`, `20261230-183318-320970-0500`, `20261230-183335-705544-0500`,
  `20261230-183351-794244-0500`, `20261230-183407-362599-0500`, `20261230-183422-714570-0500`,
  `20261230-183438-154842-0500` and `20261230-183455-564788-0500`, and the dry runs `20261230-183148-920628-0500`,
  `20261230-183156-064395-0500`, `20261230-183202-626507-0500`, `20261230-183211-489872-0500`,
  `20261230-183219-514497-0500`, `20261230-183226-562165-0500`, `20261230-183234-586023-0500` and
  `20261230-183242-724935-0500`. The one-shot re-runs raised before they wrote any.

| Page | Revision | Where | It had | It has |
|---|---|---|---|---|
| Genesis 4 | [2990855 → 3111770](https://he.wikisource.org/w/index.php?title=%D7%91%D7%A8%D7%90%D7%A9%D7%99%D7%AA%20%D7%93%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111770&oldid=2990855) | 4:23, the quotation | `וה"{{מודגש\|א}} בשוא לבד` | `והא" [והאל"ף] בשוא לבד` |
| Genesis 13 | [3106034 → 3111771](https://he.wikisource.org/w/index.php?title=%D7%91%D7%A8%D7%90%D7%A9%D7%99%D7%AA%20%D7%99%D7%92%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111771&oldid=3106034) | 13:16, the quotation | `ואין מתג ב"{{מודגש\|ז}}` | `ואין מתג בז" [בזי"ן]` |
| Genesis 22 | [3111207 → 3111772](https://he.wikisource.org/w/index.php?title=%D7%91%D7%A8%D7%90%D7%A9%D7%99%D7%AA%20%D7%9B%D7%91%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111772&oldid=3111207) | 22:13, the quotation | `שניהם ג נפתחין` | `שניהם ג [=3] נפתחין` |
| Genesis 43 | [3111507 → 3111773](https://he.wikisource.org/w/index.php?title=%D7%91%D7%A8%D7%90%D7%A9%D7%99%D7%AA%20%D7%9E%D7%92%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111773&oldid=3111507) | 43:26, the quotation | `א דגושה` | `א [אל"ף] דגושה` |
| Numbers 10 | [3111227 → 3111774](https://he.wikisource.org/w/index.php?title=%D7%91%D7%9E%D7%93%D7%91%D7%A8%20%D7%99%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111774&oldid=3111227) | 10:35, the quotation | `א[חת] (הפ") [לפ"=לפניה]` | `א[חת] [לפניה]` |
| Numbers 10 | the same | 10:35, the quotation | `(כתמונת) [תמונתן]` | `[תמונתן]` |
| Numbers 22 | [3111231 → 3111775](https://he.wikisource.org/w/index.php?title=%D7%91%D7%9E%D7%93%D7%91%D7%A8%20%D7%9B%D7%91%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111775&oldid=3111231) | 22:17, the second quotation | `ומתג בק"[ף]` | `ומתג בק" [בקו"ף]` |
| Deuteronomy 2 | [3111171 → 3111776](https://he.wikisource.org/w/index.php?title=%D7%93%D7%91%D7%A8%D7%99%D7%9D%20%D7%91%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111776&oldid=3111171) | 2:10, the quotation | `אלא כ"[ף] קמץ` | `אלא כ" [כ"ף] קמץ` |
| Deuteronomy 23 | [2990916 → 3111777](https://he.wikisource.org/w/index.php?title=%D7%93%D7%91%D7%A8%D7%99%D7%9D%20%D7%9B%D7%92%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111777&oldid=2990916) | 23:2, the quotation | `אלא ב"{{מודגש\|א}} ונמסר {{מודגש\|ג}}"` | `אלא בא" [באל"ף] ונמסר ג"` |

At Genesis 22:13 the quotation is followed by: `האות גימ"ל כתובה בכתב־היד של מאורות נתן, ואצל רפאל זר היא מופיעה בסוגריים עגולים, כנראה כדי לסמן גימ"ל זו כאות מיותרת; אבל לדעתנו היא מובנת כמספר הפתחים בשתי התיבות (אחד ב"נאחז" ושניים ב"בסבך").`

At Numbers 10:35 it is followed by: `בשני מקומות הסוגריים המרובעים מציינים תיקון ולא תוספת: בכתב־היד של מאורות נתן כתוב <הפ"> במקום [לפניה], וכן <כתמונת> במקום [תמונתן], כנראה בטעות. התיקונים הם של רפאל זר, אלא שהראשון שם הוא <לפ">, ולדעתנו זהו קיצור של "לפניה".`

## 2026-12-30 — Four links in chapters 3 and 5 of the introduction, to the Leningrad Codex's lists of the sedarim

- **Purpose:** Make four links open what they name. The introduction links the Leningrad Codex's lists of the sedarim, in
  the Internet Archive's scan of the facsimile of 1998: that of the Torah in chapters 3 and 5, and those of the Prophets
  and the Writings in chapter 5. All four opened the scan's first image. With `/Leningrad` added to its address, each
  opens its list. The table below has them.
- **Checked first:** a session opened all four old addresses and all four new ones in a browser on 2026-12-30.
- **Authorization:** that day Ben was asked how the four links should be corrected, and chose his bot: “105-3C”. He then had
  the four edits and their edit summary before him on a decision page, https://claude.ai/artifact/LM5quywZuM1NKyyNMGWHgw.
  Decision 105-8 asked whether his bot may make them, and the page recommended it. He answered “follow all your
  recommendations in the decision document except for 105-6”. A Claude Code session wrote the edit file and ran it that
  night. Nobody has asked Avi Kadish about the links.
- **Safety rule:** each `old` occurs exactly once in its live page. The `--no-save` dry run, less than a minute before the
  saves, listed exactly the two pages of the edit file. Both pages equalled the mirror's with the edits applied, code
  point for code point, with one changed line each, so nobody had changed the live pages since the mirror was made. So
  did both pages of the saving run, and both live pages, downloaded again after the saves. No other `main_ws_bot.py`
  process was running on the machine.
- **The introduction's mirror:** the run refreshed it. All thirteen mirrored pages were rewritten, and only chapters 3 and
  5 changed, by one line each. The “Drift list” was empty.
- **The English edition of the introduction:** its two sections on the sedarim follow the new revisions, and have the new
  addresses too.
- **Left as it is:** what quotes the old addresses as a record, in `doc/intro-doc-audit/`; and two links to the scan as a
  whole, which name no list, in the index of the Leningrad Codex and in the appendices on English Wikisource.
- **One-shot:** confirmed 2026-12-30, immediately after the saves: a `--no-save` re-run raised "Expected 1 occurrence".
- **Edit level:** Raw page text string replacement, page-targeted.
- **Runs:** both saves were at 11:47 PM New York time. The edit file is
  `in/mam-ws-bot-edits/intro-sedarim-lists-links.json`. The run artifacts are in the clone `GitRepos2/MAM-basics`, under
  `.novc/mam-ws-bot-intro-runs/`: the saving run is `20261230-234710-315243-0500`, and the dry run
  `20261230-234627-314560-0500`. The one-shot re-run raised before it wrote any.

| Page | Revision | Where | The link's words | Its address had | It has |
|---|---|---|---|---|---|
| Chapter 3 | [3111509 → 3111778](https://he.wikisource.org/w/index.php?title=%D7%95%D7%99%D7%A7%D7%99%D7%98%D7%A7%D7%A1%D7%98%3A%D7%9E%D7%91%D7%95%D7%90%20%D7%9C%D7%9E%D7%A7%D7%A8%D7%90%20%D7%A2%D7%9C%20%D7%A4%D7%99%20%D7%94%D7%9E%D7%A1%D7%95%D7%A8%D7%94%2F%D7%A4%D7%A8%D7%A7%20%D7%92&diff=3111778&oldid=3111509) | the division of the Torah into sedarim | `רשימת הסדרים בכתי"ל` | `Leningrad_Codex/page/n243/` | `Leningrad_Codex/Leningrad/page/n243/` |
| Chapter 5 | [3110680 → 3111779](https://he.wikisource.org/w/index.php?title=%D7%95%D7%99%D7%A7%D7%99%D7%98%D7%A7%D7%A1%D7%98%3A%D7%9E%D7%91%D7%95%D7%90%20%D7%9C%D7%9E%D7%A7%D7%A8%D7%90%20%D7%A2%D7%9C%20%D7%A4%D7%99%20%D7%94%D7%9E%D7%A1%D7%95%D7%A8%D7%94%2F%D7%A4%D7%A8%D7%A7%20%D7%94&diff=3111779&oldid=3110680) | the division into sedarim in the Prophets and Writings | `תורה` | `Leningrad_Codex/page/n243/` | `Leningrad_Codex/Leningrad/page/n243/` |
| Chapter 5 | the same | the division into sedarim in the Prophets and Writings | `נביאים` | `Leningrad_Codex/page/n655/` | `Leningrad_Codex/Leningrad/page/n655/` |
| Chapter 5 | the same | the division into sedarim in the Prophets and Writings | `כתובים` | `Leningrad_Codex/page/n930/` | `Leningrad_Codex/Leningrad/page/n930/` |

## 2026-12-31 — Ecclesiastes 1:17: which spelling the Leningrad Codex has is in doubt, in chapter 4 of the introduction and in the doc-note

- **Purpose:** Say in both places that the Leningrad Codex may have either of two spellings at Ecclesiastes 1:17, with one
  ו or with two. Chapter 4's list of unusual spellings gave the codex the two ו letters, with an exclamation mark, which
  by the list's key means that a Masoretic note of the codex contradicts the spelling. No such note is known. The table
  below has the texts.
- **Checked first:** the page [Ecclesiastes 1:17](https://bdenckla.github.io/MAM-basics/intro-doc-evidence/ecclesiastes-1v17.html)
  has the evidence, with images.
  1. By the *Masora Thesaurus* the codex has no Masoretic note on this word.
  2. In the photograph a smear stands where the right leg of the ת would be, right after the second ו. So somebody may have
     erased that leg, to correct the word to the spelling with one ו.
  3. Chapter 4's list already had two items with a codex in doubt between two spellings, 2 Kings 17:31 and Nehemiah 10:13.
     Both have the form that this item now has too: a question mark at each ל.
- **Authorization:** on 2026-12-31 Ben wrote “I am ready to commit to removing the exclamation mark, based on your
  extensive and excellent research. I am also ready to commit to adding at least one question mark.” He then had the item,
  its footnote and the doc-note before him on a decision page, https://claude.ai/artifact/TTXZkprRNcphSgSUgt9bsk, as they
  were and as proposed, in Hebrew and in English. Decision 109-4 asked which form the item should get, and 109-5 whether the
  footnote and the doc-note should change along with it. He answered “Follow your recommendations except:”, and gave two
  passages other words. In the doc-note: “the ו serves as the right leg of the tav”. In the footnote: “There may be an
  attempt at a correction towards this consensus spelling in כתי״ל”. He added: “I'm suggesting changes to the Hebrew that
  would cause the English translation to be (or be close to) what I have supplied.” A Claude Code session put the two
  passages into Hebrew, wrote the edit files and ran them that morning. An agent that did not know Ben's English
  translated the two back, and its English agreed with his. The page did not have the edit summaries. It said that one
  judgement which the doc-note loses, that the second ו is clear in the codex, is Avi Kadish's own. Nobody has asked Avi
  about the edits.
- **Safety rule:** each `old` occurs exactly once in its live page. The `--no-save` dry runs, about a minute before the
  saves, each listed exactly the one page of its edit file. Both pages equalled the mirrors' with the edits applied, code
  point for code point, with one changed line each, so nobody had changed the live pages since the mirrors were made. So
  did both pages of the saving runs, and both live pages, read again after the saves. No other `main_ws_bot.py` process was
  running on the machine.
- **The introduction's mirror:** its run refreshed it. All thirteen mirrored pages were rewritten, and only chapter 4
  changed. The “Drift list” was empty.
- **The English edition of the introduction:** its section on the unusual letters follows the new revision. The footnote's
  new sentence has Ben's English.
- **The chapter's mirror:** its run had `--no-post-download`, since a refresh was not part of the task. So `in/mam-ws/` and
  what is made from it have the old doc-note until the next refresh. `doc/waiting-on-wikisource-refresh.md` has the
  English of the new one.
- **Left as it is:** what quotes the old texts as a record, in `doc/intro-doc-audit/` and `in/intro-doc-evidence/`.
- **One-shot:** confirmed 2026-12-31, immediately after the saves: a `--no-save` re-run of each raised
  "Expected 1 occurrence".
- **Edit level:** Raw page text string replacement, chapter-targeted, and page-targeted for the introduction.
- **Runs:** both saves were at 11:43 AM New York time. The edit files are in `in/mam-ws-bot-edits/`:
  `intro-ch4-ecclesiastes-1-17-two-spellings.json`, and `note-ecclesiastes-1-17-two-spellings.json` with its
  `.chapters.json` selector. The run artifacts are in the clone `GitRepos2/MAM-basics`. Under
  `.novc/mam-ws-bot-intro-runs/`, the saving run is `20261231-114254-211504-0500` and the dry run
  `20261231-114212-749105-0500`. Under `.novc/mam-ws-bot-real-runs/`, the saving run is `20261231-114326-247878-0500`, the
  dry run `20261231-114226-844239-0500`, and an `--identity-run` that read the live page again
  `20261231-114420-342766-0500`. The one-shot re-runs raised before they wrote any.

| Page | Revision | Where | It had | It has |
|---|---|---|---|---|
| Chapter 4 of the introduction | [3111537 → 3111907](https://he.wikisource.org/w/index.php?title=%D7%95%D7%99%D7%A7%D7%99%D7%98%D7%A7%D7%A1%D7%98%3A%D7%9E%D7%91%D7%95%D7%90%20%D7%9C%D7%9E%D7%A7%D7%A8%D7%90%20%D7%A2%D7%9C%20%D7%A4%D7%99%20%D7%94%D7%9E%D7%A1%D7%95%D7%A8%D7%94%2F%D7%A4%D7%A8%D7%A7%20%D7%93&diff=3111907&oldid=3111537) | the item in the list of unusual letters | `[הוֹלֵלֹ֖ת]* / ל=[הוֹלֵל֖וֹת]!` | `ל?=[הוֹלֵלֹ֖ת]* / ל?=[הוֹלֵל֖וֹת]` |
| Chapter 4 of the introduction | the same | the item's footnote | `כזהה לרוב כתבי־היד, כנראה בטעות. וראו בתיעוד` | `כזהה לרוב כתבי־היד. ייתכן שיש בכתי"ל ניסיון לבצע תיקון בכיוון הכתיב המוסכם הזה, וראו בתיעוד` |
| Ecclesiastes 1 | [3108478 → 3111908](https://he.wikisource.org/w/index.php?title=%D7%A7%D7%94%D7%9C%D7%AA%20%D7%90%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111908&oldid=3108478) | 1:17, doc-part 1 | `=א(ק),ש1,ק-מ` | `=א(ק),ל?,ש1,ק-מ` |
| Ecclesiastes 1 | the same | 1:17, doc-part 2, at its start | `ל=` | `ל?=` |
| Ecclesiastes 1 | the same | 1:17, doc-part 2 | `(כתיב מלא וי"ו ומלא וי"ו)` | `(כתיב מלא וי"ו ומלא וי"ו?)` |
| Ecclesiastes 1 | the same | 1:17, doc-part 2, after Breuer's spelling | `, אבל הוי"ו השנייה ברורה בכתי"ל. האזור מטושטש, וייתכן שלדעתו של ברויאר יש סימני מחיקה לוי"ו; אולם גם אם היה ניסיון כזה למחיקה הוא לא צלח.` | `. האזור מטושטש, וייתכן שהרגל הימנית של התי"ו נמחקה כדי לתקן לכתיב חסר, כך שהוי"ו משמשת כרגל הימנית של התי"ו.` |

## 2026-12-31 — Four more places where the Leningrad Codex may have either of two spellings, in chapters 3 and 4 of the introduction and in one doc-note

- **Purpose:** Say at Genesis 47:24, Exodus 36:21, Ezra 2:42 and Ezra 10:44 that the Leningrad Codex may have either of two
  spellings, of which one is MAM's. The introduction's lists of the codex's spellings had a question mark there only at
  the other spelling. Now both spellings have one, at each ל, as at 2 Kings 17:31, Nehemiah 10:13 and Ecclesiastes 1:17.
  The doc-note at Ezra 2:42 had the codex's sign only at the other spelling, and now has it at MAM's too, with a question
  mark. The footnote at Ezra 10:44 also says now what the correction in the codex was towards: the qere. The table below
  has the texts, with their marks in MAM's order. The edit files have the marks in the pages' own order.
- **Checked first:** a session looked at the four words in Sefaria's photographs of the codex. At each place the codex may
  have MAM's spelling. At Ezra 10:44, which Ben had asked about, only the word's last letter is in doubt, and it can only
  be a ו or a י, so the doubt is between the two spellings alone. `doc/intro-doc-audit/NEXT-PASS-update.md`, in its entry
  of 2026-12-31 on Ecclesiastes 1:17, says what the photographs show and where in the codex each word is.
- **Authorization:** on 2026-12-31 Ben wrote “let's normalize the single-question-mark form at Ezra 10:44 to the
  two-question-mark form if we are confident that the ambiguity is between these two forms”, and asked to see the word. He
  then had it before him on a decision page, https://claude.ai/artifact/TTXZkprRNcphSgSUgt9bsk, with the photographs of
  all four words. The page had the four items as they were and as proposed, and the footnote and the doc-note as proposed,
  with their new words marked, all in Hebrew and in English. Decision 109-6 asked about Ezra 10:44 and its footnote, and
  109-7 about the three other items and the doc-note at Ezra 2:42. The session's report named the edits and asked whether
  Ben's bot may make them all. He answered “follow your recommendations”. A Claude Code session wrote the edit files and
  ran them that afternoon. The page did not have the edit summaries. Nobody has asked Avi about the edits.
- **Safety rule:** each `old` occurs exactly once in its live page. The `--no-save` dry runs, about a minute before the
  saves, listed exactly the pages of their edit files. All three pages equalled the mirrors' with the edits applied, code
  point for code point, so nobody had changed the live pages since the mirrors were made. So did the pages of the saving
  runs, and the live pages, read again after the saves. No other `main_ws_bot.py` process was running on the machine.
- **The introduction's mirror:** its run refreshed it. All thirteen mirrored pages were rewritten, and only chapters 3 and
  4 changed, by two lines each. The “Drift list” names six sections of chapter 3 of the English draft on Wikisource, which
  the section map ties to the one Hebrew section that changed. That draft has the item on Genesis 47:24, in its old form,
  and none on Exodus 36:21. By `doc/PLAN-english-intro.md` it is only a reference, so it stays as it is.
- **The English edition of the introduction:** its sections on the unusual letters, in both chapters, follow the new
  revisions.
- **The chapter's mirror:** the doc-note's run had `--no-post-download`, since a refresh was not part of the task. So
  `in/mam-ws/` and what is made from it have the old doc-note until the next refresh.
  `doc/waiting-on-wikisource-refresh.md` has the English of the new one.
- **Left as it is:** what quotes the old texts as a record, in `doc/intro-doc-audit/` and `in/intro-doc-evidence/`. The
  evidence page on Ecclesiastes 1:17, which shows chapter 4's old item on Ezra 2:42, says now that the item has changed.
- **One-shot:** confirmed 2026-12-31, immediately after the saves: a `--no-save` re-run of each raised
  "Expected 1 occurrence".
- **Edit level:** Raw page text string replacement, chapter-targeted, and page-targeted for the introduction.
- **Runs:** the introduction's saves were at 4:07 PM and the doc-note's at 4:08 PM, New York time. The edit files are in
  `in/mam-ws-bot-edits/`: `intro-four-spellings-in-doubt.json`, and `note-ezra-2-42-two-spellings.json` with its
  `.chapters.json` selector. The run artifacts are in the clone `GitRepos2/MAM-basics`. Under
  `.novc/mam-ws-bot-intro-runs/`, the saving run is `20261231-160721-945721-0500` and the dry run
  `20261231-160654-519181-0500`. Under `.novc/mam-ws-bot-real-runs/`, the saving run is `20261231-160800-606190-0500`, the
  dry run `20261231-160700-528129-0500`, and an `--identity-run` that read the live page again
  `20261231-160814-977034-0500`. The one-shot re-runs raised before they wrote any.

| Page | Revision | Where | It had | It has |
|---|---|---|---|---|
| Chapter 3 of the introduction | [3111778 → 3111933](https://he.wikisource.org/w/index.php?title=%D7%95%D7%99%D7%A7%D7%99%D7%98%D7%A7%D7%A1%D7%98%3A%D7%9E%D7%91%D7%95%D7%90%20%D7%9C%D7%9E%D7%A7%D7%A8%D7%90%20%D7%A2%D7%9C%20%D7%A4%D7%99%20%D7%94%D7%9E%D7%A1%D7%95%D7%A8%D7%94%2F%D7%A4%D7%A8%D7%A7%20%D7%92&diff=3111933&oldid=3111778) | the item on Genesis 47:24 | `[חֲמִישִׁ֖ית]* / ל?=[חֲמִישִׁ֖ת]?!` | `ל?=[חֲמִישִׁ֖ית]* / ל?=[חֲמִישִׁ֖ת]?!` |
| Chapter 3 of the introduction | the same | the item on Exodus 36:21 | `[אַמֹּ֖ת]* / ל?=[אַמּ֖וֹת]?!` | `ל?=[אַמֹּ֖ת]* / ל?=[אַמּ֖וֹת]?!` |
| Chapter 4 of the introduction | [3111907 → 3111934](https://he.wikisource.org/w/index.php?title=%D7%95%D7%99%D7%A7%D7%99%D7%98%D7%A7%D7%A1%D7%98%3A%D7%9E%D7%91%D7%95%D7%90%20%D7%9C%D7%9E%D7%A7%D7%A8%D7%90%20%D7%A2%D7%9C%20%D7%A4%D7%99%20%D7%94%D7%9E%D7%A1%D7%95%D7%A8%D7%94%2F%D7%A4%D7%A8%D7%A7%20%D7%93&diff=3111934&oldid=3111907) | the item on Ezra 2:42 | `[טַלְמֹ֣ן]* / ל=[טַלְמ֣וֹן]?!` | `ל?=[טַלְמֹ֣ן]* / ל?=[טַלְמ֣וֹן]?!` |
| Chapter 4 of the introduction | the same | the item on Ezra 10:44 | `[נָשְׂא֖יּ כתיב, נָשְׂא֖וּ קרי]* / ל?=[נָשְׂא֖וּ]` | `ל?=[נָשְׂא֖יּ כתיב, נָשְׂא֖וּ קרי]* / ל?=[נָשְׂא֖וּ]` |
| Chapter 4 of the introduction | the same | the footnote at Ezra 10:44 | `בכתי"ל יש כאן ניסיון לבצע תיקון, אולי ע"י יד מאוחרת.` | `בכתי"ל יש כאן ניסיון לבצע תיקון בכיוון הקרי, אולי ע"י יד מאוחרת.` |
| Ezra 2 | [2988426 → 3111935](https://he.wikisource.org/w/index.php?title=%D7%A2%D7%96%D7%A8%D7%90%20%D7%91%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111935&oldid=2988426) | 2:42, the doc-note on the name, doc-part 1 | `=ק-מ,ב1 ומסורת-ל וטברניות ובדפוסים` | `=ל?,ק-מ,ב1 ומסורת-ל וטברניות ובדפוסים` |

## 2026-12-31 — Psalms 57:9 and 108:3: the second possibility for the Aleppo Codex is deḥi and merkha again, in chapter 5 of the introduction and in two doc-notes

- **Purpose:** Correct the second of the two possibilities that MAM gives for an atom of the Aleppo Codex, at Psalms 57:9
  and at its parallel, 108:3. The first possibility, which MAM has, is a deḥi and a meteg. The second was a deḥi and a
  merkha everywhere until 9 November 2025. From then on the two doc-notes had a tarḥa and a merkha there, and from
  2026-12-15 so did the introduction's item on 57:9, to agree with them. (Avi Kadish and the bot made that change
  together. The bot's part, revision 3108576, has no entry here, but `doc/intro-doc-audit/adjudications.json` records it.)
  Now all of them have a deḥi and a merkha again. The doc-notes also lose their reference to section 11.43 of Breuer's
  *Cantillation of Scripture*, which is about a tarḥa and a merkha as the two conjunctives before a revia. The table below
  has the texts.
- **Checked first:** the comment on issue 397 that asked about this gives the evidence, and a session looked at it again
  before the edits.
  1. The doc-notes cite the Jerusalem Crown and Mechon Mamre for the second possibility. Both have a deḥi and a merkha, at
     57:9 and at 108:3. In the Jerusalem Crown these are on pages 603 and 638.
  2. Yeivin, in *Keter Aram Tzova* (section 44.1, page 301), lists both atoms among nine in the Aleppo Codex that have a
     deḥi and a stroke in the stressed syllable.
  3. Whether the stroke under the ר is a meteg or a merkha stays in doubt, in the introduction and in the doc-notes.
- **Authorization:** Avi ticked both boxes of
  [that comment](https://github.com/bdenckla/MAM-basics/issues/397#issuecomment-8163685168) at 1:58 PM New York time on
  2026-12-31. The first box asks whether the second possibility should be `דחי ומרכא` again. The second asks whether Ben's
  bot may change it in chapter 5 at 57:9 and in the doc-notes on 57:9 and 108:3, and says that the reference to Breuer
  would then go. By GitHub's record of the comment's edits, the account `skadish1` made both ticks and changed nothing
  else. That day Ben wrote “I believe Avi recently checked two boxes in”, with the comment's address, and “If you agree,
  please take the appropriate actions based on those checks (approvals).” A Claude Code session wrote the edit files and
  ran them that afternoon. It took the new texts from the old ones: chapter 5's item has the words that it had until
  2026-12-15, which its item on 108:3 has too, and the doc-notes have their words of before 9 November 2025 for the second
  possibility. Ben had not seen the edit summaries.
- **Safety rule:** each `old` occurs exactly once in its live page. The `--no-save` dry runs, about a minute before the
  saves, listed exactly the pages of their edit files. All three pages equalled the mirrors' with the edits applied, code
  point for code point, with one changed line each, so nobody had changed the live pages since the mirrors were made. So
  did the pages of the saving runs, and the live pages, read again after the saves. No other `main_ws_bot.py` process was
  running on the machine.
- **The introduction's mirror:** its run refreshed it. All thirteen mirrored pages were rewritten, and only chapter 5
  changed, by one line. The “Drift list” was empty.
- **The English edition of the introduction:** its section on the Psalms follows the new revision. The item on 57:9 has
  the English of the one on 108:3, as the two have the same Hebrew.
- **The chapters' mirror:** the doc-notes' run had `--no-post-download`, since a refresh was not part of the task. So
  `in/mam-ws/` and what is made from it have the old doc-notes until the next refresh.
  `doc/waiting-on-wikisource-refresh.md` has the English of the new ones.
- **Left as it is:** the doc-note on Psalms 73:1, which cites the same section of Breuer's book for a tarḥa that MAM has;
  and what quotes the old texts as a record, in `doc/intro-doc-audit/`.
- **One-shot:** confirmed 2026-12-31, immediately after the saves: a `--no-save` re-run of each raised
  "Expected 1 occurrence".
- **Edit level:** Raw page text string replacement, chapter-targeted, and page-targeted for the introduction.
- **Runs:** the introduction's save was at 4:35 PM and the doc-notes' at 4:36 PM, New York time. The edit files are in
  `in/mam-ws-bot-edits/`: `intro-ch5-psalm-57-9-dexi.json`, and `note-psalms-57-9-and-108-3-dexi.json` with its
  `.chapters.json` selector. The run artifacts are in the clone `GitRepos2/MAM-basics`. Under
  `.novc/mam-ws-bot-intro-runs/`, the saving run is `20261231-163524-724650-0500` and the dry run
  `20261231-163445-025885-0500`. Under `.novc/mam-ws-bot-real-runs/`, the saving run is `20261231-163557-080088-0500`, the
  dry run `20261231-163500-899863-0500`, and an `--identity-run` that read the live pages again
  `20261231-163630-631560-0500`. The one-shot re-runs raised before they wrote any.

| Page | Revision | Where | It had | It has |
|---|---|---|---|---|
| Chapter 5 of the introduction | [3111779 → 3111946](https://he.wikisource.org/w/index.php?title=%D7%95%D7%99%D7%A7%D7%99%D7%98%D7%A7%D7%A1%D7%98%3A%D7%9E%D7%91%D7%95%D7%90%20%D7%9C%D7%9E%D7%A7%D7%A8%D7%90%20%D7%A2%D7%9C%20%D7%A4%D7%99%20%D7%94%D7%9E%D7%A1%D7%95%D7%A8%D7%94%2F%D7%A4%D7%A8%D7%A7%20%D7%94&diff=3111946&oldid=3111779) | the item on Psalms 57:9 | `(א?=ע֭וּרָֽה* או ע֖וּרָ֥ה): דחי וגעיה*  (סימון מקום הטעם לדחי), או טרחא ומרכא?` | `(א?=ע֭וּרָֽה* או ע֭וּרָ֥ה): דחי וגעיה* או דחי ומרכא? (סימון מקום הטעם לדחי)` |
| Psalms 57 | [2988209 → 3111948](https://he.wikisource.org/w/index.php?title=%D7%AA%D7%94%D7%9C%D7%99%D7%9D%20%D7%A0%D7%96%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111948&oldid=2988209) | 57:9, doc-part 2, at its start | `א?,ל?=ע֖וּרָ֥ה (טרחא ומרכא?); וראו ברויאר, טעמי המקרא, יא.43 עמ' 285 על טרחא ומרכא כשני המשרתים הסמוכים לרביע. וכך נדפס` | `א?,ל?=ע֭וּרָ֥ה (דחי ומרכא?). וכך נדפס` |
| Psalms 108 | [2988260 → 3111949](https://he.wikisource.org/w/index.php?title=%D7%AA%D7%94%D7%9C%D7%99%D7%9D%20%D7%A7%D7%97%2F%D7%98%D7%A2%D7%9E%D7%99%D7%9D&diff=3111949&oldid=2988260) | 108:3, doc-part 2, at its start | `א?=ע֖וּרָ֥ה (טרחא ומרכא?); וראו ברויאר, טעמי המקרא, יא.43 עמ' 285 על טרחא ומרכא כשני המשרתים הסמוכים לרביע. וכך נדפס` | `א?=ע֭וּרָ֥ה (דחי ומרכא?). וכך נדפס` |

## How to look up the original code

All old versions live in the predecessor repo, `bdenckla/trope`. No forest keeps a clone of it
(`in/repo_maintenance_policy.json`, `repos_to_keep_absent`), so read them from a disposable clone
in a scratch directory outside every forest:

```
gh repo clone bdenckla/trope <scratch-directory>/trope
git -C <scratch-directory>/trope show <commit>:py/ws_bot_edit.py        # post-move
git -C <scratch-directory>/trope show <commit>:dir-for-pywikibot/ws_bot_edit.py  # pre-move (earliest)
```

The move from `dir-for-pywikibot/` to `py/` happened at commit `fe60fa6c`,
and from `py/` to `py/ws/` at commit `02f78e90`.
