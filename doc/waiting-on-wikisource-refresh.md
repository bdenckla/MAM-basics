# Work waiting on a Wikisource refresh

State: live

Each item below can be done only once MAM-basics' mirror of MAM's Hebrew Wikisource chapter and
special pages, `in/mam-ws/`, `in/mam-ws-revisions.json` and `in/mam-ws-special/`, holds a named
revision. The `mam-wikisource-refresh` skill, "Work waiting on a refresh", has every refresh read
this list. An item is due once the committed mirror holds its revision or a later revision of its
page. Do a due item as it says, and delete it from this list in the commit that completes it. Until
then, it stays here. An item headed “At every refresh” is due each time, and stays here until the end
that it names.

Add an item here, not to a session's or a commander's notes, whenever work must wait for the
mirror to take a revision. Give everything a fresh session needs: the page and where the mirror
records it, the revision, what the revision does, the work, and whose approval the work needs.
The separately mirrored MAM introduction, `in/mam-ws-intro/`, has its own refresh procedure, which
does not read this list.

## Items

### The near-Aleppo page on Genesis 43:28: bring its copy of MAM's doc-note up to date

- **Page:** בראשית מג/טעמים, the accents page of Genesis 43, page id 236109.
  `in/mam-ws-revisions.json` records its revision under Genesis, chapter מג, and
  `in/mam-ws/A1-Genesis.json` holds its text.
- **Waits for:** revision 3111211, which Ben's bot saved on 2026-12-28. The mirror holds revision
  3079388.
- **What the revision does:** together with revision 3110544 before it, it corrects two slips in the
  second doc-part of the doc-note at Genesis 43:28. Revision 3110544, by Avi Kadish, corrects a siglum,
  where `ל,לו,ק3` becomes `ל,ל1,ק3`. `doc/sigil-decoding.md`, "Sigla that are slips", has Avi's word
  on it. The bot's revision corrects a word, where `ביח באות` becomes `ביחד באות`. It is item 14 of #428.
- **Work:** do it before the mega, which stops at its step `near-aleppo-html` until this is done.
  `py/near_aleppo/doc_genesis_ketiv.py` has a copy of the doc-note, `NOTE_BODY`, and raises "Recheck
  the Genesis 43:28 decision against its exact sources" when MAM's doc-note is not the same.
  1. Compare the refreshed doc-note with the copy. If these two corrections are the only differences,
     make them in `NOTE_BODY` too. In the summary below it, write `for {ל}, {ל1} and {ק3}:`, without the
     addition on the slip, which the source has as `{{added|…}}`.
  2. Run `./.venv/Scripts/python.exe py/main_near_aleppo.py --html`. Only that sentence of
     `gh-pages/near-aleppo/ketiv-qere-genesis-43-28.html` should change, as a rehearsal on a scratch
     copy of the data showed on 2026-12-25. The page does not show the bot's word.
- **Approval:** none is needed if these two corrections are the only differences. Ben approved the bot's
  word for this copy too on 2026-12-28, in decision 76-1. The page's pointed ketiv is an editorial
  decision inferred from this doc-note, so any other difference goes to Ben first.
- **Added:** 2026-12-25, by Claude session 62, which found the check while it compared the page's
  English with `MAM-doc-notes-en/`. Brought up to date on 2026-12-28, after the bot's correction.

### near-Aleppo's copy of MAM's doc-note on Jeremiah 31:34: delete a stray apostrophe

- **Page:** ירמיהו לא/טעמים, the accents page of Jeremiah 31, page id 237690.
  `in/mam-ws-revisions.json` records its revision under Jeremiah, chapter לא, and
  `in/mam-ws/C2-Jeremiah.json` holds its text.
- **Waits for:** revision 3111508, which Ben's bot saved on 2026-12-29. The mirror holds revision
  3092656.
- **What the revision does:** it deletes an apostrophe that stands for nothing from the doc-note at
  Jeremiah 31:34, where `'" (ל"ב כ"ה)` becomes `" (ל"ב כ"ה)`.
- **Work:** do it before the mega, which stops at its step `near-aleppo-build` until this is done.
  `py/near_aleppo/aleppo_availability.py` has the doc-note word for word in `_CLAUSE_KINDS`, with
  `_Kind.TORN_START`, and raises "unrecognized Aleppo coverage clause" when MAM's doc-note is not the
  same.
  1. Compare the refreshed doc-note with the copy. If the apostrophe is the only difference, delete it
     from the copy too, with the backslash before it.
  2. Run `./.venv/Scripts/python.exe py/main_near_aleppo.py --build`, and then the same with `--html`.
     At Jeremiah 31:34 one line of `out/near-aleppo/plus/C2-Jeremiah.json` and one of
     `gh-pages/near-aleppo/edition/C2-Jeremiah.html` should change, each only by the apostrophe, as a
     rehearsal on a scratch copy of the data showed on 2026-12-29.
- **Approval:** none is needed if the apostrophe is the only difference. Ben approved its deletion on
  2026-12-29, in decision 96-1.
- **Added:** 2026-12-29, by Claude session 96, which ran the bot.

### The English of the doc-notes on Genesis 43:12 and Jeremiah 31:34

- **Pages:** בראשית מג/טעמים and ירמיהו לא/טעמים, the accents pages of Genesis 43 and Jeremiah 31, page
  ids 236109 and 237690. The two items above say where the mirror records them.
- **Waits for:** revisions 3111507 and 3111508, which Ben's bot saved on 2026-12-29. The mirror holds
  revisions 3079388 and 3092656.
- **What the revisions do:** at Genesis 43:12, the first doc-part has `ג"` where it had `ג''`. At
  Jeremiah 31:34, the doc-note loses a stray apostrophe.
- **Work:** the `mam-wikisource-refresh` skill, "Revise the doc-notes' English before the mega", finds
  both doc-parts, since their Hebrew has changed. In the English of Genesis 43:12, `{h:ג'}` becomes
  `{h:ג}`. The English of Jeremiah 31:34 stays word for word.
- **Approval:** none is needed. Ben approved both corrections on 2026-12-29, in decision 96-1.
- **Added:** 2026-12-29, by Claude session 96, which ran the bot.

### The English of the other doc-parts that Ben's bot and Avi changed from 2026-12-24 to 2026-12-29

- **Pages:** the accents pages of the chapters named below. `in/mam-ws-revisions.json` records their
  revisions, and `in/mam-ws/` holds their texts.
- **Waits for:** the revisions of these changes. `py/ws/ws_bot_edit_history.md` has the numbers of the
  bot's. Those of Avi Kadish's are not recorded here.
- **What the revisions do, and what the English then needs:**
  1. Deuteronomy 14:21, 2 Kings 17:13, Lamentations 4:16 and 2 Chronicles 35:9: the bot corrected a slip
     in each, and two in the first doc-part of 2 Kings 17:13. The hovers on these slips go. Deuteronomy
     14:21 has none.
  2. Genesis 40:1 and 46:19, Numbers 15:38 and 32:20, 2 Kings 20:11, Zephaniah 3:10 and Daniel 3:24: the
     bot corrected a slip in each on 2026-12-27 (63-6). Their hovers go.
  3. Genesis 43:28, Exodus 8:21 and Leviticus 27:28: Avi corrected the slips of #416. Their hovers go. At
     Leviticus 27:28 there are two such doc-parts, and both also name more manuscripts now.
  4. Genesis 41:50, Exodus 20:3 and 21:35 and Leviticus 16:21: Avi edited them on 2026-12-25. The new Hebrew
     names the Heidenheim edition, the Letteris edition and `א-צילום`, which the shared tables have already.
  5. The 64 verses in the tables of the bot's history under “2026-12-28 — Slips in the doc-notes on the Torah
     and the Prophets”: the bot corrected 66 slips. The English stays word for word, but for two verses. At
     Genesis 41:33 the hover on the slip goes, and at 1 Kings 3:20 the quoted `{h:מערבי}` becomes
     `{h:מערבאי}`. The `why` goes at Exodus 34:7, Numbers 10:36, Deuteronomy 4:42 and Joshua 1:7, where the
     sigla now have their commas and gershayim. At Numbers 33:9 a siglum changes too, by Avi's edit for #423.
  6. Genesis 6:16 and 27:46, Leviticus 25:10, Deuteronomy 2:10, Joshua 21:22, 1 Samuel 14:49 and 2 Samuel
     7:22: Avi corrected slips of #428 and #429 by hand on 2026-12-27, two of them at Joshua 21:22, and
     reworded some of these doc-parts. The `why` at Joshua 21:22 goes.
  7. Leviticus 25:7 and 26:28; Numbers 7:60, 10:8 and 21:4; Deuteronomy 1:33, 2:20, 4:40, 9:3 and 28:49;
     Zechariah 4:11; Ecclesiastes 5:7; Daniel 4:23, 4:24 and 7:27; Nehemiah 13:13; 1 Chronicles 10:2: Avi
     edited them by 2026-12-28 for #423, mostly their lists of sources. At Deuteronomy 9:3 the Hebrew no
     longer names דותן twice, so the hover on “WLC” goes.
  8. Numbers 8:18 and 26:23, Ezekiel 40:26, Zechariah 12:11, Psalms 118:25 and Daniel 3:25: the bot corrected
     a slip in each on 2026-12-29 (92-3). The English stays word for word.
  9. Genesis 41:50, Exodus 21:35, Numbers 21:4 and Deuteronomy 2:10, which are above too: the siglum א(ס) now
     stands inside the signs < and >. So the English says `{א(ס)} has …` there, and its
     `{{added|{א(ס)}:}}` goes (90-5).
- **Work:** the `mam-wikisource-refresh` skill, "Revise the doc-notes' English before the mega", finds all
  these doc-parts, since their Hebrew has changed, and says how to revise them. The list above has what is
  known of each in advance. The items on Genesis 43:12 and Jeremiah 31:34, above, and on brackets, below,
  have more doc-parts, and the refresh can bring changes that no item has.
- **Approval:** none is needed. Ben approved his bot's corrections before each run, and the others are
  Avi's own.
- **Added:** 2026-12-30, by Claude session 95. The list was in `doc/PLAN-english-doc-notes.md`, which Ben
  closed that day, by decision 95-1.

### near-Aleppo's table of maqaf differences: a siglum has left the list at 1 Chronicles 10:2

- **Page:** דברי הימים א י/טעמים, the accents page of 1 Chronicles 10, page id 239464.
  `in/mam-ws-revisions.json` records its revision under 1Chronicles, chapter י, and
  `in/mam-ws/FC-1Chronicles.json` holds its text.
- **Waits for:** revision 3111160, in which Avi Kadish did item 11 of #423. The mirror holds revision
  2988457.
- **What the revision does:** the second doc-part of the doc-note at 1 Chronicles 10:2 begins `א,ל=`,
  where it had `א,ל,ש2?=`.
- **Work:** do it before the mega, which stops at its step `near-aleppo-build` until this is done. In
  `py/near_aleppo/phase3_policies.py`, `_MAQAF_READINGS` names that doc-part by its exact list of sigla,
  and `_maqaf_note` raises "maqaf-differing codex clause heads not in the policy table" when MAM's
  doc-note has another list.
  1. Compare the refreshed doc-part with the old one. If `,ש2?` is all that has gone, change `א,ל,ש2?` to
     `א,ל` in the table.
  2. The step then sets near-Aleppo's review of this doc-note back to pending, as it does with every
     changed doc-note that the ledger has. The review does not depend on ש2, so carry it across, with the
     same change in its near-Aleppo clause.

  In a rehearsal on a scratch copy of the data, on 2026-12-30, with the changes to near-Aleppo at Genesis
  43:28 and Jeremiah 31:34 above made too, near-Aleppo's word at 1 Chronicles 10:2 stayed as it is, and no
  other code stopped the build. With the pages as they were on 2026-12-29, 29 reviews were pending.
- **Approval:** none is needed if `,ש2?` is all that has gone. The table takes from the doc-part that the
  Aleppo Codex has a maqaf there, and the doc-part still says so.
- **Added:** 2026-12-30, by Claude session 93, which rehearsed the refresh for the next item.

### Brackets changed in 19 doc-parts: their English, and four of near-Aleppo's reviews

- **Pages:** the accents pages of 15 chapters: Genesis 2, 7, 41 and 45; Leviticus 20; Numbers 32;
  1 Samuel 14; Jeremiah 11; Psalms 18; Job 5; Song of Songs 3; Esther 9; Daniel 3 and 7; and Nehemiah 7.
  `in/mam-ws-revisions.json` records their revisions, and `in/mam-ws/` holds their texts.
- **Waits for:** revisions 3111520 to 3111534, which Ben's bot saved on 2026-12-29, one for each of these
  chapters. `py/ws/ws_bot_edit_history.md` has them in a table, with the revisions before them, under
  “2026-12-29 — Square and round brackets in the doc-notes”.
- **What the revisions do:** they change 26 pairs of brackets, 15 from round to square and 11 from square
  to round. `doc/square-and-round-brackets-in-doc-notes.md` has each pair.
- **Work:**
  1. In `py/doc_notes_en/hebrew_side.py`, `_is_a_siglum` takes ג for a siglum only before `=` or `(`. Add
     `[`, because the second doc-part of Psalms 18:46 now begins `ג[לאחר תיקון]=`. The comment above
     `_NUMBER_NOT_SIGLUM` quotes it with round brackets, so change that too. Without this,
     `py/main_doc_notes_en.py check` finds a problem at that verse.
  2. The `mam-wikisource-refresh` skill, "Revise the doc-notes' English before the mega", finds the 19
     doc-parts, since their Hebrew has changed. Change the same brackets in the English, which is all that
     17 of them need. At Genesis 41:50 and 1 Samuel 14:49, Avi Kadish has changed words of the Hebrew
     too, on 2026-12-25 and 2026-12-27.
  3. The mega's step `near-aleppo-build` sets near-Aleppo's reviews of 1 Samuel 14:49, Jeremiah 11:10,
     Daniel 3:5 and Daniel 7:4 back to pending, and stops. No review depends on a bracket, so carry the
     four across, as the skill's `references/dependent-refresh.md` says under "Checks that a text change
     can trip". In a rehearsal on a scratch copy of the data, on 2026-12-29, the build passed once the
     four had the new brackets.
- **Approval:** none is needed. Ben approved the corrections on 2026-12-29, in decision 93-3.
- **Added:** 2026-12-29, by Claude session 93, which ran the bot.

### A sigil changed at Psalms 80:16: the English, and near-Aleppo's review

- **Page:** תהלים פ/טעמים, the accents page of Psalms 80, page id 238566. `in/mam-ws-revisions.json` records its
  revision under Psalms, chapter פ, and `in/mam-ws/D1-Psalms.json` holds its text.
- **Waits for:** revision 3111536, which Ben's bot saved on 2026-12-30. The mirror holds revision 3099195.
- **What the revision does:** the second doc-part of the doc-note at Psalms 80:16 begins `א,ל,ש1,ק-מ=`, where it
  had `א,ל,ש1,ת=`.
- **Work:**
  1. The `mam-wikisource-refresh` skill, "Revise the doc-notes' English before the mega", finds the
     doc-part, since its Hebrew has changed. Its `fill` command writes the English, in which `{ת}` becomes
     `{ק-מ}` and nothing else changes. Until then `gh-pages/MAM-with-engdoc/D1-Psalms.html` explains the ת
     of this doc-part as leaves from the Cairo Genizah, which it is only at Psalms 18:46 and 49:15.
  2. The mega's step `near-aleppo-build` sets near-Aleppo's review `D1-Psalms 80:16 note 1 נוסח` back to
     pending, and stops. The review does not depend on the sigil, so carry it across, with `ק-מ` for `ת` in
     its near-Aleppo clause, as the skill's `references/dependent-refresh.md` says under "Checks that a
     text change can trip".

  In a rehearsal on a scratch copy of the data, on 2026-12-30, the build passed once the review was carried
  across. One line changed in each of the pages of Psalms in MAM with doc, in MAM-with-engdoc and in the
  near-Aleppo edition.
- **Approval:** none is needed. Ben approved the edit on 2026-12-30, in decision 99-2.
- **Added:** 2026-12-30, by Claude session 99, which ran the bot.

### Small slips at Genesis 49:30, Numbers 31:16 and Ezekiel 40:24: the English, and near-Aleppo's reviews

- **Pages:** בראשית מט/טעמים, במדבר לא/טעמים and יחזקאל מ/טעמים, the accents pages of Genesis 49, Numbers 31 and
  Ezekiel 40, page ids 236133, 236530 and 237934. `in/mam-ws-revisions.json` records their revisions, and
  `in/mam-ws/` holds their texts.
- **Waits for:** revisions 3111638, 3111639 and 3111640, which Ben's bot saved on 2026-12-30. The mirror holds
  revisions 3007972, 2987734 and 3008026.
- **What the revisions do:** at Genesis 49:30, the phrase that the second doc-part quotes from the printed tradition
  and Koren loses the merkha of its first word. At Numbers 31:16, the double quotes around על in the second doc-part
  become straight. At Ezekiel 40:24, the word in parentheses in the second doc-note loses the yod before its last
  letter. The revision of Ezekiel 40 also has the bot's correction of 2026-12-29 at 40:26, which the item on the
  English of the other doc-parts has above.
- **Work:**
  1. The `mam-wikisource-refresh` skill, "Revise the doc-notes' English before the mega", finds the three doc-parts,
     since their Hebrew has changed. In the English of Genesis 49:30 and Ezekiel 40:24, the quoted Hebrew changes as
     it does in the doc-note, and nothing else does. The English of Numbers 31:16 stays word for word.
  2. The mega's step `near-aleppo-build` sets near-Aleppo's reviews `C3-Ezekiel 40:24 note 2 נוסח` and
     `C3-Ezekiel 40:26 note 1 נוסח` back to pending, and stops. Neither review depends on the change, so carry both
     across, as the skill's `references/dependent-refresh.md` says under "Checks that a text change can trip". In the
     clause of 40:24, delete the last sentence of the reason, which says that the doc-note still has the yod.
     near-Aleppo's own word has had none since 2026-12-30.

  In a rehearsal on a scratch copy of the data, on 2026-12-30, the build passed once the two were carried across. In
  near-Aleppo's data only these three doc-notes and the one at Ezekiel 40:26 changed.
- **Approval:** none is needed. Ben approved the corrections on 2026-12-30, in decision 92-5.
- **Added:** 2026-12-30, by Claude session 92, which ran the bot.

### Two new templates in eight doc-notes: the claims, the grammar locks, the English and two of near-Aleppo's reviews

- **Pages:** the accents pages of eight chapters: Genesis 41, Jeremiah 46, Hosea 6, Song of Songs 2 and 5, Esther 8
  and 9, and Daniel 3. `in/mam-ws-revisions.json` records their revisions, and `in/mam-ws/` holds their texts.
- **Waits for:** revisions 3111643 to 3111648 and 3111651 to 3111653, which Ben's bot saved on 2026-12-30.
  `py/ws/ws_bot_edit_history.md` has them in two tables, with the revisions before them, under “2026-12-30 — A
  template for the sigils in quotations from scholars' books, and a word at Daniel 3:5” and “2026-12-30 — A template
  for a letter that a doc-note draws attention to”.
- **What the revisions do:** in five doc-notes, each sigil in a quotation goes into the new template `מ:כינוי בציטוט`,
  26 in all. In three, each letter that the doc-note draws attention to goes into the new template `מ:אות לתשומת לב`,
  seven in all. At Daniel 3:5, `שתיקת מסורה` becomes `שתיקת המסורה`.
- **Before the download:** the clone needs commit 34277ffc6 or a later one. Without it our programs do not know the
  templates, and the download stops.
- **Work:** the download stops in any case, once it has written the chapters, at “Expanded stack grammar violation in
  parser stage”. Do steps 1 and 2 then, in commits of their own. After them `py/main_parse.py ws` passes, and the
  refresh goes on.
  1. Tell the pages on MAM-parsed-plus about both templates, as commit 127b8f2a3 did for `צבע גופן`, in the same four
     files: `py/author_misc/mp_cmn_rows_other.py`, `py/author_misc/mp_body_shared.py`, `py/author_misc/mpplus_body.py`
     and `py/verify_mp/verifiers_templates.py`. The claims are `mp.plus.templates.quoted-sigil.only-in-docnote-param2`
     and `mp.plus.templates.attention-letter.only-in-docnote-param2`. The rows go after that of `צבע גופן`:
     - `מ:כינוי בציטוט`: “The sigil of a manuscript or of a printed edition inside a quotation from a scholar’s book,
       within the notes argument (param 2) of נוסח. Param 1 is the sigil.”
     - `מ:אות לתשומת לב`: “A letter that the note draws attention to, within the notes argument (param 2) of נוסח.
       Param 1 is the letter, with its points if it is pointed.”
  2. Write the two grammar locks, as commits 68bbead28 and eb1c29137 did for `צבע גופן`. For each template, each lock
     gains one edge and two ordering constraints, and it loses nothing:

     ```powershell
     ./.venv/Scripts/python.exe py/main_parse.py ws --write-parser-stage-grammar-lock
     ```

     ```powershell
     ./.venv/Scripts/python.exe py/main_tmpl_survey.py --write-expanded-stack-grammar-lock
     ```
  3. The `mam-wikisource-refresh` skill, "Revise the doc-notes' English before the mega", finds the eight doc-parts,
     since their Hebrew has changed.
     - Hosea 6:11 gets `{attention:כְּ}שׁוּבִ֖י`, and Esther 9:2 gets `{attention:בִּ}פְנֵיהֶ֔ם`.
       Esther 8:11 gets `{h:{attention:ב}פניהם}` once,
       and `{h:{attention:ו}להרג}` and `{h:{attention:ל}פניהם}` twice each. Nothing else changes in the three.
     - The English of the other five stays word for word. The entry of Song of Songs 2:7 loses its `why`. That of Song
       of Songs 5:2 keeps only “check 3: ו is the letter here, not the siglum”, and that of Daniel 3:5 only “check 3:
       each lone ו is the letter, not the siglum”. The check sees each sigil now.
  4. The mega's step `near-aleppo-build` sets near-Aleppo's reviews `E1-Song of Songs 2:7 note 1 נוסח` and
     `F1-Daniel 3:5 note 1 נוסח` back to pending, and stops. Both reviews show MAM's whole doc-note, and neither
     depends on the change, so carry both across with the new clauses, as the skill's
     `references/dependent-refresh.md` says under "Checks that a text change can trip". The item on brackets above has
     Daniel 3:5 too.

  On Ben's laptop, scratch scripts in `~/GitRepos/MAM-basics/.novc/three-small-things/` do this work. Each takes the
  root of the clone to change: `claims_at_the_refresh_96.py` and then `claims_letter_at_the_refresh_96.py`, with
  `--write`, for step 1, after which `mpplus_body.py` needs Black; and `english_at_the_refresh_96.py`, after the
  command `sheet` for each of the six books, for step 3. It writes a draft for each book that the command `take`
  reads.

  In a rehearsal on a scratch copy of the data, on 2026-12-30, with the live pages of the eight chapters, all four
  steps worked, and the build passed once both reviews were carried across. Both lists in `out/render-tags-unused/`
  lose `mam-quoted-sigil` and `mam-letter-attention`, and `out/sigil-inventory.json` loses tokens such as `בק-מ` and
  `לל12`, in which a prefix or another sigil had run together with a sigil.
- **Approval:** none is needed. Ben approved the edits on 2026-12-30, in decisions 96-2, 96-7 and 96-8, and how our
  editions show the templates in 96-6 and 96-8.
- **Added:** 2026-12-30, by Claude session 96, which ran the bot.

### One word corrected at Genesis 12:8 and 26:15 and at Exodus 32:2, 32:3 and 33:11: the English, and the list of ḥataf notes

- **Pages:** בראשית יב/טעמים, בראשית כו/טעמים, שמות לב/טעמים and שמות לג/טעמים, the accents pages of Genesis 12 and 26
  and Exodus 32 and 33, page ids 235950, 236040, 236265 and 236269. `in/mam-ws-revisions.json` records their revisions,
  and `in/mam-ws/` holds their texts.
- **Waits for:** revisions 3111659, 3111660, 3111662 and 3111663, which Ben's bot saved on 2026-12-30. The mirror holds
  revisions 2987598, 2987613, 3007976 and 2987669.
- **What the revisions do:** each corrects one word in a quotation from *Meʾorot Natan*. At Genesis 12:8, `שוא נא`
  becomes `שוא נע`. At Genesis 26:15, `והוא`, “and it”, becomes `והואו`, “and the vav”. At the three verses of Exodus,
  `חתף` becomes `חטף`.
- **Work:**
  1. The `mam-wikisource-refresh` skill, "Revise the doc-notes' English before the mega", finds the five doc-parts,
     since their Hebrew has changed. In the English of Genesis 26:15, `Yes, and it is without a $meteg` becomes
     `Yes, and the {h:ו} without a $meteg`. The English of the other four stays word for word.
  2. The mega's step `explicit-xataf` finds the word `חטף` in the doc-notes on Exodus 32:2 and 32:3 now, so
     `out/explicit-xataf-extras.json` gains both, as "uncategorized". Give each an entry in
     `in/explicit-xataf-extras-annotations.json`, before that of Exodus 33:11, with the word as the output has it and
     the category "uncertain-xataf", as there. The summary for each is “Question: ḥataf pataḥ in resh? Answer: no,
     shewa only.” The entry of Exodus 33:11 has “in shin”, which is a slip: the shewa is in the resh there too. So
     correct that word.

  In a rehearsal on a scratch copy of the data, on 2026-12-30, with the live pages of the four chapters, both steps
  worked. near-Aleppo's build passed, and none of its reviews reopened.
- **Approval:** none is needed. Ben approved the corrections on 2026-12-30, in decision 101-3.
- **Added:** 2026-12-30, by Claude session 101, which ran the bot.

### The audit of the Introduction: record two cases that #423 settled

- **Pages:** במדבר י/טעמים and דברים א/טעמים, the accents pages of Numbers 10 and Deuteronomy 1, page
  ids 236446 and 236555. `in/mam-ws-revisions.json` records their revisions under Numbers, chapter י,
  and Deuteronomy, chapter א. `in/mam-ws/A4-Numbers.json` and `in/mam-ws/A5-Deuter.json` hold their texts.
- **Waits for:** the revisions of 2026-12-28 in which Avi Kadish did items 4 and 6 of #423. Their
  numbers are not recorded here. The mirror holds revisions 2990906 and 2987740.
- **What the revisions do:** the doc-note at Numbers 10:8 had the siglum of Firkovich B17 on both sides
  of the question whether an atom has a meteg, and the one at Deuteronomy 1:33 had that of Sassoon 1053
  on both. A Claude session confirmed on #423, on 2026-12-28, that Avi corrected both.
- **Work:** in `doc/intro-doc-audit/human-review.json`, the cases `NUM-10-8-B17-METEG` and
  `DEUT-1-33-SASSOON-METEG` still ask which side is right. Say in each what the doc-note has now and which
  revision made the change, move it to the section `tracked` with `issue_number` 423, and add #423 to the
  list of tracked issues in that folder's `README.md`. Then rebuild the page as its `RUNBOOK.md` says.
- **Approval:** none is needed to record what the issue settled.
- **Added:** 2026-12-28, by Claude session 70, which recorded Ben's decisions of that day in the audit.

### At every refresh: mark what is done in the doc-note issues, #423 to #430

- **Due:** at every refresh, until all eight issues are closed. Then delete this item.
- **What the issues are:** 186 changes to doc-notes and 10 questions about them, for Avi Kadish, each
  with a number and a checkbox. The eight took the place of #418 on 2026-12-26, by Ben's decision 56-3
  that day: “follow all of your recommendations in the decision document”. Six of the changes joined
  #425 and #426 on 2026-12-27, by his decision 63-6.
- **Work:**
  1. Read the issues that are still open, with their comments. Compare an item with its doc-note in
     the refreshed mirror if the refresh changed that doc-note, or if the item is ticked but has no
     mark.
  2. Mark what you find, with the date of the marking in place of the date in these samples:
     - a change that is done: tick the box, end the item with `**Confirmed 2027-01-05.**`, and move its
       line into a collapsed `<details>` block, “Done and confirmed”, under its heading;
     - a question that Avi has answered: the same, with `**Answered 2027-01-05.**`;
     - a change that Avi says is not needed: the same, with `**No change needed, 2027-01-05.**`;
     - a change that is done only in part, or an item of #423 to #427 that is ticked but not done: leave
       the box empty, and end the item with the date, what is done and what the doc-note still has;
     - an item of #428 to #430, the lists of plain slips, that Avi has ticked, but whose change is not
       made: leave the tick. It says that Ben's bot may make the change, as Avi wrote on #428 and #429 on
       2026-12-27. Name the item in the refresh's report.
  3. Edit with `py/main_github_issue_edit.py`. The `github-issues` skill, “An issue that asks for many
     changes”, says what to do with the “Edited on” line.
  4. Two items ask what another issue asks too, so one answer settles both: item 12 of #425 and
     question 1 of #419, and item 11 of #427 and question 2 of #420.
  5. An answer to a question of #424 can change our English even where the Hebrew stays the same. Questions
     1 to 4 are about sigla, and question 7 is about the English at 2 Kings 17:31. Question 1 is also about
     the one doc-part that has no English, the first on Exodus 36:21. Once Avi has answered it, give that
     doc-part its English, as `MAM-doc-notes-en/README.md`, “The doc-part on Exodus 36:21”, says.
  6. Write no comment on the issues unless Ben asks for one, since a comment can send Avi an email.
     When every item of an issue is done, answered or not needed, close the issue with a comment that
     says so. Name in the refresh's report the issues that are left, since Ben decides when Avi gets
     the next one.
- **Approval:** none is needed for these marks, which Ben approved in advance on 2026-12-26, in
  decision 56-1.
- **Added:** 2026-12-26, by Claude session 56, which divided #418.

### Small slips at Deuteronomy 25:19, Esther 8:11, Lamentations 4:3 and Daniel 5:10: the English, and two of near-Aleppo's reviews

- **Pages:** דברים כה/טעמים, אסתר ח/טעמים, איכה ד/טעמים and דניאל ה/טעמים, the accents pages of Deuteronomy 25, Esther
  8, Lamentations 4 and Daniel 5, page ids 236651, 239272, 235987 and 239301. `in/mam-ws-revisions.json` records their
  revisions, and `in/mam-ws/` holds their texts.
- **Waits for:** revisions 3111766 to 3111769, which Ben's bot saved on 2026-12-30, one for each of these chapters, in
  this order. They came an hour after the download of that day's refresh. The mirror held revisions 2987764, 3008239,
  3101000 and 2988417 when the bot ran, and that refresh brings 3111240, 3111652 and 3110651 for the first three.
- **What the revisions do:** at Deuteronomy 25:19, in the last doc-part, the title of an article by Mordechai
  Breuer begins with `מקראות`, where it had `ספקות`. The link to the article, there and in the doc-part of Esther
  8:11 on the Ashkenazic scrolls, has the address `https://kitveyet.herzog.ac.il/vtc/tvunot/mega10_broyer.pdf`,
  where it had `https://www.herzog.ac.il/vtc/tvunot/mega10_broyer.pdf`. In the second doc-part of Lamentations 4:3,
  the word `ספרדים` becomes `הספרדים`, and in that of Daniel 5:10, `קרובה` becomes `קרוב`.
- **Work:**
  1. The `mam-wikisource-refresh` skill, "Revise the doc-notes' English before the mega", finds the four doc-parts,
     since their Hebrew has changed.
     - Deuteronomy 25:19: the title loses its `{{corrected|…}}`, and the link gets the new address. So the English has
       `[“Verses That Can Be Resolved”](https://kitveyet.herzog.ac.il/vtc/tvunot/mega10_broyer.pdf)`. The `why` stays.
     - Esther 8:11: the link gets the new address, and nothing else changes.
     - Lamentations 4:3 and Daniel 5:10: the English stays word for word.
  2. The mega's step `near-aleppo-build` sets near-Aleppo's reviews `E3-Lamentations 4:3 note 1 נוסח` and
     `F1-Daniel 5:10 note 1 נוסח` back to pending, and stops. Neither review depends on the change, so carry both
     across with the new clauses, as the skill's `references/dependent-refresh.md` says under "Checks that a text change can trip".

  In a rehearsal on a scratch copy of the data, on 2026-12-30, with these four corrections alone, both steps worked.
  The check of the English passed, and so did near-Aleppo's build. In near-Aleppo's data only these four doc-notes
  changed.
- **Approval:** none is needed. Ben approved the corrections on 2026-12-30, in decision 106-2.
- **Added:** 2026-12-30, by Claude session 106, which ran the bot.
