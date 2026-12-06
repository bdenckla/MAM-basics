# Source-shaped shewa and dagesh sidecar

The source-shaped SDS decoder reads these maintained exceptions alongside
MAM-parsed plus. The shewa and dagesh distinctions are based on
[Al-Hatorah Mikraot Gedolot](https://mg.alhatorah.org). The initial data uses
direct annotations where available and transfers distinctions between matched
shewa and dot sites in corresponding MAM forms where needed.

Each JSON book file has exactly schema, book and entries. The schema is
mam-sheva-dagesh-sidecar-v2. Its book identifier and filename use the MAM
39-book convention. Each entry has chapter, verse, path, offset and form.
Entries are unique and sort by chapter, verse, path and offset, comparing
numeric path components numerically and string components as Unicode.
Canonical files use UTF-8 with unescaped Hebrew, LF separators, one entry
per line and a final LF.

An entry identifies an atom by the path and code-point offset of its first
Hebrew letter in the raw verse. Its form supplies both distinctions for the
complete atom. Compare the folded form with the actual atom reduced to its
declared dependencies. SDS applies the same rules to atoms without an entry
as the [projected sidecar](../in/sheva-dagesh-sidecar/README.md#rules).

The [SDS client contract](../doc/phonetic-mam-sds.md) defines the verse
bundle, the path convention and the public golden-case command.
The following repository command validates the entries against current
MAM-parsed plus and checks the Phonetic MAM release.

~~~powershell
./.venv/Scripts/python.exe py/main_phonetic_mam.py check
~~~

The Phonetic MAM `export`, which the mega runs, validates the entries in the
same way before it writes. Both commands list every entry that no longer
matches, with its verse, path, offset, stored form and MAM's current form, and
suggest a new address when exactly one other atom in the verse matches.

If a verse changes, compare its stored form and location with MAM. Move an
entry when only its location changes. Preserve its distinctions when the
correspondence is unambiguous, and review any newly changed dependency or
ambiguous alignment before editing. The generic MAM text retains MAM's terms
and Hebrew Wikisource attribution. [LICENSE.md](LICENSE.md) gives this
sidecar's attribution and terms. [Data licenses](../DATA-LICENSES.md)
