# Shewa-and-dagesh supplying (SDS)

Copy [sds.py](../py/phonetic_mam/sds.py) into a Python project to use the same SDS
implementation as the Phonetic MAM exporter. The module supports Python 3.10 and
later and uses only the standard library. Supply the projected verse and its
entries from the [compact sidecar](../in/sheva-dagesh-sidecar/README.md).

## Python interface

```python
from sds import apply_sds

marked_verse = apply_sds(projected_verse, entries, edition_reading=edition_reading)
```

A projected verse is a dictionary with positive integer `chapter` and `number`
fields and a nonempty `elements` list. The elements have these shapes.

| `kind` | Other fields | Meaning |
| --- | --- | --- |
| `text` | `text` | Text shared by the verse's readings |
| `layout` | `label` | A layout marker, preserved in the result and skipped in atom numbering |
| `qamats` | `first`, `second` | The theoretical and Sephardic parameters, respectively |

Supply the qere and the form with the stress helper. In a dual-cantillation verse,
supply the combined text and use `cant-combined` as `edition_reading`. Elsewhere
use `edition`. A verse with a qamats element also has a `qamats-sam` reading.
The returned dictionary has the same shape, with both distinctions supplied in
shared text and in both qamats parameters. The input dictionaries stay intact.

An **atom** is one written form between spaces or maqaf marks. Atom positions are
1-based within each reading. Split each text element or selected qamats parameter
at an ASCII space, a maqaf or the gray maqaf sentinel (`~`). Count only pieces that
contain a Hebrew letter (alef through tav, including final letters). For
`qamats-sam`, count atoms in the whole reading using each `second` parameter.
Entries with that reading can address atoms in `second` only. The shared text uses
the primary reading's entries and rules in both readings.

Pass an iterable of the verse's complete sidecar entry dictionaries, including
entries for its `qamats-sam` reading if present. Pass an empty iterable for a verse
with no entries. Each entry has `chapter`, `verse`, `reading`, `atom` and
`form` fields. An entry supplies both distinctions for the whole atom. The rules
supply both distinctions for an atom without an entry.

Supply text in MAM-normal order, with ordinary shewa and the ordinary dot.
SDS makes vocal shewa explicit with HEBREW POINT SHEVA NA MUDGASH (U+05C8)
and dagesh ḥazaq with HEBREW POINT DAGESH HAZAQ MUDGASH (U+05C9). It preserves
all other code points in place. In sidecar forms, MAM-normal order places the
shin dot, sin dot, and the two dagesh code points (equal priority) first, with
the remaining marks in their original relative order. The sidecar omits rafe
and other code points outside its dependency set. Keep the original code-point
order through serialization and comparison.

`SDSError`, a subclass of `ValueError`, reports unknown fields, element kinds
or layout markers, empty projected text, premarked projected text, unclassified
characters, and invalid sidecar entries. This includes duplicate positions,
duplicate shewa or dots on a letter in an entry, forms outside the dependency
set or MAM-normal order, redundant entries, entries with a missing reading or
atom, entries outside the Sephardic parameter in `qamats-sam`, and entries for
a different verse. The generic form of a sidecar entry must match the atom after
reduction to the declared dependencies. Use the repository reader to validate
book identity and canonical sidecar JSON.

## Generate golden cases

From the MAM-basics repository root, use `--book` with a MAM book ID such as
`Genesis` or use `--all-books` for all 39 books. The command writes
`sds-golden-v1.ndjson` to the chosen scratch directory under `.novc/` or outside
the checkout. Keep the generated file as scratch data.

```powershell
./.venv/Scripts/python.exe py/main_phonetic_mam.py sds-golden --book Genesis --source-revision (git rev-parse HEAD) --output-dir .novc/sds-genesis
```

```powershell
./.venv/Scripts/python.exe py/main_phonetic_mam.py sds-golden --all-books --source-revision (git rev-parse HEAD) --output-dir .novc/sds-all
```

These examples use the public commit checked out at `HEAD` and its unmodified
`MAM-parsed/plus/` and `in/sheva-dagesh-sidecar/` inputs. Use `--mam-parsed-dir`
to select another public `MAM-parsed/` directory containing `plus/`. Use
`--sidecar-dir` to select another public sidecar directory. Supply the actual
public commit or tag for those inputs with `--source-revision` and, if the
sidecar is from a different revision, `--sidecar-revision`. The command records
the supplied revision identifiers. Identical inputs, selection and identifiers
give identical bytes.

## NDJSON v1

Each line is one UTF-8 JSON object. The file uses LF line endings and ends in
LF. The first object has `record: "manifest"`, `schema: "mam-sds-golden-v1"`,
`mam_parsed_revision`, `sidecar_revision`, the ordered list of `books`, and an
`attribution` object. Each remaining object has `record: "case"` and these fields.

| Field | Meaning |
| --- | --- |
| `book`, `chapter`, `verse`, `reading` | The unique identity, using the MAM book ID and MAM versification |
| `edition_reading` | The primary reading ID, also supplied on a `qamats-sam` case |
| `projected` | The complete generic element list, including layout and both qamats parameters |
| `expected` | Exact marked text strings in element order, with the case's qamats parameter selected and layout omitted |

Each verse has a primary case for `edition` or `cant-combined`. A verse with a
qamats element also has a `qamats-sam` case immediately after its primary case.
The file covers all projected verses in the selected books.

For a client check, read the manifest and load the book's sidecar at
`sidecar_revision`. For each case, select the entries at its chapter and verse.
Supply the distinctions independently on the `projected` elements, with
`edition_reading` identifying the primary reading. Collect the output text strings
in element order, skipping layout and choosing `first` for the primary case
or `second` for the `qamats-sam` case. Compare the length of the resulting array
and every code point in each string against `expected`. Preserve whitespace,
punctuation and combining-mark order. Report a difference with book, chapter,
verse, reading and element position.

The generic and marked text are derivatives of MAM. Keep the manifest's
attribution with the data. MAM's CC-BY-SA 4.0 and Hebrew Wikisource attribution
apply, and the distinctions are based on Al-Hatorah Mikraot Gedolot.
[Data licenses](../DATA-LICENSES.md#the-mam-statement-repeated-verbatim)
