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

### Single letters and corrections in eight quotations from *Meʾorot Natan*: the English

- **Pages:** the accents pages of Genesis 4, 13, 22 and 43, Numbers 10 and 22, and Deuteronomy 2 and 23, page ids
  235918, 235954, 236021, 236109, 236446, 236494, 236559 and 236643. `in/mam-ws-revisions.json` records their revisions,
  and `in/mam-ws/` holds their texts.
- **Waits for:** revisions 3111770 to 3111777, which Ben's bot saved on 2026-12-30, one for each of these chapters, in
  this order. They came nearly two hours after the download of that day's refresh, which brought the revision just
  before each of them.
- **What the revisions do:** each changes one doc-part, which quotes *Meʾorot Natan*. `py/ws/ws_bot_edit_history.md`,
  “2026-12-30 — The single letters and the corrections in eight quotations from *Meʾorot Natan*”, has a table of what
  each had and has. At Genesis 22:13 and Numbers 10:35 an explanation now follows the quotation.
- **Work:**
  1. The `mam-wikisource-refresh` skill, "Revise the doc-notes' English before the mega", finds the eight doc-parts,
     since their Hebrew has changed. The English of six stays word for word: Genesis 4:23, 13:16 and 43:26, Numbers
     22:17, and Deuteronomy 2:10 and 23:2. That of the other two changes:
     - Genesis 22:13: add to the end, right after `and the {h:ס} with a $dagesh>`, this:
       `. The letter {h:ג} is written in the manuscript of ''Meʾorot Natan'', and it is in parentheses in Rafael Zer’s
       edition, apparently to mark that {h:ג} as a superfluous letter; but in our opinion it makes sense as the number
       of $patax marks in the two words (one in {h:נאחז} and two in {h:בסבך}).`
     - Numbers 10:35: `({h:הפ״}) [{h:לפ"}, that is, before it]` becomes `[before it]`, and
       `(like the shape of) [their shape]` becomes `[their shape]`. Add to the end, right after `As is the rule –:>`,
       this: `. In two places the square brackets mark a correction and not an addition: the manuscript of ''Meʾorot
       Natan'' has <{h:הפ״}> in place of [before it], and also <{h:כתמונת}>, “like the shape of”, in place of [their
       shape], apparently by mistake. The corrections are Rafael Zer’s, except that the first there is <{h:לפ״}>, and in
       our opinion that is short for {h:לפניה}, “before it”.`
  2. The check of the English asks for a `why` at each of the eight. The one at Numbers 10:35 stays. Give the others
     these, which at Genesis 43:26, Numbers 22:17 and Deuteronomy 2:10 take the place of one that names the old words:
     - Genesis 4:23: `check 3: the brackets of והא״ [והאל״ף] give the name of the letter, “and the א”`
     - Genesis 13:16: `check 3: the brackets of בז״ [בזי״ן] give the name of the letter, “under the ז”`
     - Genesis 22:13: `check 3: the brackets of ג [=3] say that the letter is a number, “three”`
     - Genesis 43:26: `check 3: the א of א [אל״ף] דגושה is the letter, whose name the brackets give, and not a siglum,
       and במ״ק-ב has the siglum מ״ק-ב after a prefix`
     - Numbers 22:17: `check 3: the brackets of בק״ [בקו״ף] give the name of the letter, “under the ק”`
     - Deuteronomy 2:10: `check 3: the brackets of כ״ [כ״ף] give the name of the letter, “the כ”`
     - Deuteronomy 23:2: `check 3: the brackets of בא״ [באל״ף] give the name of the letter, “with an א”`

  In a rehearsal on a scratch copy of the refreshed data, on 2026-12-30, with these eight chapters alone as they are
  live, the check of the English passed, and so did near-Aleppo's steps, with no review to carry across. Two diffs there
  may surprise: the count of the template `מודגש` in `in/near-aleppo/census/template_inventory.txt` went from 8 to 4,
  and the doc-notes of Deuteronomy 23:2 moved from `A5-Deuter.html` to `A5-Deuter-big-doc.html` in all three editions.
- **Approval:** none is needed. Ben approved the edits on 2026-12-30, in decision 101-8, with each of the eight
  doc-parts whole before him, in Hebrew and in English.
- **Added:** 2026-12-30, by Claude session 101, which ran the bot.

### Ecclesiastes 1:17, where the Leningrad Codex may have either of two spellings: the English

- **Page:** קהלת א/טעמים, the accents page of Ecclesiastes 1, page id 239195. `in/mam-ws-revisions.json` records its
  revision, and `in/mam-ws/` holds its text.
- **Waits for:** revision 3111908, which Ben's bot saved on 2026-12-31. The mirror held revision 3108478 when the bot ran,
  which is the one just before it.
- **What the revision does:** the doc-note at 1:17 now has a question mark at the Leningrad Codex's sign for both spellings,
  and says how the codex may have been corrected. `py/ws/ws_bot_edit_history.md`, “2026-12-31 — Ecclesiastes 1:17”, has a
  table of what it had and has.
- **Work:** the `mam-wikisource-refresh` skill, "Revise the doc-notes' English before the mega", finds the first two
  doc-parts of the doc-note, since their Hebrew has changed. Give them this English, with `@1` and `@2` for the pointed
  words, as in the sheet. Neither needs a `why`:
  - the first: `MAM has the same as {א(ק)}, {ל?}, {ש1}, {ק-מ} (full spelling, with a {h:ו}, and defective, without a {h:ו})`
  - the second: `{ל?} has @1 (full spelling, with a {h:ו}, and full, with a {h:ו}?), and so in Dotan and in WLC. Breuer
    noted that {ל} has @2 (as in most of the manuscripts). The area is blurred, and it is possible that the right leg of the
    {h:ת} was erased to correct the word to defective spelling, so that the {h:ו} serves as the right leg of the {h:ת}.`

  The words from “the {h:ו} serves” on are Ben's own. In a rehearsal on a scratch copy of the data, on 2026-12-31, with this
  chapter alone as it is live, the check of the English passed. Near-Aleppo has no review of this doc-note.
- **Approval:** none is needed. Ben approved the edit on 2026-12-31, in decision 109-5, with the whole doc-note before him,
  in Hebrew and in English.
- **Added:** 2026-12-31, by Claude session 109, which ran the bot.

### Ezra 2:42, where the Leningrad Codex may have either of two spellings: the English

- **Page:** עזרא ב/טעמים, the accents page of Ezra 2, page id 239338. `in/mam-ws-revisions.json` records its revision, and
  `in/mam-ws/` holds its text.
- **Waits for:** revision 3111935, which Ben's bot saved on 2026-12-31. The mirror held revision 2988426 when the bot
  ran, which is the one just before it.
- **What the revision does:** the first doc-part of the doc-note on the name at 2:42 now has the Leningrad Codex's sign too,
  with a question mark, since the codex may have MAM's spelling. Nothing else on the page has changed.
  `py/ws/ws_bot_edit_history.md`, “2026-12-31 — Four more places”, has a table of what it had and has.
- **Work:** the `mam-wikisource-refresh` skill, "Revise the doc-notes' English before the mega", finds that doc-part, since
  its Hebrew has changed. Give it this English, which needs no `why`:
  `MAM has the same as {ל?}, {ק-מ}, {ב1}, the Masorah of {ל}, Tiberian Masoretic notes and the printed tradition`. That is
  the old English with `{ל?}, ` added. Near-Aleppo has no review of this doc-note.
- **Approval:** none is needed. Ben approved the edit on 2026-12-31, in decision 109-7, with the whole doc-note before him,
  in Hebrew and in English.
- **Added:** 2026-12-31, by Claude session 109, which ran the bot.

### Psalms 57:9 and 108:3, where the second possibility for the Aleppo Codex is deḥi and merkha again: the English, and two of near-Aleppo's reviews

- **Pages:** תהלים נז/טעמים and תהלים קח/טעמים, the accents pages of Psalms 57 and 108, page ids 238474 and 238678.
  `in/mam-ws-revisions.json` records their revisions, and `in/mam-ws/` holds their texts.
- **Waits for:** revisions 3111948 and 3111949, which Ben's bot saved on 2026-12-31, one for each of these chapters, in
  this order. The mirror held revisions 2988209 and 2988260 when the bot ran, which are the ones just before them.
- **What the revisions do:** in the second doc-part of each doc-note, the second possibility for the Aleppo Codex is a
  deḥi and a merkha, where it was a tarḥa and a merkha, and a reference to Breuer's book is gone.
  `py/ws/ws_bot_edit_history.md`, “2026-12-31 — Psalms 57:9 and 108:3”, has a table of what each had and has.
- **Work:**
  1. The `mam-wikisource-refresh` skill, "Revise the doc-notes' English before the mega", finds the two doc-parts, since
     their Hebrew has changed. Give them this English, with `@1` for the pointed word, as in the sheet. Neither needs a
     `why`:
     - Psalms 57:9: `{א?}, {ל?} have @1 (with $dexi and $merkha?). And so it is printed in Breuer’s Jerusalem Crown, and likewise in Mechon Mamre.`
     - Psalms 108:3: `{א?} has @1 (with $dexi and $merkha?). And so it is printed in Breuer’s Jerusalem Crown, and likewise in Mechon Mamre.`
  2. The mega's step `near-aleppo-build` sets near-Aleppo's reviews `D1-Psalms 57:9 note 1 נוסח` and
     `D1-Psalms 108:3 note 1 נוסח` back to pending, and stops. Neither review depends on the change, so carry both across
     with the new clauses, as the skill's `references/dependent-refresh.md` says under "Checks that a text change can trip".

  In a rehearsal on a scratch copy of the data, on 2026-12-31, with these two chapters alone as they are live, both steps
  worked. The check of the English passed, and so did near-Aleppo's build. In near-Aleppo's data only these two doc-notes
  changed.
- **Approval:** none is needed. Avi approved the change on 2026-12-31, in #397, and Ben had his bot make it that day.
- **Added:** 2026-12-31, by Claude session 114, which ran the bot.
