# When an ASCII apostrophe in MAM stands for a geresh

State: live

Written by Claude (Opus 5.6) on 2026-12-29. That day Ben asked for a session “investigating whether we can tell, with
low change of false positives, when ASCII single quote (apostrophe) is being used as a shorthand for Hebrew
punctuation geresh”. This record keeps the findings. Its counts are of MAM's doc-notes, of its Introduction, and of
our English of both, at MAM-basics commit `c3fbed30e`.

Two pages, private to Ben, have the findings with examples, https://claude.ai/artifact/TWQo3stXV7JRp1YjCQxmg9, and the
decisions that followed, https://claude.ai/artifact/QDsSee2AR4nX46hW3DtPhx. What Ben decided is in
[english-translation-decisions.md](english-translation-decisions.md), “Abbreviations have true gershayim and a true
geresh”.

## In brief

1. **A program can tell.** One rule finds all 1,133 apostrophes that stand for a geresh, with one false positive.
   `py/mam_intro/geresh.py` has it.
2. **The rule pairs the single quotation marks first,** and takes every other apostrophe after a Hebrew letter for a
   geresh.
3. **Its weak point is a quotation in single marks that has a geresh inside it.** None of the 67 quotations that stand
   in ASCII single marks has one.
4. **A rule does better than a list of words for the double quote too.** The closed list that gave MAM-with-doc its
   gershayim missed 364 abbreviations. The rule in `py/mam_intro/gershayim.py` finds them all.

## The count

| Text | Apostrophes for a geresh | Found | False positives | Quotation marks |
|---|---:|---:|---:|---:|
| Doc-notes, Hebrew | 405 | 405 | 1 | 54 |
| Doc-notes, English | 127 | 127 | 0 | 0 |
| Introduction, Hebrew | 591 | 591 | 0 | 80 |
| Introduction, English | 10 | 10 | 0 | 0 |
| All four | 1,133 | 1,133 | 1 | 134 |

The four texts have 1,295 apostrophes, without the wiki's signs for italics and bold. The other 28 are 19 in web
addresses and file names, 7 in Hebrew that our English corrects and does not show, and 2 that stand for nothing.

A session judged each of the 1,295 by eye. Two sub-agents shared them out and judged them again, without the first
answers, and the two sets of judgments agree on every one.

**The false positive** was at Jeremiah 31:34, where MAM had an apostrophe that stood for nothing after the last of some
pointed words. The rule has no exception for it, because MAM puts a geresh after a pointed letter in four other places.
Ben's bot deleted that apostrophe on Wikisource on 2026-12-29, by his decision 96-1, and the refresh of 2026-12-30 took
the false positive away.

## Simpler rules do worse

| Rule | Found, of 1,133 | False positives |
|---|---:|---:|
| Pair the quotation marks first | 1,133 | 1 |
| Every apostrophe after a Hebrew letter | 1,130 | 87 |
| The same, but only at the end of a word | 1,090 | 68 |

A closed list would need 87 words, and someone would have to add each new one. A list made from the Hebrew doc-notes
alone would miss 52 of the 591 in the Introduction.

## Text that the rule was not made from

1. **Older versions.** Earlier versions of MAM's chapters and of its Introduction, in `in/mam-ws/` and
   `in/mam-ws-intro/`, have 41 apostrophes that those of the study do not. All 41 stand for a geresh, and the rule finds
   them all.
2. **The weak point.** The quotations that stand in double marks were given single ones, as a test. The rule was right
   in 2,283 of the 2,287 that have no geresh inside, and in only 11 of the 66 that have one.
3. **How often something new comes.** In the last 94 commits that changed our copies of the chapters or of the
   Introduction, seven words and quotations were new to their text. The rule is right in all seven.

So `out/geresh-words.json` lists each word that has a geresh on our pages, and each quotation whose closing mark could
pass for one, for whoever reads a refresh's diff to judge what is new.

## The double quote in the Hebrew doc-notes

The closed list, in `py/py_misc/true_gershayim.py`, has the names of the letters and 16 abbreviations. With it,
MAM-with-doc had gershayim in 3,468 abbreviations, a few of which MAM itself types with true gershayim. The other 364
kept a typed double quote, in 140 spellings, such as הוי"ה 27 times and בתנ"ך 26 times. The rule takes all 364, and
none of them is a false positive.

A doc-part's strings have to be judged one by one there, never joined. Joined, the rule would also take three double
marks that stand beside a single bold letter, at Genesis 4:23, Genesis 13:16 and Deuteronomy 23:2, and are no
abbreviation's.

The geresh needs the opposite, since a quotation may open in one string and close in another. There a paragraph, a
footnote or a doc-part is judged as a whole.

## Marks that are typed in another way

- **Curly marks.** MAM types 15 abbreviations with one: 11 in the doc-notes and four in chapter 3 of the
  Introduction. The closed list replaces nine of those in the doc-notes, and the two rules take the other six: עמ’ at
  Numbers 8:18, ואח”כ at Deuteronomy 16:3, and עמ’, פרופ’, שי”ן and וי”ו in chapter 3. So our pages have the true
  marks in all 15. On 2026-12-29 Ben's bot typed three of them straight on Wikisource, by his decision 92-3: עמ’ at
  Numbers 8:18, and עמ’ and פרופ’ in chapter 3.
- **Two apostrophes in a row** stay as they are typed, since nearly all are the wiki's signs for italics and bold. One
  pair is neither: at Genesis 43:12, MAM has ג'' in an answer that it quotes from *Meʾorot Natan*, which has one double
  mark there ([angle-brackets-in-doc-notes.md](angle-brackets-in-doc-notes.md), “The marks at single letters in the
  list”). Ben's bot typed it as one double quote on Wikisource on 2026-12-29, by the same decision 96-1.

## What the pages have now

Ben's decisions were carried out on 2026-12-29. Nothing changed on the pages but the marks:

| Pages | Geresh for a typed mark | Gershayim for a typed mark |
|---|---:|---:|
| The Introduction, `gh-pages/mam-intro/` | 659 | 2 |
| MAM-with-doc | 410 | 365 |
| The near-Aleppo edition | 416 | 371 |
| MAM-with-engdoc | 129 | 0 |
| “dexi-stress-meteg (MAM features of interest)”, in `gh-pages/MAM-with-doc/foi/` | 2 | 3 |
| “MAM Introduction and doc-note discrepancies”, `gh-pages/intro-doc-audit/` | 1 | 0 |

The Introduction and MAM-with-engdoc had gershayim in their other abbreviations already. The pages have more marks
than the texts, for four reasons:

1. The Introduction's hovers and tables explain a siglum again and again.
2. Three doc-parts with a geresh stand twice in their verse, at Daniel 7:19, Ezra 7:18 and Nehemiah 13:23.
3. The near-Aleppo edition repeats a clause of some doc-notes in its flags, `applied-and-flagged` and
   `flagged-not-applied`.
4. MAM-with-engdoc shows the Hebrew of one doc-part, on Exodus 36:21, which has no English.

**Not judged:** about 230 apostrophes after Hebrew letters on the site's other pages. Most make an English possessive or
are a program's own quotation marks. Pages that quote MAM's text as it is typed, such as its change log, keep the typed
double quote as well.

## Two issues on the marks in MAM's own text

- **trope#212,** “standardize quotation and abbreviation marks”, is Ben's, of 2023-03-14, in a private repository, and was
  closed on 2026-12-29. For abbreviations it proposes that the doc-notes' sources have the ASCII double quote alone. It
  calls the mark that a page shows “a separate and less important question”. It does not name the geresh.
- **#432,** of 2026-12-29, asks whether to replace typed characters with the real ones now and then.

[quotation-marks-in-doc-notes.md](quotation-marks-in-doc-notes.md) has what is known of MAM's two sorts of quotation
marks.
