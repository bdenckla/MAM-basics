# near-Aleppo dataset

This is a version of MAM-parsed-plus whose Scripture text is nearer to the Aleppo
Codex's body text. It includes reviewed near-Aleppo note clauses and distinguishes
MAM's original targets from changed near-Aleppo targets. It is structured data: use the closed,
role-aware template rules in each book's consumer notice.

For the dataset ZIP and release notes, see the
[latest near-Aleppo release (2026-10-12)](https://github.com/bdenckla/MAM-basics/releases/tag/near-aleppo-2026-10-12).

The [release runbook](https://github.com/bdenckla/MAM-basics/blob/main/doc/near-aleppo-release.md)
describes preparing and publishing a new release, including updating these dated links.

The changed-note templates are `נוסח עם הקשר מקרא על פי המסורה` and
`הערה-2 עם הקשר מקרא על פי המסורה`. Parameter 1 is the near-Aleppo target;
parameter 2 is its reviewed clause, or an empty array. `מקרא על פי המסורה`
holds the original structured MAM target, and `הערת מקרא על פי המסורה`
holds the remaining original clauses or the complete source body. The book
JSON contains the note transformations: consumers need no review-ledger lookup.
Display formatting remains the consumer's choice. Original source notes and
review reasoning remain in MAM-parsed-plus and the public review ledger.

Artificial carriers are not ketiv consonants. Both carrier templates have only
parameter 1, containing the payload. GA (one or more artificial alef letters
with their marks) and GV (an artificial VAV + HOLAM) keep their existing
meanings and prohibit dagesh. The no-space template `ניקוד בלי אות ובלי רווח`
accepts exactly DALET + DAGESH + TSERE with MAHAPAKH, MUNAH or ETNAHTA (GD).
The MAHAPAKH payload immediately follows the final nun at Isaiah 54:16;
all three marks remain associated with that nun as a font accommodation.
The MUNAH payload follows nun at Ezekiel 14:14 and 14:20, and the ETNAHTA
payload follows nun at 28:3. At these Ezekiel sites, nun matches the qere nun
with hiriq alone, and the carrier holds the absent qere yod's complete mark
cluster. The whole qere is preserved. Carriers add no ketiv consonant or space.

Each qere-without-ketiv site retains its complete `קרי ולא כתיב`
call. An additional body template immediately precedes the qere call in the
same sequence, with no intervening separator. `ניקוד בלי אות` records marks
with horizontal space; `ניקוד בלי אות ובלי רווח`
records exactly ALEF + TSERE + MERKHA, without
dagesh or horizontal space, at 2 Samuel 18:20. The parameterless
`רווח בלי ניקוד` records horizontal space without marks. These body
templates and their following qere calls describe the same site: a body
projection selects the body template, and a reading projection selects the
qere. The example edition displays the body below the qere in one box;
carrier and box widths do not measure manuscript spacing.

At 2 Kings 19:31, `ניקוד בלי אות` has the mixed alef/vav payload `אְאָא֖וֹ`:
three marked alef letters followed by the artificial VAV + HOLAM carrier. The final
vav retains the ḥolam male carrier meaning and is not a written body-text letter.
This exact mixed payload does not relax the GA or single-carrier GV payload rules.

The 24 book files are in `plus/`. The example edition and documentation are in
`gh-pages/near-aleppo/`. The build reads local MAM-parsed-plus, the Aleppo coverage
index, and the runtime inputs in `in/near-aleppo/`. The research archive and
approval records are retained separately in MAM-private.

## Where the Aleppo Codex is extant

`header.aleppo_availability` has one entry per book39, in `book39s` order.
In files with sub-books this is also `header.sub_book_names` order.
Each entry has its `sub_book_name`
(which may be `null`) and a `status` of `extant`, `missing`, or `beam`
(both extant and missing).

- All verses of an extant or missing book39 inherit that status.
- A BEAM book39 has `verse_runs` covering its verses once each, in book order.
  Each run has inclusive `first` and `last` references of the form
  `[chapter, verse]`, with the same string keys as `chapters`, and a `status`.
- A BEAM verse has its own run, with `first` equal to `last`. Its
  `atom_spans` partition the verse into two or more spans. Each has inclusive
  1-based `first_atom` and `last_atom` ordinals and a `status`. Adjacent spans
  have different statuses. A BEAM span denotes atoms that are each partly
  extant.

An atom is one written form between spaces or maqaf marks. Count atoms in the
dataset's third verse cell, using the selected Scripture parameters and
supplying spaces for whitespace templates. A paseq or sof pasuq does not count
as an atom. The build uses the stored pointed ketiv where available and checks
that the ketiv and qere projections agree at the span boundaries. The marks
give availability at atom resolution.

The build uses the [Aleppo index](../../aleppo/README.md#consumer-guide) in
MAM's verse numbering and MAM's documentation notes at the edges of gaps.
The build aligns photographs of pages 148r and 148v with MAM atoms. The alignment
refines the marks from Jeremiah 31:34 through 32:25 and at a further cut in 32:29.
A partly extant atom needs identifiable consonantal ink. The sidecar gives sources,
line boundaries and details of the damage. It flags provisional missing marks where
surviving traces lack a secure alignment.
[`aleppo/jeremiah-148.json`](../../aleppo/jeremiah-148.json)

## Building the dataset and example edition

From the repository root:

```powershell
./.venv/Scripts/python.exe py/main_near_aleppo.py
```

```powershell
./.venv/Scripts/python.exe py/main_near_aleppo.py --check
```

```powershell
./.venv/Scripts/python.exe py/main_near_aleppo.py --check-note-review
```

The first command regenerates the five-instrument MAM census, then the dataset,
its population file `in/near-aleppo/build-populations.json`, and the HTML. The
checks fail on unknown template variants, changed pointing guards, populations
that disagree with the census, or unreviewed note presentations. No private
repository or scan archive is a build dependency.

The shared MAM-with-doc renderer also renders the example edition. Near-Aleppo
selects ketiv as the primary text, using each stored pointed ketiv where available,
and shows pointed qere above it in an HTML ruby annotation at the same size,
with the Charitable Leningrad Codex (CLC) edition's box around each pair and a
small vertical gap between the forms.
The box has its own line height and vertical padding so the border clears marks
above and below the letters. Trivial ketiv/qere templates use their own pointed
ketiv and qere parameters. Missing
readings have the same editorial labels as CLC in the missing reading's position.
Existing notes remain beside the text; the ruby display does not synthesize qere
notes. Trivial-template qere source metadata is available on the annotation's hover.

The example edition's [features of interest](https://bdenckla.github.io/MAM-basics/near-aleppo/foi/)
start with [interesting ketiv/qere cases](https://bdenckla.github.io/MAM-basics/near-aleppo/foi/interesting-ketiv-qere.html).
These selected examples show whole verses, or an excerpt at Isaiah 26:20, with
the current edition's ruby display. The BCV in each heading links to the verse
in the near-Aleppo example edition (NAEE); relative links work locally and on
the website. The [qere-without-ketiv study](https://bdenckla.github.io/MAM-basics/near-aleppo/foi/qere-without-ketiv.html)
shows short NAEE excerpts, current MAM notes, recorded manuscript observations,
and supplied crops.
Its [source note](https://github.com/bdenckla/MAM-basics/blob/main/doc/near-aleppo-qere-without-ketiv/README.md) identifies the
maintained records and crop provenance.

The [spacing study](https://bdenckla.github.io/MAM-basics/near-aleppo/foi/cramped-atoms.html)
compares characteristic cramped words at usual spacing and with added letter
spacing. NAEE expands the original narrow-letter family, the six observed
spacing contexts in Taamey D's own rules, and the precise context where the font
raises a preceding yod's vowel beside qof. General adjacent-narrow and
qof-predecessor screens remain trials; matching a trial alone does not enable
automatic spacing.
Each family gives its sample size, total distinct pointed words, and occurrences
in the same Scripture selection; those totals are regenerated with the page.
Regenerate the FOI pages and images with:

```powershell
./.venv/Scripts/python.exe py/main_near_aleppo.py --html
```

The documentation, FOI and edition pages share the approved arrow link
presentation. Same-page targets earlier in document order use an up arrow;
later targets use a down arrow. Other MAM-basics pages use a right arrow,
and destinations outside MAM-basics use a boxed outward arrow. The authored
rules are in `py/near_aleppo/link_presentation.css`; their generator inserts
presentation attributes without rewriting the page text or link destinations.

The selection and explanations are maintained in
`py/near_aleppo/features_of_interest.py`. To print a verse's local and published
NAEE links from the current checkout, use, for example:

```powershell
./.venv/Scripts/python.exe py/main_verse_links.py 2Samuel 8:3 --near-aleppo
```

The dataset is derived from [Miqra according to the Masorah](https://en.wikisource.org/wiki/User:Dovi/Miqra_according_to_the_Masorah#beginning)
at Hebrew Wikisource, prepared by Seth (Avi) Kadish with technical assistance from
Erel Segal-Halevi and Benjamin Denckla. See [LICENSE.md](LICENSE.md).
