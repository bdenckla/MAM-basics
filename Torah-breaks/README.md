# Torah break sidecar

[`breaks.json`](breaks.json) gives two Torah scroll layouts for the five books of
[MAM-parsed plus](../MAM-parsed/README.md). The `tikkun-io` layout follows the
frozen tikkun.io arrangement. The `mam-petuhah` layout starts Leviticus 7:22
on a new line for the petuḥah in MAM. Column 118 has 42 lines in `tikkun-io`
and 43 in `mam-petuhah`. Both layouts resume at Leviticus 7:26, atom 8, on
column 119, line 1.

## Format

The UTF-8 JSON object has three fields. `schema` is `mam-torah-breaks-v1`.
`columns` holds the `tikkun-io` lines in scroll order. Column and line numbers
are their 1-based positions in the arrays. For `mam-petuhah`, replace the
suffix of column 118 beginning at `lev_7_22.from_line` with `lev_7_22.lines`,
numbering the replacement from `from_line`.

Every line has `groups`, an array of groups in reading order. Each group lists
its fragments in reading order. A group boundary preserves a parallel song
portion, and a fragment boundary within a group preserves an inline gap.
`song: true` identifies rows in the Song of the Sea or Ha'azinu.
`petuhah: true` means the layout leaves open space at the end of the line.
Omit a flag when it is false. These flags and fragment boundaries record the
chosen layout. MAM's own gap markers are available separately in the text stream.

A fragment is `null` if empty, or an inclusive start address
`[book, chapter, verse, ketiv]`. The optional fifth number is the qere token
number when it differs from ketiv. For each reading, a fragment runs up to
the next nonempty fragment's start, excluding that start, or to the end of
Deuteronomy for the final fragment. Search across blank lines and column
boundaries when looking for the next start. Keep empty fragments and blank
lines in place, including the blanks between books in a shared column.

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

## Reading and checking

The [Python reader](../py/torah_breaks/sidecar.py) exposes `load_layouts()`.
It returns both layouts by name. Each line has its scroll column and local
line number, flags, and groups of fragments. Each fragment exposes a ketiv
and a qere token sequence. A token has its address, text, and the punctuation,
whitespace and MAM gap markers attached before and after it.

Read the five plus files and the sidecar from the same MAM-basics revision.
The reader requires each stream's first anchor to start at the first token,
every later anchor to resolve in strict forward order, and the spans to reach
the end of the Torah. It also checks the Leviticus 7:22 break and the start
of column 119. The repository check additionally reconstructs both token
streams and checks their order and coverage.

```powershell
./.venv/Scripts/python.exe py/main_test.py py/tests/test_torah_breaks.py
```

If the MAM text changes, compare the affected lines with the layout before
updating their anchors. A valid address can still point to a different atom
if the verse's tokenization changes.

The layout source and the attribution for the Scripture are recorded in
[LICENSE.md](LICENSE.md).
