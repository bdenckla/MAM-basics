# The text of the English edition of MAM's introduction

Read this before writing or updating the English in this directory.

## What this directory holds

`gh-pages/mam-intro/` publishes Hebrew Wikisource's introduction to MAM with an English
translation beside it, one page a chapter, and an `index.html` that opens the edition and lists
every chapter. Its `abstract.html` is not from this directory: it sets Avi Kadish's own Hebrew and
English abstracts side by side, from the two mirrors, as `py/mam_intro/abstract.py` says.
[`doc/PLAN-english-intro.md`](../../doc/PLAN-english-intro.md)
records Ben's decisions on the edition, of 2026-12-22, and
[`doc/english-translation-decisions.md`](../../doc/english-translation-decisions.md) his policies for
its terms, sigla, abbreviations and references to verses. The chapters join the edition one at a time.
Its text is in three places:

| Files | What they hold | Who changes them |
|---|---|---|
| `english/*.mediawiki` | the English | a person: **these are the files to edit** |
| `hebrew-followed/*.mediawiki` | the Hebrew that the English follows, copied from the mirror | `mam-intro-mark-current`, apart from the hand changes listed under “Bringing a section up to date” |
| [`in/mam-ws-intro/`](../mam-ws-intro/README.md) | the mirror, which has the current Hebrew | the refresh from Hebrew Wikisource |

In both folders here, a file has the sections of a chapter that have an English translation, or only
the passages of a chapter that others show. A chapter's page shows any other section in Hebrew only.
The two folders must have the same files.

`hebrew-followed/` copies the mirror's bytes, so, like the mirror, it is exempt from the rule of MAM's
mark order, and its line-final blanks stay. Never repair or normalize it.

Avi Kadish is the author of the Hebrew, whose source is Hebrew Wikisource. The Hebrew and the English
are both under CC BY-SA 4.0, as [`DATA-LICENSES.md`](../../DATA-LICENSES.md) says. Claude (Opus 5.6)
drafted the English on 2026-12-22, and it awaits Ben's review. In Chapter 2, the English of the section on
paseq and legarmeh, and of the one on a secondary accent in a word that should have a maqaf, keeps some
wording of the excerpts that this site had before the edition, which
[`doc/PLAN-english-intro.md`](../../doc/PLAN-english-intro.md) describes.

## Generating the page

Run this from the repository root after any change here:

```powershell
./.venv/Scripts/python.exe py/main_authored.py gen-mam-intro
```

The mega runs it too, as its `mam-intro` step. The command writes no page unless each English section
goes with its followed Hebrew, unit by unit. A **unit** is a paragraph, a quotation, a list's top-level
item with its subitems, a table, or an under-construction mark. The two sides must have:

- the same sections, at the same levels;
- the same units in each section, in the same order, with the same item numbers and numbers of
  subitems, and tables with the same row colours, header cells and column spans;
- in each unit, the same pointed Hebrew, the same link targets and external addresses, as many
  footnotes, and as many links to verses, with as many of them giving the book whole, abbreviated or
  not at all.

Chapter 1 and the appendices quote the Sages and other writers in pointed Hebrew, which their English may
translate and not show. So in these two, which `_TRANSLATES_POINTED_HEBREW` in `py/mam_intro/edition.py`
lists, the English may lack a pointed word that has no accent. It must still have every word that has an
accent, and no pointed word that the Hebrew lacks.

Every line of the English must also have its Hebrew in MAM's mark order.
`py/tests/test_mam_intro_edition.py` checks all of this in the suite. Lift pointed Hebrew from the
Hebrew text with a script, through `give_std_mark_order` of `py/mb_cmn/uni_denorm.py`; do not type it or
paste it from a browser.

## The constructs of the English files

The English is in the Hebrew's wiki markup, with English names for its templates.
`py/mam_intro/markup.py` reads the lines and `py/mam_intro/inline.py` the text within them. Both are
closed: **anything not listed here raises an error that quotes it**, rather than reaching the page as
something else.

### Chapter, sections and passages

- **The chapter line**, `{{chapter|Title}}`, comes before the first heading, with nothing else but blank
  lines. The title may have letters, digits, spaces and the punctuation `. , : ; ’ “ ” - —`. A file
  that holds only the passages that another chapter shows has neither this line nor headings.
- **A heading** is `==Heading==`, `===Heading===` or `====Heading====`. There is no other level. A
  heading may have links in it, and the contents list shows them without their links.
- **The follows line** is the very next line:
  `{{follows|id=unusual-letters|revision=3108506|date=2026-12-15}}`. The id is the section's anchor on
  the page, so it does not change once published. It has lowercase letters, digits and hyphens, and is
  unique in its chapter. The revision and date are those of the mirrored Hebrew page that the section
  follows, and `mam-intro-mark-current` writes them.
- **Footnotes' section:** a last section whose only text is `<references/>` stands for the footnotes. It
  has no follows line, and the page makes its own heading. In the Hebrew a link to English Wikisource,
  `[[en:User:Dovi/…]]`, may follow the tag. It is no part of the text, and the English leaves it out.
- **`{{under construction}}`**, alone on its line, is the Hebrew's `{{בעבודה}}`.
- **A passage that another place shows** stands between `<section begin="label"/>` and
  `<section end="label"/>`, and `{{#lst:ch5|label}}` shows it. The label is the Hebrew's own, unchanged,
  and is marked exactly once in its chapter. A passage cannot itself show another. The Hebrew's forms
  are `<קטע התחלה=…/>`, `<קטע סוף=…/>` and `{{#קטע:…|…}}`.

### Lines

- **A paragraph** is one line or several adjacent lines, and a blank line ends it.
- **A quotation** is a line that opens with `:`.
- **A numbered item** opens with `#`, and its subitem with `##`, or with `#*` for bulleted subitems.
  **A bulleted item** opens with `*`, and its subitem with `**`, or with `*#` for numbered subitems. A
  subitem follows an item or subitem of its own kind, and there is no third level. Any line that is not
  a numbered item or its subitem, even a blank one, restarts the numbering.
- **An image** is a line of its own, `{{image|file name|page|caption}}`, with the page left empty where
  the Hebrew gives none. It is the Hebrew's `[[קובץ:…|thumb|…]]` and `{{תצוגת כתי"ל|…}}`. The page of
  the edition shows the caption in a frame, with a link to the image, and not the image itself, by
  Ben's decision 332-1 of 2026-12-22.
- **A link's target within a line,** `{{עוגן|name}}` or `{{עוגן בשורה|name}}`, stands in the Hebrew
  alone. A link on either side to `#name` leads to the row that has it. In the English it raises.
- An item, a quotation and a table's cell are each one line, footnotes included.
- Outside a table, a line that opens with `;`, `|` or `!` raises.
- Markup that would reach the page as plain text raises: two apostrophes together, a template's double
  braces, or a web address after an opening bracket. Most often bold, a template or a link is not closed.

### Tables

A table runs from a `{|` line to a `|}` line.

- **A row** opens with `|-`, which may be followed by `bgcolor="lime"`, `"yellow"`, `"red"` or `"orange"`, for a
  tint, and by `align`, which is ignored. Another colour or attribute raises.
- **A cell** is a line of its own, opening with `|`, or with `!` for a header. Two cells on one line,
  with `||` or `!!`, raise. A cell may begin with `colspan=2`, `rowspan=2`, `align=center` or
  `width=20%`, without quotation marks, and then another `|`; `align` and `width` are ignored.
- **A caption** is a line that opens with `|+`, before the first row.

### Text

| Write | For |
|---|---|
| `$dagesh` | a technical term: unpointed Hebrew, with its transliteration on hover |
| `$tijan`, `$taj`, `$al_taj` | the name of the Yemenite codices, the name of one, and the Aleppo Codex's name in Arabic: unpointed Hebrew, with what it is on hover. By Ben's wish of 2026-12-30, these names in whole words are not translated |
| no markup, as in `כתי"ל` and `ל has […]` | a siglum that is a letter or an abbreviation, typed as in the Hebrew. The page shows gershayim, כתי״ל |
| no markup, as in `[כְּתוּבִ֗ים]` and `“בְּנוֹת צִיּוֹן”` | pointed Hebrew |
| `{{h\|שהתקיף}}` | other unpointed Hebrew, or a phrase that has both pointed and unpointed words. It may have bold and `{{=}}` in it. A phrase whose words are all pointed raises, since it needs no markup |
| `{{rtl\|…}}` | a passage of several pieces, such as sigla, brackets and pointed words, that is to run right to left as one. A pointed word with a bracket in it, such as `{{rtl\|[הַ]שָּׁמַיִם}}`, raises without it. A quotation needs none for a bold or marked word in it, since `inline.py` keeps its pieces together. The Hebrew has no counterpart |
| `ל<sup>מ</sup>`, `כתי"ל<sup>א</sup>`, `ק<sup>מ</sup>` | a siglum with a superscript, which is one siglum. It has the hover of ל-מ, ל-א or ק-מ in the table of sigla |
| `{{big\|ז}}` | a large letter within a pointed word: the Hebrew's `{{מ:אות-ג\|…}}` or `{{אות-ג\|…}}` |
| `{{small\|ן}}` | a small letter within a pointed word: the Hebrew's `{{מ:אות-ק\|…}}`, `{{אות-ק\|…}}` or `{{ק\|…}}` |
| `{{v\|Daniel 8:2}}` | a verse, linked to MAM on Hebrew Wikisource |
| `{{v\|2 Kings 15:15\|2 Kgs. 15:15}}`, `{{v\|Psalms 17:12\|17:12}}` | the same, shown in a short form, where the Hebrew shortens it |
| `{{v\|1 Kings 4:2\|1 Kgs. 4:2–19}}` | several verses, linked to the first |
| `{{v\|Psalms 24:4\|Psalms (24:4)}}`, `{{v\|Genesis 1:1\|(1:1)}}`, `{{v\|2 Kings 17:13\|(2 Kgs. 17:13)}}` | the same, with the parentheses that the Hebrew's label has |
| `{{v\|Psalms 2:7\|'''Psalms''' 2:7}}` | the same, with the bold that the Hebrew's label has |
| `[[שמות כא/טעמים#כא א\|the portion {{h\|משפטים}}]]` | a link to a verse, a chapter or a book of MAM whose label in the Hebrew is no reference: the Hebrew's own target |
| `{{v\|2 Samuel 21:19\|Samuel (2 Sam. 21:19)}}` | the same, for `שמואל (שמ"ב כא,יט)` |
| `{{MAM\|Ezra 2:66}}` | a whole verse of MAM: `{{#קטע:עזרא ב/טעמים\|סו}}`. Another book must first be added to `verse_refs.py` |
| `{{source\|משנה אבות ה כא\|Mishnah Avot 5:21}}` | a source in parentheses: `{{מקור\|…\|…}}`, with the Hebrew's target. Type no parentheses |
| `{{source\|Mishnah Sanhedrin 10:1}}` | the same where the Hebrew has one argument. It has no link |
| `({{v\|Deuteronomy 17:19}})` | `{{מקור\|…}}` of a verse of the Bible, with typed parentheses |
| `{{gray\|…}}`, `{{red\|…}}`, `{{orange\|…}}`, `{{yellow\|…}}`, `{{green\|…}}` | colored text: `{{צבע גופן\|אפור\|…}}` and so on |
| `{{gray maqaf}}` | a maqaf in gray: `{{מ:מקף אפור}}` |
| `{{suspended\|ע}}` | a suspended letter within a word: `{{מ:אות תלויה\|…}}` or `{{אות תלויה במקרא\|…}}` |
| `{{kq\|ketiv\|qere}}`, `{{qk\|ketiv\|qere}}` | a ketiv in gray with its qere, in the order of the name: `{{כו"ק\|…}}`, `{{קו"כ\|…}}` |
| `{{smaller\|…}}` | smaller text: `{{קק\|…}}`. Around a footnote alone it does nothing |
| `{{glossed\|text\|note}}` | text with a note on hover: `{{ב\|…\|…}}` |
| `<sup>…</sup>` | superscript: `{{כתב עילי\|…}}` |
| `{{ר1}}` to `{{ר4}}` | a new line of a poetic verse, with the Hebrew's indent |
| `{{ר0}}` | a space, where a line of a poetic verse might have been divided once more |
| `<nowiki>…</nowiki>` | wikitext shown as it is typed, right to left if it has Hebrew in it |
| `<code>&amp;thinsp;</code>` | code. `&amp;`, `&thinsp;` and `&nbsp;` are the only entities allowed |
| `{{=}}` | an equals sign within a template, where a plain one would name a parameter |
| `{{u\|…}}` | underlining: `{{קו תחתי\|…}}`. Pointed Hebrew in it raises |
| `{{large\|…}}` | large text: `{{ג\|…}}` |
| `{{emended\|text\|explanation}}` | text with an explanation on hover, both plain: `{{נוסח\|…\|…}}` |
| `{{corrected\|text\|Hebrew\|note}}` | the correction of a mistake in the Hebrew, with a note on hover. The Hebrew has no counterpart |
| `{{added\|text}}` | words that only the English has, such as the translation of a word that it leaves in Hebrew. The page shows “[text]” in gray. The text may have links, verses, terms and pointed Hebrew in it |
| `{{added remark\|text}}` | a remark or a link of this site's own, which is likewise only in the English. The page shows “[Added in translation: text]” in gray. The text may have the same in it |
| `{{added image\|file\|alt text\|caption}}` | an image that only the English has, on a line of its own, over “Added in translation: caption”. The file is a path below `gh-pages/`, with plain spaces |
| `<span style="background-color: orange">…</span>` | the background of a doubtful spelling, and the only span allowed |
| `<ref>…</ref>` | a footnote: `{{הערה\|…}}` |
| `<ref name="x">…</ref>`, `<ref name="x"/>` | a footnote referred to more than once: its text once, and its name alone elsewhere |
| `'''bold'''`, `''italic''`, `<br>` | as in any wikitext. Bold left open closes at the line's end |
| `[[target\|label]]` | a link to a section of the page, to a chapter of the edition or a section of one, or else to Hebrew Wikisource |
| `[https://… label]` | a link elsewhere. An address of this site becomes relative |

- **Corrections.** By Ben's decision 328-9 of 2026-12-22, the English corrects a mistake of substance
  in the Hebrew, such as a wrong verse, and a note on hover says what the Hebrew has. In
  `{{corrected|{{v|Daniel 12:2|12:2}}|יב,יב|The Hebrew has Daniel 12:12.}}`, the first part is the English,
  the second the words of the followed Hebrew that it corrects, copied from it, and the third the
  note, which is plain text. The check raises when the Hebrew no longer has those words, and it
  compares their pointed Hebrew, not the correction's, with the Hebrew side. The first part may be a
  source, whose target is then the right one: `{{corrected|{{source|ברכות ח א|Berakhot 8a}}|ברכות ח' ע"ב|The
  Hebrew has Berakhot 8b.}}`. Its second part is the label of the Hebrew's `{{מקור|…|…}}`, whole.
  A term or a siglum in the first part has no hover of its own: its explanation opens the note's, as in
  “gershayim. The Hebrew has geresh.”
- **Additions.** By Ben's decision 87-4 of 2026-12-29, a square bracket that only the English has is
  gray, and `{{added|…}}` writes it. So type a plain square bracket only where the Hebrew has one, or
  has one of a pair. The number of a word within its verse is the exception: the Hebrew's `(כו,ז2)` is
  `{{v|Genesis 26:7|(26:7)}} [2]`. By his decision 337-1 of 2026-12-22, the English of Chapter 2 keeps
  some images, links and explanations of this site's earlier excerpt that the Hebrew does not have.
  `{{added remark|…}}` and `{{added image|…|…|…}}` mark each of these as added in translation. All three
  constructs stand within a line, such as at the end of a paragraph, a subitem or a footnote. The check
  of the English against the Hebrew leaves them out. An addition within another raises, and so does a
  footnote in one, an image that is not there, and an alt text that is empty or has markup.
- **Terms.** `HEBREW` in `py/mam_intro/terms.py` lists the placeholders. An unknown one raises, and so
  does any listed term's transliteration or placeholder name without its `$`, capitalized or not and with
  or without a plural *s*. For a plural, pluralize an English noun: `$gaya marks`.
- **Two names of one sign.** By Ben's preference and his decision 88-1, both of 2026-12-29, “aka” joins
  them, whatever word the Hebrew has, as in `a $meteg (aka $gaya) sign`. “Or” could suggest two signs, so
  it joins two signs, as in `$geresh or $gershayim`. Where a word such as “called” already says that they
  are names, “or” may stay. It also stays between two names of a manuscript, a transcription or a song,
  where its meaning is usually clear.
- **Quoted notes on a qere without a ketiv, or the reverse.** By Ben's decision 91-1 of 2026-12-29, a quoted
  Masoretic note such as “קרי ולא כתב” has no translation after it. The translation of MAM's own words
  stays. By his decision 111-1 of 2026-12-31 it is `read aloud but not {{added|officially}} written`, or for the
  reverse `{{added|officially}} written but not read aloud`.
- **The term רפה.** By Ben's decision 87-2 of 2026-12-29, the English has the term where the Hebrew says that a
  letter is רפה, with that word or with רפויה or רפות, as in `the first ת is $rafeh`. “Soft” does not stand
  for it.
- **Sigla.** `py/mam_intro/sigla.py` has the table of them, and its docstring says how the text's sigla
  are found. A siglum that is a whole word, such as דפוסים, is translated instead (decision 328-7), but
  for `$tijan` and `$taj`.
- **Shelf marks of St. Petersburg.** By Ben's decision 108-1 of 2026-12-30, a chapter's text leaves out the
  city before a shelf mark that begins with EVR: `EVR II B 10`, for `סנקט פטרבורג-EVR-II-B-10`. The city
  stays where a manuscript is explained: in `sigla.py`, and in the appendices' list of manuscripts, as in
  `Ms. Saint Petersburg, EVR II B 8`.
- **Words for the notation.** By Ben's decision 83-1 of 2026-12-28, the English has words where the
  Hebrew has only a sign between a siglum and a form. An equals sign, a slash or a bracket shows no
  direction, so without a word the order of the Hebrew beside it is challenging to follow. The signs ?,
  ! and * stay, on their siglum or form. `sigla.py` finds a siglum by these words, so keep to them:

  | The Hebrew's notation | The English |
  |---|---|
  | `ל=X`, `א,ל=X`, `דפוסים=X` | `ל has X`, `א,ל have X`, `the printed tradition has X` |
  | `ל!=X`, `ל?=X` | `ל! has X`, `ל? has X` |
  | `(א=X) =ל` | `(א has X), and ל has the same` |
  | `(א=X) ל=Y` | `(א has X), but ל has Y` |
  | `[X]* / ל=[Y]` | `[X]*, but ל has [Y]` |
  | `[X]*=א,ל / [Y] (=ש)` | `[X]*, as in א,ל, or [Y] (as in ש)` |
  | `(א-כתיב=X [א-קרי=Y])` | `(א-כתיב has X [and א-קרי has Y])` |
  | `ל=[כתיב X, קרי Y]` | `ל has [X as the $ketiv and Y as the $qere]` |
  | `(מקף)`, `(געיה ודגש)` | `(with a $maqaf)`, `(with $gaya and $dagesh)` |

  A slash between two forms stays where the second has no source of its own, as in
  `ל has [X]* / [Y]`, since “or” would say that the manuscript is in doubt. An equals sign stays in a
  definition, a number of the sedarim, a table's legend, an example of wikitext, and a table's cell that
  is all Hebrew.
- **Gershayim and geresh.** The Hebrew types an abbreviation's gershayim as an ASCII double quote, as in
  `כתי"ל`, and its geresh as an ASCII apostrophe, as in `עמ'`, and so may the English. The page shows
  HEBREW PUNCTUATION GERSHAYIM and HEBREW PUNCTUATION GERESH on both sides, by a policy of Ben's.
  `py/mam_intro/gershayim.py` and `py/mam_intro/geresh.py` tell an abbreviation from a quotation. Do not
  change either mark in a link's target, which is an address.
- **Guillemets.** The Hebrew types the signs `<` and `>` around a quotation, and so may the English. The page
  shows the single guillemets ‹ and › on both sides, by a policy of Ben's (`py/mam_intro/guillemets.py`). A
  pair around a web address, a `>` by itself and the tags of an example of wikitext show as they are typed.
- **Hebrew.** A single letter may stand bare, as in “a doubtful ו”. Any longer unpointed Hebrew that is
  neither a siglum nor in `{{h|…}}` raises. A paragraph, an item or a cell that shows only Hebrew runs
  right to left. `_POINTED_PROSE` in `markup.py` lists the words of the introduction's own prose that have a
  point or two, such as שֹפטים. They are no quotations, so the English need not have them. Bold, parentheses or `{{big|…}}` may set off some of a
  pointed word's letters. Angle brackets may stand around Hebrew as text. The Hebrew's `{{ש}}` is `<br>`, and its
  `{{מ:טעמי המקרא}}` and `{{עם-ניקוד|…}}`, which set a font, have no English form. The Hebrew's templates for a
  mark, such as `{{מ:פסק}}` and `{{מ:לגרמיה}}`, have no English form: write the mark itself. For a paseq or
  a legarmeh, that is a space, the paseq code point (U+05C0) and, before another atom, a space.
- **Verses.** A label of the Hebrew is a reference if it gives a chapter and a verse, with or without a
  known book. Any other label, such as `שמות פרק כ'`, a weekly portion or a phrase, is not, and its link
  keeps the Hebrew's target: `[[שמות כ/טעמים|Exodus, chapter 20]]`. `_BOOKS` in `py/mam_intro/verse_refs.py` lists the books' names, and `_ABBREVIATIONS`
  the short names of those that the Hebrew abbreviates. Another book or another form of reference
  raises. By a policy of Ben's, the English shortens a reference where the Hebrew does, and only
  there: “2 Kgs. 15:15” for `מל"ב טו,טו`, and “17:12” for `יז,יב` in the list of Psalms. The check
  compares the links, but not a reference that is no link, such as “2 Kgs. 14–18”. A corrected
  reference counts as the Hebrew that it corrects, so it may name a book that the Hebrew does not.
- **Footnotes.** A footnote inside a footnote raises, and so does one whose text is given twice or never.
  The page puts one no-break space before each callout, whether or not the text has a space there.
- **Links.** The target is the Hebrew's own, character for character. With no label, as in
  `[[תבנית:נוסח]]`, a link shows its target. A link to a verse's own page, `[[בראשית כב כ]]`, is
  `{{v|Genesis 22:20}}` in the English. `_MEANT_HEADINGS` in `inline.py` lists the Hebrew's links that
  lead nowhere on the wiki, and the headings that they mean. A target
  in the same chapter, such as `[[#heading|label]]`, names a Hebrew heading, as `hebrew-followed/` has
  it, and leads to that section of the page. A target in another chapter leads to that chapter's page here
  once the edition has it, and until then to Hebrew Wikisource. A heading that the chapter does not have
  raises. Other targets are pages of Hebrew Wikisource in a namespace
  that `_WIKI_NAMESPACES` in `inline.py` lists or in none, or pages of the other wikis in `_OTHER_WIKIS`
  there, such as `:W:` for Hebrew Wikipedia and `:w:en:` for English. The Hebrew's links to verses become
  `{{v|…}}`, if their labels are references. Its `{{NNL|…}}` links to the National Library keep only their labels.

## Bringing a section up to date

The page always shows the current Hebrew, and a note on each section whose English is behind it or
missing (decision 328-6). The work begins with a refresh of the mirror, as
[its README](../mam-ws-intro/README.md) says:

1. **Read the refresh's list.** The refresh ends by printing each section whose Hebrew has changed, by
   its chapter's slug and its id, or by its Hebrew heading if it is new. Every refresh prints a section
   until step 4, or a change by hand as below, takes it off the list.
2. **See what changed**, with a comparison of the followed Hebrew and the mirror. For a passage from
   Chapter 5, read the mirror's own Git diff.

   ```powershell
   git diff --no-index in/mam-intro-edition/hebrew-followed/ch4.mediawiki in/mam-ws-intro/ch4.mediawiki
   ```

3. **Edit the English** in `english/`. Where the Hebrew now has a correction that the English already
   had, replace the `{{corrected|…}}` with its first part.
4. **Mark the section current**, once for each section on the list:

   ```powershell
   ./.venv/Scripts/python.exe py/main_authored.py mam-intro-mark-current ch4 unusual-letters
   ```

   The command copies the section's Hebrew, and that of the passages it shows, from the mirror into
   `hebrew-followed/`, and writes the revision and date of the chapter's page in the follows line. It
   does not look at the English, so run it only when the English is done. It is not in the mega, since
   only a person can say that.
5. **Regenerate the page**, which checks the English against the Hebrew that it now follows, and read
   the diffs.

A passage that several sections show is one text, so marking any one of them current updates the
passage's followed Hebrew for all of them.

**Some changes to `hebrew-followed/` are made by hand**, because the command only replaces what is
already there. Copy the Hebrew from the mirror unchanged:

- A section that the Hebrew has added goes into both folders, at the same place. Its follows line takes
  the revision and date of the chapter's page from `in/mam-ws-intro/manifest.json`. A section that the
  Hebrew has dropped comes out of both folders.
- A passage that a section newly shows goes, with its section markers, into both folders' file for the
  passage's chapter. Do this before step 4.
- A changed chapter title is changed in both folders.

## Adding a chapter

1. Put its files in both folders, and add a module for it like `py/mam_intro/ch4.py`, named for its
   slug. An English file that opens with a chapter line makes a chapter: `gen-mam-intro` then writes its
   page, and links it from the page that opens the edition, `index.html`, by its English title. That page
   says how many of the chapter's sections have English, until all of them do.
2. Add its new terms and sigla to `terms.py` and `sigla.py`, each in its alphabetical or logical place.
   `verse_refs.py` has every book. `_SIGNS` in `chapter_page.py` has the signs, such as the asterisk, that
   the list at the end of the chapter's page explains, and `_SIGN_TEXTS` there explains each one. Correct
   the chapter's own if its text uses them otherwise.
3. Generate the pages, as above. The site's index does not change.

A chapter may join a few sections at a time. Put only the sections that have English into the two
folders, in the Hebrew's order. The page shows the rest of the Hebrew too, with a note on each section
that it is not yet translated. A link in the English to such a section leads to its Hebrew.

[`doc/PLAN-english-intro.md`](../../doc/PLAN-english-intro.md), “Drafting the other chapters”, says how
several sessions can work at once.
