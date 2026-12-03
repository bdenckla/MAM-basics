# Shewa and dagesh sidecar

This maintained input records the shewa and dagesh distinctions that the public
rules do not supply. It is one JSON file per book, under
`mam-sheva-dagesh-sidecar-v1`, with filenames matching `Phonetic-MAM/data/`.
It is not a distributed data product. The Phonetic MAM export currently retains
its existing source adapter.

The shewa and dagesh distinctions are based on [Al-Hatorah Mikraot Gedolot](https://mg.alhatorah.org).

## Format and position

Each book has exactly `schema`, `book` and `entries`. The `book` identifier is
from `bib_locales.ALL_BK39_IDS`. Each entry has exactly `chapter`, `verse`,
`reading`, `atom` and `form`. Chapter, verse and atom are positive integers.
Entries are unique and sorted by chapter, verse, reading and atom. The edition
reading precedes the Sephardic qamats reading. Canonical files are UTF-8 with
unescaped Hebrew, LF line endings, one entry per line and a final newline.
The reader rejects any other serialization.

An **atom** is one written form between spaces or maqaf marks. An atom's
position is 1-based in its verse's reading. Text elements and qamats parameters
split at spaces, maqaf marks and the projection's gray maqaf (`~`); only pieces
containing a Hebrew letter count. Layout elements do not count.

The three readings are:

- `edition`: MAM's qere, the form with the stress helper in either stress-helper
  template, and the theoretical parameter of each qamats template.
- `cant-combined`: the same reading in the 25 dual-cantillation verses, using
  the combined text. Every non-Sephardic entry in those verses has this reading.
- `qamats-sam`: the complete verse with each qamats template's Sephardic
  parameter. An entry in this reading must lie inside a Sephardic parameter.

The `form` holds the atom's dependencies in MAM-normal mark order. A vocal
shewa is HEBREW POINT SHEVA NA MUDGASH (U+05C8); a dagesh ḥazaq is HEBREW POINT
DAGESH HAZAQ MUDGASH (U+05C9). In an entry, ordinary shewa (U+05B0) is resting
and an ordinary dot (U+05BC) is not a dagesh ḥazaq. An entry is complete for its
atom and replaces the rules for that atom. Atoms without entries use the rules.

## Rules

The rules read generic text: shewa is U+05B0 and a dot is U+05BC. An atom's
letters run from alef through tav, including final letters, and each letter
carries the following marks up to the next letter. The begadkefat letters are
bet, gimel, dalet, kaf, final kaf, pe, final pe and tav.

1. **Default dagesh rule (2B).** A dot in any letter except a begadkefat letter,
   vav, he or alef is a dagesh ḥazaq.
2. **R4.** A dot in a begadkefat letter is a dagesh qal if that letter is the
   atom's first or the letter before it has a shewa. Otherwise it is a dagesh
   ḥazaq. The preceding letter need not have a vowel point.
3. **R1.** A shewa on the atom's first letter is vocal.
4. **R2 and R3.** A shewa on a letter that is neither the atom's first nor its
   last is vocal if that letter has a dot, of either kind, or if the letter
   before it has a shewa.
5. **Tetragrammaton exclusion.** In an atom whose letters end with yod, he,
   vav, he, R1 to R3 make no shewa vocal. R4 still applies.
6. **Defaults.** A shewa that no rule makes vocal is resting. No rule makes a
   dot in vav, he or alef a dagesh ḥazaq; the phonetic core reads such a dot as
   a shuruq dot or a mappiq.

## Dependencies and checking

An entry retains Hebrew letters; shin and sin dots; vowels from ḥataf segol
through qubuts (U+05B1 to U+05BB); qamats qatan; shewa; the ordinary dot;
U+05BD, whether meteg or silluq; varika; and the two distinguished points.
It drops accents (U+0591 to U+05AF), rafe, maqaf, paseq, sof pasuq, inverted
nun marks, gray maqaf, spaces, extraordinary upper and lower dots and CGJ.
Any code point outside these declared sets stops the reduction and is named
in the error.

Folding the distinguished points to ordinary shewa and dot gives the form to
compare with the reduced MAM atom. The application helper refuses mismatches,
names each failing entry and both forms, and suggests a new atom position
when exactly one atom in the same verse and reading matches. The reader also
rejects redundant entries that agree with the rules, unknown fields, unknown
readings, duplicate keys and noncanonical order. `check` validates the complete
sidecar's closed shape without private data or writes.

An initial dagesh ḥazaq can depend on the preceding atom. An entry does not
retain that preceding atom; its own dot remains part of the checked form.

## Import and maintenance

From the MAM-basics repository root:

```powershell
./.venv/Scripts/python.exe py/main_phonetic_mam.py import-sidecar
```

This hand-run command reads the private marks adapter on every run and writes
only this directory. It compares complete source-marked atoms with the rules,
prints counts by reading and reason, and lists entries whose vocal shewa follows
a letter with qamats qatan. A dot outside begadkefat, vav, he and alef must be
marked as dagesh ḥazaq; otherwise the import stops because the core cannot read it.

After bootstrap, repair entries individually. A changed MAM atom requires a
review of its entry: move an entry if only its position changed, carry over an
unambiguous judgment, and ask Ben when a changed vowel, meteg, varika or other
dependency requires judgment. The importer refuses to replace differing
maintained files unless `--replace-existing` is explicitly supplied. Any use of
that option must be justified in the commit message.

The MAM text retains MAM's terms and Hebrew Wikisource attribution in
[`DATA-LICENSES.md`](../../DATA-LICENSES.md).
