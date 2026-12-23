# The English of MAM's doc-notes

Read this before writing or updating the English in this directory.

## What this directory holds

These files are the source of the English of MAM's documentation notes. The first use of that English
is the edition `gh-pages/MAM-with-engdoc/`, "MAM with English doc-notes", which is MAM-with-doc with its
doc-notes in English. A few of the site's other pages that show a single doc-note take its English from
here too, through `py/doc_notes_en/notes.py`.

- [`doc/PLAN-english-doc-notes.md`](../../doc/PLAN-english-doc-notes.md) records Ben's decisions on this
  work, of 2026-12-22, and its phases.
- [`doc/english-translation-decisions.md`](../../doc/english-translation-decisions.md) has his policies
  for terms, sigla, abbreviations and references to verses.

A **doc-note** is one note of MAM's, on one target in one verse, which is its **lemma**. A **doc-part**
is one of the parts that the `ש` template separates in it. Each doc-part has its own English.

Avi Kadish is the author of the Hebrew, whose source is Hebrew Wikisource. The Hebrew and the English
are both under CC BY-SA 4.0, as [`DATA-LICENSES.md`](../../DATA-LICENSES.md) says. Claude drafts the
English, and it awaits human review.

## Files and entries

There is one JSON file for each file of `MAM-parsed/plus/`, under the same name. A file has `schema` and
`book39s`, one item for each of that file's books in its order. Each item has:

- `book`, the MAM 39-book identifier, such as `Ruth`;
- `finished`, the date on which every doc-part of the book had English, or null. A book that has the date
  has its page in the edition;
- `entries`, one on each line, in the order of MAM's verses.

An entry has:

- `cv`, the chapter and verse as MAM numbers them;
- `he`, the doc-part's Hebrew as MAM-with-doc shows it, as plain text in MAM's order of marks. Its rare
  markup is in the constructs below;
- `en`, the English, in the same constructs;
- `why`, in few entries, the reason for an exception to a check, such as
  `check 4: סימנים here is “signs”`.

**An entry belongs to its doc-part by its verse and its exact Hebrew.** When MAM's Hebrew changes, no entry
matches it any more, and the doc-part is **behind**. The edition then shows its new Hebrew with a mark, and
`out/doc-notes-en-behind.json` lists it beside the old Hebrew and its English. Never edit an entry's `he` by
hand: give the new Hebrew an English of its own, with `take`, which also drops an entry that no doc-part
uses any more.

Some doc-parts are not here. The edition makes them itself, from trivial ketiv/qere templates, and
`py/py_misc/trivial_qere_to_doc.py` has their English beside their Hebrew.

## The constructs

`py/mb_misc/doc_note_english.py` renders them, and raises on anything else.

| Write | For |
|---|---|
| `$gaya` | a technical term, in unpointed Hebrew with its transliteration on hover. `py/mam_intro/terms.py` lists them. An English noun takes a plural, as in `$gaya marks`; the term does not |
| `{ל}`, `{ש1?}`, `{כתי״ל}` | a siglum with its signs, with an English explanation on hover. `py/mam_intro/sigla.py` lists them |
| `{!}`, `{?}` | a sign that does not follow a siglum: `the transcription{!}` |
| `{h:ו}`, `{h:אלי קרי}` | other unpointed Hebrew, one letter or more |
| a bare pointed word, or several | a quotation from the Bible or a manuscript |
| `{q:…}` | a quotation that has something else in it, such as a plus sign or brackets |
| `{big:X}`, `{small:X}`, `{gray:X}` | letters set apart within a word |
| `''…''`, `'''…'''` | italics, as for a book's title, and bold |
| `[label](https://…)` | a link |
| `{{corrected\|text\|Hebrew\|note}}` | the correction of a mistake in the Hebrew: the right English, the words of the Hebrew that it corrects, and what the Hebrew has, which shows on hover |

A quote mark in an abbreviation may be ASCII here, as in the Hebrew. The page shows true gershayim.

## How to translate

1. **Say what the doc-part says, and no more.** The English claims nothing of its own about a manuscript. If
   the Hebrew leaves out something that an English reader needs, put it in square brackets.
2. **Keep the notation** (Ben's decision 347-2). `X = Y` says that the source X has Y. The signs ? and !
   stay beside their siglum. A doc-part that opens with an equals sign opens with `MAM = `. Put spaces
   around the equals sign, and one after each comma of a list.
3. **Be as terse as the Hebrew.** A bare noun in parentheses is a bare noun in English: `(געיה)` is
   `($gaya)`. With ב it takes "with": `(בגעיה)` is `(with a $gaya)`.
4. **End as the Hebrew ends.** If it has no final period, the English has none.
5. **Translate a source whose name is a whole word,** such as דפוסים, קורן and ברויאר, and keep a siglum
   that is a letter or an abbreviation. `py/doc_notes_en/named_sources.py` has the names.
6. **Shorten a reference to a verse where the Hebrew does,** and as much: "2 Kgs. 17:13" for `מל"ב יז,יג`,
   "Leviticus 10:6; 21:10" for `ויקרא י,ו; כא,י`.
7. **Correct a mistake of substance,** such as a wrong verse, with `{{corrected|…}}` (decision 347-4), and
   list it for the batch's issue. A slip of grammar or typing that leaves the meaning clear needs nothing.
8. **Never type a pointed word.** Write its slot from the sheet, such as `@1`.
9. Use curly quotes and apostrophes, and precomposed letters such as ḥ. Never say "reading" for what a
   source has.

## Settled English

Use these, and add to them what recurs. The introduction's English, in `in/mam-intro-edition/english/`, is the
first place to look for a word that is not here.

| Hebrew | English |
|---|---|
| `=א,ל ובדפוסים`, `ורוב הדפוסים` | MAM = {א}, {ל} and the printed tradition; and most of the printed tradition |
| `ל=X ובדפוסים ובסימנים` | {ל} = X, and so in the printed tradition and in the Simanim Tanakh |
| `=א ומסורות-א,ל וטברנית` | MAM = {א}, the Masorah of {א} and of {ל}, and a Tiberian Masoretic note |
| `ומסורת-ל וטברניות` | the Masorah of {ל}, and Tiberian Masoretic notes |
| `(געיה)`, `(אין געיה)`, `(בגעיה)` | ($gaya), (no $gaya), (with a $gaya) |
| `(בגעיה ימנית)`, `געיה אמצעית` | (with a $gaya on the right), a $gaya in the middle |
| `(חטף)`, `(אין חטף)`, `(בחטף פתח)` | ($xataf), (no $xataf), (with a $xataf_patax) |
| `(טעם זקף גדול)`, `(בטעם גרשיים)` | (the accent $zaqef_gadol), (with the accent $gershayim) |
| `(כתיב מלא וי״ו)`, `(כתיב חסר וי״ו)` | (full spelling, with a {h:ו}), (defective spelling, without a {h:ו}) |
| `(כתיב מלא וי״ו וחסר יו״ד)` | (full spelling, with a {h:ו}, and defective, without a {h:י}) |
| `(כתיב יו״ד)` | (spelled with a {h:י}) |
| `אין דגש`, `חסר דגש` | no $dagesh, without a $dagesh. `אין` says that a mark is not there, and `חסר` that it is missing |
| `(קו״ף דגושה)` | (with a $dagesh in the {h:ק}) |
| `חסרות נקודות החטף בעי״ן` | the dots of the $xataf under the {h:ע} are missing |
| `(אות נו״ן גדולה)`, `(אין אות גדולה)` | (a large letter {h:נ}), (no large letter) |
| `באות בי״ת`, `בבי״ת` | on, in or under the letter {h:ב}; on, in or under the {h:ב}. The English has the letter and not its name |
| `הערת המקליד`, `הערות דותן וברויאר` | The transcriber’s note, The notes of Dotan and Breuer |
| `המקליד`, `הקלדה` | the transcriber, the transcription. These are the transcriber and the transcription of {ל} from which MAM began |
| `הכתר`, `כתי״ל` | the Aleppo Codex, {כתי״ל} |
| `שיטת-א`, `שיטת הכתר`, `דרכו של הכתר` | the method of {א}, the method of the Aleppo Codex, the practice of the Aleppo Codex |
| `=ק ושיטת-א ובדפוסים`, `=ל ומסורת-ל ורמ״ה` | MAM = {ק}, the method of {א}, and the printed tradition; MAM = {ל}, the Masorah of {ל}, and {רמ״ה}. The comma after “of {א}” keeps the next source apart from it |
| `וכך`, `וכן`, `וכמו כן` | and so in, and so in, and likewise in |
| `וכך הכריעו ברויאר ומג״ה` | and so Breuer and {מג״ה} decided |
| `בניגוד ל`, `ע״פ`, `לגבי` | contrary to, according to, with regard to |
| `בתחום שלטונו של` | in the domain of |
| `מטושטש`, `מחוק`, `חריג` | blurred, erased, unusual |
| `ציין ספק געיה` | noted a doubtful $gaya |
| `אמנם`, `אבל`, `כנראה`, `ייתכן` | however, but, apparently, it is possible |
| `ראו`, `השוו`, `לעיל`, `להלן` | see, compare, above, below |
| `תיבה`, `אות` | word, letter |
| `[אחרי תיקון]`, `[לפני תיקון]` | [after correction], [before correction] |
| `נקרא ולא נכתב`, `נכתב ולא נקרא` | read and not written, written and not read |
| `יש רווח ניכר ובו עיגול מסורה להערה` | there is a clear space, and in it a Masorah circle for the note |
| `חסרים ניקוד וטעמים` | there are no points and accents |
| `ויקרא י,ו (שמיני)` | Leviticus 10:6 (Shemini), the name of the weekly portion |
| `=ל1,ב,ש`, `=א` | MAM = {ל1}, {ב}, {ש}; MAM = {א}. A bare list of sigla has no “and” |
| `=ל1,ב ומסורת-ל וטברניות ורמ״ה` | MAM = {ל1}, {ב}, the Masorah of {ל}, Tiberian Masoretic notes and {רמ״ה} |
| `וכמו כן בתיגאן ובדפוסים` | , and likewise in the ''tījān'' and in the printed tradition |
| `קורן, ברויאר, סימנים, מכון ממרא` | Koren, Breuer, the Simanim Tanakh, Mechon Mamre |
| `ל=פרשה סתומה`, `ל=אין פרשה` | {ל} = a $setumah $parashah, {ל} = no $parashah |
| `(כתיב מלא יו״ד ומלא יו״ד)` | (full spelling, with a {h:י}, and full, with a {h:י}) |
| `(כתיב אל״ף)` | (spelled with an {h:א}) |
| `ל=יתיר ו'` | {ל} = $yatir {h:ו} |
| `חסר דגש באות שי״ן`, `חסר מקף` | without a $dagesh in the letter {h:ש}, without a $maqaf |
| `(השמטת נקודת הרביע)`, `(השמטת סימן העולה)` | (omission of the $revia dot), (omission of the $oleh mark) |
| `(מקום המתיגה)`, `(אין מתיגה)` | (the place of the $metigah), (no $metigah) |
| `(מקף בתיבת משרת הנחוץ לקריאה)` | ($maqaf after a word with a conjunctive, needed for reading aloud) |
| `(תיבה מוקפת בגעיה)` | (a word joined by $maqaf, with a $gaya) |
| `(נקודה בוי״ו עיצורית)` | (a dot in the consonantal {h:ו}) |
| `(טעם כפול בכתב־היד)` | (a doubled accent in the manuscript) |
| `(באות רגילה)` | (with an ordinary letter) |
| `חסר פשטא מלעיל` | without a $pashta on the stressed penultimate syllable |
| `כדרכו`, `בניגוד לדרכו` | as is its practice, contrary to its practice |
| `שם הוי"ה` | the Tetragrammaton |
| `המקליד תיקן בלי להעיר` | the transcriber corrected it without remarking on it |
| `ואולי נפלה טעות` | and perhaps this is a mistake |
| `(מ:הערה) בספרי ספרד ואשכנז` | (Note) In the Sephardic and Ashkenazic scrolls, … |
| `ראו בהערה לעיל על פסוק א'` | See the note above on verse 1 |
| `טעמי המקרא, יא.43 (עמ' 285)` | ''Taʿamei ha-Miqra'', 11.43 (p. 285) |
| `מהדורתו הראשונה (מוסד הרב קוק)`, `חורב`, `כתר ירושלים` | his first edition (Mossad Harav Kook), Ḥorev, the Jerusalem Crown |

## How a book is worked

The plan's “How a batch is worked” has the steps and who takes each. These are the commands, from the
repository's root.

1. Write the book's sheet, `.novc/doc-notes-en/Ruth-sheet.txt`. It numbers the doc-parts and lists the slots
   of their pointed quotations:

   ```powershell
   ./.venv/Scripts/python.exe py/main_doc_notes_en.py sheet Ruth
   ```

2. Draft the English as a JSON file, by the numbers of the sheet:

   ```json
   {
     "5": "{ל} = @1 (no $gaya)",
     "39": {"en": "…", "why": "check 3: …"}
   }
   ```

3. Put the draft into the data. The command checks each entry, and takes none if one has a problem:

   ```powershell
   ./.venv/Scripts/python.exe py/main_doc_notes_en.py take Ruth .novc/doc-notes-en/Ruth-draft.json
   ```

4. Check all the data, as `py/tests/test_doc_notes_en.py` does too:

   ```powershell
   ./.venv/Scripts/python.exe py/main_doc_notes_en.py check
   ```

5. When every doc-part of the book has English, record the date, and generate the edition:

   ```powershell
   ./.venv/Scripts/python.exe py/main_doc_notes_en.py finish Ruth
   ```

   ```powershell
   ./.venv/Scripts/python.exe py/main_mam_with_engdoc.py
   ```

`fill` gives English to every doc-part, in every book, whose pattern has it already. Two doc-parts have
one pattern if they differ only in their pointed quotations:

```powershell
./.venv/Scripts/python.exe py/main_doc_notes_en.py fill
```

The docstring of `py/doc_notes_en/checks.py` says what is checked. An entry's `why` exempts it from the
check, 3 to 6, that it names.

The older English of the doc-notes, made for Accordance, is a private check only. Nothing of it goes into
these files, a commit message, an issue or a page.
