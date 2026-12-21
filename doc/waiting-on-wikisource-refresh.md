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

### MAM-basics #398: change the sidecar for Ezra 4:15

- **Page:** עזרא ד/טעמים, the accents page of Ezra 4, page id 239346. `in/mam-ws-revisions.json`
  records its revision under Ezra, chapter ד, and `in/mam-ws/FA-Ezra.json` holds its text.
- **Waits for:** revision 3109552, which skadish1 (Avi Kadish)
  [reported done](https://github.com/bdenckla/MAM-basics/issues/398#issuecomment-7903280255) on
  2026-12-21. The mirror holds revision 2988428.
- **What the revision does:** it gives the ḥet a qamats qatan in both qamats variants, keeps
  the variant-specific qamats sizes under the he, and wraps the qamats template in a
  documentation note citing Ezekiel 26:2, Weinberg §3.5 and Davidson. The shewa under the
  resh then follows a qamats qatan and is resting, as Koren and the Simanim Tanakh have it.
- **Work:** check the revision against revision 2988428. Then, in one push:
  1. Delete the sidecar's two entries at Ezra 4:15, one for each variant, which make the shewa
     under the resh vocal.
  2. Record the change in `Sheva-dagesh-sidecar/provenance/changed-shewas.json` (Ben's 304-6 A).
  3. In MAM-private's `shadow/Sheva-dagesh-sidecar/full-check-2026-12-16/`, record the deletions
     in `sidecar-changes-311/`, reconcile the earlier comparison judgments and apply the
     documentation-note display policy. Rerun `py/main_sd_editions.py export-comparison`
     (Ben's 311-1 A).
  4. Keep `py/tests/test_sds_samekh_qamats.py` passing (Ben's 307-1 B).
- **Approval:** Ben authorized applying revision 3109552 with its documentation note and both
  sidecar deletions on 2026-12-21. Refer a materially different incoming revision to Ben before
  applying changed editorial policy.
- **Added:** 2026-12-20, by Claude session 316, after Ben approved #398's text: “yes, file it as
  it is”.
