# The English of MAM's doc-notes

MAM, [Miqra according to the Masorah](https://en.wikisource.org/wiki/User:Dovi/Miqra_according_to_the_Masorah),
is an edition of the Hebrew Bible. Its documentation notes, which are in Hebrew, say what its sources have
and why its text is as it is. This directory has those notes in English, as JSON files that set each piece
of English beside the Hebrew that it translates. Its tables say what the terms and the sigla in the English
stand for.
<!-- No non-Dovi equivalent currently exists for this page on en.wikisource.org. -->

**The English is made by AI.** Claude drafted it, and it awaits human review. Avi Kadish is the author of
the Hebrew, whose source is Hebrew Wikisource.

All of the directory is under CC BY-SA 4.0. [`LICENSE.md`](LICENSE.md) has the terms and the attribution.

Whoever uses the data needs the sections before [For the translator](#for-the-translator). The rest are for
whoever writes the English.

## What this directory holds

These files are the source of the English of MAM's documentation notes. The first use of that English
is the edition `gh-pages/MAM-with-engdoc/`, "MAM with English doc-notes", which is MAM-with-doc with its
doc-notes in English. A few of the site's other pages that show a single doc-note take its English from
here too, through `py/doc_notes_en/notes.py`.

A **doc-note** is one note of MAM's, on one target in one verse, which is its **lemma**. A **doc-part**
is one of the parts that the `ש` template separates in it. Each doc-part has its own English.

## Files and entries

There is one JSON file for each file of `MAM-parsed/plus/`, under the same name. A file has `schema` and
`book39s`, one item for each of that file's books in its order. Each item has:

- `book`, the MAM 39-book identifier, such as `Ruth`;
- `finished`, the date on which the book was finished: each of its doc-parts had English then, or was
  [marked as untranslated](#a-doc-part-without-english);
- `entries`, one on each line, in the order of MAM's verses and of the doc-parts in each.

This is an entry of Ruth:

```json
{"cv": "1:2", "he": "ל=שְׂדֵי־מוֹאָ֖ב (אין געיה)", "en": "{ל} has שְׂדֵי־מוֹאָ֖ב (no $gaya)"}
```

An entry has:

- `cv`, the chapter and verse as MAM numbers them;
- `he`, the doc-part's Hebrew as MAM-with-doc shows it, as plain text in MAM's order of marks. Its rare
  markup is in the constructs below. In an abbreviation it may have an ASCII `'` or `"` where MAM-with-doc
  shows a true geresh or true gershayim, and around a quotation it has `<` and `>` where MAM-with-doc shows ‹
  and ›;
- `en`, the English, in the same constructs, or null in [a doc-part without
  English](#a-doc-part-without-english);
- `why`, in few entries, a remark for the translator, which a program that shows the English can ignore. It
  is the reason for an exception to a check, such as `check 4: סימנים here is “signs”`, or, beside a null
  `en`, what the English waits for.

## How to join an entry to its doc-part

**An entry belongs to its doc-part by its verse and its exact Hebrew.** One entry serves every doc-part of
its verse that has that Hebrew.

`MAM-parsed/plus/` has the doc-parts, in the file of the same name. [Reading
MAM-parsed-plus](https://bdenckla.github.io/MAM-basics/MAM-parsed/plus/html/mpplus.html) describes its format,
with a page on [the `נוסח` template](https://bdenckla.github.io/MAM-basics/MAM-parsed/plus/html/mpplus_docnote.html)
and one on [the `מ:הערה-2` template](https://bdenckla.github.io/MAM-basics/MAM-parsed/plus/html/mpplus_haarah_2.html).
These steps take you from there to an entry:

1. **Find the doc-notes.** Look in columns C and E of each verse, and in the book's `good_ending_plus`. Each
   `נוסח` template there is a doc-note, however deep in other templates it stands. So is each `מ:הערה-2`
   template, unless it is the whole target of a `נוסח`. The doc-notes of column D, on where a seder or a
   chapter begins, are not here, since MAM-with-doc does not show them.
2. **Take the verse.** A doc-note in column E has the `cv` of its verse. One in column C is on the space
   before its verse, and has the `cv` of the verse before that, which may be in the chapter before. One in
   `good_ending_plus` has the `cv` that `last_chapnver` gives.
3. **Divide the doc-note into its doc-parts.** They are in the second parameter of the `נוסח`, with a `ש`
   template between each two. A `מ:הערה-2` has one doc-part, which is its second parameter with `(מ:הערה) `
   before it. If it is the whole target of a `נוסח`, that doc-part comes before the doc-note's others.
4. **Make each doc-part plain text.** Its strings stay as they are, and its templates become:

   | Template | In `he` |
   |---|---|
   | `מ:לגרמיה-2` | a thin space and a paseq |
   | `מ:פסק` | a no-break space, a double vertical line and a space |
   | `מ:אות-ג`, `מ:אות-ק` | `{big:…}`, `{small:…}`, with its first parameter |
   | `מ:אות לתשומת לב` | `{attention:…}`, with its first parameter |
   | `צבע גופן` | `{gray:…}`, with its second parameter. The first is the color, always gray |
   | `מודגש` | `'''…'''`, with its first parameter |
   | `מ:כינוי בציטוט` | `{…}`, with its first parameter. It is a siglum inside a quotation from a scholar’s book, the only siglum that the Hebrew marks |
   | `מ:אות-מיוחדת-במילה` | its first parameter |
   | `מ:קישור בהערה` | `[…](…)`, with its second parameter as the label and its first as the address |
   | `מ:קישור פנימי בהערה` | the same, but its first parameter is the name of a page of Hebrew Wikisource. The address is `https://he.wikisource.org/wiki/` and that name, percent-encoded, with `_` for each space. A colon stays, but after the `#` it is `%3A` |

5. **Find the entry of that verse whose `he` is the same,** taking the marks `"`, `”` and `״` as equal, since
   `he` has gershayim for most of the quote marks in abbreviations.

On 2026-12-25 these steps took every doc-part of MAM to its entry, but for one on Exodus 39:10 that is empty.

Some doc-parts are not here. The edition makes them itself, from trivial ketiv/qere templates, and
`py/py_misc/trivial_qere_to_doc.py` has their English beside their Hebrew.

## The constructs

| Construct | What it is | Its hover |
|---|---|---|
| `$gaya` | a technical term, to show in unpointed Hebrew. An English noun takes a plural, as in `$gaya marks`; the term does not | its transliteration. `terms.json` has the Hebrew and the transliteration |
| `$tijan`, `$taj`, `$al_taj` | the name of the Yemenite codices, the name of one, and the Aleppo Codex’s name in Arabic: terms that show in unpointed Hebrew too | what it is, in `terms.json` under `en` |
| `{ל}`, `{ש1?}`, `{כתי״ל}` | a siglum with its signs | its English explanation, in `sigla.json` under the siglum without its signs. Each sign has a hover of its own |
| `{any:מ״ג}` | the siglum of a book of many printings, where the doc-note means another printing than the siglum does by itself: `the Warsaw printing of {any:מ״ג}`. It shows without `any:` | the title of the book alone, in `sigla.json` under `any:מ״ג` |
| `{!}`, `{?}` | a sign that does not follow a siglum: `WLC{!}` | what the sign says, in `signs.json` |
| `{h:ו}`, `{h:אלי קרי}` | other unpointed Hebrew, one letter or more | |
| a bare pointed word, or several | a quotation from the Bible or a manuscript | |
| `{q:…}` | a quotation that has something else in it, such as a plus sign or brackets | |
| `{{rtl\|{א}({h:ע,ק})}}` | one item that has sigla and other Hebrew in it, with only punctuation between them, so that it reads from right to left as one piece | |
| `{big:X}`, `{small:X}`, `{gray:X}`, `{attention:X}` | letters set apart within a word, as large, small or gray, or as a letter that the doc-note draws attention to, which our editions show in a color of its own | |
| `''…''`, `'''…'''` | italics, as for a book's title, and bold | |
| `[label](https://…)` | a link | |
| the printed tradition | the English of דפוסים, in plain words, with a small or a capital T | what it means, in `phrases.json` |
| WLC, UXLC | the English of המקליד and הקלדה, in plain letters | what it means, in `phrases.json` |
| EVR | the beginning of a shelf mark of St. Petersburg, such as EVR II B 8, in plain letters | what it means, in `phrases.json` |
| `{{added\|text}}` | what only the English has, such as the translation of a quoted Masoretic note. Show it in square brackets; the site's pages have it in gray too. Any other square bracket is one of the Hebrew's | |
| `{{corrected\|text\|Hebrew\|note}}` | the correction of a mistake in the Hebrew: the right English, the words of the Hebrew that it corrects, and what the Hebrew has | the note. If the text has hovers of its own, they go into this one, before the note, and end in one period: `zaqef qatan. The Hebrew has …` |

So the entry above shows as ל has שְׂדֵי־מוֹאָ֖ב (no געיה), with the hovers “Leningrad Codex” and “gaʿya”.

A link's label, a correction's text, a `{{rtl|…}}`, an `{{added|…}}`, and what is in italics or in bold can have
constructs in them. So can a bare pointed word, `{h:…}` and `{q:…}`, but only letters set apart.

A quote mark in an abbreviation may be ASCII here, as in the Hebrew. The page shows true gershayim, and so
can any program: in a siglum, in `{h:…}` and in `{q:…}`, a quote mark between two Hebrew letters is always one.
An ASCII apostrophe after a Hebrew letter always stands for a geresh in the English, and the page shows a true
geresh. The signs `<` and `>` always stand around a quotation, and the page shows the guillemets ‹ and ›. Type
them where the Hebrew does. At the few places where the Hebrew itself has ‹ and ›, the English has them too.

`py/mb_misc/doc_note_english.py` renders the constructs for the site's pages, and raises on anything else.

## The tables

`tables/` has what the constructs stand for, so that a program in any language can show the English with its
hovers:

| File | Its items |
|---|---|
| [`terms.json`](tables/terms.json) | each term that the English uses, such as `$gaya`: `he`, its Hebrew, and `transliteration`. A term whose hover says what it is, such as `$tijan`, has that hover too, in `en` |
| [`sigla.json`](tables/sigla.json) | each siglum that the English uses, as it is written there but without its signs, such as `א(ס)` or `any:מ״ג`: its explanation in Hebrew, `he`, and in English, `en` |
| [`signs.json`](tables/signs.json) | the signs `?` and `!`: `en`, what each says |
| [`phrases.json`](tables/phrases.json) | the phrases that have a hover, “the printed tradition”, “WLC”, “UXLC” and “EVR”: `en`, what each means |

A table has `provenance`, `schema`, and its items in an object under the name of the file. The tables have a
folder of their own because each JSON file beside this README has the name of a file of `MAM-parsed/plus/`.
A command writes them from what the site's pages use, so never edit them by hand.

## A doc-part without English

An entry whose `en` is null marks its doc-part as **untranslated**. Its `why` begins with `untranslated: ` and
says what the English waits for, as `untranslated: nobody has explained its siglum ט yet` does. Since 2026-12-25
one doc-part is marked, [the first of a doc-note on Exodus 36:21](#the-doc-part-on-exodus-3621).

A doc-part has no English either if MAM's Hebrew has changed since it was translated: no entry matches it any
more. `out/doc-notes-en-behind.json` lists the doc-parts of both kinds.

In place of the English, the edition shows “[The English of this is not ready.]” and the doc-part's Hebrew.

## For the translator

Read this before writing or updating the English in this directory.

- [`doc/english-translation-decisions.md`](../doc/english-translation-decisions.md) has Ben's policies
  for terms, sigla, abbreviations and references to verses.
- The `hebrew-prose` skill, with its `references/mam-basics.md`, has the rules for prose about accents. In this
  translation “word” stands for תיבה, in place of the skill's rule to name the unit.
- [`doc/waiting-on-wikisource-refresh.md`](../doc/waiting-on-wikisource-refresh.md) has what the next refresh
  from Hebrew Wikisource has to do in this English.
- [`doc/PLAN-english-doc-notes.md`](../doc/PLAN-english-doc-notes.md) is the finished plan of this work. It
  records Ben's decisions on the work, what each phase did, and what came of Codex's first eight reviews. Ben
  closed it on 2026-12-30 (95-1), and nothing more goes into it.

Write the English in [the constructs](#the-constructs). `py/mam_intro/terms.py` lists the terms that there
are, and `py/mam_intro/sigla.py` the sigla.

When MAM's Hebrew changes, no entry matches it any more, and the doc-part is **behind**. The edition then
shows its new Hebrew with a mark, and `out/doc-notes-en-behind.json` lists it beside the old Hebrew and its
English. Never edit an entry's `he` by hand: give the new Hebrew an English of its own, with `take` or `fill`.
Both commands also drop each entry that no doc-part uses any more, once every doc-part of its verse has
English.

If a doc-part's English has to wait, mark it as [untranslated](#a-doc-part-without-english) with `take`. The
list of what is behind then gives the `why`, and the mark stays until `take` or `fill` puts English in its
place.

### The doc-part on Exodus 36:21

The first doc-part of [the doc-note there](https://bdenckla.github.io/MAM-basics/MAM-with-doc/A2-Exodus.html#c36v21)
has the siglum ט, twice, and nobody has explained that siglum. [Question 1 of issue
424](https://github.com/bdenckla/MAM-basics/issues/424) asks Avi what it means. Once Avi has answered, a session
gives the doc-part its English:

1. Put the siglum into `py/mam_intro/sigla.py`, with both hovers, and into
   [`doc/sigil-decoding.md`](../doc/sigil-decoding.md), whose section “Sigla that are slips” ends by calling it
   unexplained.
2. Write the English, and put it into the data with `take`, as [How a book is worked](#how-a-book-is-worked)
   says. It takes the place of the mark. If the siglum is a slip, the English has the right one in a
   `{{corrected|…}}`.
3. Do what [After a change to the English](#after-a-change-to-the-english) says. The doc-part is then no longer
   in `out/doc-notes-en-behind.json`.
4. Take this section out, with the sentence under [A doc-part without English](#a-doc-part-without-english) that
   links to it. `doc/english-translation-decisions.md`, “The introduction comes first”, and
   `doc/waiting-on-wikisource-refresh.md` name the doc-part too.

## How to translate

1. **Say what the doc-part says, and no more.** The English claims nothing of its own about a manuscript. If
   the Hebrew leaves out something that an English reader needs, put it in `{{added|…}}`, which shows it in
   square brackets and in gray (Ben's decision 87-3). Do so within one of the Hebrew's own brackets too. Type a
   square bracket only for one that the Hebrew has: a check counts them.
2. **Put words for the notation** (Ben's decision 83-2, which changed 347-2). `X=Y` says that the source X
   has Y, so the English says `X has Y`. A doc-part that opens with an equals sign opens with `MAM has the
   same as `. The signs ? and ! stay beside their siglum. Put a space after each comma of a list. [Words for
   the notation](#words-for-the-notation) has the rest.
3. **Be as terse as the Hebrew,** but give a bare term in parentheses its "with": both `(געיה)` and
   `(בגעיה)` are `(with a $gaya)`, and `(אין געיה)` is `(no $gaya)`.
4. **End as the Hebrew ends.** If it has no final period, the English has none.
5. **Translate a source whose name is a whole word,** such as דפוסים, קורן and ברויאר, and keep a siglum
   that is a letter or an abbreviation. `py/doc_notes_en/named_sources.py` has the names. The name of the
   Yemenite codices stays in Hebrew, as the term `$tijan`, or `$taj` for one of them. Ben wished it so on
   2026-12-30, as
   [`doc/english-translation-decisions.md`](../doc/english-translation-decisions.md) says.
6. **Shorten a reference to a verse where the Hebrew does,** and as much: "2 Kgs. 17:13" for `מל"ב יז,יג`,
   "Leviticus 10:6; 21:10" for `ויקרא י,ו; כא,י`.
7. **Correct a mistake of substance,** such as a wrong verse, with `{{corrected|…}}` (decision 347-4), and
   list it for the batch's issue. A slip of grammar or typing that leaves the meaning clear needs nothing.
8. **Never type a pointed word.** Write its slot from the sheet, such as `@1`.
9. Use curly quotes and apostrophes, and precomposed letters such as ḥ. Never say "reading" for what a
   source has.
10. **Join two names of one sign with "aka",** as in `a $meteg (aka $gaya)`. "Or" could suggest two signs
    (Ben, 2026-12-29). No doc-part has needed it yet. Between two names of one manuscript or edition, "or"
    is usually clear, and stays (decision 88-1).

### Words for the notation

In the Hebrew, a siglum and the word that it has often stand with only a sign between them. In an English line
such a sign shows no direction, so the order of the Hebrew on its two sides is challenging to follow. By Ben's
decision 83-2 of 2026-12-28 the English has words there, and the check allows no equals sign in it.

| The Hebrew's notation | The English |
|---|---|
| `ל=X`; `א,ל=X`; `דפוסים=X`; `דפוסים וקורן=X` | {ל} has X; {א}, {ל} have X; The printed tradition has X; The printed tradition and Koren have X |
| `ל!=X`, `ל?=X` | {ל!} has X, {ל?} has X |
| `=א,ל`, `=א,ל ובדפוסים` | MAM has the same as {א}, {ל}; MAM has the same as {א}, {ל} and the printed tradition |
| `קרי=X`, `קורן-קרי=X` | the $qere is X, Koren’s $qere is X |
| `(געיה)`, `(געיה ומקף)` | (with a $gaya), (with $gaya and $maqaf) |
| `("יהי" בטעם מונח)` | (the word {h:יהי} with the accent $munax) |
| `<א(ס)=מתג? כן>`, `<א(ס)=מקף? אינו כן אלא מונח>` | <{א(ס)} has a $meteg? Yes>, <{א(ס)} has a $maqaf? It is not so, but with a $munax> |
| `<רביע? לא כן אלא בזקף קטן>`, after a list of sources that has `א(ס)` | <{{added\|{א(ס)}:}} with a $revia? Not so, but with a $zaqef_qatan> |

One source “has”. Several sources, or a plural name such as “some books”, “have”. “And” goes before the last
of a list only if that last one is a name.

Two pieces of Hebrew can also stand side by side in the middle of a sentence. Put the word there that says how
they go together:

- **“as in”** before a pointed word that shows what was said: `the $gaya is on the penultimate syllable, under
  the {h:י}, as in <…>`. If the word shows what the doc-part says is not so, write **“which would be”**: `but not
  under the letter {h:י} [which would be …]`;
- **“that is,”** between two forms of one word, such as a typing with a plus sign and the word itself, and
  before what explains a term: `$shuruq {{added|that is, a $qubuts}}`;
- **“in”** between a mark and the word that has it, and before the sources in a bracket: `with a $qamats in
  <…>`, `(in {ל}, {ל1}, as against {ק3}, {ו})`;
- **“with the note”** before a Masoretic note, as in `{ש1} [with the note “…”]`, or **“which has”** after a
  list of sources;
- **“and then”** before the accents of the words that follow: `(the word {h:כי} with the accent $munax, and then
  $munax and $zarqa)`;
- **“and so”** before a source that has no verb of its own: `and so, following them, in Koren`.

Where no word would improve the English, leave the two side by side. So stand `$setumah $parashah`, and a word
and its paseq.

**A quotation of ''Meʾorot Natan'' names its siglum** (Ben's decisions 90-1 and 90-4). Such a quotation, between
the signs `<` and `>`, is mostly a question about the Aleppo Codex and its answer. In more than half of them the
Hebrew has `א(ס)=` inside the signs, or names the source in the words before the quotation. Elsewhere the English
adds the siglum inside the signs, as in the table's last row, so that nobody has to look for it in the list of
sources. It adds `א(ס)` at seven places in Exodus too, where that list has `א(ק)` instead, since the words there
are from ''Meʾorot Natan'' as well: 28:15, 28:18, 28:20, 28:41, 32:2, 32:3 and 33:11.

### WLC and UXLC

The Hebrew has two words for the digital transcription of {ל} from which MAM began: `המקליד`, “the
transcriber”, and `הקלדה`, “the transcription”. The English names it instead (Ben's decisions 63-1 to 63-3):

1. **Both words are “WLC”,** with a version where the Hebrew gives one: “WLC 4.14”.
2. **Write “UXLC” where only UXLC can be meant.** UXLC, the edition at tanach.us, began from WLC 4.20. Since
   then it has corrected words and added notes. `in/` has six versions of WLC, from `in/wlc412/` to `in/wlc422/`,
   and `in/UXLC-39/` has UXLC as it is now. MAM used tanach.us's copies of WLC, which are not always the same as
   WLC's own files. At Genesis 5:29, tanach.us's copies of 4.12 to 4.18 lack an accent that WLC's own files have.
3. **WLC may itself correct, remark and decide:** “WLC corrected it without remarking on it”.
4. **Add a version that the Hebrew leaves out** if what the doc-part says is not true of the newest WLC:
   `WLC {{added|up to version 4.20}}`. Where a doc-part cites a note that WLC has since dropped, name the last
   version that has the note: `WLC’s note {{added|up to version 4.14}}`. If the doc-part is not true of 4.10
   either, name the first version as well: `{{added|from version 4.12}} up to version 4.18`. tanach.us's list of
   the changes from 4.10 to 4.12 shows that for a word, in `in/mam-ws-intro/westminster-typing.mediawiki`. The
   list leaves out a change of a note alone, and has nothing on Zephaniah or Daniel. For those, look in morphhb's
   first files on GitHub, commit `c299c30a` of openscriptures/morphhb, which are from before 4.12.

### A shelf mark of St. Petersburg

Before a shelf mark that begins with EVR the Hebrew names the city, as in `פטרבורג-EVR-II-C-1`. The English
has the shelf mark alone, “EVR II C 1” (Ben's decision 108-1), and the hover of “EVR” has the library and the
city. A check reports an English that names the city. A manuscript of another city keeps its city, as in
“Cairo 13” and “Vatican 448”, since only a number would be left without it.

## Settled English

Use these, and add to them what recurs. The introduction's English, in `in/mam-intro-edition/english/`, is the
first place to look for a word that is not here.

| Hebrew | English |
|---|---|
| `=א,ל ובדפוסים`, `ורוב הדפוסים` | MAM has the same as {א}, {ל} and the printed tradition; and most of the printed tradition |
| `ל=X ובדפוסים ובסימנים` | {ל} has X, and so in the printed tradition and in the Simanim Tanakh |
| `=א ומסורות-א,ל וטברנית` | MAM has the same as {א}, the Masorah of {א} and of {ל}, and a Tiberian Masoretic note |
| `ומסורת-ל וטברניות` | the Masorah of {ל}, and Tiberian Masoretic notes |
| `(געיה)`, `(אין געיה)`, `(בגעיה)` | (with a $gaya), (no $gaya), (with a $gaya) |
| `(בגעיה ימנית)`, `געיה אמצעית` | (with a $gaya on the right), a $gaya in the middle |
| `(חטף)`, `(אין חטף)`, `(בחטף פתח)` | (with a $xataf), (no $xataf), (with a $xataf_patax) |
| `(טעם זקף גדול)`, `(בטעם גרשיים)` | (the accent $zaqef_gadol), (with the accent $gershayim) |
| `(כתיב מלא וי״ו)`, `(כתיב חסר וי״ו)` | (full spelling, with a {h:ו}), (defective spelling, without a {h:ו}) |
| `(כתיב מלא וי״ו וחסר יו״ד)` | (full spelling, with a {h:ו}, and defective, without a {h:י}) |
| `(כתיב יו״ד)` | (spelled with a {h:י}) |
| `אין דגש`, `חסר דגש` | no $dagesh, without a $dagesh. `אין` says that a mark is not there, and `חסר` that it is missing |
| `(קו״ף דגושה)` | (with a $dagesh in the {h:ק}) |
| `חסרות נקודות החטף בעי״ן` | the dots of the $xataf under the {h:ע} are missing |
| `(אות נו״ן גדולה)`, `(אין אות גדולה)` | (a large letter {h:נ}), (no large letter) |
| `באות בי״ת`, `בבי״ת` | on, in or under the letter {h:ב}; on, in or under the {h:ב}. The English has the letter and not its name |
| `הערת המקליד`, `הערות דותן וברויאר` | WLC’s note, The notes of Dotan and Breuer |
| `המקליד`, `הקלדה` | WLC, or UXLC, as [above](#wlc-and-uxlc) |
| `הכתר`, `כתי״ל` | the Aleppo Codex, {כתי״ל} |
| `שיטת-א`, `שיטת הכתר`, `דרכו של הכתר` | the method of {א}, the method of the Aleppo Codex, the practice of the Aleppo Codex |
| `=ק ושיטת-א ובדפוסים`, `=ל ומסורת-ל ורמ״ה` | MAM has the same as {ק}, the method of {א}, and the printed tradition; MAM has the same as {ל}, the Masorah of {ל}, and {רמ״ה}. The comma after “of {א}” keeps the next source apart from it |
| `וכך`, `וכן`, `וכמו כן` | and so in, and so in, and likewise in |
| `וכך הכריעו ברויאר ומג״ה` | and so Breuer and {מג״ה} decided |
| `בניגוד ל`, `ע״פ`, `לגבי` | contrary to, according to, with regard to |
| `בתחום שלטונו של` | in the domain of |
| `מטושטש`, `מחוק`, `חריג` | blurred, erased, unusual |
| `ציין ספק געיה` | noted a doubtful $gaya |
| `אמנם`, `אבל`, `כנראה`, `ייתכן` | however, but, apparently, it is possible |
| `ראו`, `השוו`, `לעיל`, `להלן` | see, compare, above, below |
| `תיבה`, `אות` | word, letter. It is “chanted word” only where “word” would point at the wrong one, as at Ecclesiastes 2:1 and 4:8 |
| `[אחרי תיקון]`, `[לפני תיקון]` | [after correction], [before correction] |
| `נקרא ולא נכתב`, `נכתב ולא נקרא`, `שאינה נכתבת` | read aloud but not {{added\|officially}} written, {{added\|officially}} written but not read aloud, which is not {{added\|officially}} written (Ben's decision 111-1) |
| `קרי ולא כתב`, `כתב' ולא קרי'`, `אלי קרי` and the like, in a quoted Masoretic note on a word that is read aloud but not officially written, or officially written but not read aloud | kept in `{h:…}`, with no translation after it (Ben's decision 91-1) |
| `יש רווח ניכר ובו עיגול מסורה להערה` | there is a clear space, and in it a Masorah circle for the note |
| `חסרים ניקוד וטעמים` | there are no points and accents |
| `ויקרא י,ו (שמיני)` | Leviticus 10:6 (Shemini), the name of the weekly portion |
| `=ל1,ב,ש`, `=א` | MAM has the same as {ל1}, {ב}, {ש}; MAM has the same as {א}. A bare list of sigla has no “and” |
| `=ל1,ב ומסורת-ל וטברניות ורמ״ה` | MAM has the same as {ל1}, {ב}, the Masorah of {ל}, Tiberian Masoretic notes and {רמ״ה} |
| `וכמו כן בתיגאן ובדפוסים` | , and likewise in the $tijan and in the printed tradition |
| `קורן, ברויאר, סימנים, מכון ממרא` | Koren, Breuer, the Simanim Tanakh, Mechon Mamre |
| `ל=פרשה סתומה`, `ל=אין פרשה` | {ל} has a $setumah $parashah, {ל} has no $parashah |
| `(כתיב מלא יו״ד ומלא יו״ד)` | (full spelling, with a {h:י}, and full, with a {h:י}) |
| `(כתיב אל״ף)` | (spelled with an {h:א}) |
| `ל=יתיר ו'` | {ל} has the {h:ו} as $yatir |
| `חסר דגש באות שי״ן`, `חסר מקף` | without a $dagesh in the letter {h:ש}, without a $maqaf |
| `(השמטת נקודת הרביע)`, `(השמטת סימן העולה)` | (omission of the $revia dot), (omission of the $oleh mark) |
| `(מקום המתיגה)`, `(אין מתיגה)` | (the place of the $metigah), (no $metigah) |
| `(מקף בתיבת משרת הנחוץ לקריאה)` | (with a $maqaf after a word with a conjunctive, needed for reading aloud) |
| `(תיבה מוקפת בגעיה)` | (a word joined by $maqaf, with a $gaya) |
| `(נקודה בוי״ו עיצורית)` | (a dot in the consonantal {h:ו}) |
| `(טעם כפול בכתב־היד)` | (a doubled accent in the manuscript) |
| `(באות רגילה)` | (with an ordinary letter) |
| `חסר פשטא מלעיל` | without a $pashta on the stressed penultimate syllable |
| `כדרכו`, `בניגוד לדרכו` | as is its practice, contrary to its practice |
| `שם הוי"ה` | the Tetragrammaton |
| `המקליד תיקן בלי להעיר` | WLC corrected it without remarking on it |
| `ואולי נפלה טעות` | and perhaps this is a mistake |
| `(מ:הערה) בספרי ספרד ואשכנז` | (Note) In the Sephardic and Ashkenazic scrolls, … |
| `ראו בהערה לעיל על פסוק א'` | See the note above on verse 1 |
| `טעמי המקרא, יא.43 (עמ' 285)` | ''Taʿamei ha-Miqra'', 11.43 (p. 285) |
| `מהדורתו הראשונה (מוסד הרב קוק)`, `חורב`, `כתר ירושלים` | his first edition (Mossad Harav Kook), Ḥorev, the Jerusalem Crown |

### Settled in Phase 3

The rows are from Phase 3's batches. Where a slash divides a row's Hebrew, it divides the English in the same
order.

| Hebrew | English |
|---|---|
| `ראו רשימת ברויאר ב"ספיקות שאין להם הכרע", הערה 8 ובספר טעמי המקרא פרק ח` | see Breuer’s list in “Doubts That Cannot Be Resolved”, note 8, and the book ''Taʿamei ha-Miqra'', chapter 8 |
| `ברויאר, הערת שוליים` / `הערה 23` / `עמ' 184` / `שם` | footnote / note 23 / p. 184, pp. 81–87 / there |
| `<א(ס)=מתג? כן>` | <{א(ס)} has a $meteg? Yes>. These are the questions and answers of ''Meʾorot Natan''. [Words for the notation](#words-for-the-notation) says what to add where one does not name its siglum |
| `אינו כן אלא X` / `לא כן אלא X` | It is not so, but X / Not so, but X. A mark takes “with”: but with a $tsere |
| `כן אבל בלי מתג` | Yes, but without a $meteg |
| `<א(ס)=מלעיל? כן>` / `מלרע` | stressed on the penultimate syllable? Yes / stressed on the last syllable |
| `שוא לבד`, `בשוא לבד` | only a $shewa, with only a $shewa |
| `א(צילום ויקס)` | a siglum with its parentheses, if sigla.py has it; otherwise {א} (Wickes’s photograph) |
| `שש נקודות` / `חמש נקודות` | six dots / five dots (two $tsere; a $tsere and a $segol): translate the number only |
| `פטרבורג-EVR-II-B-8(1ב)` | EVR II B 8 (1b), [without the city](#a-shelf-mark-of-st-petersburg). `(8ב)` is (8b), `(12א)` is (12a) |
| `ותיקן-448` / `פריז 25` / `תנ"ך ליסבון` | Vatican 448 / Paris 25 / the Lisbon Bible |
| `היללי` / `ש2 (כתר שם טוב)` | Codex Hilleli / {ש2} (Keter Shem Tov) |
| `בכתבי־יד ספרדים (נוספים) כגון` | in (other) Sephardic manuscripts such as |
| `מ״ג דפוס ונציה` | the Venice printing of {מ״ג}. `מ״ג-ונציה` is the siglum |
| `מ״ג ורשה`, `מ״ג נטר` | the Warsaw printing of {any:מ״ג}, the Netter printing of {any:מ״ג} |
| `ליסר`, `בער`, `לטריס`, `היידנהיים`, `גינצבורג` | Leeser, Baer, Letteris, Heidenheim, Ginsburg |
| `דפוס היידנהיים` / `דפוס לטריס` | the Heidenheim edition / the Letteris edition |
| `כתבי־יד מאת שמואל בן יעקב` | manuscripts by Samuel ben Jacob |
| `חלק מהדפוסים` / `רוב הדפוסים` / `דפוסים רבים` / `יש דפוסים=` | part of the printed tradition / most of the printed tradition / much of the printed tradition / some of the printed tradition has |
| `תיגאן בכתב־יד` / `תאג' חבשוש` / `תאג' דפוס ראשון` | the manuscript $tijan / the Ḥabshush $taj / the first printed $taj |
| `חלק הדקדוק` | the grammatical part (of the first printed $taj) |
| `ספרי תימן`, `ספרי ספרד ואשכנז`, `ספרי התורה של כל העדות` | the Yemenite scrolls, the Sephardic and Ashkenazic scrolls, the Torah scrolls of all the communities |
| `יש ספרים=` / `ס"א` / `בס"א כ"י` in Minḥat Shai’s words | some books have / another version / in one book, a manuscript |
| `ב"א`, `ב"נ`, `בן־אשר`, `בן־נפתלי` | Ben Asher, Ben Naphtali |
| `ספר החילופים`, `בחילופים` | ''Sefer ha-Ḥillufim'', in the ''Ḥillufim'' |
| `מאורות נתן`, `אור תורה`, `מנחת שי`, `דעת מקרא`, `דקדוקי הטעמים`, `אכלה ואכלה` | ''Meʾorot Natan'', ''Or Torah'', ''Minḥat Shai'', ''Daʿat Miqra'', ''Diqduqei ha-Teʿamim'', ''Okhlah we-Okhlah'' |
| `ברויאר (נוסח המקרא ב"כתר ירושלים")` | Breuer (''The Biblical Text in the Jerusalem Crown'') |
| `עופר, קאסוטו` / `פנקובר, הרמב"ם` / `פנקובר, עדות חדשה` | Ofer, “Cassuto” / Penkower, “Maimonides” / Penkower, ''New Evidence''. Full titles: “The Aleppo Codex in the Light of M. D. Cassuto’s Notes”, “Maimonides and the Aleppo Codex”, ''New Evidence for the Pentateuch Text in the Aleppo Codex'' |
| `המקליד בגירסה 4.14` | WLC 4.14 |
| `וכן דעתם של ברויאר ודותן` / `וכן דעתו של המקליד` | and so in the opinion of Breuer and Dotan / and so in the opinion of WLC |
| `ברויאר ציין ספק` / `ברויאר בספק` | Breuer noted a doubt / Breuer, with a doubt |
| `הכריע`, `העיר`, `השמיט`, `הוסיף`, `תיקן` | decided, remarked, omitted, added, corrected |
| `בהגדלה` | under magnification |
| `ניתן לראות` / `ניתן להבחין` / `קשה להבחין` | can be seen / can be made out / it is hard to make out |
| `צילום בצבע`, `הצילום הצבעוני` / `צילום בשחור ולבן` | the color photograph / the black-and-white photograph |
| `כתם (בקלף)` / `סדק` / `מטושטש` / `דהוי` / `נמחק` | a stain (on the parchment) / a crack / blurred / faded / was erased |
| `נראה` / `כנראה` / `לכאורה` / `ייתכן` / `אולי` | it seems / apparently / on the face of it / it is possible / perhaps |
| `כלומר`, `דהיינו` | that is |
| `שלא כדין` | contrary to the rule |
| `הברה הראויה לגעיה (קלה)` | a syllable fit for a (light) $gaya |
| `געיה קלה`, `געיה כבדה`, `געיה כבדה סדירה`, `געיית־שווא` | a light $gaya, a heavy $gaya, a regular heavy $gaya, a $gaya with a $shewa |
| `געיה ימנית`, `שמאלית`, `אמצעית/מרכזית` | a $gaya on the right, on the left, in the middle |
| `מוקפת` / `מוקפת ל־X` / `בלתי־מוטעמת` | joined by $maqaf / joined by $maqaf to X / unaccented |
| `("יהי" בטעם מונח)` | (the word {h:יהי} with the accent $munax) |
| `("פן" מוקפת ובגעיה)` | (the word {h:פן} joined by $maqaf and with a $gaya) |
| `(אין געיה ב"ויהי" ודומותיה המוטעמת במשרת)` | (no $gaya in {h:ויהי} and similar words when accented with a conjunctive) |
| `טעם מפסיק` / `טעם מחבר, משרת` | a disjunctive / a conjunctive |
| `חטף קמץ לסימון תנועת קמץ חטוף` | a $xataf_qamats marking the vowel $qamats_xatuf |
| `קמץ רחב`, `קמץ קטן`, `קמץ חטוף` | $qamats_raxav, $qq, $qamats_xatuf |
| `קו״ף שווּאה`, `ה״א רפה`, `מ״ם דגושה` | with a $shewa under the {h:ק}; the {h:ה} is $rafeh; with a $dagesh in the {h:מ} |
| `סימן רפה` | a $rafeh sign |
| `עשרת הדברות` / `הטעם העליון` / `הטעם התחתון` | the Decalogue / $taam_elyon / $taam_taxton |
| `פסק`, `לגרמיה`, `קו של פסק`, `קו של לגרמיה` | $paseq, $legarmeh, a $paseq stroke, a $legarmeh stroke |
| `רווח של שורה ריקה` / `רווח בסוף השורה` | the space of a blank line / a space at the end of the line |
| `פרשה פתוחה/סתומה` / `אין פרשה` | a $petuxah/$setumah $parashah / no $parashah |
| `מסורת קריאה` | a tradition of pronunciation; of an accent, a tradition of chanting |
| `אות גדולה`, `אות זעירא/קטנה`, `רבתי`, `זעירא` | a large letter, a small letter; in a quoted Masoretic remark keep {h:רבתי} {{added\|large}} |
| `וי״ו קטיעא` | a truncated {h:ו} |
| `ניקוד`, `לנקד`, `נקדן` | points or pointing, to point, $naqdan |
| `הערת קרי` | a $qere note |
| `המהדורה הדיגיטלית` | the digital edition |
| `(מרכא בתיבת תביר)` / `(מרכא בטעם תביר)` | (with a $merkha in a word with $tevir) / (with a $merkha together with the accent $tevir) |
| `(בי״ת רפה)` / `סימן רפה` | (the {h:ב} is $rafeh) / a $rafeh sign. Nothing explains the term, and “soft” never stands for it (Ben's decisions 87-1 and 87-2). Don’t write “with $rafeh” for the first, since a note may go on to say who has the sign |
| `המוטעמת בטעם טפחא` | when accented with $tipexa |
| `כמעט ואין געיה` / `דגש מיותר` | almost no $gaya / a superfluous $dagesh |
| `(בשתי נקודות לזקף קטן)` / `(בנקודה אחת לרביע)` | (with two dots, for $zaqef_qatan) / (with one dot, for $revia) |
| `ונמסר עליו ג'`, `ומסר עליו` (also misspelled `ונמסר על`) | and the Masoretic note on it is {h:ג'} {{added\|“3”}} |
| `והא" [והאל"ף]` / `בז" [בזי"ן]` / `בא" [באל"ף] ונמסר ג"` / `ג [=3] נפתחין`, in a quotation of ''Meʾorot Natan'' | and the {h:א} / under the {h:ז} / with an {h:א}, and the Masoretic note is {h:ג} {{added\|“3”}} / with three $patax marks. The brackets are MAM's own, and say what the single letter stands for. The English says so itself, and leaves out the brackets and the quoted text's own double mark |
| `לית`, `ל'`, `חס'`, `מל'`, `דגש'` in a quoted Masoretic note | kept in `{h:…}`, with a translation in `{{added\|…}}`: “there is no other”, “no other is defective”, “4 are full” |
| `חדא מלה` / `תרתין מלין` | {h:חדא מלה} {{added\|“one word”}} / {h:תרתין מלין} {{added\|“two words”}} |
| `כמ״ש` | as in {מ״ש} |
| `אצל ברויאר ומג״ה` | in Breuer and {מג״ה} |
| `הערת הנוסח על איוב לג,כא` | the note on the text at Job 33:21 |
| `יש ספרים=X באות טי״ת גדולה` | Some books have X, with a large letter {h:ט} |
| `כשיטת ב"א` / `כמנהג־ל` | in keeping with the method of Ben Asher / in keeping with the practice of {ל} |
| `ספק פרשה פתוחה` | A doubtful $petuxah $parashah |
| `רשימת הרמב"ם` / `סתהון`, `קמחי`, `עמאדי` | Maimonides’ list / Setihon, Kimchi, Amadi |
| `הערת מ״ק`, `הערת מסורה קטנה` | a $masorah_qetanah note |
| `המסרן` / `יד שנייה` | the Masorete / a second hand |
| `התיבות צמודות` | the words are run together |
| `אות דבוקה` | a joined letter |
| `לחילוף זה` | of this difference {{added\|between Ben Asher and Ben Naphtali}} |
| `מונח רביעי`, `מרכא טפחא`, `דרגא תביר` | $munax and $revia, $merkha and $tipexa, $darga and $tevir. Alone in parentheses: (with $munax and $revia) |
| `והמקליד לא העיר` | and WLC did not remark on it |
| `רד״ק`, `בשרשים` | Radak, in the ''Shorashim'' |
| `התבלט`, `יושם לב`, `יש לשים לב` | stood out, note that, it should be noted |
| `X ‖ Y` | `{q:@1 ‖ @2}`, with a no-break space before ‖ as in the Hebrew |
| `=ראו ברויאר, …`, `=לגבי ההקפה ראו…` (an opening equals sign before a sentence, which equates nothing) | See Breuer, …: leave the sign out, with the why `check 3: the opening equals sign stands before a sentence and equates nothing` |
| `כשיטתו` / `כמנהגו`, `כדרכו` / `בניגוד לשיטתו` | in keeping with its (Breuer’s: his) method / as is its practice / contrary to its method |
| `מקום ה"עולה"` / `סימן העולה` / `קו מיותר של דחי` | the place of the $oleh / the $oleh mark / a superfluous $dexi stroke. No quotation marks around an accent’s name |
| `תחום שלטונו של` / `לחלק` / `הצלע השנייה` | the domain of / to divide / the second part {{added\|of the verse}} |
| `ע' הפועל` / `בניין פועל` | the second root letter / the {h:פועל} stem |
| `בכמה דפוסים כגון` | in several editions of the printed tradition, such as |
| `לפסק`, `פיסוק` | to make a break, the break |
| `הערת קרי מפורשת` / `אין הערת קרי` | an explicit $qere note / no $qere note |
| `במג״ה בדפוס` | the printed {מג״ה} |
| `ואולי נפלה טעות` | and perhaps this is a mistake |
| `וברויאר תיקן בלי להעיר` | and Breuer corrected it without remarking on it |
| `(מקום הטעם)` / `(מקום העולה)` | (the place of the accent) / (the place of the $oleh) |
| `מכאן ואילך חסר בכתר` / `קיים מכאן ואילך` | From here on {{added\|the text}} is missing from the Aleppo Codex / is extant from here on |
| `יסוד הנוסח` | the basis of the text |
| `אינו מובהק`, `לא באופן מובהק` | is not distinct, not distinctly |
| `לפי צבעה` / `הצילום באיכות גבוהה` | judging by its color / the high-quality photograph |
| `המסרן התחרט` / `ניסיון מחיקה` / `רושם קלוש` | the Masorete had second thoughts / an attempt at erasure / a faint trace |
| `שם פועל` / `שם על משקל` | an infinitive / a noun on the pattern of |
| `במילון של דוידזון` | in Davidson’s lexicon |
| `במידע על מהדורה זו, פרק שני` | in the information on this edition {{added\|MAM}}, chapter 2 |
| `ייבין, כתר` / `ייבין, מסורה` | Yeivin, ''The Aleppo Codex'' / Yeivin, ''The Biblical Masorah'' |
| `משפטי הטעמים` / `מכלול` | ''Mishpetei ha-Teʿamim'' / ''Mikhlol'' |
| `כ״ף סופית`, where no quoted word has the letter ך | the final letter {h:כ} |
| `לעיל פסוק י"א` / `להלן פסוק ח׳` | above, verse 11 / below, verse 8 |
| `אינה מובנת כלל` | is not understood at all |
| `כתבי־יד מזרחים` | Eastern manuscripts |
| `ע״פ קריאתם של` | as read by |
| `מובלע בתוך` / `לכל היותר` / `שמץ של נקודה` | merged into / at most / a hint of a dot |
| `סימן קלוש` / `קמט בקלף` / `נטיית הקו` | a faint sign / a crease in the parchment / the slant of the stroke |
| `ל' וחס'` | {h:ל' וחס'} {{added\|“there is no other, and it is defective”}} |
| `המקרה המקביל` / `אינו קיים` | the parallel case / is not extant |
| `קונטרסי-א` | the Masorah quires of {א} |
| `(כתיב וי״ו אחרי מ״ם)`, at a ketiv/qere | (the $ketiv has a {h:ו} after the {h:מ}) |
| `אין סימון לקרי` / `אין ציון לקרי` | there is no marking of the $qere / no marking of a $qere |
| `מחלוקת מסורה` / `גלגל המסורה` | a Masoretic disagreement / the Masorah circle |
| `גורס` | has |
| `כפל טעמים` / `כמקובל` / `לפי כללי המסורה` | doubled accents / as is usual / according to the rules of the Masorah |
| `פרשות`, the plural | parashot, as in the introduction |
| `מהדורת סימנים` | the Simanim Tanakh |
| `יש ספרים=X באות חי״ת גדולה` | Some books have X, with a large letter {h:ח} |
| `[תיקון]` / `[אחרי תיקון]` / `[מחיקה?]` | [correction] / [after correction] / [erasure?] |
| `ב"כ` in Kimchi’s words | {h:ב״כ} {{added\|in the Aleppo Codex}} |
| `מובלעת בתוך ראש האות` | merged into the top of the letter |
| `תקלדה` | a typing error |
| `מג״ה המקוון` | the online {מג״ה} |
| `סימן מחיקה` / `סריטה` | a sign of erasure / a scratch |
| `כתבי־יד טברנים מובהקים` | clearly Tiberian manuscripts |
| `קמץ חטוף` where the quoted word has a ḥataf qamats | $qamats_xatuf {{added\|that is, a $xataf_qamats}} |
| `שורוק` for the three dots, as in `נקודות שורוק` | $shuruq {{added\|that is, a $qubuts}} |
| `נו״ן הפוכה` | an inverted {h:נ} |
| `געיה במקום מתיגה` | with a $gaya instead of a $metigah |
| `ראויה לגעיה` | fit for a $gaya |
| `והסכמת ב"א-ב"נ` | the agreement of Ben Asher and Ben Naphtali |
| `קורן-קרי` / `קורן-ניקוד` | Koren’s $qere / Koren’s pointing. Before a quotation: Koren’s $qere is X |
| `שיטת מדנחאי` / `נוסח מערבאי` | the method of the {h:מדנחאי} {{added\|“Easterners”}} / the text of the {h:מערבאי} {{added\|“Westerners”}} |

### Settled in Phase 4

The rows are from Phase 4, which made the wording of the books agree. Slashes divide a row as above.

| Hebrew | English |
|---|---|
| `תנ"ך קורן` / `תנ"ך קורן החדש` | the Koren Tanakh / the new Koren Tanakh |
| `מקראות גדולות` | Mikra’ot Gedolot, not in italics |
| `מ״ג דפוס ראשון` / `מ״ש דפוס ראשון` | the first edition of {any:מ״ג} / the first edition of {מ״ש}. But `תאג' דפוס ראשון` is the first printed $taj |
| `אהרן בן־אשר` | Aaron ben Asher |
| `פרשת כי תשא` | the weekly portion Ki Tissa |
| `תופעה` | a feature |
| `בהתאם ל` | in keeping with. But Daniel 3:18 quotes WLC’s note q, whose English is “In doing this we agree with L against BHS”, so it has “in agreement with” |
| `לפי שיטת` / `שלא כשיטתו` / `שלא כדרכו` | according to the method of / contrary to its method / contrary to its practice |
| `מנהג` | a custom, of a community; a practice, of a manuscript or a scribe |
| `נגד` before a source | against |
| `ולכן` | and therefore. “And so” is `וכך` |
| `ועל פיהם בקורן` | and so, following them, in Koren. In parentheses after “in …”: (and, following them, in Koren) |
| `לגבי X ראו` | On X, see. Any other `לגבי` is “with regard to” |
| `למרות` before a noun | despite |
| `אמנם X, אבל Y`, which grants X | it is true that X, but Y; although X, Y |
| `להורות על` / `להבליט` | to show / to bring out |
| `הביא` | cited, of a source or an opinion; gave, of a text; presented, of findings. Never “brought” |
| `השארנו`, `השאירו`, of a mark | kept |
| `קבע` / `רשם ספק` | determined / recorded a doubt |
| `ציין ספק לגבי` / `כספק`, `בתור ספק` / `נשאר בספק` | noted a doubt with regard to / as a doubt / remained in doubt |
| `לא ציין את הקרי` | did not note the $qere |
| `מעיון ב` / `וכך נראה מעיון ב` | from an examination of / and so it seems from an examination of |
| `וכך נראה בכתי״ל` / `לא נראה כך בצילום` | and so it looks in {כתי״ל} / it does not look so in the photograph |
| `יותר נראה ש` | it seems more likely that |
| `לפי צורתה` | judging by its shape |
| `קצת מטושטש` / `טשטוש` | slightly blurred / blurring |
| `סימן`, of a trace on the page | a sign. But the $oleh mark and the $qamats mark are marks |
| `נבלע בתוך` | merged into |
| `הוזז שמאלה`, `הזזה שמאלה` | shifted to the left |
| `ה״א מנוקדת`, of a dot inside the letter | a dot in the {h:ה}. “Dotted” is for the extraordinary dots |
| `חסרה נקודת שי״ן ימנית` / `בנקודת שי״ן שמאלית` | the right-hand dot of the {h:ש} is missing / with the dot of the {h:ש} on the left |
| `באות מ״ם הראשונה` | in, on or under the first letter {h:מ} |
| `תחת האות`, `מתחת לאות` / `מתחת לקו` | under the letter / below the stroke |
| `בראש התיבה` | at the beginning of the word |
| `ראש הלמ״ד` | the top of the {h:ל} |
| `בשתי תיבות` / `בתיבה אחת` | as two words / as one word |
| `(בשתי נקודות של זקף קטן)` / `(בנקודה אחת של רביע)` | (with two dots, of $zaqef_qatan) / (with one dot, of $revia) |
| `חטפים` | $xataf vowels |
| `התנעת השווא` / `השווא נע` | the $shewa is vocal / the $shewa is a $shewa_na |
| `אלמלא ההקפה` | were it not for the joining by $maqaf |
| `בתחום הטעמים`, `בתחום של הטעמים` | in the field of the accents |
| `חסרים שני דפים בכתר (עד X אחרי התיבה Y)` | two leaves are missing from the Aleppo Codex (up to X, after the word Y) |
| `ברשימותיו` / `בהערותיו` | in his lists / in his notes |
| `אח"כ`, `אחר כך` / `בכל זאת` / `בטעות` | afterward / nevertheless / by mistake |

## How a book is worked

The finished plan's “How a batch is worked” has the steps and who takes each. These are the commands, from the
repository's root.

1. Write the book's sheet, `.novc/doc-notes-en/Ruth-sheet.txt`. It numbers the doc-parts and lists the slots
   of their pointed quotations:

   ```powershell
   ./.venv/Scripts/python.exe py/main_doc_notes_en.py sheet Ruth
   ```

2. Draft the English as a JSON file, by the numbers of the sheet:

   ```json
   {
     "5": "{ל} has @1 (no $gaya)",
     "39": {"en": "…", "why": "check 3: …"},
     "40": {"en": null, "why": "untranslated: …"}
   }
   ```

3. Put the draft into the data. The command checks each entry, and takes none if one has a problem. It
   writes the tables too:

   ```powershell
   ./.venv/Scripts/python.exe py/main_doc_notes_en.py take Ruth .novc/doc-notes-en/Ruth-draft.json
   ```

4. Check all the data, as `py/tests/test_doc_notes_en.py` does too:

   ```powershell
   ./.venv/Scripts/python.exe py/main_doc_notes_en.py check
   ```

5. When every doc-part of the book has English, or a mark that says why it has none, record the date, and
   generate the edition:

   ```powershell
   ./.venv/Scripts/python.exe py/main_doc_notes_en.py finish Ruth
   ```

   ```powershell
   ./.venv/Scripts/python.exe py/main_mam_with_engdoc.py
   ```

`fill` gives English to every doc-part, in every book, whose pattern has it already, and writes the tables.
Two doc-parts have one pattern if they differ only in their pointed quotations:

```powershell
./.venv/Scripts/python.exe py/main_doc_notes_en.py fill
```

`tables` only writes the tables. Run it after a change to a term, a siglum or a hover in `py/mam_intro/` or
`py/mb_misc/`. Until then `check` fails:

```powershell
./.venv/Scripts/python.exe py/main_doc_notes_en.py tables
```

The docstring of `py/doc_notes_en/checks.py` says what is checked. An entry's `why` exempts it from the
check, 3 to 6, that it names.

The older English of the doc-notes, made for Accordance, is a private check only. Nothing of it goes into
these files, a commit message, an issue or a page.

## After a change to the English

1. Run `check` and generate the edition, by the commands in steps 4 and 5 above. Read the diff of each page that
   changed.
2. Four more of the site's pages take the English of some doc-notes from these files.
   [`doc/english-translation-decisions.md`](../doc/english-translation-decisions.md), “The English of single
   doc-notes”, names them. After a change to one of those doc-notes, run its page's generator. This one is for the
   page on דחי with a stress helper:

   ```powershell
   ./.venv/Scripts/python.exe py/main_foi_features_of_interest.py --foi args-foi-dexi-stress-meteg
   ```

   For the other three it is `py/main_accgram.py`, with `generate-html-telg-doc-notes`,
   `generate-html-ps17v14-mam-doc-notes` or `generate-html-almost-errors`.
3. A change to a shared table, such as `py/mam_intro/sigla.py`, or to `render_book`, in
   `py/mwd/mwd_write_book.py`, can reach MAM-with-doc, the introduction and the near-Aleppo edition too. Generate
   their pages, and explain every change in them:

   ```powershell
   ./.venv/Scripts/python.exe py/main_mam_with_doc.py
   ```

   ```powershell
   ./.venv/Scripts/python.exe py/main_authored.py gen-mam-intro
   ```

   ```powershell
   ./.venv/Scripts/python.exe py/main_near_aleppo.py --html
   ```

4. After the pages, write the list of the words that have a geresh on them:

   ```powershell
   ./.venv/Scripts/python.exe py/main_geresh_words.py
   ```

5. Run the tests that read the English or the pages:

   ```powershell
   ./.venv/Scripts/python.exe py/main_test.py -q -k "doc_notes_en or transliterations or prose or mark_order or h_dot_below or tracked_filenames or product_scopes or mega_coverage or entry_point or site_links or site_index or mam_intro_edition"
   ```

6. Push. If the English has changed in substance, do as [Codex's review](#codexs-review) says.

## Codex's review

**The next review is deferred.** Ben, 2026-12-30, with a prompt for it before him: “I'd like to defer a Codex
review for a while.” Until he asks for one, no session gives him a prompt, however much the English changes. At
`f96fdcdb`, 173 entries were new to Codex. In 166 of them only the name of the Yemenite codices had changed, which
a script can check. Of the other seven, the four that the ninth review led to, at the end of this section, need the
most care: nobody but the session that corrected them has checked their new words. Decision 108-1 has since taken
“St. Petersburg” out of 75 entries, and decision 111-1 has made “read and not written” into “read aloud but not
[officially] written” in six, and “not written” into “not [officially] written” at 2 Samuel 8:3, which a script can
check too.

Ben passes the English to Codex himself. After a push that changes the English in substance, the session gives him
a prompt that he can paste, in its report or on the page that the report links. No session waits for the review.
The prompt says:

- what to do: compare each entry's English with the Hebrew beside it, and report findings without changing
  anything;
- the commit to review;
- which entries are new to Codex, and how many there are, so that Codex can check its own list;
- the verses of the entries that need the most care, where there are such entries, since the commits do not
  mark them.

A fresh session, or the one that changed the English, judges the findings. It applies a finding about a wording
that recurs wherever that wording stands.

This table has every review. By the one at `c3fbed30`, Codex had reviewed every entry that had English then. So
what is new to Codex is each entry whose Hebrew or English has changed since the last commit in the table.

| When | What Codex reviewed | At commit |
|---|---|---|
| 2026-12-24 | All 39 books, but for the 13 doc-parts that had no English then | `71edb5cb` |
| 2026-12-24 | Genesis, Leviticus, 2 Samuel, 2 Kings, Ecclesiastes, Daniel, Ezra and 2 Chronicles | `2af83608` |
| 2026-12-24 | Numbers 20:19; Deuteronomy 1:3, 6:3, 9:3, 12:31, 14:24 and 31:7; Ezekiel 10:11; Nahum 1:3; Song of Songs 2:7, 4:3 and 8:2; 1 Chronicles 17:20 | `2af83608` |
| 2026-12-26 | All that was new that day: 199 entries in 35 books, and seven hovers. Also the 44 rows of [Settled in Phase 4](#settled-in-phase-4), each in all of the English | `8fa68533` |
| 2026-12-26 | The 459 entries, in all 24 files, that decisions 63-1 to 63-3 changed at `43d9ccd6`, with their 22 version brackets and three hovers | `80107e3d` |
| 2026-12-27 | The 24 entries that changed after `80107e3d`. Also the 45 doc-parts that the plan's “What the doc-notes say about WLC” calls right, ten of them among the 24 | `e697be46` |
| 2026-12-27 | The two entries that changed after `e697be46`. Also all 30 entries whose range ends at a named version of WLC, those two among them | `4150bb73` |
| 2026-12-29 | The 5,888 entries, in all 24 files, that decisions 83-2 and 83-4 changed at `b8950ee6` | `c3fbed30` |
| 2026-12-29 | The 255 entries, in all 24 files, that changed after `c3fbed30` | `a196dab6` |

For a later review, add its row here, and say below what came of it.

What came of the first eight is in [`doc/PLAN-english-doc-notes.md`](../doc/PLAN-english-doc-notes.md), “Codex's
review”. The eighth also has [a results page](https://claude.ai/artifact/D5kTHpQm1XgBv1Y5fXkKZr), private to
Ben, which shows the 17 corrections that followed.

**The ninth review**, of 255 entries, had one finding, and the English there stays as it is. The fifth doc-part
on Song of Songs 5:2 says that WLC “added a qubuts here without remarking on it, as it did [remark] below, in
verse 11”. Codex would have it say that WLC added a qubuts in verse 11 as well, and remarked on that one. But
WLC has no qubuts in verse 11 in any of its six versions from 4.12 to 4.22, and neither has UXLC. What WLC has
there is a note: note 1 in 4.12 and 4.14, which says that WLC keeps the form that BHS has, and note U from 4.16
on. The third doc-part on verse 11 says the same from the other side: WLC did not remark on it “above, in verse
2”.

A session checked the rest of that review on 2026-12-30. Codex had the right entries, each with all of its
Hebrew and with its English before and after, but it went through all of them in under four minutes. So the
session compared all 255 with their Hebrew itself, and three sub-agents compared 207 of them again. The
sub-agents found these four to correct. Each had its fault before the changes that Codex reviewed:

1. **Numbers 7:60,** the second doc-part. The English said that the atnaḥ is “not under the letter” yod “as
   Dotan remarked”, which could mean that Dotan agrees. MAM rejects Dotan's remark that the atnaḥ is there.
2. **Deuteronomy 25:19,** the fourth. The Hebrew had a wrong title for Breuer's article in *Megadim* 10, and
   the English had followed it. The English got the right one, in a `{{corrected|…}}`. That goes with the
   refresh that brings the Hebrew's own correction, which Ben's bot made on Wikisource the same day.
3. **Ecclesiastes 6:10,** the second. The English left a parenthesis open, as the Hebrew does. At the other 21
   doc-parts where a round bracket of the Hebrew has no partner, the English has pairs.
4. **Exodus 17:16,** the third. `חדא מלה` lacked its settled English.
