# Plan: translate MAM's doc-notes into English

State: live, with one doc-part left to translate, the first on Exodus 36:21. It waits for Avi to explain
its siglum ט, which is question 1 of MAM-basics#424. “What is left”, below, says what to do with the answer,
and the plan ends there. Written by Claude (Opus 5.6) and approved by Ben on 2026-12-22. Phases 1 and 2 were
done on 2026-12-23, Phase 3 from that day to 2026-12-25, and Phase 4 on 2026-12-25. Every book has its page in
MAM-with-engdoc, and the English is a data product, `MAM-doc-notes-en/`.

Ben asked for this plan on 2026-12-22:

> Please start a session to write the doc-notes translation plan.

He approved its execution the same day, as decision 347-7 below. He gave his word on Ruth, which
Phases 2 to 4 waited for, on 2026-12-23, as decision 348-1. The umbrella issue is MAM-basics#256.

## What the plan proposes

1. **The English is data,** one JSON file for each file of MAM-parsed plus. Each entry has a verse,
   a doc-part's Hebrew and its English. The Hebrew itself ties the English to its doc-part. So when
   a refresh from Wikisource changes a doc-part, its old English no longer applies, and the doc-part
   is listed as behind.
2. **MAM-with-engdoc is the first use of that data:** MAM-with-doc's pages, with the same file names
   and anchors, with the doc-notes in English.
3. **Ruth is the pilot.** Then the phrases that recur throughout MAM are translated once for all the
   books. Then five sessions work at once, each with its own books.
4. **The size is about half of the introduction's,** and the use of Ben's weekly allowance about
   10%.

A **doc-note** is one note of MAM's, on one target in one verse. A **doc-part** is one of the parts
that the `ש` template separates in it. The plan translates doc-parts.

## What is decided already

[english-translation-decisions.md](english-translation-decisions.md) has Ben's words and the
details. This plan reopens none of it:

- **Terms:** technical terms stay in unpointed Hebrew, with a transliteration on hover.
- **Sigla:** letters and abbreviations stay in Hebrew, with an English explanation on hover. Whole
  words are translated: דפוסים is "the printed tradition".
- **Abbreviations and references:** gershayim are true gershayim, and since 2026-12-29 a geresh is
  a true geresh (89-1). A reference to a verse is abbreviated where the Hebrew abbreviates it, and
  as much.
- **Quotations:** since 2026-12-29 the pages show ‹ and › where the Hebrew types < and > (90-2).
- **The Accordance English** of October 2023 is a private check only. Every doc-part is drafted
  afresh, and none of the older English is published.
- **The English is data first,** and MAM-with-engdoc is its first use. Ben, 2026-12-22:

  > Also in case it is not mentioned somewhere, in addition to translating the doc-notes "abstractly", i.e. translations ending up in a JSON sidecar or similar, I would like a "MAM-with-engdoc" edition to be the first use of these translations. The idea is that it is just like MAM-with-doc but its doc-notes are in English.

- **The introduction came first.** It has been finished since 2026-12-22, so its tables of terms and
  sigla and its wording are there to use.

## Decisions of 2026-12-22

Claude asked seven questions on a decision page, each with a recommendation. Ben answered all of
them at 22:23 New York time. His whole message:

> go with all your recommendations

| Number | Question | Answer | Choices not taken |
|---|---|---|---|
| 347-1 | Will Ben look at Ruth before the other books are translated? | **1A.** Yes: the rest waits for his word on Ruth | 1B, go straight on |
| 347-2 | Does the English keep the doc-notes' notation? | **2A.** Keep it, as in “ל = Y”, with the signs ? and ! | 2B, write it out as sentences |
| 347-3 | What does MAM-with-engdoc show where there is no English? | **3A.** A book's page appears when all its doc-notes have English. After that, a changed doc-part shows its new Hebrew, marked, until its English is revised | 3B, all 39 books from the start, with marked Hebrew where there is no English; 3C, as 3A, but a changed doc-part keeps its old English, marked |
| 347-4 | What does the English have where a doc-note has a mistake, such as a wrong verse? | **4A.** The correction, with a hover that says what the Hebrew has, as 328-9 B has it for the introduction | 4B, the mistake, translated as it stands |
| 347-5 | When is the English offered to others as a data product? | **5A.** When every book is finished | 5B, from the pilot on; 5C, not at all |
| 347-6 | What are the edition's address and name? | **6A.** `MAM-with-engdoc`, titled "MAM with English doc-notes" | 6B, another address or title, such as `MAM-with-doc-en` |
| 347-7 | May the work start? | **7A.** Yes, with the tools and Ruth | 7B, not yet |

Three of these have changed. On 2026-12-25, 54-4, below, departed from 347-3, and 54-2 replaced 347-5. On
2026-12-28, 83-2 put words in place of the equals sign that 347-2 had kept.

347-2 settled the first of the two choices of session 341's that
[english-translation-decisions.md](english-translation-decisions.md) lists. The second one, on a page's
own prose that reports what a note says, does not affect this plan.

## Decisions of 2026-12-23

Ben looked at Ruth's page and answered two questions:

> 1B my only change I want is that the English doc-note column in MAM-with-engdoc should, unlike the Hebrew doc-note column in MAM-with-doc, be the rightmost column. I.e. the "utility" column (mainly verse numbers) should be in the middle.
>
> 2A yes, please file an issue that is assigned to Avi

| Number | Question | Answer | Choices not taken |
|---|---|---|---|
| 348-1 | Is Ruth's English right, so that the work can go on? | **1B.** Yes, with the changes that Ben names: the order of the columns, and nothing in the English | 1A, yes as it is; 1C, not before Codex has reviewed Ruth |
| 348-2 | Who should say what the eleven sigla mean that nothing explains? | **2A.** Avi, in one issue, which is MAM-basics#416 | 2B, Ben; 2C, nobody yet, so that each book's session asks when it reaches one |

Later the same day, while the columns were being changed:

> Just complete the column re-word of Ruth. Pause the larger proceeding on to all books phase... I'll continue that on a different machine (my laptop).

## Decisions of 2026-12-25

The session that began Phase 4 asked five questions on a decision page, each with a recommendation. Ben
answered all of them at 19:52 New York time. His whole message:

> go with all your recommendations

| Number | Question | Answer | Choices not taken |
|---|---|---|---|
| 54-1 | May the upkeep text go into the `mam-wikisource-refresh` skill, and may it then be deployed? | **1A.** Yes to both | 1B, the text, without deploying it yet; 1C, the text changed first, as Ben says |
| 54-2 | Does the English become a data product now, or wait for Exodus 36:21? | **2A.** Now, with that one doc-part marked as untranslated. This replaces 347-5 | 2B, wait, so that the product is whole from its first day |
| 54-3 | What is the product's folder called? | **3A.** `MAM-doc-notes-en`, at the top level, under MAM's license, CC BY-SA 4.0 | 3B, `MAM-engdoc`, after the edition's name; 3C, another name |
| 54-4 | May Exodus have its page now, with that one doc-part in Hebrew and marked? | **4A.** Yes, and the edition's index loses its list of unfinished books. This departs from 347-3 | 4B, no: Exodus's page waits for Avi's answer |
| 54-5 | May a fresh session finish Phase 4? | **5A.** Yes | 5B, no: the session that began the phase goes on |

## Decisions of 2026-12-26 and 2026-12-27

Ben asked that morning for a new look at the English of המקליד, “the transcriber”, and הקלדה, “the
transcription”. [english-translation-decisions.md](english-translation-decisions.md) has his words and the
policy that came of it. The session that took the look asked four questions on a decision page, each with a
recommendation. Ben answered all of them at 13:12 New York time. His whole message:

> Follow all your recommendations in the decision document.

| Number | Question | Answer | Choices not taken |
|---|---|---|---|
| 63-1 | What name should the English give? | **1A.** “WLC” for both words, and “UXLC” in the six doc-parts that can only mean UXLC and at Psalms 18:7 | 1B, the same, but “tanach.us” in the two that could mean either, Psalms 18:7 and Zephaniah 3:17 |
| 63-2 | May WLC itself correct, remark and decide? | **2A.** Yes: “WLC corrected it without remarking on it” | 2B, no: “WLC’s editors corrected it without remarking on it” |
| 63-3 | Should the English add a version that the Hebrew leaves out? | **3A.** Yes, in square brackets after the name: “[up to version 4.20]” in 13 doc-parts, and “[in a version before 4.20]” in nine | 3B, no: a version stands only where the Hebrew gives one |
| 63-4 | How should the reader learn what the Hebrew says? | **4A.** From a hover on every “WLC” and “UXLC” in the doc-notes, and from the new names in the introduction's definition | 4B, the hover alone; 4C, neither |

The two words are in 462 doc-parts. The session looked up what each doc-part says in WLC 4.20 and 4.22 and in
UXLC 1.0 and 2.6. 454 mean WLC. The six that can only mean UXLC are Genesis 16:2 and 17:20, Exodus 30:36, 2
Kings 17:15, Song of Songs 4:16 and Ecclesiastes 9:18. In 13 doc-parts, what the Hebrew says is true of WLC up to
version 4.20 and not of 4.22. Nine more cite a note that neither has, so they can only mean an older version.
459 entries changed. One of the 454, at Ezra 3:5, later proved to mean UXLC too, as “Codex's review”, below,
says.

The session then asked a fifth question on the same page, also with a recommendation. Ben answered it at 15:00
New York time. His whole message:

> 5A

| Number | Question | Answer | Choices not taken |
|---|---|---|---|
| 63-5 | Should every session that translates a doc-note write “WLC”? | **5A.** Yes: the `hebrew-prose` skill has the rule, in `references/terminology.md`, “MAM's המקליד and הקלדה are "WLC" or "UXLC"” | 5B, no: the rule stays with the doc-notes |

That evening the page had two more questions, each with a recommendation. Ben answered both on 2026-12-27, at
10:50 New York time, in these words:

> Follow all your recommendations in the decision document.

| Number | Question | Answer | Choices not taken |
|---|---|---|---|
| 63-6 | Shall the mistakes in 14 verses go to Avi in the open issues, or shall Ben's bot correct them? | **6C.** The bot makes the seven corrections that are certain. The other seven verses go to Avi, as six new items in MAM-basics#425 and #426 | 6A, all 14 go to Avi; 6B, the bot corrects all 14, after Ben has chosen the words for the seven that need a judgment |
| 63-8 | Shall the common instructions say when a finding keeps a session open? | **8A.** Yes: they have a paragraph on it, in “Final messages begin with one H1 report heading” | 8B, no: each session judges for itself |

“What the doc-notes say about WLC”, below, says what became of the 14 verses. Question 63-7, whether to fetch
public copies of older versions of WLC, fell away when the versions themselves came.

## Decisions of 2026-12-28

In an English line a siglum and its Hebrew, with only an equals sign between them, are challenging to follow. Ben
suggested words in place of the sign that day, and [english-translation-decisions.md](english-translation-decisions.md),
“Words stand between a siglum and its Hebrew”, has his words, the policy that came of them, and the four questions
that a session then asked, each with a recommendation. Ben answered all of them at 19:44 New York time. His whole
message:

> I concur with all of your recommendations.

Two of the four are about the doc-notes:

| Number | Question | Answer | Choices not taken |
|---|---|---|---|
| 83-2 | Should a word or an equals sign join a siglum to its Hebrew? | **D.** A word, as in “ל has …” and “MAM has the same as ל”. A bare remark gets “with”, as in “(with a געיה)”. The signs ? and ! stay, and each lemma stays where it is. This changes 347-2 | A, the equals sign stays, with a siglum and its Hebrew as two pieces, as they were; B, the sign stays, and the two are one right-to-left piece |
| 83-4 | Should the Hebrew words, quotations and sigla that are out of order inside be put right? | **A.** Yes, all 30, of which 19 are in the doc-notes | B, no |

The same day a session put the words into 5,888 of the 7,145 entries that the data has. “Words for the notation”,
in `MAM-doc-notes-en/README.md`, says what they are. Six sub-agents then proofread one example of each shape of
wording against its Hebrew, and each finding was applied to all the entries that have the shape.

## The work, measured

These are dated figures, measured on 2026-12-22 at commit `b87b303b`, by rendering every book as
MAM-with-doc does. The `check` command of Phase 1 will print the counts of the day.

**Totals.** MAM-with-doc shows 4,011 doc-notes with 7,361 doc-parts, one of them empty. Of the
doc-parts, 146 are not in MAM's data: the edition makes them itself from trivial ketiv/qere
templates, as in `קרי=אׇֽהֳלוֹ֙ (מקור=ל-קרי)`. That leaves 7,214 doc-parts to translate. A doc-part
has a median of 4 words; one in ten has 15 or more, and the longest has 187.

| Books | Doc-parts |
|---|---|
| Genesis 886, Exodus 578, Leviticus 338, Numbers 513, Deuteronomy 805 | 3,120 |
| Joshua 76, Judges 59, Samuel 203, Kings 252 | 590 |
| Isaiah 133, Jeremiah 208, Ezekiel 175, the Twelve 281 | 797 |
| Psalms 795, Proverbs 124, Job 165 | 1,084 |
| Song of Songs 130, Ruth 113, Lamentations 85, Ecclesiastes 159, Esther 137 | 624 |
| Daniel 543, Ezra 192, Nehemiah 232, Chronicles 179 | 1,146 |

**Repetition.** The doc-parts have 5,395 distinct texts. Once each pointed quotation counts as one
slot, they have 3,745 distinct patterns, such as `=א (אין געיה)` and `ל=… (געיה)`:

- 195 patterns occur three times or more. They cover 3,612 doc-parts, about half, with only 906
  words to translate.
- The other 3,549 patterns have about 43,000 words, sigla included. They are the real work.

**Kinds of doc-part.** About 6,000 of the 7,360 say what one or more sources have, with an equals
sign. The other 1,360 or so are prose: remarks of Breuer's or the transcriber's, references, and
discussions of a rule or of a doubtful mark.

**Markup** is rare: 37 links, 34 large letters, 6 small letters, 19 passages in bold and one in
gray.

**Sigla and terms.** `py/mam_intro/sigla.py` has 42 of the sigla in use, with some 11,900 uses. It
lacks about 40 forms with some 600 uses:

- St. Petersburg and Vatican manuscripts given by shelf mark, such as `פטרבורג-EVR-II-B-8` and
  `ותיקן-448`;
- `ה`, `ל-גדולות`, `ל-קטנות`, and `כתיב` or `קרי` joined to a siglum that has no such entry yet;
- words joined to a siglum, such as `שיטת-א` and `מסורות-א`.

[sigil-decoding.md](sigil-decoding.md) explains most of them. Of the 104 terms of
`py/mam_intro/terms.py`, 82 occur in the doc-notes. The drafting will show which terms it lacks.

**English that exists.** The repository has English of 45 distinct doc-parts, which between them
occur 393 times. Four of Ruth's 80 distinct doc-parts are among them.

**The Accordance Hebrew** of October 2023 compares with today's as follows: 38% of today's doc-parts
have the same Hebrew at the same verse, 18% nearly the same, 22% something like it, and 22% nothing.
So the check has something to say about some three quarters of the doc-parts.

**Change.** Between 2026-09-10 and 2026-12-21 about 130 doc-parts on MAM-with-doc's book pages
changed, some 2% of them. Upkeep will be about ten doc-parts a week.

## The data

### Files and entries

`MAM-doc-notes-en/`, which was `in/doc-notes-en/` until 2026-12-25, has one JSON file for each file of
`MAM-parsed/plus/`, under the same name, as `Sheva-dagesh-sidecar/` does. A file has `schema` and `book39s`,
one item for each of that file's books in its order. Each item has:

- `book`, the MAM 39-book identifier, such as `Ruth`;
- `finished`, the date on which every doc-part of the book had English or was marked as untranslated;
- `entries`, one on each line, in the order of MAM's verses.

An entry of the first verse of Ruth that has a doc-note looks like this:

```json
{"cv": "1:2", "he": "א=געיה ימנית (!) אבל במג״ה בשמאל", "en": "{א} has a $gaya on the right ({!}), but in {מג״ה} it is on the left"}
```

- `cv` is the chapter and verse as MAM numbers them.
- `he` is the doc-part's Hebrew as MAM-with-doc shows it, as plain text in MAM's order of marks. Its
  rare markup is written in the same constructs as in the English, so that a changed link or a
  letter that is no longer large counts as a change too.
- `en` is the English, in the constructs of `py/mb_misc/doc_note_english.py`. A null marks the doc-part as
  untranslated (54-2).
- `why`, which few entries have, gives the reason for an exception to one of the checks below, or says what
  an untranslated doc-part waits for.

`MAM-doc-notes-en/README.md` describes the data as it is, and stands where this plan differs from it.

The files hold the doc-parts of MAM's `נוסח` templates and the 32 notes on scroll differences that
MAM-with-doc shows as doc-notes. The 146 that the edition makes itself get their English from code,
beside the code that makes their Hebrew.

### How the English is tied to its doc-part

A doc-part finds its English by its verse and its exact Hebrew. If two doc-parts of one verse have
the same Hebrew, one entry serves both.

When a refresh changes a doc-part's Hebrew, no entry matches it any more. The generator then lists
it as **behind**: the verse, the Hebrew now, and beside it the entry of that verse that no doc-part
uses any more, which is as a rule the old Hebrew and its English. The list is a tracked file,
`out/doc-notes-en-behind.json`, so each refresh's diff shows exactly which English to revise. A
doc-part that is marked as untranslated is on the list too, with its `why`.

This needs no hash, fingerprint or stored position, which `AGENTS.md` rules out for a product
derived from MAM's text. Two other ways were considered:

- **Verse and position in the verse as the key.** A doc-part added before another would shift every
  later one, and English could stand beside the wrong Hebrew without a sign of it.
- **One entry for each distinct text or pattern, for all of MAM.** That has fewer entries, but
  nobody could read a book's English in order, and a changed doc-part would not show which old
  English it replaces. Patterns are used for drafting instead: see `fill` below.

### The English of an entry

`doc_note_english.py` has the constructs now in use: `$gaya` for a term, `{ל}`, `{ש1?}` and `{!}`
for sigla and signs, `{h:…}` for other unpointed Hebrew, `{q:…}` for a quotation with something else
in it, a bare pointed word, and `''…''` for italics. Phase 1 adds links, bold, and large and small
letters.

Words stand for the notes' equals sign (83-2). `X=Y` says that source X has Y, so the English is
`X has Y`, and a doc-part that opens with an equals sign opens with "MAM has the same as ". The signs
? and ! stay beside their siglum with a hover each.

`MAM-doc-notes-en/README.md` documents the format, the constructs, and the settled English of
whatever recurs. It starts from what the introduction and the existing English of single doc-notes
settled.

### Mistakes in the Hebrew

Where a doc-part has a mistake of substance, such as a wrong verse, the English has the correction,
with a note on hover that says what the Hebrew has (347-4). `in/mam-intro-edition/README.md`,
“Corrections”, has the construct. When Avi corrects the Hebrew, the entry falls behind, so the note
comes out when that doc-part is next brought up to date.

Each session files one issue in MAM-basics for its books, as the introduction's sessions did. The
issue is unassigned, opens "Drafted by a Claude session on <date>.", and mentions Avi with no at
sign. Ben edits it and assigns Avi, which is his approval. Load the `github-issues` skill first.
What a session knows only from memory goes in as a question.

### Checks on the data

`check` makes these, and `py/tests/test_doc_notes_en.py` runs it:

1. Each English text parses, each of its terms and sigla is in the shared tables, and no term stands
   in transliteration.
2. Each siglum with its signs, and each quoted Hebrew word, is in the Hebrew. `doc_note_english.py`
   checks this now.
3. New: each siglum with its signs, and each pointed word of the Hebrew, is in the English, as many
   times. This finds what a draft left out. Since 2026-12-28 the English also has no equals sign (83-2), and
   since 2026-12-29 it has as many square brackets as the Hebrew, apart from those of its additions (87-3). A
   siglum in an addition, as in “[א(ס):]”, is not counted either (90-1 and 90-4).
4. New: each source that the Hebrew names in a whole word, such as דפוסים, קורן or ברויאר, has its
   English name in the English, from one table of those names.
5. New: the references to verses agree, compared through `py/mam_intro/verse_refs.py`.
6. The same Hebrew has the same English everywhere.
7. The file is in its canonical form: the order of verses, one entry on a line, the Hebrew in MAM's
   order of marks, and the Latin letters precomposed.
8. Since Phase 4: the JSON tables of what the constructs stand for are up to date.

An entry with a `why` is exempt from check 3, 4, 5 or 6, whichever its reason names. Checks 1 to 6 are not
made on a doc-part that is marked as untranslated. A doc-part that is behind is not a failure: the list
shows it.

## The edition

**The generator** is `py/main_mam_with_engdoc.py`. It calls `render_book` in
`py/mwd/mwd_write_book.py`, which already serves the near-Aleppo edition as well as MAM-with-doc,
with a new argument that gives a doc-part's English. Any other argument stays as MAM-with-doc has
it. So the two editions cannot drift apart in anything but the doc-notes. MAM-with-doc's own pages
do not change, and a diff in them is a finding.

**The pages** go in `gh-pages/MAM-with-engdoc/` (347-6):

- They have MAM-with-doc's file names and anchors, so that an address in either edition gives the
  address in the other. The limit that sends long doc-notes to a book's page of big docs is still
  measured on the Hebrew, for the same reason.
- The English doc-notes are the rightmost column, the verse numbers are in the middle, and MAM's
  text is on the left (Ben, 2026-12-23, 348-1). The column of doc-notes runs from left to right. Each
  doc-note opens with its lemma, in Taamey D, and links to the same place in MAM-with-doc, for its
  Hebrew.
- Each page opens with the introduction's caveat: "AI-generated English translation. The translation
  awaits human review." The index has a short key to the notation, and a link to
  `sigil-decoding.html`. A book's page links to the key beside the caveat.

**Where there is no English** (347-3 and 54-4): every book has its page. A doc-part whose Hebrew has
changed, or that is marked as untranslated, shows its Hebrew after the words “[The English of this is not
ready.]”.

**In the repository:**

- `py/main_0_mega.py` gets a step right after `mam-with-doc`, and `py/product_scopes.py` gets the
  entry point in `_GENERATOR_ENTRY_POINTS`. The pages need no entry of their own there, since all of
  `gh-pages/` is in the published tier.
- The site's index links to the edition beside MAM-with-doc, through `py/author_site/site_data.py`.
- `DATA-LICENSES.md` gets a row for the data and a row for the pages. Both derive from MAM and take
  its CC-BY-SA 4.0 terms.
- The pages will add about as much to the repository as MAM-with-doc's own, 11 MB.

## Phases

Each phase ends pushed, with its checks passed and its results recorded here in this plan's State
line and below the phase's heading.

### Phase 1: the tools and Ruth

One fresh session, not the one that wrote this plan. It also takes Ben's later input on the plan and
on Ruth.

1. Add the missing sigla to `py/mam_intro/sigla.py`, each with both hovers, from `sigil-decoding.md`
   and the introduction's appendices. Add the table of whole-word sources, and one for the words
   that join a siglum. Leave a siglum that `sigil-decoding.md` does not explain out of the table,
   and list it for Ben. A manuscript that the notes name by its city, such as `ותיקן-448`, is a whole
   word, so it is translated, "Vatican 448", and belongs in the table of whole-word sources.
2. Extend `doc_note_english.py` with links, bold, and large and small letters.
3. Write the package `py/doc_notes_en/` and its entry point `py/main_doc_notes_en.py`, with five
   subcommands:
   - `check`, described above;
   - `sheet <book>`, which writes a facing sheet to `.novc/`, with each doc-note's verse, lemma,
     Hebrew and English;
   - `take <book> <draft>`, which puts a draft into the data, with the pointed quotations in their
     slots, and takes nothing if an entry fails a check;
   - `fill`, which gives English to each doc-part whose pattern already has English, with that
     doc-part's own quotations in its slots. A filled entry is an ordinary entry and passes the same
     checks;
   - `finish <book>`, which records the date, and refuses while a doc-part has no English.
4. Move the existing English of single doc-notes into the data, checked again against its Hebrew.
   Then have the pages that show it take it from there: `py/foi/dexi_stress_meteg_translations.py`
   and the `py/accgram/` modules that
   [english-translation-decisions.md](english-translation-decisions.md) lists. So each
   doc-part is translated once. The pages' English should not change; explain any that does. The
   other renderings on that list keep their own copies, and the session that translates a book
   compares them with the data once. Those of the near-Aleppo pages word the notes as sentences, for a
   layout of their own.
5. Translate Ruth, 113 doc-parts, as “How a batch is worked” says.
6. Write the generator, and publish Ruth's page and the index to `gh-pages/`.
7. Push. Give Codex its line, as “Codex's review” says, and give Ben Ruth's page for 347-1: a
   `file:///` link, or the site's address if he has asked for a Pages dispatch.

#### What Phase 1 did, 2026-12-23

Ruth has its page in MAM-with-engdoc: 113 doc-parts, of which the edition makes one itself. One
sub-agent drafted the English, a second proofread it against the Hebrew, and a third compared it with
the Accordance English. The second and the third found no error of meaning. Their other findings are
settled: the doc-notes' English takes the introduction's words where the introduction has them, such as
"Masorah", "Masoretic note" and "read and not written". The edition's index sends the reader to
MAM-with-doc for the other 38 books.

The 48 doc-parts of other books that had English already are in the data too, and four of the site's
pages take it from there. On those pages the apostrophes are now curly, a final period stands only where the
Hebrew has one, and MAM's own `<…>` replaces the ‹…› that two of the pages had typed for it. Two
questions on Ruth's Hebrew and one slip in it are MAM-basics#415.

**Sigla that nothing explains.** `sigil-decoding.md` and the introduction explain every siglum of Ruth.
These are in other books, so the table leaves them out, and check 1 will stop at each until it is
explained. MAM-basics#416 asks Avi what the eleven mean (348-2). Read his answers there before Phase 2,
and add each siglum that he explains to `py/mam_intro/sigla.py` and `sigil-decoding.md`:

| Siglum | Where |
|---|---|
| `לו` | Genesis 43:28; perhaps ל1 is meant |
| `ל2` | Leviticus 27:28 |
| `ק27?` | 2 Kings 8:6; Cairo 27 is ק2 elsewhere |
| `או"א(97)` | 2 Samuel 8:3; perhaps list 97 of *Okhlah we-Okhlah* |
| `ל-מערבאי`, `ל-מדנחאי` | Ecclesiastes 6:10 |
| `ל-מקליד` | Genesis 17:20 |
| `קורן-ניקוד` | Daniel 6:20 |
| `א-תיקון` | 2 Chronicles 28:18 |
| `ל-ה` | Exodus 8:21 |
| `ב"א-ב"נ` | Genesis 45:14; perhaps Ben Asher and Ben Naphtali |

At Exodus 34:7 and Deuteronomy 4:42, `לשש1` and `ש1ק3` lack the commas between their sigla.

**For the next sessions.** The script that pairs a book's English with the Accordance English is not in
the repository, by the rule of “How a batch is worked”. It is in the commander's folder of notes, under
`doc-notes-348/`, on the machine where Phase 1 was done. It has 56 lines, so a session on another machine
writes its own from step 4 there. Nothing else that the later phases need is on that machine alone.

### Phase 2: the phrases that recur

One session, which may be on another machine than Phase 1's. Ben's change to Ruth is made.

1. Translate the patterns that occur three times or more: 191 by the count of `fill`'s own rule on
   2026-12-23, in 3,463 doc-parts. No command lists them. A doc-part's pattern is
   `fill.with_slots(he, fill.quotations(he))`, of `py/doc_notes_en/fill.py`, and the list is a count of
   that over `parts.doc_parts` of every book. Ruth's 55 patterns have English already, in 499 of all the
   doc-parts, and `fill` gives it to those of the other books.
2. Run `fill`. About half of all the doc-parts then have English.
3. Give Codex the list of the patterns by themselves, before Phase 3 if it can be: a mistake in one
   of them would repeat in many places.

#### What Phase 2 did, 2026-12-23

The 180 patterns that had no English yet were drafted, a sub-agent proofread them, and the session then
went over them once more. `fill` then gave English to the other doc-parts of each, so 3,560 of the 7,214
doc-parts have English.
“Settled English” in `MAM-doc-notes-en/README.md` has the wording that recurs. Avi had not yet answered
MAM-basics#416, so the eleven sigla are still unexplained.

### Phase 3: five batches, one after another

**Changed on 2026-12-23.** Ben asked that day whether the translations can “proceed [...] in one or more
cloud sessions, accessible from any machine with cloud on it”, and whether “perhaps sub-agent parallelism
rather than session-level parallelism is best”. So one cloud session does the five batches, one after
another. Its sub-agents draft, proofread and compare a batch's runs in parallel, and only the session
itself changes tracked files. A book with a siglum that nobody has explained yet stays unfinished. The
rest of this section is the plan as it was approved, with a session for each batch.

Five sessions, each with a clone of its own, which it keeps until its batch is finished. One session
writes a book's file. The words counted are those of the patterns that occur once or twice, sigla
included.

| Batch | Books | Doc-parts | Words left |
|---|---|---|---|
| 1 | Genesis, Exodus | 1,464 | 9,000 |
| 2 | Leviticus, Numbers | 851 | 6,400 |
| 3 | Deuteronomy, Joshua, Judges, Samuel, Kings | 1,395 | 9,200 |
| 4 | Isaiah, Jeremiah, Ezekiel, the Twelve, Psalms, Proverbs | 1,716 | 8,400 |
| 5 | Job, the Megillot except Ruth, Daniel, Ezra, Nehemiah, Chronicles | 1,822 | 9,800 |

If fewer clones are free, take the batches in the order 1, 4, 5, 3, 2. Within a batch a session
finishes its short books first, so that Ben and Codex can look at finished pages early.

The sessions share the tables of sigla, terms and names, and the README's settled wording. Each adds
what its books need, commits the addition by itself and merges `origin/main` often. When two
sessions word one thing differently, the wording on `origin/main` first stands until Phase 4.

#### What Phase 3 did, 2026-12-23 to 2026-12-25

The session cut each batch into runs of about 2,000 words. For each run one sub-agent drafted the English
and another, which had not seen the first one's account, proofread it. The private repository MAM-for-Acc
was not attached to the session, so the books other than Ruth had the comparison with the Accordance
English later, from 2026-12-24 on. It is recorded below.

| Batch | Books | State |
|---|---|---|
| 1 | Genesis, Exodus | All but five doc-parts, on 2026-12-23. Genesis was finished on 2026-12-24, and Exodus on 2026-12-25, in Phase 4, with one doc-part marked as untranslated |
| 4 | Isaiah, Jeremiah, Ezekiel, the Twelve, Psalms, Proverbs | All finished, on 2026-12-23 |
| 5 | Job, Song of Songs, Lamentations, Ecclesiastes, Esther, Daniel, Ezra, Nehemiah, 1 and 2 Chronicles | All finished, on 2026-12-23, but Ecclesiastes, Daniel, Ezra and 2 Chronicles, which were finished on 2026-12-24 |
| 3 | Deuteronomy, Joshua, Judges, 1 and 2 Samuel, 1 and 2 Kings | All finished, on 2026-12-23, but 2 Samuel and 2 Kings, which were finished on 2026-12-24 |
| 2 | Leviticus, Numbers | Numbers is finished, on 2026-12-23. Leviticus was finished on 2026-12-24 |

So 7,213 of the 7,214 doc-parts have English. The one that is left is at Exodus 36:21, and “What is left”,
below, is about it.

**The sigla that Avi explained.** On 2026-12-24 Avi answered the eleven questions of MAM-basics#416, and
the twelve other doc-parts whose sigla nobody had explained then got their English:

- [sigil-decoding.md](sigil-decoding.md) has what each siglum means, and `py/mam_intro/sigla.py` its
  hover.
- Three were slips: לו at Genesis 43:28, ל-ה at Exodus 8:21 and ל2 at Leviticus 27:28. All three are
  corrected on Wikisource, as the live pages showed on 2026-12-25. The English has the right siglum, with a
  hover that says what the Hebrew has, until a refresh brings the correction in and the doc-part falls behind.
- Hebrew Wikisource's page of the notes on Leviticus 27 shows that Avi changed the next doc-part of 27:28
  too, from ל1 to ל-מ in two places. Its English was corrected in the same way.
- The ל-מקליד of Ezra 4:9 has the English that Avi confirmed for Genesis 17:20. MAM-basics#424 asks
  whether it means the same there.

**The comparison with the older English.** Where the two disagree in substance, the Hebrew decided. A
doc-part is compared if the older English has a doc-part of like Hebrew at its verse. The entries that
changed are the data's whose English was corrected.

| Books | Doc-parts compared | Entries changed |
|---|---|---|
| Genesis | 677 | 4 |
| Exodus | 428 | 3 |
| Leviticus | 277 | 2 |
| Numbers | 413 | 1 |
| Deuteronomy | 571 | 6 |
| Joshua | 52 | none |
| Judges | 45 | none |
| 1 and 2 Samuel | 131 | 1 |
| 1 and 2 Kings | 196 | 1 |
| Isaiah | 114 | none |
| Jeremiah | 167 | none |
| Ezekiel | 107 | 1 |
| The Twelve | 243 | 1 |
| Psalms | 536 | none |
| Proverbs | 54 | none |
| Job | 68 | none |
| Song of Songs | 118 | 3 |
| Lamentations | 63 | none |
| Ecclesiastes | 134 | none |
| Esther | 109 | none |
| Daniel | 453 | 2 |
| Ezra and Nehemiah | 373 | 1 |
| 1 and 2 Chronicles | 142 | 2 |

Those are the books in the order of MAM's files, every book but Ruth. In all, 5,471 doc-parts were
compared, and 28 entries changed.

The English was also compared with the older English of doc-notes that MAM-basics already had, in
`doc/intro-doc-audit/human-review.json`, `in/near-aleppo/qere-without-ketiv-mam-notes-en.json` and
`py/near_aleppo/doc_daniel_sheva.py`. The two agree in substance.

The mistakes, questions and small slips that the translation turned up in these books' doc-notes went into
MAM-basics#418, which Ben assigned to Avi on 2026-12-24. Avi settled five of them the next day. On
2026-12-26, by Ben's decision 56-3, eight smaller issues took its place for the rest, MAM-basics#423 to #430.
[waiting-on-wikisource-refresh.md](waiting-on-wikisource-refresh.md) says how each refresh marks what is
done in them.

The comparison turned up four slips that none of these issues had. Ben's bot corrected the first on
Wikisource on 2026-12-24, by decision 53-1: Lamentations 4:16 had `ש1=כתיב`, and now has `ש1-כתיב`. The
English has it so already, with a hover that can go once the next refresh brings the correction in.

Ben decided on the other three on 2026-12-27 (63-6). His bot corrected the first two on Wikisource that day,
and the English has both right already, with hovers that can go in the same way. The third is for Avi, as item
12 of MAM-basics#426:

- Daniel 3:24 had `(כתיב ה״א)`, on ל!, of a quoted word that ends in אל״ף. It now has `(כתיב אל״ף)`.
- 2 Kings 20:11 had `(מרכא ותביר)`. MAM's words have a תביר and then a מרכא, and the doc-note now says so.
- 2 Kings 17:24 says that the תלישא is on the כ״ף, and the word that it quotes there has it on the וי״ו.

It also bore out a guess of MAM-basics#418. The third name at Deuteronomy 9:3, where the Hebrew has דותן a
second time, should be המקליד. The English has “WLC” there, with a hover. Each of the three has a note on the
word, which ל! has with a plain פתח under its אל״ף:

- Dotan: BHL, Appendix A, page 1231.
- Breuer: Da'at Miqra on Deuteronomy, page 48, on verse 3.
- WLC: note U, in versions 4.20 and 4.22.

An older version of the doc-note, in MAM-for-Acc's files of June 2022 and October 2023, also has המקליד
there. That alone proves nothing, as Ben said on 2026-12-25: “I don't see what just because an older version
had X that means that a change to Y means that change was accidental.”

**Codex's reviews of 2026-12-24.** Codex reviewed the eight books that were finished that day, and the
thirteen verses of other books whose English had changed since its earlier review. One finding changed the
English: the doc-notes at Ecclesiastes 2:1 and 4:8 now have “chanted word”, as
[english-translation-decisions.md](english-translation-decisions.md) has it for the introduction.

Judging the reviews also turned up three slips that MAM-basics#418 does not have. Avi has not been told of
them. The English has all three right, each with a hover that gives the Hebrew as it was. Ben approved the
first and the third on 2026-12-25 (“55-1A, 55-3A”) and the second on 2026-12-26 (“55-2A”), and his bot
corrected each on Wikisource the same day. [ws_bot_edit_history.md](../py/ws/ws_bot_edit_history.md) has the
runs. At the next refresh `check` lists both entries as behind, and the three hovers can then go.

- 55-1: 2 Kings 17:13 quoted its word with a גרש מוקדם and a תלישא קטנה, and then named a גרש and a תלישא
  גדולה, which are the accents of MAM's word.
- 55-2: the same doc-part said that the two accents are בראש התיבה בכתר כשיטת הכתר, but the part of the
  Aleppo Codex with that verse is lost. The bot deleted בכתר. Ben had suggested first that the last three
  words together might mean what we would expect in the codex, by its method. The introduction explains
  כשיטת הכתר so, in Chapter 2's section on this pair of accents. Its lists have בכתר for the pair only where
  the codex survives, at Ezekiel 48:10 and Zephaniah 2:15, and Chapter 4 describes 2 Kings 17:13 itself
  without בכתר. The three words stood together in no other doc-note.
- 55-3: 2 Chronicles 35:9 cited note 6 on page [28] at the end of the Jerusalem Crown. The note is on page
  [23].

Three more issues, which Ben asked for, ask Avi about the names of vowel signs:

- MAM-basics#419: קמץ חטוף, in six doc-notes that seem to mean the sign חטף קמץ. Elsewhere MAM uses the
  term as another name for קמץ קטן. As reworded for Ben on 2026-12-24, the issue asks whether the term is
  a synonym there and, if so, whether that is a good idea even if it was intended. Ben would rather have
  חטף קמץ wherever the words are MAM's own.
- MAM-basics#420: שורוק, in three doc-notes that seem to mean the sign קובוץ. As reworded for Ben on
  2026-12-24, the issue asks whether the term is a synonym there and, if so, whether that is a good idea
  even if it was intended.
- MAM-basics#421: the three dots before the first letter at 2 Kings 4:7 and Lamentations 4:16. It suggests
  that the doc-notes, and the introduction's items on the same two words, say that the dots stand for the
  שורוק of the קרי.

Item 12 of MAM-basics#425 is the first of these questions, less fully. It stays, since it is the
shorter way to the change that Ben prefers. If Avi makes the change there, the first question of
MAM-basics#419 can come out.

In the doc-notes of the first two issues, the English keeps the note's term and has the sign's name after
it in square brackets. If Avi changes a note, `check` lists it as behind, and its new English needs no
brackets.

Six links in these issues did not work at first: 1 Chronicles 6:45, 8:6, 18:4 and 27:12, and 2 Chronicles
33:25, in MAM-basics#418, and 2 Chronicles 6:42, in MAM-basics#419. When the issues were filed from the
cloud, backticks and spaces came to stand around these addresses. They have 149 characters or more, and
only one other address in the issues is that long, so length seems to be the cause. A cloud session may
not edit an issue's body, so a session on Ben's computer mended the six on 2026-12-24, with
`py/main_github_issue_edit.py`.

### Phase 4: the whole

One session.

1. Run `check` on all of MAM. Make the wording agree where the five batches differ, and list for Ben
   what was changed. The comparison of Phase 3 left two points for this step:
   - The hover on מ״ג says that it is the second Venice edition. In 13 doc-parts the doc-note has the
     siglum for another printing: Warsaw, Netter or the first Venice edition.
   - Exodus 28:15 has “a Masoretic note on it has”, where 14 other doc-parts have “the Masoretic note on
     it”.
2. Add the edition to the index of the site, and remove the text about unfinished books from the
   edition's own index.
3. Add the upkeep step to the `mam-wikisource-refresh` skill, under “Complete the dependent
   refresh”, with Ben's approval of its text: after each refresh, revise the English of what the
   list shows as behind, about ten doc-parts a week.
4. Move the data to a product folder at the top level (347-5), with its README and license, a row in
   `DATA-LICENSES.md` and an entry in `_PRODUCT_DIR_NAMES`. Ship the tables of terms and sigla with
   it as JSON, so that another program can make the hovers.
5. Bring [english-translation-decisions.md](english-translation-decisions.md) up to date, and record
   the end of the plan in its State line.

#### What Phase 4 did, 2026-12-25

One session began the phase, and a second one finished it from the first one's notes (54-5).

1. **The wording.** Four sub-agents compared the English of some 1,400 Hebrew phrases that recur. They found
   phrases that had more than one English, and none whose English is wrong. The second session judged what
   they found. 74 phrases now have one English each, and so 191 entries in 34 books changed. As a rule the
   English is the one that the README's table had already, or else the introduction's or the commonest.
   “Settled in Phase 4”, in the README, has the wording that recurs. Exodus 28:15 now has “the Masoretic note
   on it is”. Ben has a private page that lists every change.
2. **The hover on מ״ג.** Where a doc-note means another printing than the second Venice edition, the English
   has the new construct `{any:מ״ג}`, whose hover is only “Mikra’ot Gedolot”. 13 doc-parts have it.
3. **The edition.** Exodus has its page (54-4), and the edition's index has no list of unfinished books. The
   site's index links to the edition, after MAM-with-doc.
4. **The upkeep.** The `mam-wikisource-refresh` skill has the text that Ben approved (54-1), under “Revise the
   doc-notes' English before the mega”, and it is deployed. `take` and `fill` now drop an entry that no
   doc-part uses any more.
5. **The data product.** `MAM-doc-notes-en/` (54-2 and 54-3) has a license file, a README that also serves
   people who only use the data, and `tables/`, with the terms and the sigla as JSON.
6. **The older renderings.** The last three renderings of doc-notes that stand outside the data were compared
   with it. They agree in substance, but for one point: the page on Genesis 43:28, of
   `py/near_aleppo/doc_genesis_ketiv.py`, still said that nobody had decoded לו. It now says that לו is a
   slip for ל1.

## What is left

### The first doc-part on Exodus 36:21

Nobody has explained its siglum ט, which it has twice. Question 1 of MAM-basics#424 asks Avi what it means.
Until Avi answers, the data marks the doc-part as untranslated, and the edition shows its Hebrew. Whoever
has the answer does this:

1. Put the siglum into `py/mam_intro/sigla.py`, with both hovers, and into
   [sigil-decoding.md](sigil-decoding.md), whose section “Sigla that are slips” ends by calling it
   unexplained.
2. Write the doc-part's English and put it into the data with `take`, as “How a book is worked” in
   `MAM-doc-notes-en/README.md` says. The English takes the place of the mark. If the siglum is a slip, the
   English has the right one in a `{{corrected|…}}`, as the slips of MAM-basics#416 did.
3. Run the checks that “For the executor”, below, gives, and read the diff of Exodus's page. Exodus is then
   off the list in `out/doc-notes-en-behind.json`.
4. Push, and give Ben the prompt for Codex that “Codex's review”, below, describes.
5. Record the end of the plan: `executed` and the date in its State line.

### What the doc-notes say about WLC

WLC 4.12, 4.14, 4.16 and 4.18 came on 2026-12-26 and are in `in/wlc412/`, `in/wlc414/`, `in/wlc416/` and
`in/wlc418/`. Until then MAM-basics had only 4.20 and 4.22, and 14 doc-parts could not be checked. A session then
looked up each of the 14 in all six versions, and each of the 41 doc-parts that cite 4.12, 4.14, 4.16 or 4.18. Two
doc-parts, at Genesis 48:19 and Ecclesiastes 2:1, are in both groups, so there were 53.

**Twelve doc-parts are wrong about WLC,** four of them in neither group. The English has each of them right, with
a hover that says what the Hebrew has (347-4):

| Doc-parts | The Hebrew says | WLC |
|---|---|---|
| Genesis 5:29, the first and the third | WLC has both accents since version 4.20. Before that it has the telisha gedolah alone | All six versions have both. Only tanach.us's copies of 4.12 to 4.18 have the telisha gedolah alone |
| Genesis 40:1; Numbers 15:38 and 32:20 | WLC has the gaʿya from version 4.12 | It has the gaʿya from 4.14. 4.12 has a merkha |
| Genesis 46:19 | WLC has the gaʿya from version 4.12 | It has the gaʿya from 4.14. 4.12 has neither gaʿya nor merkha |
| Exodus 20:3 | WLC has a note on the word | No version has one on it. Each has one on the second word after it |
| Leviticus 11:42; Numbers 27:5 | WLC did not note the large letter | All six versions have note 5, “Large letter(s)” |
| 2 Kings 17:13, the third | Up to version 4.16 the word has a telisha gedolah and then a geresh | In 4.12, 4.14 and 4.16 it has a geresh muqdam and then a telisha qetannah. What the doc-part says of 4.18 is right. The first doc-part had the word with the accents of 4.16 until Ben's bot corrected it (55-1), so the two may have been exchanged |
| Obadiah 1:18 | WLC's note on the word is not understood | No version has a note on it |
| Zephaniah 3:10 | WLC 4.14 has a note on the word | 4.12 and 4.14 have none. The note came with 4.16 |

**What became of them (63-6).** The twelve are in 11 verses. Ben decided on them together with the last three
slips of “What Phase 3 did”, above, at 2 Kings 17:24 and 20:11 and Daniel 3:24. That makes 14 verses:

- **His bot corrected seven** on Wikisource on 2026-12-27: Genesis 40:1 and 46:19, Numbers 15:38 and 32:20, 2 Kings
  20:11, Zephaniah 3:10 and Daniel 3:24. [ws_bot_edit_history.md](../py/ws/ws_bot_edit_history.md) has the runs.
- **Seven need Avi's judgment,** and are new items of two open issues. Items 15 to 17 of MAM-basics#425 are
  Genesis 5:29, Exodus 20:3, and Leviticus 11:42 with Numbers 27:5. Items 11 to 13 of MAM-basics#426 are 2 Kings
  17:13, 2 Kings 17:24 and Obadiah 1:18. Until Avi answers, the English of 2 Kings 17:24 says what the Hebrew says.

Item 15 of MAM-basics#425 also suggests words for the third doc-part of Genesis 5:29, in case Avi would rather
keep it than delete it. They follow a pattern that Ben gave on 2026-12-27: “WLC 4.xx has Y (although tanach.us
version Z has W, due to an error in its conversion of WLC 4.xx)”. Three facts show that error:

1. WLC writes a gershayim that stands before the first letter with a code of its own, 12. Its list of codes,
   `in/wlc420/supplmt.wts`, has had that code since 7 April 2009, and the file of WLC 4.12 is dated 1 October 2009.
2. All six versions have the code at two words, Genesis 5:29 and Zephaniah 2:15, and nowhere else.
3. tanach.us's copy of 4.18 has the telisha gedolah alone at both words. UXLC 1.0, which began from WLC 4.20, has
   both accents at both. tanach.us's copy of 4.10 had both at Genesis 5:29, and morphhb's first files, which are
   from before 4.12, have both at both words.

Of the five doc-parts that named version 4.12, four were wrong, and name 4.14 on Wikisource now. The fifth, at
Genesis 6:16, is right.

**Of the 14 doc-parts that could not be checked before, the other 12 are right:**

| Doc-parts | The six versions |
|---|---|
| Genesis 31:52 | Note 1 in 4.12 and 4.14 |
| Genesis 48:19 | Note 1 in 4.12 and 4.14. From 4.16 on, the gaʿya and no note |
| Exodus 14:5 | Note 3 in 4.12 alone |
| 2 Kings 17:30; Psalms 21:14 and 25:3; Daniel 11:12 | Note 3 in 4.12 and 4.14 |
| Psalms 18:7 | No ḥataf in any of them, so the doc-part means UXLC, as the English says |
| Zephaniah 3:17 | No note up to 4.18. Note U from 4.20 on |
| Song of Songs 5:2 | No note in 4.12 and 4.14. Note U from 4.16 on |
| Song of Songs 5:11 | Note 1 in 4.12 and 4.14. Note U from 4.16 on |
| Ecclesiastes 2:1 | Note 1 in 4.12 and 4.14. None from 4.16 on |

**The other 35 of the 41 are right:** Genesis 6:16, 14:17 and 48:19; Exodus 35:20; Leviticus 10:17 and 20:27;
Deuteronomy 31:25; 2 Kings 17:24 and 18:27; Obadiah 1:1 and 1:8; Micah 1:15 and 5:7; Haggai 1:10; Zechariah 1:4,
1:10 and 6:12; Psalms 21:2; Ecclesiastes 2:1 and 2:23; Daniel 2:29, 2:31, 2:37, 2:38, 3:18, 4:22 (two), 4:29 and
6:1; Ezra 3:11, 4:11, 4:12 (two) and 10:44; Nehemiah 5:7. Genesis 6:16 dates its change to 4.12, and tanach.us's
list of the changes from 4.10 to 4.12 has it (`in/mam-ws-intro/westminster-typing.mediawiki`).

**The versions that the English adds (63-3).** Nine doc-parts had “[in a version before 4.20]”. Seven now name the
last version that has the note: 4.12 at Exodus 14:5; 4.14 at Genesis 31:52, 2 Kings 17:30, Psalms 21:14 and 25:3 and
Daniel 11:12; and 4.18 at Exodus 4:18. The other two are Exodus 20:3 and Obadiah 1:18, where no version has a note.
Four more doc-parts are true only of older versions, and now say so: Genesis 48:19 and Song of Songs 5:2 and 5:11
have “[up to version 4.14]”, and Zephaniah 3:17 has “[up to version 4.18]”.

**One range gets its first version too.** The doc-part at Ecclesiastes 2:23 says that the word lacks its ḥolam dot
in WLC “up to version 4.18”. The six versions bear that out: 4.12 to 4.18 lack the dot, and 4.20 and 4.22 have it.
But 4.10 had the dot as well, by tanach.us's list of the changes from 4.10 to 4.12. So since 2026-12-27 the English
has “[from version 4.12] up to version 4.18”. The Hebrew needs no correction, since the version that it names is
right.

For a note that WLC has since dropped, the English gives only the last version with the note. tanach.us's lists do
not show whether 4.10 had the note too, since they leave out a change of a note alone: the list from 4.12 to 4.14
has all 67 places where the words of WLC's own files differ, and none of the 186 where only the notes differ. The
list from 4.10 to 4.12, as copied in `in/mam-ws-intro/westminster-typing.mediawiki`, also has nothing on Zephaniah
or Daniel.

morphhb's first files on GitHub do show it (commit `c299c30a` of openscriptures/morphhb, 2009-12-28). They were made
from a copy of WLC at tanach.us that is older than 4.12, and they have 4.10's word in all 442 rows of the list from
4.10 to 4.12. A session compared them with WLC 4.12 on 2026-12-28. Of the 30 entries whose range ends at a named
version, 18 are about whether WLC has a note, and for each of the 18 the two have the same notes. So what those
entries say was true before 4.12 too, and none of them needs a first version.

**Two doc-parts are about versions that MAM-basics does not have.** Numbers 30:2 says that WLC left out the silluq
“in the first versions”, and Esther 6:11 that WLC had a tevir “in earlier versions”. All six versions have the
silluq, and none has the tevir. Neither word is in the list of the changes from 4.10 to 4.12, so both doc-parts are
about versions before 4.10. Their English stays as it is.

Chapter 3 of MAM's introduction takes the doc-note at Exodus 14:5 as its example, and said that UXLC had already
remarked on the word. Of the six versions only 4.12 has a note there, and UXLC 1.0 and 2.6 have none. Ben's bot
corrected the sentence on 2026-12-28: it now names WLC, up to version 4.12.

### Stray apostrophes and wiki italics in MAM's Hebrew

Nothing is changed at these places yet. Each waits for Ben's answer to one of the decisions 96-1 to 96-3, which were open
on 2026-12-29. The questions are on a page that is private to him, https://claude.ai/artifact/DGRqKj6yKmyJNxm9GQFJPo.
Our English is right at each place:

| Place | The Hebrew has | What Ben is asked | Decision |
|---|---|---|---|
| The doc-note on Jeremiah 31:34 | A stray apostrophe after the last of the pointed words that it quotes: `'" (ל"ב כ"ה)`. MAM-with-doc and the near-Aleppo edition show it as a geresh | May his bot delete it? | 96-1 |
| Chapter 3 of the introduction, note 123 | A stray apostrophe: `"ואתחנן"'`. MAM-basics#410 has it already, as the last row of “Typing slips” | May his bot delete it? | 96-1 |
| The doc-note on Genesis 43:12 | Two apostrophes for one double mark: `ונמסר עליו ג''`. The wiki takes them for the start of italics. [angle-brackets-in-doc-notes.md](angle-brackets-in-doc-notes.md), “The marks at single letters in the list”, has the evidence | May his bot type them as one double quote, or else delete one of them? | 96-1 |
| The doc-notes on Song of Songs 2:7 and 5:2 | Yeivin's sigla in the wiki's italics, as in `''ל''`. MAM-with-doc and the near-Aleppo edition show the apostrophes, since nothing in their programs reads wiki italics | Should the two editions show italics, or plain letters? | 96-2 |
| The same two doc-notes | Three words that are not those of Yeivin's *The Aleppo Codex*: `וכן ל` at 2:7, where the book has `וכך ל` (p. 218), and `מקומות` and `שהניקוד` at 5:2, where the book has `דוגמות` and `הניקוד` (p. 65) | May a comment on MAM-basics#430 tell Avi, as its items 52 to 54? | 96-3 |

Once Ben has answered, a session carries the answers out:

1. **96-1.** If his bot corrects chapter 3, the row in MAM-basics#410 has to say so. The verses that the bot corrects join
   the table of “The next refresh from Hebrew Wikisource”, below. At Genesis 43:12, a double quote in the Hebrew means
   `{h:ג}` in the English, where it has `{h:ג'}` now. [geresh-typed-as-apostrophe.md](geresh-typed-as-apostrophe.md)
   names both verses, and needs a line on what was done.
2. **96-2.** The place for the change is `_html_for_doc_part` in `py/py_misc/mwd_utils.py`, before the geresh is put in.
   The data keep the apostrophes, since a doc-part finds its English by its Hebrew. Only a pair of double apostrophes is
   italics. The one at Genesis 43:12 has no partner, so it needs an exception until a refresh brings its correction. In
   Yeivin's book, the sigla are in a lighter type than the words beside them.
3. **96-3.** The comment goes on MAM-basics#430, whose last item was no. 51 on 2026-12-29.

### The next refresh from Hebrew Wikisource

The plan does not wait for this refresh. These doc-parts are known to have changed on Hebrew Wikisource since
the last refresh, so the next one will leave them behind. The upkeep step of the `mam-wikisource-refresh`
skill then revises their English:

| Verses | What changed |
|---|---|
| Deuteronomy 14:21, 2 Kings 17:13, Lamentations 4:16, 2 Chronicles 35:9 | Ben's bot corrected a slip in each, and two in the one doc-part of 2 Kings 17:13. Where the English has a hover for a slip, the hover goes |
| Genesis 40:1 and 46:19, Numbers 15:38 and 32:20, 2 Kings 20:11, Zephaniah 3:10, Daniel 3:24 | Ben's bot corrected a slip in each on 2026-12-27 (63-6), so their hovers go |
| Genesis 43:28, Exodus 8:21, Leviticus 27:28 | Avi corrected the slips of MAM-basics#416, so their hovers go. At Leviticus 27:28 there are two such doc-parts, and both also name more manuscripts now |
| Genesis 41:50, Exodus 20:3 and 21:35, Leviticus 16:21 | Avi edited them on 2026-12-25. The new Hebrew names the Heidenheim edition, the Letteris edition and `א-צילום`, which the shared tables have already |
| The 64 verses in the tables of `py/ws/ws_bot_edit_history.md`, under “2026-12-28 — Slips in the doc-notes on the Torah and the Prophets” | Ben's bot corrected 66 slips of the Hebrew. That leaves the English word for word at all but two of the verses. At Genesis 41:33 the hover on the slip goes, and at 1 Kings 3:20 the quoted `{h:מערבי}` becomes `{h:מערבאי}`. The `why` goes at Exodus 34:7, Numbers 10:36, Deuteronomy 4:42 and Joshua 1:7, where the sigla now have their commas and gershayim. At Numbers 33:9 a siglum changes too, by Avi's edit for #423 |
| Genesis 6:16 and 27:46, Leviticus 25:10, Deuteronomy 2:10, Joshua 21:22, 1 Samuel 14:49, 2 Samuel 7:22 | Avi corrected slips of MAM-basics#428 and #429 by hand on 2026-12-27, two of them at Joshua 21:22, and reworded some of these doc-parts. The `why` at Joshua 21:22 goes |
| Leviticus 25:7 and 26:28; Numbers 7:60, 10:8 and 21:4; Deuteronomy 1:33, 2:20, 4:40, 9:3 and 28:49; Zechariah 4:11; Ecclesiastes 5:7; Daniel 4:23, 4:24 and 7:27; Nehemiah 13:13; 1 Chronicles 10:2 | Avi edited them by 2026-12-28 for MAM-basics#423, mostly their lists of sources. At Deuteronomy 9:3 the Hebrew no longer names דותן twice, so the hover on “WLC” goes |
| Genesis 41:50, Exodus 21:35, Numbers 21:4 and Deuteronomy 2:10, which the rows above name too | The siglum א(ס) now stands inside the signs < and >, so the English says `{א(ס)} has …` there, and its `{{added\|{א(ס)}:}}` goes (90-5) |

The near-Aleppo page on Genesis 43:28 has its own copy of that doc-note, and the mega stops there until the
copy is brought up to date. That work is an item of
[waiting-on-wikisource-refresh.md](waiting-on-wikisource-refresh.md), the list that every refresh reads.

### Slips of the Hebrew that no issue has

The session that checked Codex's review of 2026-12-29 found the first four of these slips, and the session that wrote
[quotation-marks-in-doc-notes.md](quotation-marks-in-doc-notes.md) that day found the last four. Neither corrected any.
The English has the right sense at each, and needs no change:

| Doc-part, or place in the Introduction | The Hebrew has | It should have |
|---|---|---|
| Ezekiel 40:26 | `כמו כמו` | `כמו` |
| Zechariah 12:11, the third | `ועקבותיהם` | `ובעקבותיהם` |
| Psalms 118:25, the second | `הילסהיימר` | `הילדסהיימר`, the name Hildesheimer |
| Daniel 3:25, the second | `מסורת=ל,ד` | `מסורת-ל,ד` |
| Numbers 26:23, the first | `בן נפלתי` | `בן נפתלי`, the name Ben Naphtali |
| Numbers 8:18, the second | `עמ’ 46` | `עמ' 46`, with a straight apostrophe |
| Chapter 3, the footnote that cites page 67 of Breuer | `עמ’ 67` | `עמ' 67`, with a straight apostrophe |
| Chapter 3, before the name of Israel Yeivin | `פרופ’` | `פרופ'`, with a straight apostrophe |

Where these eight should go is Ben's decision 92-3, which was open on 2026-12-29: into #433, into an issue of their
own, to his bot with no issue, or nowhere but this list. The question is on a page that is private to Ben,
https://claude.ai/artifact/VNb97PnJZxL1ZzuNE2NrU2.

Two more doc-parts may have a slip, but someone has to look at the source first:

1. **Genesis 49:30, the second.** The phrase that it quotes from the printed tradition has a merkha on the word אשר,
   though the doc-part says that the word is joined by maqaf. The merkha may be left over from MAM's own word. An edition
   such as Koren would show it.
2. **Ezekiel 40:24, the second.** The word that it quotes from the Aleppo Codex has the letters of the qere, `ואילמיו`,
   where the ketiv is `ואילמו`. The doc-part on 40:26 quotes the like word with the letters of its ketiv, `ואלמו`. The
   page of the codex would show it.

The fourth doc-part on Song of Songs 5:2 has no such slip. It quotes Yeivin on a dot in the letter ו that stresses the
letter's vocalic pronunciation, `מבטאה התנועי`, where the sense seems to need the consonantal one, `העיצורי`. But those
are the words of Yeivin's *The Aleppo Codex*, p. 66.

## How a batch is worked

This is how the introduction's chapters were worked, with the check against the Accordance English
added.

1. **Runs.** A session divides its books into runs of about 2,500 words.
2. **Draft.** One sub-agent drafts a run from its sheet, the decisions file, the README and the
   shared tables. It keeps the session's model, since this is judgment. It writes a pointed
   quotation as a slot, which a script fills from the Hebrew. A model that types a pointed word
   itself puts the marks in another order, and check 2 then fails, as it did in this plan's trial.
3. **Proofread.** A second sub-agent, which has not seen the first one's account, compares the
   English with the Hebrew, doc-part by doc-part, and lists what is missing, added or wrong.
4. **Compare with the Accordance English.** A script pairs each new draft with the older English at
   its verse, by the likeness of their Hebrew. A third sub-agent lists where the two disagree in
   substance, and the Hebrew decides. The script, the pairs and the list stay in `.novc/`. Nothing
   of the older English goes into a tracked file, a commit message, an issue or a page. The source
   is the archived private repository `bdenckla/MAM-for-Acc`, read with `gh`.
5. **Integrate.** Only the session itself changes tracked files. It settles the wording that recurs,
   runs `check` and regenerates the edition.
6. **Finish.** When a book has all its English, run `finish`, regenerate, read the page's diff, and
   push.

The Aleppo Codex and the other manuscripts are not consulted. The English says what a doc-note says,
and claims nothing of its own about a manuscript.

## Codex's review

Ben passes the English to Codex himself, as he did for the introduction. After a push that changes the
English in substance, the session's final message gives him a prompt that he can paste. No session waits for
the review. The prompt says:

- what to do: compare each entry's English with the Hebrew beside it, and report findings without changing
  anything;
- the commit to review;
- which entries are new to Codex, worked out against the commits that it has reviewed, and how many there
  are, so that Codex can check its own list;
- the verses of the entries that need the most care, where there are such entries, since the commits do not
  mark them.

Until 2026-12-25 a session gave Ben only a line that began `Ready for Codex review:`. The last such lines said
what was new but not what to do, and they offered all of Exodus, most of which Codex had read already.

Findings go to the session that has the batch, or to a fresh one, and a finding about a recurring pattern is
applied everywhere with `fill`.

Codex has reviewed the English eight times: three times on 2026-12-24, twice on 2026-12-26, twice on 2026-12-27 and
once on 2026-12-29:

| What Codex reviewed | At commit |
|---|---|
| All 39 books, but for the 13 doc-parts that had no English then | `71edb5cb` |
| Genesis, Leviticus, 2 Samuel, 2 Kings, Ecclesiastes, Daniel, Ezra and 2 Chronicles | `2af83608` |
| Numbers 20:19; Deuteronomy 1:3, 6:3, 9:3, 12:31, 14:24 and 31:7; Ezekiel 10:11; Nahum 1:3; Song of Songs 2:7, 4:3 and 8:2; 1 Chronicles 17:20 | `2af83608` |
| All that was new on 2026-12-26: 199 entries in 35 books, and seven hovers. Also the 44 rows of the README's “Settled in Phase 4”, each in all of the English | `8fa68533` |
| The 459 entries, in all 24 files, that decisions 63-1 to 63-3 changed at `43d9ccd6`, with their 22 version brackets and three hovers | `80107e3d` |
| The 24 entries that changed after `80107e3d`. Also the 45 doc-parts that “What the doc-notes say about WLC”, above, calls right, ten of them among the 24 | `e697be46` |
| The two entries that changed after `e697be46`. Also all 30 entries whose range ends at a named version of WLC, those two among them | `4150bb73` |
| The 5,888 entries, in all 24 files, that decisions 83-2 and 83-4 changed at `b8950ee6` | `c3fbed30` |

Of the 199 entries, 191 are the ones that `6cce8204` changed. The other eight are at Exodus 6:6, 8:21, 36:2
and 38:12, Deuteronomy 9:3, Ecclesiastes 2:1 and 4:8, and 2 Chronicles 35:9. The one finding was at Daniel
3:18, which has “in agreement with” for `בהתאם ל`, where the README has “in keeping with”. That English stays,
because the doc-note quotes WLC's note q, whose English is “In doing this we agree with L against BHS”
(`in/mam-ws-intro/westminster-typing.mediawiki`). The README's row now says so.

Of the 459 entries, the one finding was at Ezra 3:5, and the English there has been corrected. The doc-part says
that the transcription ran two words together in earlier versions, and that a note there now points this out. WLC
has no such note in any version from 4.12 to 4.22, and UXLC has had one since its release of 2024-04-01, so the
English now says “UXLC”. Codex would have kept “WLC” for the earlier versions, but the newest WLC has the two
words run together as well. No other doc-part has this fault: all 462 were looked up in WLC 4.12, 4.14, 4.16,
4.18, 4.20 and 4.22, and in UXLC 1.0 and 2.6.

Codex reported these too, and none of them needs a change to the English:

- **Deuteronomy 28:11** has “WLC’s note of a change” with no version in brackets. That note is most likely the
  word's row in tanach.us's list of the changes from 4.12 to 4.14 (`in/mam-ws-intro/westminster-typing.mediawiki`),
  since no version from 4.14 on has a note on the word.
- **Deuteronomy 31:25** has a doc-part that is true of WLC only up to version 4.14. The next doc-part says that
  version 4.16 has the correction.
- **Ecclesiastes 6:2, Esther 6:11 and Daniel 4:16** have slips in the Hebrew. MAM-basics#430 already had them, as
  its items 23, 27 and 34.

Of the 24 entries and the 45 doc-parts, the one finding was at Genesis 5:29, and the English there has been
corrected. The third doc-part had “tanach.us’s copy of WLC, up to version 4.18”. But tanach.us's copy of 4.10 has
both accents, so the English now has “tanach.us’s copies of WLC versions 4.12 to 4.18”.

A session then looked for the same fault in all 474 entries about WLC or UXLC: a range that names only its last
version, though an older version has something else. The session compared each entry's word with the six versions of
WLC and with tanach.us's three lists of changes, which run from 4.10 to 4.16. One more entry had the fault, at
Ecclesiastes 2:23. That entry has been corrected too, as “What the doc-notes say about WLC”, above, says.

Of the 30 entries whose range ends at a named version, Codex found none to change. A session checked all 30 again on
2026-12-28, and agrees. Codex named two things that its evidence did not show. Both are known now, and neither calls
for a change to the English or to item 15 of MAM-basics#425:

1. **Whether 4.10 had the notes that some of those entries are about.** What the entries say of the notes was true
   before 4.12 too, as “What the doc-notes say about WLC”, above, says.
2. **What tanach.us's copies of 4.14 and 4.16 have at Genesis 5:29.** They have the telisha gedolah alone, as its
   copy of 4.12 does. tanach.us's lists count the accents that changed in each book, and have a row for each. Genesis
   has 7 from 4.12 to 4.14 and 3 from 4.14 to 4.16, and none of the ten is at 5:29. morphhb's files also have the
   telisha gedolah alone there after their updates to 4.14 and 4.16.

Of the 5,888 entries, Codex found none to change. A session checked that review the same day, and corrected 17 of the
entries. Codex had the right entries, each with all of its Hebrew and with its English before and after. It was also
right about the 19 entries that it looked at once more, because a siglum, a term or a quotation had changed along with
the equals sign. But a session had chosen the new words one by one at 759 places, and Codex could not tell which they
were, since the commits do not mark them. Codex had also told its readers that minor polish alone was no finding.

The checking session found the 759 places in the log of the change. They are in 633 entries, and it compared each of
those with its Hebrew. It also looked at all 1,008 places in the English that say of a mark that it is on, in or under a
letter. It corrected these 17 entries:

1. **Eight had a fault that came with the words for the notation:** Numbers 7:60; Deuteronomy 31:21, 32:6 (two) and
   32:13; Daniel 7:4; Nehemiah 7:67; 2 Chronicles 25:17. At Numbers 7:60, for example, “as in” stood before a word that
   the doc-note rejects.
2. **Nine had an older fault:** 1 Samuel 23:17; Haggai 1:1; Psalms 86:7 and 139:7; Song of Songs 6:12; Ruth 4:4;
   Esther 9:4; Ezra 4:3 and 4:4. Five of them had a mark “on” a letter that it stands under.

## Size and cost

| Phase | Sessions | Share of one week's allowance |
|---|---|---|
| 1. Tools and Ruth | 1 | 2% to 3% |
| 2. Recurring phrases | the same one | under 1% |
| 3. Five batches | 5 at once | 5% to 9% |
| 4. The whole | 1 | 1% |
| All | | about 10%, and between 8% and 14% |

**What this rests on.** On 2026-12-22 Claude translated MAM's introduction, about 91,000 Hebrew
words, with its generator, its pages and its proofreading. The use recorded in those sessions'
transcripts, set against the weekly gauge of the same day, comes to about 12% of a week's allowance.
The doc-notes have about 44,000 words to translate once each pattern is counted once, so 6% at the
introduction's rate. The estimate is higher because the doc-notes also need the comparison with the
Accordance English, tools of their own, and more care for each word: a doc-part is short and dense
with sigla. Codex's review draws on Codex's own allowance and is not counted.

**Time.** The introduction's chapters were worked at once and took an afternoon and part of an
evening. The five batches should take about as long.

## For the executor

**Repositories.** The work is in MAM-basics alone. It reads the private MAM-for-Acc with `gh`. The
commander, the session that coordinates Claude's clones, places each session and names its clone.
Each session has a full clone, commits on `main` and pushes it normally. It integrates its own work.

**Before the first edit:**

1. For Phase 1, Ben's approval is recorded above. For a later phase, this plan records his word on
   Ruth.
2. `b87b303b` is an ancestor of `HEAD`, the clone is clean and level with `origin/main`, and its
   `.venv` exists.
3. Read `AGENTS.md`, all of `english-translation-decisions.md`, `in/mam-intro-edition/README.md`,
   the docstrings of `py/mb_misc/doc_note_english.py`, `py/mam_intro/terms.py` and
   `py/mam_intro/sigla.py`, and `sigil-decoding.md`.
4. Load the `hebrew-prose` skill with its `references/mam-basics.md`. For this translation, Ben's
   "word" for תיבה stands in place of the skill's rule to name the unit.

**Checks.** Under [review-trial.md](review-trial.md), focused checks by day and the broad ones at
night. From the clone's root:

```powershell
./.venv/Scripts/python.exe py/main_doc_notes_en.py check
```

```powershell
./.venv/Scripts/python.exe py/main_mam_with_engdoc.py
```

```powershell
./.venv/Scripts/python.exe py/main_test.py -q -k "doc_notes_en or transliterations or prose or mark_order or h_dot_below or tracked_filenames or product_scopes or mega_coverage or entry_point or site_links or site_index or mam_intro_edition"
```

Four more of the site's pages take the English of some doc-notes from the data, as
[english-translation-decisions.md](english-translation-decisions.md), “The English of single doc-notes”, says. A
change to one of those doc-notes also needs its page's generator. For the page on דחי with a stress helper that is
`py/main_foi_features_of_interest.py --foi args-foi-dexi-stress-meteg`. For the other three it is `py/main_accgram.py`
with `generate-html-telg-doc-notes`, `generate-html-ps17v14-mam-doc-notes` or `generate-html-almost-errors`. Last of
all, `py/main_geresh_words.py` lists the words that have a geresh on the pages of the introduction and the doc-notes.

A change to `render_book` or to the shared tables also needs `py/main_mam_with_doc.py`, the
introduction's `py/main_authored.py gen-mam-intro` and the near-Aleppo edition run, with no change
in their output that is not explained. Then Black on changed Python and `git diff --check`. The last
commit of a push says what was skipped and why.

**Expected to stay unchanged:** `gh-pages/MAM-with-doc/`, apart from that page on דחי, `MAM-parsed/`, every other
product, and the introduction's pages, except where a new siglum gets its hover there.

**Commits** are small: tables, tools, each book's data with its page, and this plan's record. A
message quotes Ben's words where they govern the change.

**Outward acts:** pushes to MAM-basics' `main`, and the issues for Avi described above. The site
shows a push only after a Pages dispatch, which waits for Ben's word. The plan needs no request to
Wikisource and no change to MAM-basics#256.

## Not in this plan

- The doc-notes in the Kindle and paper editions, which
  [PLAN-kindle-and-paper-editions.md](PLAN-kindle-and-paper-editions.md) covers.
- Hebrew hovers for the sigla in MAM-with-doc itself. The shared table will have their text, so
  adding them later is a small step.
- The pages that report what a doc-note says in their own prose.
