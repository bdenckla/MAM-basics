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
