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

### The near-Aleppo page on Genesis 43:28: bring its copy of MAM's doc-note up to date

- **Page:** בראשית מג/טעמים, the accents page of Genesis 43, page id 236109.
  `in/mam-ws-revisions.json` records its revision under Genesis, chapter מג, and
  `in/mam-ws/A1-Genesis.json` holds its text.
- **Waits for:** revision 3110544, which was live on 2026-12-25. The mirror holds revision 3079388.
- **What the revision does:** it corrects a siglum in the doc-note at Genesis 43:28, where `ל,לו,ק3`
  becomes `ל,ל1,ק3`. `doc/sigil-decoding.md`, "Sigla that are slips", has Avi Kadish's word on it.
- **Work:** do it before the mega, which stops at its step `near-aleppo-html` until this is done.
  `py/near_aleppo/doc_genesis_ketiv.py` has a copy of the doc-note, `NOTE_BODY`, and raises "Recheck
  the Genesis 43:28 decision against its exact sources" when MAM's doc-note is not the same.
  1. Compare the refreshed doc-note with the copy. If that siglum is the only difference, make the
     same change in `NOTE_BODY`. In the summary below it, write `for {ל}, {ל1} and {ק3}:`, without the
     words in square brackets on the slip.
  2. Run `./.venv/Scripts/python.exe py/main_near_aleppo.py --html`. Only that sentence of
     `gh-pages/near-aleppo/ketiv-qere-genesis-43-28.html` should change, as a rehearsal on a scratch
     copy of the data showed on 2026-12-25.
- **Approval:** none is needed if that siglum is the only difference. The page's pointed ketiv is an
  editorial decision inferred from this doc-note, so any other difference goes to Ben first.
- **Added:** 2026-12-25, by Claude session 62, which found the check while it compared the page's
  English with `MAM-doc-notes-en/`.
