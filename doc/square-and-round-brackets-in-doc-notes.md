# Square and round brackets in MAM's doc-notes

State: live

Written by Claude (Opus 5.6) on 2026-12-29. That day Ben asked for a session “regarding inconsistency in MAM's
use of bracket-types in general”, and wrote: “it is not clear to me that MAM's use of square brackets reflects
any consistent semantics.” This record keeps the findings and their sources. Its counts are of MAM's Hebrew at
MAM-basics commit `b4e8eebdb`, which has the copy of Wikisource of 2026-12-21.

Two pages, private to Ben, show the doc-parts in question whole, in Hebrew and in English: the results,
https://claude.ai/artifact/BQqi7HRrLdnpNmjDfiRmEU, and the decisions,
https://claude.ai/artifact/GZQbVRuc9151wtXrCYMPvj. On 2026-12-29 Ben answered the first two decisions, “93-1A
93-2B”: both types stay, the pairs that break the pattern are to be corrected, and no issue is filed. The third
decision, 93-3, asked whether Ben's bot may make the corrections, and Ben answered “93-3A”, which is yes. The
bot made them that night, in 16 chapters. [ws_bot_edit_history.md](../py/ws/ws_bot_edit_history.md) has the run,
under “2026-12-29 — Square and round brackets in the doc-notes”. The refresh from Wikisource of 2026-12-30
brought them into the copy of the chapters in this repository, and into the editions. Nobody has asked Avi
Kadish about the corrections. Two records of the same day are on the quotation marks:
[angle-brackets-in-doc-notes.md](angle-brackets-in-doc-notes.md) and
[quotation-marks-in-doc-notes.md](quotation-marks-in-doc-notes.md).

## In brief

1. **In the doc-notes, square brackets have no consistent meaning.** The same remark can have either type. Right
   after ק3, the siglum of a manuscript, `לאחר תיקון`, “after correction”, has round brackets at Genesis 45:15
   and square ones at Genesis 46:9.
2. **Where each type stands is nearly consistent.** Square brackets stand right after a siglum, inside round
   brackets, inside a quotation and inside a pointed word. Round brackets stand in MAM's own sentences, and in a
   siglum such as א(ס). Of the 5,537 pairs, 26 broke that pattern, in 19 doc-parts, until the bot corrected
   them.
3. **The pattern is inferred from the counts.** No place was found where MAM explains the brackets of its
   doc-notes. Whether Avi Kadish means the pattern is not known, but Avi's newest brackets follow it (“When the
   square brackets came in”, below).
4. **In the biblical text, each type has fixed meanings,** and the two types never do the same work.

## The pattern

<div align="center">

| Where the brackets stand | Square pairs | Round pairs |
|---|---:|---:|
| Right after a siglum, without a space: a remark on that source | 69 | **10** |
| Right after a siglum: whose testimony is meant, or which page or photograph, as in א(ס) | 0 | 303 |
| Inside round brackets | 48 | **3** |
| Inside a quotation: what MAM adds to it | 26 | **2** |
| Inside a quotation: what the source has in brackets, or by mistake | 0 | 21 |
| Inside a pointed word or phrase | 5 | 1 |
| Elsewhere, in MAM's own sentences | **11** | 5,038 |
| All | 159 | 5,378 |

</div>

The numbers in bold are the pairs that broke the pattern. Each of the 159 square pairs was read in its whole
doc-part. The round pairs were sorted by rule, and those that stand where square brackets are usual were read.
Some pairs could be sorted either way, and all of the sorting is Claude's judgment.

As a rule, the pattern is:

> Square brackets stand right after a siglum, without a space, around a remark on that source; inside round
> brackets; inside a quotation, around what MAM adds; and inside a pointed word. Round brackets stand everywhere
> else. They also say whose testimony is meant, or which page or photograph, as in א(ס).

Three findings go with it:

1. **The type tells where a remark stands, not what kind of remark it is.** Right after a siglum, a remark on
   that one source has square brackets 69 times of 79. After a source that is named in words, such as “the
   Lisbon Bible”, it has them only 9 times of 93. A rule of meaning, with square brackets for every remark on
   one source, would change at least 94 round pairs.
2. **After a list of sigla, the type tells what a remark is about.** The doc-note on Joshua 11:12 has
   `א,ל,ק,ק2[קהיר 27] (הגעיה באות למ"ד)`. The square brackets are about ק2 alone, which is the manuscript
   Cairo 27. The round ones are about the word as all four manuscripts have it. In the Hebrew the spacing tells
   this too. The English has a space before both pairs, so there only the type tells it.
3. **Twelve remarks, letters or signs stand in both types.** For eight of them, the place explains every case.
   For example, `ימנית`, “on the right”, has round brackets at Deuteronomy 1:33, in a sentence, and square ones
   at Exodus 15:23, where it stands inside round ones.

On 2026-12-30 another session compared MAM's quotations from *Meʾorot Natan* with the edition that they come from.
They have 11 of the 26 square pairs inside a quotation. Eight of these are MAM's own. The other three, two at
Numbers 10:35 and one at 22:17, are the edition's, around what it corrects or adds. The record on the angle
brackets has more, under “What the edition's parentheses and square brackets mean”. The 15 pairs in other
quotations were not looked at for this. That evening Ben's bot changed eight of the quotations from *Meʾorot
Natan*. So on Wikisource those at Genesis 4:23, 13:16, 22:13 and 43:26 and Deuteronomy 23:2 have gained a square
pair, and the one at Numbers 10:35 has lost its two round pairs. The counts here are from before that.

## The 26 pairs that broke the pattern

By the rule, the bot changed these 15 pairs from round to square. The table has them as they were:

<div align="center">

| Verse | Pairs of round brackets | Where they stand |
|---|---|---|
| Genesis 2:8 | <code dir="rtl">(לגבי הטעמים)</code> | right after a siglum |
| Genesis 7:11 | <code dir="rtl">(נגד הרמ"ה!)</code> | right after a siglum |
| Genesis 41:35 | <code dir="rtl">(ההתחלה חסרה אבל מלא וי"ו בסוף)</code> | right after a siglum |
| Genesis 41:50 | <code dir="rtl">(לאחר תיקון)</code> | right after a siglum |
| Genesis 45:15 | <code dir="rtl">(לאחר תיקון)</code> | right after a siglum |
| Numbers 32:16 | <code dir="rtl">(!)</code> | inside round brackets |
| Jeremiah 11:10 | <code dir="rtl">(במדבר יא,ח)</code> | inside a quotation |
| Psalms 18:46 | <code dir="rtl">(לאחר תיקון)</code> | right after a siglum |
| Job 5:27 | <code dir="rtl">(בניה)</code> | right after a siglum |
| Song of Songs 3:11 | <code dir="rtl">(!)</code> | inside round brackets |
| Daniel 3:25 | <code dir="rtl">(והוא כנראה "ועבד נגוא" ג,כט)</code> | inside round brackets |
| Daniel 7:4 | <code dir="rtl">(יתיר י')</code>, <code dir="rtl">(יתיר יוד)</code>, <code dir="rtl">(ית' י')</code> | right after a siglum |
| Nehemiah 7:67 | <code dir="rtl">(קמחי עוד מחק את המילה הראשונה "סוּסֵיהֶ֕ם" והכניס את כל הפסוק לתוך סוגריים עגולים)</code> | inside a quotation |

</div>

And it changed these 11, which stand in MAM's own sentences, from square to round:

<div align="center">

| Verse | Pairs of square brackets |
|---|---|
| Leviticus 20:27 | <code dir="rtl">[החל מגירסה 4.14]</code> |
| 1 Samuel 14:49 | <code dir="rtl">[כאן]</code> |
| Esther 9:9 | <code dir="rtl">[לאחר תיקון]</code>, <code dir="rtl">[לאחר תיקון]</code>, <code dir="rtl">[נמסר עליו ל' וחס']</code>, <code dir="rtl">[לאחר תיקון]</code>, <code dir="rtl">[לאחר תיקון]</code>, <code dir="rtl">[לאחר תיקון ונמסר עליו &lt;ל' וחס'&gt;]</code> |
| Esther 9:16 | <code dir="rtl">[ש2]</code> |
| Daniel 3:5 | <code dir="rtl">[לאחר תיקון בראשון ובשלישי]</code> |
| Daniel 7:9 | <code dir="rtl">[לאחר תיקון]</code> |

</div>

1. At Leviticus 20:27 and 1 Samuel 14:49, the copy has a closing round bracket with no opening one. Both have
   been removed on Wikisource since (#428, item 29, and #429, item 7). Without it, the pair at 1 Samuel 14:49
   stands in a sentence of MAM's, and it is counted so.
2. About a dozen round pairs in Genesis, such as the first one at Genesis 5:3, are about the last source of a
   list and stand after a space. Their words make that plain, and the rule leaves them as they are.
3. One slip is not among the 26. At Numbers 18:25, the note on the seder opened a round bracket before `להלן`,
   “below”, and never closed it. The bot has added the missing one.
4. The first version of this record had 27 pairs. The one at Micah 2:12, `(ישעיהו ה,יז)`, was a mistake of
   Claude's. It stands in a quotation from Radak's *Sefer ha-Shorashim*, and the edition of Berlin 1847 has that
   reference in round brackets too, on page 68. So the brackets are the quoted book's, and they stay.
5. At Jeremiah 11:10, MAM quotes Minḥat Shai, whose text at Sefaria has no reference there. So the reference is
   MAM's addition. At Nehemiah 7:67, MAM quotes a note about the Aleppo Codex, on a verse that some Bibles add
   after 7:67. The note stands in the margin of the Bible in which Yehoshua Kimḥi recorded what the codex has.
   It is a question by the Bible's owner, R. Shalom Shachna Yellin, and Kimḥi's answer, `כן לא נכתב הפסק`, “Yes,
   the verse is not written”. The remark after it in MAM's quotation says that Kimḥi also deleted the verse's
   first word and put the verse in round brackets. It is not in the note. It describes the page, where the word
   is struck out and a round bracket closes the verse. Yosef Ofer's article gives the same note, also without
   the remark. So the remark is MAM's addition too.
6. At Job 5:27, `בניה` is Benaya, the scribe who wrote ב1. At Leviticus 3:17 and 18:20, a remark on a “second
   hand”, `יד שניה`, stands right after a siglum in square brackets.

Three choices were put to Ben: to correct these pairs, which Ben chose, to correct nothing, or to use the two
types as most printed books do. The third choice would keep square brackets only inside round ones, inside a
quotation and inside a pointed word. It would change 85 pairs in 65 verses.

On 2026-12-29, before the bot's run, the chapters that had changed since the copy were downloaded into a scratch
copy. The same 26 pairs broke the pattern there, and no others did. The corrections were 20 replacements in 16
chapters, with the slip at Numbers 18:25.

## When the square brackets came in

After a siglum, square brackets are recent. Two copies of MAM's Google Sheet, of 2021-12-07 and 2023-04-06, have
none there. The second has only three round pairs there, apart from those in a siglum such as א(ס). The oldest
copy in `MAM-parsed/historical/`, of 2024-12-17, has 61 of today's 69 square ones.

In Genesis today, a remark right after a siglum has round brackets up to chapter 45 and square ones from chapter
46 on. MAM's change log has changes to doc-notes on Genesis 37 to 46, in order, from 22 to 28 August 2023. So
the habit probably changed in those days, and the older round brackets in Genesis were left as they were. That
is an inference too: the log says nothing about brackets.

Avi's newest brackets follow the pattern. By 2026-12-28, for #423, Avi typed three remarks right after a siglum:
`ש[רפה]` at Numbers 21:4, `ש[תיקון]` at Deuteronomy 28:49 and `ב1[תיקון?]` at Daniel 4:24. For #428, Avi added a
missing letter to a quotation, `כ"[ף]` at Deuteronomy 2:10. All four have square brackets. On the other side,
Avi edited two of the doc-parts in the tables above, at Genesis 41:50 on 2026-12-25 and at 1 Samuel 14:49 on
2026-12-27, and approved a change to a third, at Leviticus 20:27. Their brackets stayed as they were until the
bot's run.

## The other types of bracket

1. **Angle brackets, and single guillemets,** enclose what a source has, such as its word or its Masoretic note.
   The record on the angle brackets has the findings on both. Round brackets sometimes hold a source's word too,
   but then it usually repeats or illustrates what MAM has just said.
2. **Double guillemets,** « and », have only two pairs, at 2 Kings 4:7 and Proverbs 6:24. Each pair stands
   around one letter of a pointed word.
3. **Curly brackets** have one pair, in the note on the seder before Deuteronomy 20, which quotes a sign of
   Dotan's. The {פ} and {ס} on the pages of MAM-with-doc come from templates.

## The biblical text

<div align="center">

| What has brackets | Square | Round |
|---|---|---|
| Ketiv and qere | a qere without a ketiv, or with another number of words | a ketiv without a qere |
| Labels of the aliyot | the Levite's and the Israelite's, for weekdays | those for two joined portions |
| Numbers of the sedarim | a seder that only old sources have there | a seder that only the accepted division has there |

</div>

MAM's Introduction explains the first row in `in/mam-ws-intro/ch2.mediawiki`, at `סוגריים מיוחדים`, and the
second in `in/mam-ws-intro/ch3.mediawiki`, at `שתי פרשות מחוברות` and at `מופיע בסוגריים מרובעים`. Chapter 3
uses the third, at `הפרש קל של 6 פסוקים`, without explaining it.

## The Introduction

The Introduction has 7,485 pairs of round brackets and 1,208 of square ones. In its lists of spellings, 900 of
the square pairs enclose a word as MAM or a source has it. In the doc-notes, such a word stands bare after the
equals sign, or in angle brackets. So the Introduction and the doc-notes differ here, but each is consistent in
itself.

## References to verses

In a comment of 2026-09-22 on #287, Ben wrote that the doc-notes' references to verses “use a mix of no
brackets, square brackets, and "round brackets" (parentheses)”. There are 204 of them: 110 in no brackets, 90 in
round ones, three in square ones and one in angle brackets. The three in square ones stand inside round brackets
too, so they follow the pattern.

## What depends on the type of a bracket

When a bracket in a doc-note changes its type on Wikisource, these need a look after the next download. For the
corrections of 2026-12-29, they had it with the refresh of 2026-12-30.

1. The English in `MAM-doc-notes-en/`. Its check, `py/main_doc_notes_en.py check`, wants as many square brackets
   in the English as in the Hebrew.
2. The key of the English edition, in `py/doc_notes_en/edition.py`. It gives [after correction] as an example of
   square brackets that the Hebrew has too.
3. `_is_a_siglum`, in `py/doc_notes_en/hebrew_side.py`. It takes ג for a siglum only before an equals sign or a
   bracket of either type, which is for Psalms 18:46. The bracket there was round until the corrections of
   2026-12-29, and until the refresh of 2026-12-30 the function took no square one.
4. The siglum `א[לאחר תיקון]`, from Judges 7:13, which two of near-Aleppo's modules name:
   `py/near_aleppo/phase3_policies.py` and `py/near_aleppo/census/nusach_aleppo_readings.py`. It is not one of
   the 26 pairs.
5. Near-Aleppo's ledger of reviewed notes, `in/near-aleppo/doc-note-review.json`. It quotes four of the 19
   doc-parts, at 1 Samuel 14:49, Jeremiah 11:10, Daniel 3:5 and Daniel 7:4.

## Sources

1. **The doc-notes:** MAM's wikitext in `in/mam-ws/`, at `b4e8eebdb`.
2. **MAM's Introduction:** `in/mam-ws-intro/`, at the same commit.
3. **Avi's edits of December 2026:** Avi's comments on #423, of 2026-12-28, and on #428, of 2026-12-27;
   `py/ws/ws_bot_edit_history.md`; and `doc/PLAN-english-doc-notes.md`, “The next refresh from Hebrew
   Wikisource”, as it was at `eb1177618`.
4. **Radak's *Sefer ha-Shorashim*,** Berlin 1847, page 68, right column, lines 1 and 2, seen in the scan at
   https://archive.org/details/sefer-ha-shorashim-berlin-1847-images (its image n75).
5. **Minḥat Shai:** Sefaria's text, in its public export.
6. **Kimḥi's note at Nehemiah 7:67:** Yellin's Bible, London 1837, seen in the scan at
   https://archive.org/details/YellinTanakh (its image n456); and Yosef Ofer, “The Aleppo Codex and the Bible of
   R. Shalom Shachna Yelin” (in Hebrew), in the jubilee volume for Mordechai Breuer, Jerusalem 1992, pages 295
   to 353, here page 347, read in the Internet Archive's copy:
   https://web.archive.org/web/20241219080728/http://yosefofer.com/papers/Jubilee%20Rabbi%20Mordechai%20Breuer.pdf
   (its page 54).
7. **The change log:** `in/mam-go-changes-tab/changes.csv`, the rows of 22 to 28 August 2023.
8. **The older copies:** `in/mam-go-2021-12-07/` and `in/mam-go-2023-04-06/` in Ben's private repository
   `trope`, and `MAM-parsed/historical/` here.

No earlier issue of Ben's was found on square against round brackets in the doc-notes. The nearest are #287,
above, and two on the biblical text: trope#406 (private tracker), on the brackets of ketiv and qere, and
trope#444 (private tracker), on those of the aliyot's labels. All three are closed.

**Not consulted:** the page histories on Wikisource, which may show who typed which bracket and when. The site's
robots.txt bars programs from them.

## The pairs, by place

Two kinds of round pairs are left out, since they have hundreds: those that say whose testimony is meant, or
which page or photograph, and those in MAM's own sentences.

- **Square, right after a siglum, 69:** Genesis 46:9, 46:12; Exodus 17:16 (3 pairs), 23:22, 25:14, 34:24, 36:18;
  Leviticus 3:17, 18:20; Numbers 2:25, 7:7, 9:3, 10:10, 11:26, 13:26, 15:14, 21:4 (2 pairs), 21:30, 22:5 (2
  pairs), 26:24, 32:22, 33:3, 33:52, 34:11 (2 pairs), 35:19 (3 pairs), 35:33; Deuteronomy 1:3 (2 pairs), 1:15,
  2:20, 3:25, 5:16, 6:21 (2 pairs), 8:12, 10:1, 10:11, 11:7, 12:17, 16:2, 20:1, 22:14 (3 pairs), 28:49, 28:59,
  29:22, 29:25, 30:9, 31:21 (2 pairs), 32:6, 33:25 (2 pairs); Joshua 11:12, 15:54; Judges 7:13 (2 pairs); Job
  21:24; Lamentations 4:3; Esther 9:9; Daniel 7:21
- **Square, inside round brackets, 48:** Genesis 8:13, 8:21 (2 pairs), 9:29, 14:1, 17:20, 41:45, 46:13; Exodus
  1:19, 8:3, 15:23, 20:2, 20:9, 36:4 (4 pairs); Leviticus 10:6, 19:16, 25:28; Numbers 5:27, 7:60, 12:9, 18:25,
  33:14; Deuteronomy 11:7; 2 Kings 17:15 (2 pairs); Isaiah 45:1; Jeremiah 33:26, 49:8; Ezekiel 28:22; Zechariah
  6:5; Psalms 27:5, 89:6 (2 pairs); Job 40:29; Song of Songs 2:7; Ecclesiastes 2:1, 4:8, 6:10, 9:11; Esther
  6:13; Daniel 3:25, 6:11, 7:18, 7:23; 2 Chronicles 35:9
- **Square, inside a quotation, around what MAM adds, 26:** Genesis 14:1, 41:45; Numbers 10:35 (5 pairs),
  15:14 (2 pairs), 16:9, 16:13 (2 pairs), 18:2, 22:17 (2 pairs); Deuteronomy 25:19; Judges 7:13; 1 Samuel 14:49;
  2 Samuel 19:20; Psalms 27:13 (3 pairs); Job 18:15; Ruth 3:12; Daniel 3:25 (2 pairs)
- **Square, inside a pointed word or phrase, 5:** 2 Kings 18:27; Isaiah 36:12; Jeremiah 31:37, 50:29;
  2 Chronicles 28:18
- **Square, elsewhere, 11:** Leviticus 20:27; 1 Samuel 14:49; Esther 9:9 (6 pairs), 9:16; Daniel 3:5, 7:9
- **Round, right after a siglum, around a remark on that source, 10:** Genesis 2:8, 7:11, 41:35, 41:50, 45:15;
  Psalms 18:46; Job 5:27; Daniel 7:4 (3 pairs)
- **Round, inside round brackets, 3:** Numbers 32:16; Song of Songs 3:11; Daniel 3:25
- **Round, inside a quotation, around what MAM adds, 2:** Jeremiah 11:10; Nehemiah 7:67
- **Round, inside a quotation, where the source has the brackets or a mistake, 21:** Genesis 12:8; Exodus 17:16;
  Leviticus 25:10 (2 pairs); Numbers 10:35 (2 pairs); Deuteronomy 16:2; Isaiah 45:1; Micah 2:10 (3 pairs),
  2:12 (2 pairs); Psalms 30:4 (2 pairs), 49:15, 72:20 (3 pairs), 80:11; Job 6:10
- **Round, inside a pointed phrase, 1:** 2 Chronicles 28:18
