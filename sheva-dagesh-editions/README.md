# The Sheva-dagesh sidecar compared with three printed editions

This folder holds the full check of 2026-12-16 in public, git-tracked form. The check
compared the [Sheva-dagesh sidecar](../Sheva-dagesh-sidecar/) with Koren, the Simanim
Tanakh and the Simanim Tiqqun at 1,602 sites. A site is one letter of one of MAM's atoms,
in one edition. At each site, Codex found the edition's mark on its scan, without being told
the sidecar's. The page presents the comparison as recorded and judges no outcome.

## Files

| File | What it is |
|---|---|
| [`index.html`](index.html) | The page: a table of the 1,602 sites, with search, four filters (edition, outcome, shewa or dagesh, varika), sorting, MAM's atoms in Taamey D, and the crops. Its introduction and counts start closed, and its table starts with only the atom and the verse, until Show all columns. Each atom is followed by a slash and its letters alone, with a shewa only where the sidecar has a vocal shewa and a dagesh only where it has a dagesh ḥazaq. Open it from a clone. It takes `document.css` and Taamey D from `../gh-pages/` by relative paths, so it works offline, but GitHub shows only its source. |
| [`sites.json`](sites.json) | The extract: one row for each site, with the seven later records that change the check applied. Its `description` and `vocabulary` say what each field holds. Its `sidecar_word` is the atom with the sidecar's distinctions, in the sidecar's own notation, for the page's slash notation. |
| `img/` | 475 crops of the scans, JPEG at quality 90. There is one at each site whose outcome is not agreement in the same notation, where the software placed the atom and Codex found the letter. A red bar above a crop marks the site's letter where Codex found the software's placement right. At a qere that Koren has, pointed, in its margin, the crop shows that margin beside the line. |
| [`controls.js`](controls.js), [`style.css`](style.css) | The page's controls and stylesheet, authored by hand after `gh-pages/stress-helpers/`'s. |

`DATA-LICENSES.md` gives the terms of each, in its `sheva-dagesh-editions/` rows. The crops
remain each rights holder's.

## Making it

`py/main_sd_editions.py export-comparison` writes `sites.json`, `img/` and `index.html`, in
that order. It is run by hand, from a full clone on a machine that has MAM-private and the
scan archive:

```powershell
./.venv/Scripts/python.exe py/main_sd_editions.py export-comparison
```

It reads MAM-private's record of the check, `shadow/Sheva-dagesh-sidecar/full-check-2026-12-16/`,
and the scans. `py/sd_editions/public_extract.py` writes the extract and the crops.
`py/sd_editions/comparison_page.py` renders the page from them and reads nothing else. The
mega does not run it, as `NOT_IN_MEGA` in `py/tests/test_mega_coverage.py` records. Rerun
it after a change to the check's record, such as a decision about one of its sites, or to
either module, and read the diff.

This folder is not one of the repository's products in `py/product_scopes.py`. It is a
study's record, as `morphhb-on-mam/` is.

## Ben's decisions

- 2026-12-17, session 287's decision 287-3, "287-3: A": a public extract and a searchable,
  filterable page of the check's sites, as the stress-helper study has. The message that
  raised it set the priority: "Right now the only goal is to get the comparison with other
  editions into git-tracked form".
- 2026-12-17, before anything was committed, Ben moved the page out of the published site:
  "I'm getting cold feet about putting it in gh-pages... somewhere else in MAM-basics might
  be okay". He then chose this folder, "289-5: A", with no link from the site's index.
- The same day, "289-1: A": no crop at the 71 sites where Codex could not find the letter,
  having found the software's placement wrong, since a crop there shows other words. After
  the fifth, sixth and seventh later records, below, such sites are 65, none of them in
  Koren. Also
  "289-2: A" for the title and the folder's name, "289-3: A" for the Simanim Tiqqun's credit
  line, taken from its title page and copyright page, and "289-4: A" for the Outcome menu's
  labels.
- The same day, in that message to session 289: "Regarding "the 17 pages scanned upside down
  and then turned, where no agent has looked at the placement," why don't we go ahead and
  revisit those pages?", and "Regarding "Koren, printed page 206, line 27. 1 Kings 8:26, atom
  6, letter 3, resh.", you (Claude) and Codex need to learn to look for Koren's marginal
  pointed qere in such cases." Codex rechecked, blind, the 130 sites on those pages that no
  agent had confirmed and the 57 Koren sites that the check had recorded as the ketiv's
  letters, finding Koren's mark in the qere in its margin. That recheck is the fourth later
  record.
- The same day, "292-2: A": at 1 Samuel 28:14, where Codex found a dagesh qal in the Simanim
  Tanakh's tav on a turned scan, the extract records the edition's dagesh ḥazaq, agreeing
  with the sidecar, as decision 281-1 A did at three other sites, since the dot has that
  dagesh's size and square shape. And "292-3: A": the page and the extract drop the outcome
  for the ketiv's letters, which no site has after the recheck.
- The same day, Ben wrote to Claude's commander of 6 Koren sites among the 71 where Codex
  could not find the letter: "3 of those 6 problem-sites are likely due to the whole "Koren
  marginal qere" confusion". At those 3, Joshua 18:19, Ezekiel 25:9 and Psalms 74:11, Koren's
  text has the accented ketiv, where the software placed the atom, and the pointed qere
  stands in the page's outer margin beside the line. Codex checked the margins, blind, and
  found each site's mark there: a vocal shewa, as the sidecar has, at Joshua 18:19 and Psalms
  74:11, and a resting shewa at Ezekiel 25:9, where the sidecar has a vocal one. That check
  is the fifth later record. At Joshua 18:19, Koren's qere has a vav after the tav, a ḥolam
  male where MAM's atom has a ḥolam ḥaser, so the site's letter, the tsadi, is MAM's second
  and Koren's third; the row's note says so.
- 2026-12-18, answering session 301's decision page, "301-1 A; 301-2 A; 301-3 A;". By
  "301-2 A", the site's outcome at 1 Chronicles 7:18, one of the other 3 of those 6 Koren
  sites, carries Ben's verdict that Koren's text there cannot be compared with MAM's atom:
  Koren divides the atom into two atoms with a space. The extract gives the site a new
  outcome, incomparable, with that division as its reason, in `incomparable_because`.
  It gives no mark of Koren's there and no crop, since Codex did not find the letter. That
  verdict is the sixth later record.
- The same day, by "301-1 A", Codex checked Koren, blind, at the last 2 of those 6 sites,
  Psalms 74:5 and Ezra 10:9. At each, the software's box was off the atom, and Ben's review
  of the 71 sites had found where the atom is. Codex was shown a tile of the atom there, with
  a bar over the site's letter, and found a vocal shewa at both, as the sidecar has, so both
  agree in the same notation. That check is the seventh later record. Each row's placement,
  "found by review", says how the atom was found. At Psalms 74:5 the atom is a line below
  the software's, so that row gives no line; at Ezra 10:9 it is on the software's line.
- The same day, in a message to Claude's commander, Ben set the page's layout: "For this
  document and indeed all future documents with some introductory material followed by a
  big table, make all that introductory material collapsible and collapsed by default. I.e.
  by default, take me to the table as early ("high") in the document as possible." And: "By
  default, hide the "edition" column and all after it: letter, sidecard, "edition has", and
  "outcome"." So the page's introduction and counts start closed, and its table starts
  with the atom and its verse alone. He also asked, "for MAM, show MAM's SD distinctions
  using "slash notation"", which shows "a vocal shewa via a kind of doubling of the shewa,
  i.e. by its appearance on the otherwise-unpointed version of the atom." So each atom is
  followed by a slash and its letters alone, with a shewa where the sidecar has a vocal
  shewa and a dagesh where it has a dagesh ḥazaq. His words cover a vocal shewa; that a
  resting shewa and a dagesh qal leave their letter bare follows the sidecar's own notation,
  which marks only a vocal shewa and a dagesh ḥazaq, and awaits his confirmation.
