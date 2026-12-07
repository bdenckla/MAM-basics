# Aliyah starts where MAM and hebcal differ, in other sources

State: live

Written by Claude sessions on 2026-12-06 and 2026-12-07. It records
where other sources start the aliyot at which MAM and hebcal differ. It began so that the
questions put to Avi in #379, #380 and #381 could be answered from evidence; Avi answered all
three on 2026-12-06, keeping MAM's starts, as "What Avi answered" says. Ben decided on
2026-12-06 that this record may be tracked here: "I consider 4 aliyah locations to be well
within fair use".

## The four places

MAM-basics' on-demand check, `py/main_aliyot_hebcal.py`, compares where MAM starts each aliyah,
maftir and weekday reading of the Torah with where hebcal's leyning data starts it. On
2026-12-06, at MAM-basics commit 49c758e0, it found three differences, verse numbering around
the Decalogues aside, and each got an issue that asked Avi about it. A fourth place began the
comparison: Avi moved MAM's maftir of Bechukotai from Leviticus 27:31 to 27:32 that day, and
the check now finds MAM and hebcal agreeing there.

| Reading | MAM | hebcal | mgketer.org | TAMC | Trope Trainer |
| --- | --- | --- | --- | --- | --- |
| Bereshit, aliyah 6 (#379) | Genesis 5:1 | Genesis 4:23 | Genesis 5:1 | Genesis 5:1 | Genesis 4:23 |
| Mishpatim, maftir (#380) | Exodus 24:16 | Exodus 24:15 | Exodus 24:15 | Exodus 24:16 | Exodus 24:15 |
| Matot, maftir, when Matot is read alone (#381) | Numbers 32:40 | Numbers 32:39 | Numbers 32:40 | Numbers 32:40 | Numbers 32:39 |
| Bechukotai, maftir | Leviticus 27:32; 27:31 until 2026-12-06 | Leviticus 27:32 | Leviticus 27:31 | Leviticus 27:31 | Leviticus 27:32 |

At every one of the four places TAMC has the start that MAM had before 2026-12-06. So TAMC
agrees with MAM at the three places the issues asked about, and TAMC differs from MAM at
Bechukotai's maftir since that day's fix. Trope Trainer has hebcal's start at every one of the
four places.

Three printed editions in Ben's scans were looked up by a Claude session, session 149, on
2026-12-06 and 2026-12-07. Ben had asked for them on 2026-12-06, before anything was posted
to #379, #380 or #381: "let's try to, with a fresh session, collect data on these 3 aliyah
boundaries (and the fourth one not represented by a github issue) in two other sources we have
available to us", naming the Simanim Tiqqun and the Koren Tanakh, and "you might as well check
to see if the simanim tanakh has aliyah boundary markings". On 2026-12-07 he neither confirmed
nor denied the session's lookups ("I don't confirm the twelve lookups. Neither do I deny
them.") and asked that they be recorded as the session's, not his. So this table has the
session's lookups, and "How each source was read" says how they were made.

| Reading | Koren | Simanim Tiqqun | Simanim Tanakh |
| --- | --- | --- | --- |
| Bereshit, aliyah 6 (#379) | Genesis 5:1 | Genesis 4:23 | Genesis 5:1 |
| Mishpatim, maftir (#380) | Exodus 24:15 | Exodus 24:15 | Exodus 24:16 |
| Matot, maftir, when Matot is read alone (#381) | Numbers 32:40 | Numbers 32:40 | Numbers 32:40, very probably |
| Bechukotai, maftir | ambiguous: Leviticus 27:31 or 27:32 | Leviticus 27:32 | Leviticus 27:32 |

Koren has MAM's start at Bereshit and Matot and hebcal's at Mishpatim, and its maftir mark at
Bechukotai does not tell Leviticus 27:31 from 27:32. The Simanim Tanakh has MAM's start at all
four places. The Simanim Tiqqun has hebcal's start at Bereshit and Mishpatim and MAM's at Matot,
and at Bechukotai, where MAM and hebcal now agree, it has their start too. So the two Simanim
editions differ at Bereshit and at Mishpatim.

Etz Hayim was looked up by another Claude session, session 160, on 2026-12-07, in the
Rabbinical Assembly's files of its printed pages. Ben had asked on 2026-12-06 that it be read
in a session of its own and its results put "in a common, git-tracked location". Its readings
are the session's, and Ben has not checked them.

| Reading | Etz Hayim |
| --- | --- |
| Bereshit, aliyah 6 (#379) | Genesis 5:1 |
| Mishpatim, maftir (#380) | Exodus 24:16 |
| Matot, maftir, when Matot is read alone (#381) | Numbers 32:40 |
| Bechukotai, maftir | Leviticus 27:32 |

Etz Hayim has MAM's start at all four places, as the Simanim Tanakh does. At Bechukotai, where
TAMC has Leviticus 27:31, Etz Hayim has 27:32.

## What Avi answered

Avi answered each of the three issues on 2026-12-06, and all three were closed that day with
MAM's labels unchanged. What follows is his account, as his comments on the issues give it,
with his names for his sources. No session has read Heidenheim, Breuer or the two tiqqunim he
names for this record.

1. **Bereshit, aliyah 6 (#379):** MAM's Genesis 5:1 is deliberate, following Heidenheim, Koren,
   Simanim, Breuer and MGH. He notes that a printed tiqqun on Commons starts aliyah 6 at
   Genesis 4:23.
2. **Mishpatim, maftir (#380):** not a slip but a difference among sources. Koren, mgketer.org
   and an online tiqqun start the maftir at Exodus 24:15; Heidenheim, Breuer and Simanim start
   it at 24:16. He generally followed Koren when he made MAM's labels, but now takes Heidenheim,
   the main basis of Koren's Torah, as the starting point, so MAM keeps 24:16.
3. **Matot, maftir (#381):** MAM keeps Numbers 32:40, following Heidenheim, Koren, Breuer, MGK
   and Simanim. The online tiqqun has 32:39.

Heidenheim is Wolf Heidenheim's Torah, 'Ein ha-Sofer (Rödelheim, 1818 to 1821), whose pages Avi
links on archive.org. MGK, and very probably MGH, is the Miqraot Gedolot HaKeter of
mgketer.org: in #380 Avi writes MGK where the issue cited mgketer.org. His "Simanim" does not
say which of Feldheim's two Simanim editions he means; at Bereshit and Mishpatim it fits the
Simanim Tanakh and not the Simanim Tiqqun, as "The four places" shows.

## How each source was read

### MAM

Run from the repository root; the command prints every difference between MAM and hebcal:

```powershell
./.venv/Scripts/python.exe py/main_aliyot_hebcal.py
```

MAM's labels for Bechukotai were also read from `MAM-parsed/plus/` through
`py/aliyot_hebcal/mam_labels.py`: the maftir of Bechukotai read alone and the maftir of
Behar-Bechukotai are both at Leviticus 27:32.

### hebcal

The same command fetches hebcal's file, `src/aliyot.json` of github.com/hebcal/hebcal-leyning
at release v10.1.1. hebcal's Bereshit carries two notes: that some sources end aliyah 5 at
Genesis 4:26, and "some sources use 5:1-24" for aliyah 6, which is MAM's division.

### mgketer.org

As #379, #380 and #381 report it, from pages saved on 2026-08-08. #381 reports that MAM's old
maftir of Bechukotai, at Leviticus 27:31, agreed with mgketer.org. mgketer.org was not read
again for this record.

### TAMC

TAMC is Ben's short name for The Torah: A Modern Commentary. The copy read is Ben's Kindle
copy of the Revised Edition, whose general editor is W. Gunther Plaut and whose general editor
of the revised edition is David E. S. Stein. Its copyright page gives copyright 2005 and 2006
to CCAR Press, says that URJ Press first published it in 2005, and names Ben's copy the Reform
Judaism Publishing edition of 2015.

Ben looked up each place himself on 2026-12-06 and sent the session a screenshot of the two
lines around it, with his reading. The session read each screenshot the same way and saw
nothing else of the book but its copyright page. At Ben's prompting the session then checked
that each screenshot is of the place named: the words on the two sides of each mark, letters
only, occur together at exactly one place in MAM's Torah, and it is the place named. The marks
at the four places:

1. **Bereshit, aliyah 6:** a circled 6 stands at the end of the line that ends Genesis 4:26,
   after the samekh that follows that verse. Genesis 5:1 opens the next line, beside the
   chapter numeral.
2. **Mishpatim, maftir:** the word maftir, in Hebrew letters and in small, light type, stands
   after the end of Exodus 24:15 and before the verse number 16.
3. **Matot, maftir:** the word maftir, in the same type, opens the line on which verse 40
   begins, before the verse number 40. The line above it ends Numbers 32:39.
4. **Bechukotai, maftir:** the word maftir, in the same type, stands at the end of the line
   that ends Leviticus 27:30. The next line opens with the verse number 31. Ben wrote of it:
   "Bexuqotai maftir is (surprisingly?) at 27:31".

### Trope Trainer

Trope Trainer here is the web application at tropetrainer.com, not Kinnor Software's old
desktop program. Its public Annual Reading pages were read on 2026-12-06 without sign-in:

- [Bereshit](https://www.tropetrainer.com/parsha/bereshit): aliyah 5 is Genesis 4:19 to 4:22
  and aliyah 6 is Genesis 4:23 to 5:24. Each carries the same note as in hebcal.
- [Mishpatim](https://www.tropetrainer.com/parsha/mishpatim): the maftir is Exodus 24:15 to
  24:18.
- [Matot](https://www.tropetrainer.com/parsha/matot): the maftir is Numbers 32:39 to 32:42.
- [Bechukotai](https://www.tropetrainer.com/parsha/bechukotai) and
  [Behar-Bechukotai](https://www.tropetrainer.com/parsha/behar-bechukotai): the maftir of each
  is Leviticus 27:32 to 27:34.

The two notes on its Bereshit page are hebcal's notes word for word. So Trope Trainer very
probably takes its aliyah divisions from hebcal's data, and is then not a source independent
of hebcal. That is the session's inference from the matching notes; its code was not seen.
Its settings offer no other division of the annual reading, and its triennial readings were
not read.

### The three scanned editions

A Claude session, session 149, read Koren and the two Feldheim Simanim editions in Ben's scans,
which MAM-basics' scan-pages index covers (`doc/scan-pages.md`, "Using the index"). The index's
lookup found the page of each edition that holds each place, and the session cut crops of the
lines around each mark and read them. For each marked line, and for each line where the other
candidate verse starts, it typed the line's words, letters only, and checked them against MAM's
text: each line's words occur at exactly one place in MAM's Torah, the place named, and the
verses that start on the line were taken from that check, not judged by eye. Two sub-agents of
the session first read the two Simanim editions; the session then looked at every crop itself.
The scans and the crops are Ben's private copies and are not in this repository.

#### Koren Classic Tanakh

Printed pages 6, 120, 199, 200 and 263. Koren has each aliyah's name as a small word in one
margin beside a text line, the verse numerals in the other margin, and nothing inside the line,
so an aliyah word names a line, and it tells a verse only when one verse starts on that line. A
combined pair's aliyah stands between slashes under the parashah's own: on printed page 199,
beside the line where Leviticus 27:16 starts, חמישי stands above שביעי between slashes.

1. **Bereshit, printed page 6:** חמישי stands beside the line on which Genesis 4:19 starts, and
   ששי beside the line on which 5:1 starts, after the end of 4:26 and a gap; no other verse
   starts on either line. The line on which 4:23 starts has no aliyah word.
2. **Mishpatim, printed page 120:** מפטיר stands beside the line on which Exodus 24:15 starts,
   and no other verse starts there. Exodus 24:16 starts on the next line, which has none.
3. **Matot, printed page 263:** a plain מפטיר, with no slashes, stands beside the line on which
   Numbers 32:40 starts, and no other verse starts there. The line on which 32:39 starts has
   none.
4. **Bechukotai, printed page 200:** מפטיר stands beside a line on which two verses start,
   Leviticus 27:31 at its first word and 27:32 at its last, and nothing tells which of the two
   the word belongs to. Such a word need not belong to the first verse on its line: on printed
   page 263, שני stands beside a line on which Numbers 33:10 and 33:11 both start, and MAM and
   hebcal both start Masei's second aliyah at 33:11. The one plain מפטיר does not tell
   Bechukotai read alone from Behar-Bechukotai.

#### The Simanim Tiqqun

Printed pages 5, 89, 147, 148 and 196 of the Feldheim Simanim Tiqqun. Its pages have the text
twice, pointed and unpointed, and only the pointed column was read. Its aliyah mark is a small
tinted box holding the ordinal or מפטיר, set inside the text line right before the reading's
first word, so a box tells its verse even when two verses start on one line. A combined pair's
ordinal shares the box, after a comma: on printed page 147, before Leviticus 27:16, the box
holds חמישי, שביעי.

1. **Bereshit, printed page 5:** a box holding חמישי stands before ויקח, the first word of
   Genesis 4:19, and one holding ששי before ויאמר, the first word of 4:23. Genesis 5:1 starts
   after the end of 4:26 and a gap, with no box.
2. **Mishpatim, printed page 89:** a box holding מפטיר opens a line, before ויעל, the first word
   of Exodus 24:15. Exodus 24:16 starts later in the same line, at וישכן, with no box.
3. **Matot, printed page 196:** a box holding מפטיר stands before ויתן, the first word of
   Numbers 32:40. Numbers 32:39 starts on the line above, with no box.
4. **Bechukotai, printed page 148:** a box holding מפטיר stands before וכל, the first word of
   Leviticus 27:32. Leviticus 27:31 starts on the line above, with no box. The box holds one
   word, so it does not tell Bechukotai read alone from Behar-Bechukotai.

#### The Simanim Tanakh

Printed pages 6, 126, 209, 210 and 277 of the Feldheim Simanim Tanakh, the edition that
`doc/simanim-tanakh-signs.md` describes. It does mark aliyot: each aliyah's ordinal, or מפטיר,
is a small unpointed word in the outer margin beside the line on which the reading's first
verse starts, with nothing inside the line. The same margin has the edition's topical headings,
pointed and ending in a colon. A combined pair's ordinal stands between slashes under the
parashah's own: on printed page 209, beside the line where Leviticus 27:16 starts, חמישי stands
above /שביעי/.

1. **Bereshit, printed page 6:** חמישי stands beside the line on which Genesis 4:19 starts, and
   ששי beside the line on which 5:1 starts, after the end of 4:26 and a gap; no other verse
   starts on either line. The line on which 4:23 starts has nothing in its margin.
2. **Mishpatim, printed page 126:** מפטיר stands beside the line on which Exodus 24:16 starts,
   and no other verse starts there. The line on which 24:15 starts has nothing in its margin.
3. **Matot, printed page 277:** a plain מפטיר stands level with the line on which Numbers 32:40
   starts, and no other verse starts there. The margin beside the line on which 32:39 starts
   holds a topical heading, so a mark of 32:39 set below the heading cannot be ruled out from
   position alone. Against it: the word is level with the 32:40 line, and on printed page 6 the
   edition sets a mark above the heading that shares its line.
4. **Bechukotai, printed page 210:** מפטיר stands beside the line that Leviticus 27:32 opens,
   and no other verse starts there; 27:31 starts on the line above. The one plain word does not
   tell Bechukotai read alone from Behar-Bechukotai.

### Etz Hayim

The book is Etz Hayim: Torah and Commentary, published in 2001 by the Rabbinical Assembly and
the United Synagogue of Conservative Judaism, whose senior editor is David L. Lieber. The copy
read is the Rabbinical Assembly's file of each portion's printed pages: one for Bereshit, one
for Mishpatim, one for Mattot with Mas'ei and one for Behar with Behukkotai, as the files spell
the portions. Each page carries the book's printed page number and its copyright line of 2001.
Bereshit's pages are typeset, and the other three files' are scanned.

Session 160 rendered the pages, found each place by its running heads, and cut crops of the
lines around each mark and read them. It checked them as session 149 checked its own: for each
marked line, and for each line where the other candidate verse starts, the line's words,
letters only, occur at exactly one place in MAM's Torah, the place named, and the verses that
start on the line were taken from that check, not judged by eye. It also measured which line
each mark stands beside: on each page it found the Hebrew column's justified right edge from
the ink, and matched every bit of ink beyond that edge to the text line whose rows it overlaps.
The files and the crops are not in this repository.

Etz Hayim has each aliyah's ordinal, or מפטיר, as a small word in the margin to the right of the
Hebrew column, beside a text line, with nothing inside the line; so a word names a line, and it
tells a verse only when one verse starts on that line. The English column has no aliyah marks.
A combined pair's ordinal stands in square brackets under the parashah's own: on printed page
755, beside the line where Leviticus 27:16 starts, חמישי stands above [שביעי], and on printed
page 951, beside the line where Numbers 32:20 starts, שביעי stands above [רביעי].

1. **Bereshit, printed pages 28 to 30:** חמישי stands beside the line on which Genesis 4:19
   starts, on printed page 28, and no other verse starts there. ששי stands twice, on the two
   sides of the page break between 4:26 and 5:1: beside the last line of printed page 29,
   which ends 4:26 and on which no verse starts, and beside the first line of printed page 30,
   on which 5:1 starts, after the chapter's large ה, and no other verse starts. The line on
   which 4:23 starts, the first of printed page 29, has none.
2. **Mishpatim, printed pages 479 and 480:** מפטיר stands beside the first line of printed
   page 480, which opens with the last word of Exodus 24:15 and on which 24:16 starts; no
   other verse starts there. Exodus 24:15 starts on the last line of printed page 479, whose
   Hebrew column has no mark.
3. **Matot, printed page 953:** a plain מפטיר, with nothing in brackets, stands beside the
   line on which Numbers 32:40 starts, and no other verse starts there. The line on which
   32:39 starts has none. The maftir of Mattot with Mas'ei is at the end of Mas'ei: on
   printed page 967 a plain מפטיר stands beside the line on which Numbers 36:11 starts.
4. **Bechukotai, printed page 756:** מפטיר stands beside the page's last Hebrew line, on which
   Leviticus 27:32 starts, and no other verse starts there; 27:31 starts two lines above, and
   its line has none. The one plain word does not tell Bechukotai read alone from
   Behar-Bechukotai.

## Avi's account of Koren

Ben relayed on 2026-12-06 Avi's explanation of MAM's old maftir of Bechukotai. In Koren,
Leviticus 27:31 and 27:32 start on the same line, so Koren's mark does not tell the two verses
apart; and Avi did not take such starts from mgketer.org, so neither MAM nor mgketer.org was
the source of the other. A lookup in Koren therefore records the line that a mark stands beside
and every verse that starts on that line, as the Koren lookup under "How each source was read"
does; it finds Koren's maftir mark ambiguous between Leviticus 27:31 and 27:32.

## Limits

- Ben's 2015 copy of TAMC has not been compared with the 2005 printing.
- The screenshot of Bechukotai's maftir shows one maftir label. It does not show whether TAMC
  has a second label near Leviticus 27:32, and nothing in it tells Bechukotai read alone from
  Behar-Bechukotai.
- What TAMC and Trope Trainer mark at any other place was not read.
- The lookups in Ben's scans and in Etz Hayim are Claude sessions', and Ben has not checked
  them.
- The Etz Hayim files were not compared with a printed copy of the book.
- The Simanim Tanakh's maftir at Matot rests on the word's height beside a margin that a heading
  also fills, as "How each source was read" says.
