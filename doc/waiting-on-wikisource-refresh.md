# Work waiting on a Wikisource refresh

State: live

Each item below can be done only once MAM-basics' mirror of MAM's Hebrew Wikisource chapter and
special pages, `in/mam-ws/`, `in/mam-ws-revisions.json` and `in/mam-ws-special/`, holds a named
revision. The `mam-wikisource-refresh` skill, "Work waiting on a refresh", has every refresh read
this list. An item is due once the committed mirror holds its revision or a later revision of its
page. Do a due item as it says, and delete it from this list in the commit that completes it. Until
then, it stays here.

Add an item here, not to a session's or a commander's notes, whenever work must wait for the
mirror to take a revision. Give everything a fresh session needs: the page and where the mirror
records it, the revision, what the revision does, the work, and whose approval the work needs.
The separately mirrored MAM introduction, `in/mam-ws-intro/`, has its own refresh procedure, which
does not read this list.

## Items

### MAM-basics #316: record its application in the Introduction and doc-note audit

- **Page:** דברים ו/טעמים, the accents page of Deuteronomy 6, page id 236575.
  `in/mam-ws-revisions.json` records its revision under Deuteronomy, chapter ו, and
  `in/mam-ws/A5-Deuter.json` holds its text.
- **Waits for:** revision 3108622, which skadish1 (Avi Kadish) made and
  [reported done](https://github.com/bdenckla/MAM-basics/issues/316#issuecomment-7758697725) on
  2026-12-16. The mirror's refresh of 2026-12-14 holds revision 2987745.
- **What the revision does:** it removes the bare ל and its comma from the start of the first
  clause of the doc-note at Deuteronomy 6:21, as #316 proposes, and changes nothing else. A Claude
  session checked the live revision against revision 2987745 and
  [closed #316](https://github.com/bdenckla/MAM-basics/issues/316#issuecomment-7770538693) on
  2026-12-16.
- **Work:** in `doc/intro-doc-audit/`, record the application of decision
  `DEUT-6-21-BEN-20261014`, which `adjudications.json` records as submitted in #316 and not
  applied. Follow `RUNBOOK.md`, "Update one case", step 4, and the earlier records of #311–#315
  (`aa8de6fc`), #318 and #320 (`89e36fc9`) and Psalm 57:9 (`52977690`): the decision's
  application record, checked against the mirror commit that holds the revision; the State line
  and an "Applied on Wikisource" section in `deuteronomy-6-21-adjudication.md`; an entry in
  `NEXT-PASS-update.md`; and the rebuilt review,
  `./.venv/Scripts/python.exe py/main_intro_doc_audit.py review`, with its focused diff read.
- **Approval:** Ben approves the exact record before it is committed, as he did each earlier one.
  Put it to him on a decision page with the refresh's report. His approval holds only this item's
  commit, not the refresh or its push.
- **Added:** 2026-12-16, by Claude session 283 for Ben's commander. Ben asked the commander to
  “store it somewhere guaranteed to be picked up later (e.g. at the next wikisource referesh)”.
