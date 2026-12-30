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
