# MAM's two sorts of quotation marks

State: live

Written by Claude (Opus 5.6) on 2026-12-29. That day Ben asked about “the use of double quotes vs angle brackets
in MAM Intro and doc-notes”: whether it is random or follows a pattern, whether he has an old issue about it,
and where the curly quotes in the English come from. This record keeps the findings and their sources. Its
counts are of MAM's Hebrew at MAM-basics commit `d2b59cdd9`, which has the copy of Wikisource of 2026-12-21. The
corrections that Ben's bot made on Wikisource from then to 2026-12-28 changed none of the pairs that break the
pattern.

Two pages, private to Ben, show the doc-parts whole, in Hebrew and in English: the results,
https://claude.ai/artifact/KEZX1pXsJuL6NkmYxGsA5g, and the decisions,
https://claude.ai/artifact/VNb97PnJZxL1ZzuNE2NrU2. What the angle brackets enclose, with the verses, is in
[angle-brackets-in-doc-notes.md](angle-brackets-in-doc-notes.md).

## In brief

1. **The use is not random.** In the doc-notes, angle brackets enclose what a source has, and double quotes
   enclose what MAM itself names. Of the 993 pairs, 76 break this pattern. It is inferred from the counts: no
   place was found where MAM explains its marks.
2. **Double quotes are the majority.** The doc-notes have 596 pairs of them and 397 pairs of angle brackets. The
   Introduction has 1,926 and 44.
3. **In the English doc-notes the use looks random,** because the English leaves out most of the double quotes
   around a word that MAM names.
4. **The curly quotes are the English edition's own.** MAM has typed, straight double quotes, apart from twelve
   curly ones that look like accidents.
5. **What to do about the two marks is not decided.** It is question 92-1 on the decision page, and it was open
   on 2026-12-29.

## What each mark encloses

| What the marks enclose | Pairs of double quotes | Pairs of angle brackets |
|---|---:|---:|
| **What MAM itself names** | **478** | **0** |
| A word or words of the Bible, without points | 249 | 0 |
| A word or words of the Bible, with points | 96 | 0 |
| The title of a book, an article or a list | 79 | 0 |
| A term, or the name of a sign | 43 | 0 |
| The name of a weekly Torah portion | 8 | 0 |
| A sign or a letter by itself | 3 | 0 |
| **What a source has** | **71** | **377** |
| A pointed word or words | 34 | 202 |
| A Masoretic note, or another note in a manuscript | 18 | 42 |
| A qere or a spelling, in letters only | 15 | 6 |
| A question or an answer from *Meʾorot Natan* | 2 | 124 |
| Kimchi's testimony on the Aleppo Codex | 2 | 3 |
| **What a scholar or a book says** | **47** | **20** |
| Words of *Minḥat Shai* | 13 | 11 |
| Words of another scholar, book or edition | 34 | 9 |
| **All** | **596** | **397** |

The double quotes were sorted by hand, each from its whole doc-part, by what they enclose. 26 of their pairs
stand inside angle brackets. The sort of the angle brackets is the one behind
[angle-brackets-in-doc-notes.md](angle-brackets-in-doc-notes.md). The session that made that one also checked
the total of the double quotes against `MAM-doc-notes-en/`, and went through 208 of the pairs again. All of the
sorting is Claude's judgment, and some pairs could be sorted either way.

The counts leave out ten pairs of true guillemets, ‹ and ›. They all enclose what a source has.

## Where the pattern is strong, and where it is weak

1. **Right after an equals sign it is nearly a rule:** 189 pairs are angle brackets and 13 are double quotes.
   Two older copies of MAM's Google Sheet, in the private repository `trope`, have 117 and
   7 (`in/mam-go-2021-12-07/`), and 143 and 8 (`in/mam-go-2023-04-06/`). The share of exceptions has hardly
   changed, so a change of habit does not explain them.
2. **It mostly holds where a doc-part has both marks side by side:** in 65 of those 70 doc-parts, every pair
   follows the pattern. The second doc-part of Genesis 3:3 is an example.
3. **It is weak where a sentence quotes a source without an equals sign:** apart from *Meʾorot Natan*, 73 of
   those pairs are angle brackets and 56 are double quotes.
4. **The words of *Minḥat Shai* are divided about evenly:** 11 pairs of angle brackets and 13 of double quotes.

## The pairs that break the pattern

To find them, the pattern was taken as a rule:

1. Angle brackets enclose what a source has, and anything else that stands right after an equals sign.
2. Double quotes enclose what MAM itself names, and what a scholar or a book says.
3. A quotation that has another one inside it has angle brackets, and the inner one has double quotes.

By this rule, 68 pairs would change from double quotes to angle brackets, and 8 the other way. They are in 58
doc-parts, in 53 verses of 21 books. Ruth 3:12 is one of them, and it led Ben to ask. A page had shown him its
doc-note beside the one on 2 Kings 5:18. Both quote a Masoretic note of the Aleppo Codex right after an equals
sign, in double quotes at Ruth 3:12 and in angle brackets at 2 Kings 5:18.

Double quotes right after an equals sign:

- **A pointed word or words, 6:** Genesis 14:2, 30:16; Numbers 15:14 (2 pairs); 2 Kings 6:25; Joel 2:25
- **A Masoretic note, or another note in a manuscript, 5:** 2 Samuel 8:3; Ruth 3:12; Daniel 3:25 (2 pairs), 5:10
- **A qere or a spelling, in letters only, 1:** 2 Samuel 8:3
- **A question or an answer from *Meʾorot Natan*, 1:** Exodus 12:15

Double quotes inside a sentence, around what a source has:

- **A pointed word or words, 28:** Genesis 2:10, 14:2; Deuteronomy 12:31, 28:68; 1 Samuel 24:10; 2 Samuel 8:18;
  2 Kings 19:25; Isaiah 26:20, 55:5 (2 pairs); Ezekiel 27:15, 27:27, 27:32, 27:34, 28:9, 28:18, 28:19; Psalms
  73:1; Ruth 2:13; Ecclesiastes 9:11 (2 pairs); Esther 9:9, 9:31; Daniel 5:10 (3 pairs); Ezra 4:11; Nehemiah
  7:67
- **A Masoretic note, or another note in a manuscript, 12:** Exodus 7:13, 16:13, 17:16 (2 pairs); Leviticus
  11:42, 14:19; Zechariah 9:15; Ruth 3:5, 3:17; Daniel 3:25, 5:10; Nehemiah 9:37
- **A qere or a spelling, in letters only, 14:** Deuteronomy 20:1; 2 Samuel 21:12 (4 pairs); Lamentations 4:3;
  Esther 8:11 (6 pairs); Daniel 5:10; Ezra 4:11
- **A question or an answer from *Meʾorot Natan*, 1:** Exodus 8:7

Angle brackets inside a sentence, around what a scholar or a book says:

- **Words of *Minḥat Shai*, 4:** 2 Samuel 7:22; Nahum 1:3; Psalms 27:13, 80:11
- **Words of another scholar, book or edition, 4:** Leviticus 10:6; Numbers 1:17; Psalms 72:20, 80:11

The rule keeps the marks of 15 more pairs that may seem to break the pattern:

- **Inside another quotation, 3:** Leviticus 25:10 (2 pairs); Esther 9:9
- **Right after an equals sign, 6:** Genesis 21:15; Deuteronomy 18:13; 2 Kings 4:3; Job 19:2; Daniel 7:9;
  1 Chronicles 27:12
- **With another quotation inside, 3:** Micah 2:12; Haggai 1:1; Esther 9:9
- **An edition's own note on the word, 3:** Isaiah 30:5 (2 pairs); Esther 9:9

## What one mark everywhere would change

| The mark | Pairs in the doc-notes | Verses | Pairs in the Introduction |
|---|---:|---:|---:|
| Angle brackets everywhere | 596 | 364 | up to 1,926 |
| Double quotes everywhere | 397, and the ten pairs of true guillemets | 311 | 44 |

With double quotes everywhere, 58 of the 397 pairs would have a double quote or gershayim inside them, so it
would be hard to see where they end.

## The English edition

Where MAM names a word of the Bible in double quotes, the English mostly has “the word”, or nothing. Of 318 such
places that were compared, 30 have quotation marks in the English. But the English keeps the marks around 52 of
66 double-quoted quotations from a source. So a Masoretic note in curly quotes stands beside one in angle
brackets, and little is left to show what the double quotes are usually for.

The curly quotes come from a rule in `MAM-doc-notes-en/README.md`, “Use curly quotes and apostrophes”. A Claude
session wrote it with the first entries, on 2026-12-23 (commit `b6c83f760`). No decision of Ben's behind it was
found.

## The Introduction

The Introduction is running prose, and its double quotes do every job. All 44 pairs of angle brackets there
enclose what a source has, and 33 of them stand right after an equals sign. Only in its lists of what sources
have does the pattern give a clear answer about the double quotes. Four pairs stand in such lists: two for
Psalms 17:14, in chapter 2, and one each for Isaiah 17:9 and 27:5, in chapter 5. The other double quotes there
were not sorted.

## Slips in these marks

These were found on the way:

1. At Isaiah 44:8, a quotation in double quotes has no closing mark.
2. Twelve double quotes in the doc-notes are curly. Two are the pair around על at Numbers 31:16. The other ten
   stand for gershayim in abbreviations, at Leviticus 24:10 and 27:33, Numbers 27:5, Deuteronomy 10:1 and
   16:3 (two) and 1 Chronicles 5:41, 8:6 and 17:20 (two).
3. Two places in the Introduction have one double quote too many: in chapter 2, after טעם המרכא בתיבה, and in
   the index to the Leningrad Codex, after בנות ציון.

## Earlier issues, and Ben's words

- trope#182, “angle brackets used inconsistently in doc-notes”, of 2022-05-26, was open on 2026-12-29. So was
  trope#212, “standardize quotation and abbreviation marks”, of 2023-03-14. Both are Ben's, in a private
  repository. Whether to close them is question 92-2 on the decision page.
- trope#487, “Standardize use of <> in נוסח templates”, of 2026-02-27, was closed as not planned in March 2026.
  It is about pointed words after an equals sign that have no marks at all.
- #432, of 2026-12-29, asks whether to replace typed characters, such as < for ‹, with the real ones now and
  then.
- In MAM's change log, on 2021-11-25, Ben gave the reason why he had put a typed double quote in place of a
  curly one at Proverbs 8:34: “Even though ASCII dbl. quot. is ugly, it is easy to enter and is our standard.”
  (`in/mam-go-changes-tab/changes.csv`).

## What is not known

- Whether Avi Kadish, MAM's editor, meant the pattern.
- Who typed which mark. The page histories on Wikisource may show it, but its robots.txt does not let programs
  open them, so they were not consulted.

## The places of the double quotes

- **A word or words of the Bible, without points, 249:** Genesis 1:3 (2 pairs), 2:6 (2 pairs), 2:7, 2:8, 3:3 (2
  pairs), 3:17 (2 pairs), 5:3, 5:9, 5:10, 5:12, 5:15, 5:16, 5:26, 7:10, 7:12, 8:6, 8:13, 8:21 (2 pairs), 9:24 (2
  pairs), 9:29, 10:19, 10:30, 11:1, 11:2, 11:13, 18:15 (2 pairs), 19:28 (2 pairs), 20:16, 23:12 (2 pairs),
  24:21, 26:8, 26:16 (2 pairs), 30:40 (2 pairs), 31:43 (2 pairs), 34:7 (2 pairs), 38:16 (2 pairs), 39:17 (2
  pairs), 41:19 (2 pairs), 44:19, 49:30 (4 pairs); Exodus 1:19, 3:15, 9:23 (2 pairs), 10:13, 17:14, 20:2 (3
  pairs), 20:3 (4 pairs), 20:12 (2 pairs), 28:41 (2 pairs), 36:4 (4 pairs), 37:3; Leviticus 7:3 (3 pairs),
  11:32, 15:26, 16:21 (3 pairs), 17:5 (2 pairs), 17:11 (2 pairs), 26:44 (2 pairs), 27:26 (2 pairs), 27:28 (2
  pairs); Numbers 1:10 (2 pairs), 1:28, 7:3, 9:10 (3 pairs), 9:21 (2 pairs), 10:35 (4 pairs), 10:36 (3 pairs),
  12:15, 13:31, 14:25, 18:9, 22:36 (2 pairs), 25:18 (4 pairs), 31:16 (2 pairs), 31:32, 35:28; Deuteronomy
  1:29 (6 pairs), 1:42 (4 pairs), 2:9, 4:3, 5:6 (5 pairs), 5:7 (4 pairs), 6:10 (2 pairs), 7:5 (2 pairs), 9:25,
  11:7 (2 pairs), 11:16 (2 pairs), 12:20 (2 pairs), 14:21, 16:2, 16:15, 16:16 (4 pairs), 19:6 (3 pairs), 20:6 (2
  pairs), 20:20 (2 pairs), 25:19 (2 pairs), 26:8, 27:8, 27:9 (2 pairs), 29:22 (2 pairs), 33:8; Joshua 11:12;
  Judges 7:17 (2 pairs); 1 Samuel 6:16, 18:19, 23:11; 2 Samuel 8:3, 21:12 (5 pairs); 1 Kings 20:29 (3 pairs);
  2 Kings 5:18, 15:15; Isaiah 11:2, 26:20, 56:10 (3 pairs); Haggai 1:1 (2 pairs); Psalms 35:10, 39:6, 88:3 (2
  pairs), 107:18; Proverbs 1:21 (4 pairs), 19:7, 28:3 (2 pairs); Job 17:3 (3 pairs), 18:15, 23:5; Song of Songs
  6:12 (2 pairs), 8:4, 8:10; Lamentations 5:5; Esther 4:11 (2 pairs), 5:14 (2 pairs), 7:4, 9:9; Daniel 1:5,
  3:25, 7:4; Ezra 2:43 (2 pairs), 8:36 (2 pairs); Nehemiah 7:46, 11:30 (2 pairs); 1 Chronicles 18:4;
  2 Chronicles 25:17 (2 pairs)
- **A word or words of the Bible, with points, 96:** Genesis 1:3, 19:2, 23:9, 24:21, 27:25, 27:26, 28:9, 28:10,
  30:41, 43:26; Exodus 7:27, 17:16, 34:6; Leviticus 7:21 (3 pairs), 14:19, 23:8, 23:14, 25:20; Numbers 1:10 (2
  pairs), 5:18, 5:19 (2 pairs), 18:2, 18:24, 19 (before verse 1), 22:6, 22:11, 27:5, 32:42 (2 pairs);
  Deuteronomy 16:2 (2 pairs), 28:13, 29:28, 31:21; 2 Samuel 8:3, 16:23, 18:20, 22:6 (2 pairs); 2 Kings 14:21;
  Isaiah 36:12, 44:8 (2 pairs); Jeremiah 5:6, 29:9 (2 pairs), 31:34; Amos 8:13; Micah 2:12 (2 pairs); Zephaniah
  3:20; Psalms 2:4, 5:5, 7:18, 15:1, 15:2, 15:3, 18:1, 24:1, 31:20, 46:8, 49:15 (2 pairs), 53:2 (2 pairs),
  55:20, 89:11, 118:25 (3 pairs), 132:11 (2 pairs), 141:4 (2 pairs), 147:8; Proverbs 11:12, 28:17; Job 19:2,
  33:21, 40:29, 41:26; Song of Songs 2:7, 7:3; Esther 6:11; Daniel 7:18 (2 pairs); Nehemiah 7:46, 7:67 (4
  pairs); 2 Chronicles 28:18
- **The title of a book, an article or a list, 79:** Genesis 18:9, 19:13, 25:31, 31:43, 32:26, 36:18, 38:18,
  41:45, 49:18; Exodus 1:21, 8:7, 8:21, 13:5, 13:11, 15:26, 17:16 (2 pairs), 30:10; Leviticus 1:5, 3:17, 23:3,
  23:14, 23:31, 25:10, 25:28, 27:28; Numbers 3:27, 4:32, 5:21, 10:8, 14:25, 14:38, 15:14, 15:40, 17:21, 18:2,
  25:2, 26:31; Deuteronomy 1:29, 1:33, 7:8, 7:13, 8:3, 11:14, 11:24, 11:25, 12:17, 12:20, 12:30, 12:31, 14:23,
  16:2, 18:4, 20:18, 23:2, 25:19; 2 Samuel 7:22; 2 Kings 16:6; Isaiah 42:5; Zechariah 7:2; Psalms 18:2, 73:1,
  81:8, 132:11, 139:1; Job 5:27; Song of Songs 2:7; Ecclesiastes 4:16, 9:11 (2 pairs); Esther 2:10 (2 pairs),
  8:11, 9:9; Daniel 6:6, 6:8, 7:19, 7:21; 1 Chronicles 10:2
- **A term, or the name of a sign, 43:** Exodus 13:14, 17:16; Numbers 23:13; Deuteronomy 25:19 (2 pairs),
  31 (before verse 1), 33:8; 2 Samuel 5:2 (2 pairs), 21:12; 2 Kings 5:18, 18:27; Isaiah 18:4, 26:20; Jeremiah
  31:37, 33:26 (2 pairs); Ezekiel 43:15; Psalms 11:1 (2 pairs), 27:14, 32:10, 50:23, 52:9, 56:5, 64:8, 68:21,
  70:6 (2 pairs), 71:18 (2 pairs), 84:3, 85:9, 104:1, 130:7, 137:7, 142:6, 144:7; Proverbs 5:19 (2 pairs), 8:34,
  30:9; Job 9:22
- **The name of a weekly Torah portion, 8:** Exodus 36:2; Leviticus 4:2, 20:2; Numbers 18:24; Deuteronomy
  20 (before verse 1), 31 (before verse 1) (3 pairs)
- **A sign or a letter by itself, 3:** Numbers 10:35 (2 pairs); Esther 2:10
- **A pointed word or words, 34:** Genesis 2:10, 14:2 (2 pairs), 30:16; Numbers 15:14 (2 pairs); Deuteronomy
  12:31, 28:68; 1 Samuel 24:10; 2 Samuel 8:18; 2 Kings 6:25, 19:25; Isaiah 26:20, 55:5 (2 pairs); Ezekiel 27:15,
  27:27, 27:32, 27:34, 28:9, 28:18, 28:19; Joel 2:25; Psalms 73:1; Ruth 2:13; Ecclesiastes 9:11 (2 pairs);
  Esther 9:9, 9:31; Daniel 5:10 (3 pairs); Ezra 4:11; Nehemiah 7:67
- **A Masoretic note, or another note in a manuscript, 18:** Exodus 7:13, 16:13, 17:16 (2 pairs); Leviticus
  11:42, 14:19; 2 Samuel 8:3; Zechariah 9:15; Ruth 3:5, 3:12, 3:17; Esther 9:9; Daniel 3:25 (3 pairs), 5:10 (2
  pairs); Nehemiah 9:37
- **A qere or a spelling, in letters only, 15:** Deuteronomy 20:1; 2 Samuel 8:3, 21:12 (4 pairs); Lamentations
  4:3; Esther 8:11 (6 pairs); Daniel 5:10; Ezra 4:11
- **A question or an answer from *Meʾorot Natan*, 2:** Exodus 8:7, 12:15
- **Kimchi's testimony on the Aleppo Codex, 2:** Leviticus 25:10 (2 pairs)
- **Words of *Minḥat Shai*, 13:** Exodus 15:10; 2 Kings 6:25 (2 pairs); Jeremiah 11:10, 49:8; Ezekiel 19:9;
  Micah 6:2; Zechariah 12:11; Psalms 18:2, 27:13, 81:8; Daniel 7:9; Nehemiah 7:67
- **Words of another scholar, book or edition, 34:** Genesis 32:18, 41:45; Exodus 17:16; Leviticus 25:10;
  Numbers 11:8, 13:30; Deuteronomy 16:2, 25:19 (2 pairs); 2 Samuel 7:22, 15:12; Isaiah 42:5, 45:1; Jeremiah
  46:23; Micah 2:10, 2:12; Malachi 2:7; Psalms 17:14, 49:15, 53:2, 92:8, 132:11; Job 6:10, 34:33, 41:26; Song of
  Songs 2:7 (4 pairs); Daniel 3:5, 3:18; Nehemiah 7:67 (2 pairs); 2 Chronicles 35:9
