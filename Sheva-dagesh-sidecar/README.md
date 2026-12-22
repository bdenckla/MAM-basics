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
declared [dependencies](#dependencies). SDS applies the [rules](#rules) to each
atom without an entry.

The [SDS client contract](../doc/phonetic-mam-sds.md) defines the verse
bundle, whose schema remains mam-sheva-dagesh-sidecar-v2, and says how to
build it from these files. It also gives the path convention and the public
golden-case command.
The following repository command validates the entries against current
MAM-parsed plus and checks the Phonetic MAM release.

~~~powershell
./.venv/Scripts/python.exe py/main_phonetic_mam.py check
~~~

The Phonetic MAM `export`, which the mega runs, takes its shewa and dagesh
distinctions from these entries and the rules, and validates the entries in the
same way before it writes. Both commands list every entry that no longer
matches, with its verse, path, offset, stored form and MAM's current form, and
suggest a new address when exactly one other atom in the verse matches.

[Phonetic MAM's change log](https://bdenckla.github.io/MAM-basics/phonetic-mam/change-log/)
shows, release by release since 2026-12-12, each change to SDS's marks: a
vocal or resting shewa, or a dagesh ḥazaq or another dot, at each letter. It
says whether MAM's text, an entry, the rules or both made the change, shows the
entries added, removed or changed, and gives the reason that a record in
`provenance/` gives for the change, joined to it by the record's address and
letter.

The comparison of the sidecar with three printed editions, in
[`sheva-dagesh-editions/`](../sheva-dagesh-editions/README.md), compares the
sidecar's marks at the atoms of a full check of 2026-12-16 with Koren, the
Simanim Tanakh and the Simanim Tiqqun. Its export,
`py/main_sd_editions.py export-comparison`, is run by hand. It checks every row
against these files, as they are now, and fails at an atom whose form here has
changed since the check unless the check's eleventh later record, in
MAM-private, lists the change with Ben's decision (his decision 311-1 A of
2026-12-20). So a change to an entry at a compared atom, or an entry added or
deleted there, takes a line in that record and a rerun of the export, in the
same change.

If a verse changes, compare its stored form and location with MAM. Move an
entry when only its location changes. Preserve its distinctions when the
correspondence is unambiguous, and review any newly changed dependency or
ambiguous alignment before editing. The generic MAM text retains MAM's terms
and Hebrew Wikisource attribution. [LICENSE.md](LICENSE.md) gives this
sidecar's attribution and terms. [Data licenses](../DATA-LICENSES.md)

## Rules

The rules read generic text: shewa is HEBREW POINT SHEVA (U+05B0) and a dot is
HEBREW POINT DAGESH OR MAPIQ (U+05BC). An atom's letters run from alef through
tav, including final letters, and each letter carries the following marks up
to the next letter. The begadkefat letters are bet, gimel, dalet, kaf, final
kaf, pe, final pe and tav.

1. **Default dagesh rule (2B).** A dot in any letter except a begadkefat letter,
   vav, he or alef is a dagesh ḥazaq.
2. **R4.** A dot in a begadkefat letter is a dagesh qal if that letter is the
   atom's first or the letter before it has a shewa. Otherwise it is a dagesh
   ḥazaq. The preceding letter need not have a vowel point.
3. **R1.** A shewa on the atom's first letter is vocal.
4. **R2 and R3.** A shewa on a letter that is neither the atom's first nor its
   last is vocal if that letter has a dot, of either kind, or if the letter
   before it has a shewa.
5. **Varika rule.** A shewa on a letter with a varika (HEBREW POINT
   JUDEO-SPANISH VARIKA, U+FB1E) is vocal, wherever that letter stands. The
   rule follows Ben's policy of 2026-12-16: “a "varika shewa", i.e. a shewa
   that shares a letter with a varika, must be considered vocal, i.e. must be
   vocal in the sidecar if a sidecar entry is present for it, and otherwise
   must be considered vocal by the rules. As this varika reflects vocality in
   the Tiberian rather than a modern pronunciation, we may have to loosen that
   policy, but it should at least be our starting policy.”
6. **Tetragrammaton exclusion.** In an atom whose letters end with yod, he,
   vav, he, R1 to R3 make no shewa vocal. R4 and the varika rule still apply.
7. **Defaults.** A shewa that no rule makes vocal is resting. No rule makes a
   dot in vav, he or alef a dagesh ḥazaq; Phonetic MAM's phonetic core takes
   such a dot for a shuruq dot or a mappiq.

## The four varika shewas

[provenance/varika-shewas.json](provenance/varika-shewas.json) records four
shewas that the [varika rule](#rules) made vocal where the sidecar had them
resting. Before the rule, at
[`a3cc1e9f`](https://github.com/bdenckla/MAM-basics/tree/a3cc1e9fc3021d37f472ef12636a0413fc29bccd/Sheva-dagesh-sidecar),
Judges 7:7's entry marked the mem's shewa resting, and the rules left the
three in Psalms resting. The rule, added in
[`50d04781`](https://github.com/bdenckla/MAM-basics/commit/50d04781149f3c02fbe1b653b93c63d7a920018d),
made all four vocal and made Judges 7:7's entry redundant, so no entry shows
them now. Ben asked for the record on 2026-12-16:

> I think it would be a good idea if the sidecar recorded the provenance of the
> four special shewas that are vocal only by virtue of their varika, i.e. the
> ones that disagree with al-hatorah. Is this part of the plan? If not, please
> make it part of the plan

MAM's data has a varika with each of these four shewas:

1. Judges 7:7, the mem, letter 2 of the atom הַֽמְﬞלַֽקְﬞקִים֙
2. Psalms 14:1, the shin, letter 2 of the atom הִֽשְׁﬞחִ֗יתוּ
3. Psalms 14:1, the tav, letter 2 of the atom הִֽתְﬞעִ֥יבוּ
4. Psalms 31:12, the shin, letter 3 of the atom וְלִ֥שְׁﬞכֵנַ֨י

Each record names its letter by the address of its atom, as an entry gives it
(book, chapter, verse, path and offset), and by the letter's number in the
atom, counting from 1. It gives the mark that the sidecar had before the rule,
with its commit and whether an entry or the rules gave it; the mark that it has
since the rule, with the rule's commit; the reason, Ben's policy of 2026-12-16
that the rule carries out; and two public copies of MAM's text, the latest
found without the varika and the earliest found with it, each with its
repository, path, commit and commit time. Each copy holds MAM's text as
downloaded before its commit, so MAM's data gained the varika before the
second copy's commit and after the download behind the first.

The file is in a subfolder, `provenance/`, because each JSON file at the
sidecar's top level has the name of a MAM-parsed-plus file. The subfolder also
holds the record of [the resting shewa at Isaiah 53:12](#the-resting-shewa-at-isaiah-5312).
SDS and its clients read neither file.
[`py/tests/test_sds_varika_provenance.py`](../py/tests/test_sds_varika_provenance.py)
checks varika-shewas.json against MAM-parsed plus: at each record's address the atom's letter
must still be the one recorded, with a varika and a shewa, and SDS must mark
that shewa vocal. A Wikisource refresh that moves or changes one of the four
fails the check, which names the record; a record moves as an entry does. The
same test checks Ben's policy at every entry: no entry may mark a varika shewa
resting. A loosening of the policy, which its words allow, changes that check
too.

## The resting shewa at Isaiah 53:12

From
[`5775c3bc`](https://github.com/bdenckla/MAM-basics/tree/5775c3bcb62f5978b6cfbeca773dbd2cffefd172/Sheva-dagesh-sidecar),
where the sidecar was first distributed, through
[`28b50097`](https://github.com/bdenckla/MAM-basics/tree/28b50097efa04b45e30fd96c65c95694446d7201/Sheva-dagesh-sidecar),
an entry gave the atom חֵטְא at Isaiah 53:12, path [2, 0], offset
148, a vocal shewa on its tet. MAM's data joins the atom by a maqaf to the next.
That vocal shewa was the entry's one distinction: the rules give the shewa resting,
since the tet is neither the atom's first letter nor its last, has no dot and
follows a letter with no shewa. The comparison of the sidecar with printed
editions, in [`sheva-dagesh-editions/`](../sheva-dagesh-editions/README.md),
records that Koren and the Simanim Tanakh, the two editions it compares at this
atom, both have a resting shewa there. Ben wrote on 2026-12-18, of the
comparison's rows for this atom:

> regarding that particular case of חֵטְא, to me SimTan is clearly correct in
> having a resting shewa so we should record the plan to "demote" that shewa
> to resting in the sidecar (if the sidecar is where it gets its current
> vocality from).

By his decision 304-5 A of that day,
[`ed2ce624`](https://github.com/bdenckla/MAM-basics/commit/ed2ce624d676cc36934cff3ec9fa91ae2a561643)
deleted the entry, so SDS's rules now give the shewa resting. The sidecar's
initial data is based on Al-Hatorah Mikraot Gedolot, and Al-Hatorah's text, in
the copy from which that data was made, annotates this shewa as vocal. So here
SDS now differs from Al-Hatorah. The comparison's two rows for this atom kept
the vocal shewa until Ben's decision 311-1 A of 2026-12-20, by which its export
takes each change to the sidecar at a compared atom, as the paragraph on that
comparison before [Rules](#rules) says; they now agree with both editions.

By Ben's answer of the same day to session 304's decision 304-6, "304-6 A",
[provenance/changed-shewas.json](provenance/changed-shewas.json) records the
change. Its record names the letter as the
[varika records](#the-four-varika-shewas) do, by its atom's address and the
letter's number in the atom, counting from 1. It gives the mark before the
change, vocal, with whether an entry or the rules gave it and the first and
last commits that had it, `5775c3bc` and `28b50097`; the mark after the change,
resting, with whether an entry or the rules give it and the change's commit,
`ed2ce624`; and the reason, Ben's paragraph about this atom and his decision
304-5 A. A later change of a shewa's mark by Ben's decision, from vocal to
resting or from resting to vocal, takes a record in the same file.

A record with `"publish_on_verse_page": true` supplies its reason to a
**Pronunciation note** on the Phonetic MAM chapter page. Select reasons that
explain an editorial choice readers may encounter in another edition.

[`py/tests/test_sds_changed_shewas_provenance.py`](../py/tests/test_sds_changed_shewas_provenance.py)
checks the file against MAM-parsed plus and the sidecar: at each record's
address the atom's letter must still be the one recorded, with a shewa; SDS
must give that shewa the mark recorded after the change; and an entry must be
at the address if the record says an entry gives that mark, and none if it says
the rules do. A Wikisource refresh that moves or changes the letter fails the
check, which names the record; a record moves as an entry does.

Ben's paragraph about this atom went on:

> Also study and report on this rare phenomenon of an unpointed letter (in
> this case alef) ending an atom, where the previous letter has any kind of
> shewa. My claim is that this should only ever be a silent shewa and this
> letter is "more silent that a mater lectionis", i.e. in this case a true
> silent alef, i.e. not just not representing a consonant sound, but
> representing no sound at all. Indeed this feels like it should be a k/q, but
> I take it that it is not?

On 2026-12-18 MAM's data had 225 atoms whose last letter has no point and follows
a letter with a shewa. Each of the 225 ends in an alef, none is in a ketiv/qere,
and SDS gave the shewa resting at all of them but this one. By Ben's decision
304-2 B of that day, his claim is a check rather than a rule:
[`py/tests/test_sds_final_unpointed_letter.py`](../py/tests/test_sds_final_unpointed_letter.py)
fails wherever SDS gives a vocal shewa on the letter before an atom's last letter,
when that last letter keeps none of the marks among the sidecar's
[dependencies](#dependencies). Before the entry was deleted, the check failed at
this atom alone.

## Dependencies

An entry's form, and the atom it is compared with, keep Hebrew letters; shin
and sin dots; vowels from ḥataf segol through qubuts (U+05B1 to U+05BB);
qamats qatan; shewa; the ordinary dot; HEBREW POINT METEG (U+05BD), whether
meteg or silluq; varika; and the two distinguished points. The reduction drops
accents (U+0591 to U+05AF), rafeh, maqaf, paseq, sof pasuq, inverted nun marks,
gray maqaf, spaces, the extraordinary upper and lower dots and the combining
grapheme joiner. Any code point outside these declared sets stops the
reduction and is named in the error.

An initial dagesh ḥazaq can depend on the preceding atom. An entry does not
retain that preceding atom; its own dot remains part of the checked form.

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

## The Phonetic MAM sidecar

Until 2026-12-12 MAM-basics also kept an older sidecar with the same
distinctions, made for the Phonetic MAM exporter alone, in
`in/sheva-dagesh-sidecar/`: 39 files, one for each book, under the schema
mam-sheva-dagesh-sidecar-v1, each of whose entries named an atom by its
position in the text that Phonetic MAM's projection makes of a verse. At Ben's
request of 2026-12-12 it was removed, and the Phonetic MAM exporter now has
SDS mark each verse from this sidecar, in memory, before the projection.
[MAM-basics at `6ffa8c78`](https://github.com/bdenckla/MAM-basics/tree/6ffa8c78a7b3baad2dd01a008145257597b9ac5f/in/sheva-dagesh-sidecar)
holds it.
