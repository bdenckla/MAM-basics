# Aliyah starts where MAM and hebcal differ, in other sources

State: live

Written by a Claude session on 2026-12-06 and still being extended. It records where other
sources start the aliyot at which MAM and hebcal differ. It began so that the questions put to
Avi in #379, #380 and #381 could be answered from evidence; Avi answered all three on
2026-12-06, keeping MAM's starts, as "What Avi answered" says. Ben decided on 2026-12-06 that
this record may be tracked here: "I consider 4 aliyah locations to be well within fair use".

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
say which of Feldheim's two Simanim editions he means.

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

## Avi's account of Koren

Ben relayed on 2026-12-06 Avi's explanation of MAM's old maftir of Bechukotai. In Koren,
Leviticus 27:31 and 27:32 start on the same line, so Koren's mark does not tell the two verses
apart; and Avi did not take such starts from mgketer.org, so neither MAM nor mgketer.org was
the source of the other. A reading of Koren therefore records the line that a mark stands
beside and every verse that starts on that line.

## Sources still to read

Ben asked for these on 2026-12-06, before anything was posted to #379, #380 or #381: "let's try
to, with a fresh session, collect data on these 3 aliyah boundaries (and the fourth one not
represented by a github issue) in two other sources we have available to us", and "you might as
well check to see if the simanim tanakh has aliyah boundary markings".

1. The Koren Classic Tanakh, at the four places.
2. The Feldheim Simanim Tiqqun, at the four places.
3. The Feldheim Simanim Tanakh: whether it marks aliyot at all, and, if it does, the four
   places.
4. Etz Hayim, at the four places. Ben asked for it the same day, in another session, to be
   read in a session of its own whose results stand in this file.

`doc/scan-pages.md`, "Using the index", gives the lookup that finds each place in Ben's scans
of those editions.

## Limits

- Ben's 2015 copy of TAMC has not been compared with the 2005 printing.
- The screenshot of Bechukotai's maftir shows one maftir label. It does not show whether TAMC
  has a second label near Leviticus 27:32, and nothing in it tells Bechukotai read alone from
  Behar-Bechukotai.
- What TAMC and Trope Trainer mark at any other place was not read.
