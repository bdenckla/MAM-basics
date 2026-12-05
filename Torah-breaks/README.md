# Torah break sidecar

[`breaks.json`](breaks.json) gives Torah scroll layouts for the five books of
[MAM-parsed plus](../MAM-parsed/README.md). MAM’s main text has a petuḥah
before both Leviticus 7:22 and 7:28. MAM’s notes describe a single break in
each tradition. The sidecar supplies the three combinations and an independent
choice for the final line of the Song of the Sea.

- **`sephardic-ashkenazic`** follows the frozen tikkun.io arrangement in Leviticus.
  Verse 7:22 continues within column 118, line 36. Verse 7:28 starts
  column 119, line 3, after a petuḥah.

- **`yemenite`** keeps the petuḥah before 7:22, which starts on column 118,
  line 37. Verse 7:28 continues within column 119, line 2.
- **`mam-petuhah`** keeps both petuḥot. It uses the Yemenite line breaks
  in column 118 and the frozen tikkun.io line breaks in column 119.

All three layouts have 42 lines in columns 118 and 119. In column 118 the
layouts with the break before 7:22 reflow lines 37–41 and share the full
final line with the continuous layout. All three start column 119 at
Leviticus 7:26, atom 8. The Yemenite reflow redistributes lines 2–5 in
that column.
All three agree from column 119, line 6, at Leviticus 7:30, atom 4. The
variant names refer to the choice at these verses.

## Song of the Sea

Column 78 has 40 Scripture lines and two blank lines, line 6 before
Exodus 15:1 and line 37 before Exodus 15:20. The song occupies lines 7–36.
Choose `tikkun-io` for the frozen final line or `mam-alternate` for the
[MAM alternate layout](../in/mam-ws-special/song-sea-alternates.mediawiki),
which has an extra gap before the final הים. Either choice can be used with
any of the three Leviticus layouts.

The closing lines of column 78 distribute the text to ease width pressure.
Line 40 starts at Exodus 15:21, atom 9, and preserves the inline setumah
before Exodus 15:22. Line 42 starts at Exodus 15:23, atom 3.

## Format

The UTF-8 JSON object has five fields. `schema` is `mam-torah-breaks-v5`.
`columns` holds the base layout in scroll order, with 42 lines in each of
245 columns. Columns 61, 111, 148 and 200 have four blank lines between
books. Column 78 has a blank line on either side of the Song of the Sea.
Column and line numbers are their 1-based positions in the arrays.

`variants` holds the three Leviticus choices. `song_of_the_sea` holds the
two Song of the Sea choices, each as a list of replacements. Apply the
selected song replacements, then the selected Leviticus choice’s
`replacements`. Within each list, apply replacements in ascending column
order. Each replacement substitutes `lines` for the inclusive `from_line`
through `through_line` span in the indicated `column` and keeps the same
line count. The Sephardic/Ashkenazic choice uses the base Leviticus lines.

`wide_columns` lists the columns that need a wider Hebrew text measure, in
ascending order. It applies to every line of each listed column. The
publication chooses the measure and checks fit at its chosen type size.

In each stream, omit MAM’s petuḥah before the token at the selected choice’s
`omit_petuhah_before` address. A value of `null` retains both breaks. Keep
all other MAM markers.

Every line has `groups`, an array of groups in reading order. Each group lists
its fragments in reading order. A group boundary preserves a parallel song
portion, and a fragment boundary within a group preserves an inline gap.
`song: true` identifies rows in the Song of the Sea or Ha'azinu.
`petuhah: true` means the layout leaves open space at the end of the line.
Column 78, line 36, and column 243, line 35, which end the two songs, have no
`petuhah` flag, although MAM has a petuḥah after each song: the blank line
after each song stands for it.
Omit a flag when it is false. These flags and fragment boundaries record the
chosen layout. MAM's own gap markers are available separately in the text stream.

A fragment is `null` if empty. Otherwise it is an anchor: four or five
positive numbers followed by one or two strings. The numbers are the
inclusive start address `[book, chapter, verse, ketiv]`, then, only when it
differs from ketiv, the qere token number. The first string holds the letters
of the ketiv token at the start. A second string, present only when the qere
token at the start has different letters, holds that token's letters. Letters
are the Hebrew letters alef to tav, final forms included, in the token's order
and nothing else. A token that is a standalone inverted nun has the inverted
nun itself as its letters. An `omit_petuhah_before` address is four numbers
with no letters.

For each reading, a fragment runs up to the next nonempty fragment's start,
excluding that start, or to the end of Deuteronomy for the final fragment.
Search across blank lines and column boundaries when looking for the next
start. Keep empty fragments and blank lines in place, including the blanks
between books in a shared column.

## MAM coordinates

Book numbers 1–5 correspond to `A1-Genesis.json`, `A2-Exodus.json`,
`A3-Levit.json`, `A4-Numbers.json` and `A5-Deuter.json` in
`MAM-parsed/plus/`. Chapters and verses use MAM numbering. A token number is
1-based in the verse and reading. Count each atom, the written form between
spaces or maqaf marks, and each standalone inverted nun. Gaps, punctuation and
labels have no token number.

Select the Scripture target of a documentation or scroll-difference template.
Choose the ketiv or qere branch for the respective stream, including parameter
2 or 3 of the implicit ketiv/qere template `מ:קו״כ-אם-2`. Use the
`cant-bet` strand (parameter `ב`) for dual cantillation, the `ד` qamats
parameter and parameter 1 of a stress-helper template. The
[reference projection](../py/torah_breaks/projection.py) specifies the closed
template dispatch and how punctuation and MAM gaps accompany each token.

When the qere parameter of an explicit or implicit ketiv/qere template ends
in a maqaf, the ketiv ends an atom at the end of the template as well, as the
scroll does, so the text that follows starts a new ketiv atom. In the Torah
this applies only at Numbers 23:13, whose ketiv and qere therefore have the
same number of tokens.

## Reading and checking

The [Python reader](../py/torah_breaks/sidecar.py) exposes `load_layouts()`.
Pass `song_of_the_sea="mam-alternate"` to select the MAM alternate line.
The default is `tikkun-io`. The reader applies each Leviticus layout’s
omission in each reading and returns the layouts by name. Each line has its
scroll column and local line number, `petuhah`, `song` and `wide` flags,
and groups of fragments. Each fragment exposes a ketiv
and a qere token sequence. A token has its address, text, and the punctuation,
whitespace and MAM gap markers attached before and after it. In the qere
stream the reader writes MAM's narrow-sense paseq template as Unicode DOUBLE
VERTICAL LINE (U+2016) and its legarmeh template as Unicode PASEQ followed by
a space, both in the punctuation after a token. The ketiv stream has neither,
and no points or accents.

Read the five plus files and the sidecar from the same MAM-basics revision.
The reader requires each stream's first anchor to start at the first token,
every later anchor to resolve in strict forward order, and the spans to reach
the end of the Torah. For the petuḥah before Leviticus 7:22 and the one before
7:28, and for no other, it checks in both readings that a retained petuḥah
starts a line after a line flagged `petuhah` and that an omitted petuḥah falls
within a continuous fragment.
The repository check reconstructs both token streams and checks their order,
coverage and shared column starts.

```powershell
./.venv/Scripts/python.exe py/main_test.py py/tests/test_torah_breaks.py
```

If the MAM text changes, compare the affected lines with the layout before
updating their anchors. An address can still resolve after the verse's
tokenization changes, but to a different token, so the reader compares each
anchor's stored letters with the token that the anchor resolves to in each
reading. If any differ, it raises once, naming for each difference the
anchor's source (`columns`, or the choice whose replacement holds it), its
column and line, the reading and address, and the stored and current letters.
Repair such an anchor by moving its address to the token that now holds the
stored letters. Change the stored letters only when MAM's text changed the
letters of the anchored token itself.

The layout source and the attribution for the Scripture are recorded in
[LICENSE.md](LICENSE.md).
