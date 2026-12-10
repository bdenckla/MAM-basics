# Source-shaped shewa and dagesh sidecar

The source-shaped SDS decoder reads these maintained exceptions alongside
MAM-parsed plus. The shewa and dagesh distinctions are based on
[Al-Hatorah Mikraot Gedolot](https://mg.alhatorah.org). The initial data uses
direct annotations where available and transfers distinctions between matched
shewa and dot sites in corresponding MAM forms where needed.

Each JSON file has the name of a [MAM-parsed-plus](../MAM-parsed/README.md)
file and has exactly schema and book39s. The schema is
mam-sheva-dagesh-sidecar-v3. Its book39s list parallels the book39s list of
the MAM-parsed-plus file of the same name: it has an item for each of that
file's books, in the same order. So BA-Samuel.json has an item for 1 Samuel
and then one for 2 Samuel, as MAM-parsed plus's BA-Samuel.json has. Each item
has exactly book and entries. The book is the MAM 39-book identifier, such as
1Samuel, which MAM-parsed plus does not give: it names the books of a file
only in Hebrew. Each entry has chapter, verse, path, offset and form. A
book's entries are unique and sort by chapter, verse, path and offset,
comparing numeric path components numerically and string components as
Unicode. Canonical files use UTF-8 with unescaped Hebrew, LF separators, one
entry per line and a final LF.

An entry identifies an atom by the path and code-point offset of its first
Hebrew letter in the raw verse. Its form supplies both distinctions for the
complete atom. Compare the folded form with the actual atom reduced to its
declared dependencies. SDS applies the same rules to atoms without an entry
as the [projected sidecar](../in/sheva-dagesh-sidecar/README.md#rules).

The [SDS client contract](../doc/phonetic-mam-sds.md) defines the verse
bundle, whose schema remains mam-sheva-dagesh-sidecar-v2, and says how to
build it from these files. It also gives the path convention and the public
golden-case command.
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

## Toward MAM-parsed plus

These distinctions are data beyond Wikisource. They are meant eventually to
join the MAM-parsed-plus files themselves, as part of what the "plus" of
MAM-parsed plus adds to the parsed Wikitext. The files are shaped for that
move. Each pairs by name with a MAM-parsed-plus file, each book39s item could
become one more key of the matching MAM-parsed-plus item, beside chapters,
and an entry's path already starts at its verse's row.

## The earlier layout

Until 2026-12-10 the sidecar had 39 files, one for each book of the 39-book
count, named as Phonetic MAM names its book files, such as BA-1Samuel.json.
Each had exactly schema, book and entries, with the schema
mam-sheva-dagesh-sidecar-v2.
[MAM-basics at `1790ba0e`](https://github.com/bdenckla/MAM-basics/tree/1790ba0e3f0adcfd921a517878d1a20713f29609/Sheva-dagesh-sidecar)
holds them. The change to 24 files regrouped their entries and changed none.
