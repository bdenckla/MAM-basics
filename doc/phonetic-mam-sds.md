# Shewa-and-dagesh supplying (SDS)

The Python and JavaScript clients supply shewa and dagesh distinctions in a
complete MAM-parsed-plus verse using its entries from the
[source-shaped sidecar](../Sheva-dagesh-sidecar/README.md).

## JavaScript interface

Copy [sds.mjs](../js/sds.mjs) into your project and import it as an ES module
in Node.js 17 or later, the first version with `structuredClone`, or in a
browser with `structuredClone`. The module has no third-party
dependencies. Start with MAM-parsed-plus and sidecar JSON from the same revision.
Each sidecar file has the name of a MAM-parsed-plus file, and the items of their
`book39s` lists pair by position. In this example, `parsedFile` is the parsed
[Samuel JSON](../MAM-parsed/plus/BA-Samuel.json) and `sidecarFile` is the parsed
[Samuel sidecar](../Sheva-dagesh-sidecar/BA-Samuel.json). In both, the second
`book39s` item is 2 Samuel.

```js
import {applySds, SOURCE_SIDECAR_SCHEMA} from "./sds.mjs";

const identity = {book: "2Samuel", chapter: 1, verse: 1};
const index = sidecarFile.book39s.findIndex(({book}) => book === identity.book);
const row = parsedFile.book39s[index].chapters[identity.chapter][identity.verse];
const entries = sidecarFile.book39s[index].entries
  .filter(({chapter, verse}) => chapter === identity.chapter && verse === identity.verse)
  .map(({path, offset, form}) => ({path, offset, form}));

const markedVerse = applySds(
  {...identity, row},
  {schema: SOURCE_SIDECAR_SCHEMA, ...identity, entries},
);
```

`applySds` returns a new verse tree and takes the same JSON-shaped inputs as
the Python client. Catch the exported `SDSError` for input errors. The module
and [Node golden-case checker](../js/check-sds-golden.mjs) are licensed under
[GPL-3.0-only](../LICENSE).

## Python interface

Copy [sds.py](../py/phonetic_mam/sds.py) into a Python project. It supports
Python 3.10 and later and uses only the standard library.

```python
from sds import apply_sds

marked_verse = apply_sds(verse, sidecar)
```

## Additional language clients

Java, C (shared with C++), Ruby, Lua and Haskell expose the same source-v2 operation.
[Client APIs, cloud builds and differential verification](sds-language-ports.md)
describe their source layouts, dependencies, errors and ownership. TypeScript uses
the JavaScript module above with `sds.d.mts`; `js/sds-consumer.mts` is a strictly
checked NodeNext consumer, with no additional SDS algorithm.

## Verse and sidecar inputs

The verse is an object with exactly `book`, `chapter`, `verse` and `row`.
Book uses the MAM 39-book identifier, such as `Genesis` or `1Samuel`. Chapter
and verse are positive integers in MAM versification. Supply an actual verse's
three cell arrays from MAM-parsed plus in `row`, in their original order C,
D and E. The [MAM-parsed-plus navigation guide](mpplus-navigation.md) shows
where to find the row.

The result keeps the verse envelope and complete template tree. SDS preserves
all unrelated code points and their order, including accents, vowels,
whitespace and punctuation. The inputs stay intact.
Supply generic shewa and dot code points in Scripture. SDS writes vocal
shewa as HEBREW POINT SHEVA NA MUDGASH (U+05C8) and dagesh ḥazaq as HEBREW POINT
DAGESH HAZAQ MUDGASH (U+05C9). Resting shewa and the ordinary dot retain their
generic code points.

SDS supplies distinctions in the body Scripture in column E. Inline Scripture
fragments are joined for processing, so a template may divide an atom across
several strings. An **atom** is one written form between spaces or maqaf
marks. In the stored tree an atom also ends at the setumah and petuḥah
templates, the song-section divider, the poetic spacing templates, the three
templates for an absent parashah break, narrow-sense paseq, gray maqaf, and
ketiv without qere, whose text passes through verbatim. The other templates
without annotatable Scripture end no atom: legarmeh, the inverted nun, the
verse and aliyah markers, the new-book template, the two first-verse spacing
templates, the two note-link templates and the doc-part separator. The table
gives the annotatable fields of the templates that carry Scripture.

| Template | Annotatable fields |
| --- | --- |
| Dual cantillation | Both strands, parameters `א` and `ב` |
| Qamats variants | Both variants, parameters `ד` and `ס` |
| Poetic stress-helper choices | Both stored parameters |
| Ordinary ketiv/qere, including the special wrapper | Pointed qere, parameter `2` |
| Trivial ketiv/qere | Pointed ketiv and pointed qere, parameters `1` and `3` |
| Qere without ketiv | Plain and bracketed copies of the qere |
| Special-letter template | Interrupted and continuous copies of the same text |
| Documentation and targeted notes | The Scripture target, parameter `1` |
| Explicit silluq position | The full atom, parameter `1` |
| Bold, large, small and suspended-letter wrappers | The inline text, parameter `1` |
| Good ending, found only in a book's `good_ending_plus`, outside the verses | The text, parameter `1` |

The same policy applies within eligible branches and targets. Columns C and D,
note bodies, metadata, ordinary ketiv, the combined cantillation form and
the unpointed trivial ketiv pass through verbatim. The recognized template
names and parameter keys follow the current MAM-parsed-plus schema.

### Sidecar input

Pass exactly `schema`, `book`, `chapter`, `verse` and `entries`. The schema
is `mam-sheva-dagesh-sidecar-v2`, which the Python and JavaScript modules name
`SOURCE_SIDECAR_SCHEMA`, and the identity is the same as the verse's. The
sidecar's files have a schema of their own, `mam-sheva-dagesh-sidecar-v3`.
Entries is an array, empty when the rules supply every distinction for the
verse. Build it from the sidecar file that has the name of the verse's
MAM-parsed-plus file. In that file's `book39s` list, take the item whose
`book` is the verse's book; it stands at the same position as the verse's
item in MAM-parsed plus. Select its entries at this chapter and verse and
remove their `chapter` and `verse` fields.

Each entry contains `path`, `offset` and `form`. The path starts at the
`row` array and reaches the string containing the first Hebrew letter of
the atom. The offset is that letter's position in the string. List indices
and offsets are zero-based. Offsets count Unicode code points. When descending
into a parameter, include the dictionary key `tmpl_params` and the literal
parameter key. A singleton array supplies its own index. For example, the
path `[2, 0, "tmpl_params", "2"]` addresses parameter 2 when it is
stored as a string on column E's first element.

With duplicated text, locate the atom in the plain qere or in the interrupted
special-letter text, as applicable. The decoder validates the duplicate before
applying its marks. Qere parameter 1 must be parameter 2 enclosed in square
brackets. The two special-letter copies must agree when the interrupted copy
is flattened by the template's rules. An atom can extend into a neighboring
string or template.

The form is the complete reduced atom with both distinctions supplied. Its
folded form must match the source atom's dependencies in MAM-normal order.
An entry is keyed by its location alone. An atom that starts before a
template with alternatives (dual cantillation, qamats variants, stress-helper
choices or trivial ketiv/qere) and continues into it has one version for each
branch, all at that location, so the entry's form must match every version.
The rules apply to each atom without an entry. The
[rule and dependency definitions](../in/sheva-dagesh-sidecar/README.md#rules)
are shared with the projected sidecar.

`SDSError` (a `ValueError` in Python and an `Error` in JavaScript) reports
invalid verse or sidecar shapes, a sidecar for a different verse, unknown
templates, duplicate-text mismatches, unexpected Scripture code points,
premarked Scripture, and invalid or redundant entries. Duplicate, absent or
ineligible locations and mismatched forms raise. An entry carries no verse, so
SDS matches it by its location and form only: an entry that belongs to another
verse raises only when its location or form does not fit this one, and is
otherwise applied without error. Conflicting distinctions in two alternatives
that share a stored site also raise.

## Generate golden cases

Run from the MAM-basics root. Supply the public MAM-parsed-plus revision with
`--source-revision` and use `--sidecar-revision` if the source-shaped sidecar
comes from a different revision. Use `--mam-parsed-dir` for another
MAM-parsed directory containing `plus/` and `--sidecar-dir` for another
directory of source-shaped sidecar files.

```powershell
./.venv/Scripts/python.exe py/main_phonetic_mam.py sds-golden --book Genesis --source-revision (git rev-parse HEAD) --output-dir .novc/sds-genesis
```

```powershell
./.venv/Scripts/python.exe py/main_phonetic_mam.py sds-golden --all-books --source-revision (git rev-parse HEAD) --output-dir .novc/sds-all
```

The command writes `sds-golden-v2.ndjson`. The caller chooses a scratch
directory in `.novc/` or outside the checkout. Identical inputs, selection
and revision identifiers produce identical bytes.

### Check golden cases in Node.js

Pass the NDJSON file and the directory of sidecar files at the manifest's
sidecar revision. The checker imports the `sds.mjs` in its own directory, so
the command below checks the copy in `js/`; to check your application's copy,
put the checker beside it.

```powershell
node js/check-sds-golden.mjs .novc/sds-all/sds-golden-v2.ndjson Sheva-dagesh-sidecar
```

The checker reports the verse count when every case matches. On a difference
it exits with a nonzero status and identifies the verse, field path and code-point
offset for a string mismatch. It checks only the cases that the file holds: it
fails when an entry of one of the manifest's books has no case for its verse,
but not when the file lacks the case of a verse that has no entries.

### NDJSON v2

The file is UTF-8, with one object per line, LF separators and a final LF.
The first object has `record: "manifest"`, `schema: "mam-sds-golden-v2"`,
`mam_parsed_revision`, `sidecar_revision`, `books` and `attribution`. A case
has exactly `record: "case"`, `input` and `expected`. The latter two fields
hold the complete generic and marked verse envelopes with their verse identity.
There is one case per real verse in the selected books.

To check a client, load the manifest's sidecar revision and construct the
sidecar bundle for each case's `input`. Compare the decoded envelope with
`expected` recursively. Compare object keys, array lengths and positions,
and exact code points in every string, including ineligible fields. Preserve
combining-mark order through decoding, serialization and comparison. Report
a difference with the verse identity, the path to the field and its
code-point offset.

### Projected NDJSON v1

Use `--format projected-v1` to generate `sds-golden-v1.ndjson` and select a
projected sidecar with `--sidecar-dir` if needed. This output uses the
`mam-sds-golden-v1` schema and verse cases keyed by book, chapter, verse and
reading. Each case carries `edition_reading`, the generic `projected`
elements, and `expected` text strings. The legacy Python function is
`apply_projected_sds(projected_verse, entries, edition_reading=...)`.
The [projected sidecar](../in/sheva-dagesh-sidecar/README.md) defines the
edition, combined and Sephardic qamats positions.

Keep the manifest's attribution with the data. The generic and annotated forms
are derivatives of MAM. MAM's CC-BY-SA 4.0 and Hebrew Wikisource attribution
apply. The shewa and dagesh distinctions are based on Al-Hatorah Mikraot
Gedolot. [Data licenses](../DATA-LICENSES.md#the-mam-statement-repeated-verbatim)
