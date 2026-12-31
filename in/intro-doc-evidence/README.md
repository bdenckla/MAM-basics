# The pages on places where MAM's Introduction and doc-notes do not agree: their inputs

State: live

`gh-pages/intro-doc-evidence/` has a page for each of 26 questions, and an index of them. Each question is about a
place where MAM's Introduction and MAM's documentation notes do not agree, or where one of them seems wrong. Ben,
2026-12-29, of 23 decisions that a Claude session had put to him: "Rather than resolving all (or any) of these decisions
here, I suggest that each one of them be made a GitHub Pages-served web page of its own, pointed to from the relevant
github issue (they are all already mentioned in a github issue right? If not, give each one not already pointed to its
own thin github issue). Assume that the small amount of copyrighted material involved (e.g. Da'at Miqra crops and Unicode
transcriptions) is within fair use."

Two questions are settled. The one on Ecclesiastes 1:17 Ben decided on 2026-12-31, and his bot changed MAM that day. The
one on twenty doc-notes without an exclamation mark he decided that day too, and nothing was changed in MAM. On 21 pages
Claude proposes a change, and three leave a question open. Nothing has been changed in MAM because of these 24.
A page's last sections name the issue, or the issues, where its question is followed. The site's own index does not list
the pages. The questions come from the audit in [`doc/intro-doc-audit/`](../../doc/intro-doc-audit/README.md), whose
cards link the pages. The pages do not link the audit's page, because Ben asked on 2026-10-31 that no other page do so.
They have no paragraph on what MAM, its Introduction and its doc-notes are. Each page, and the index, had one until
2026-12-30, when Ben asked for it to be deleted.

The question on the twenty doc-notes is whether they should have an exclamation mark at the Leningrad Codex's spelling. It
came up at the doc-note at Daniel 5:7, in the work on the page on Ecclesiastes 1:17, which asked it at its end until
2026-12-30. That evening Ben agreed to drop it. On 2026-12-31 he asked where it was tracked, and then: "Please write this
all up as a thin github issue pointing to a github-pages evidence page and then close the issue as not planned." The issue
is #449. The question has no card in the audit, whose log has an entry on it.

## Which file holds what

- The pages' words are in four modules of [`py/intro_doc_evidence/`](../../py/intro_doc_evidence/): `torah.py`,
  `prophets.py`, `writings.py` and `twenty_doc_notes.py`, one `Page` for each question. `page.py` there says what a
  `Page` holds, `notes.py` names the sources and explains the signs, and `build.py` has the frame and the index. The
  definitions of ketiv and qere in `notes.py` are Ben's, of 2026-12-31, nearly in his words, and what a page says of a
  ketiv or a qere must agree with them.
- `passages.json` has what the pages quote from the Introduction and the doc-notes, in Hebrew and English: under `both`,
  the passages that do not agree; under `changes`, each passage that a proposed change touches, as it is and as proposed;
  under `forms`, the atoms that a page sets one above the other; under `pieces`, what a page quotes further down; and
  under `places`, the twenty doc-notes of the page on them, with the Introduction's items on the same words. All of it is
  frozen as it was on the day that `quoted_on` gives, since it is what the question is about. The page on the twenty
  doc-notes has a `quoted_on` of its own. All of it was lifted by script from the site's English edition of the
  Introduction, from `MAM-doc-notes-en/` and from MAM's text, never retyped. The heading of a passage from a doc-note
  links MAM with doc, by Ben's decision of 2026-12-29 on every such link. So the file has the doc-note's verse, under
  `doc_note`, and the generator finds the page that shows the doc-note: long ones are on a second page. A passage from the
  Introduction has its `address` in the site's edition.
  On the page of a settled question `made` takes the place of `changes`, if MAM was changed. It has each passage that was
  changed, before the change and after it, and it is lifted by script too. A doc-note's passage has no `doc_note` there,
  and its heading no link, since MAM with doc has a doc-note's new words only after a refresh from Wikisource.
  One passage is from neither: the *Masora Thesaurus*'s entry on the page on Ecclesiastes 1:17, which Ben copied from
  Accordance on 2026-12-30. In Accordance the dot above a letter of a Masoretic note is Unicode UPPER DOT; here it is
  COMBINING DOT ABOVE, as in `printed-passages.json`.
  Two wordings changed after that day, both in the English and both as Ben wished for every page. In the doc-note on
  Isaiah 59:19 the name of the Yemenite codices was put into Hebrew on 2026-12-30. In the passages on 2 Samuel 16:23
  “read and not written” became “read aloud but not [officially] written” on 2026-12-31, by his decision 111-1.
- `printed-passages.json` has the text of each passage of a printed book, or of a Masoretic note, that an image shows,
  with the characters that each kind of passage may hold. The generator fails on any other character. An entry has:
  - `region`, the kind of passage;
  - `he`, the text, line by line. In it `{^11}` is a raised number. The dot above a letter of a Masoretic note is
    COMBINING DOT ABOVE, and Unicode UPPER DOT is only for the Bible's extraordinary points, by Ben's policy of
    2026-12-30, which the `hebrew-prose` skill has in its `references/terminology.md`;
  - `en`, the English translation. A passage that has only words of the Bible has none, unless their meaning is at issue.
    Ben, 2026-12-30: "only translate Bible words in the rare case in which their meaning is at issue". The generator
    fails on a passage without a translation that has any unpointed Hebrew;
  - `entries`, where each line is an entry of its own. The page keeps the lines apart, and the English has " / " between
    them;
  - `goes_on`, where the source's text goes on after the passage. The page adds "[…]";
  - `left_to_right`, where the line runs from left to right in its book, as in the appendix of an English edition;
  - `remark`, a remark on the transcription, which the page does not show.
- `images.json` has each image's caption and size, where the arrows beside it stand, and the address of the photograph
  that a crop comes from. It also settles how wide the page shows the image, in one of two ways:
  - `letters`, for a close-up of a manuscript, which shows a word or a few words: the height of a letter such as `ה`, in the
    image's own pixels. The page shows the image so wide that its letters stand 5 rem tall, as `CLOSE_UP_LETTERS` in
    `html_parts.py` says, so the letters of all the close-ups are about equally large. The rule dates from 2026-12-31. Ben
    then asked for the manuscript images on the page on Psalm 18:7 to be "about half their size", and for the same to be
    done on other recent pages with images "similarly zoomed in, i.e. only containing a single chanted word or so";
  - `rem`, the width itself, for every other image: a whole line of a manuscript, with its margins or without, a crop of a
    printed book, or a Masoretic note. The letters of a note are about half as tall as those of the Bible's text beside it,
    and stand about 2.7 rem tall.
- The images are tracked only as published, in `gh-pages/intro-doc-evidence/img/`. MAM-private records which scan or
  photograph, and which part of it, each one was cut from. It also has the evidence on the five cases of the audit in
  which the Introduction and the doc-notes do not contradict each other.

## How to build and check

From the MAM-basics root:

```powershell
./.venv/Scripts/python.exe py/main_authored.py gen-intro-doc-evidence
```

The generator checks the pages that it has written: the marks' order, the isolation and font of the Hebrew, every
relative link and its place, and that each image is shown. If the Introduction's edition or MAM with doc no longer has a
place that a page links, it fails. So it does if the Introduction's mirror, `in/mam-ws-intro/`, no longer has the heading
that the page on Ecclesiastes 1:17 links on Hebrew Wikisource. Then correct the address in `passages.json` or in the
page's module; the quoted passage stays as it is.

## When a question is settled

1. On its page, say what was decided, by whom and when, and what was changed. The `Page` gets the day under `settled` and
   the words under `decision`, and loses its `change`. `build.py` then rewords the box at the top, puts the decision and
   the changed passages first, and counts the question as settled in the index. The page on Ecclesiastes 1:17 is the model.
   Where nothing was changed in MAM, `passages.json` has no `made` for the page, and the box and the index say so. The page
   on the twenty doc-notes is the model for that, and the index's words on it stand in `build.py`.
2. The passages stay as they were on the day that `quoted_on` gives. In `passages.json`, `made` takes the place of
   `changes`. What the page says of a passage that was changed goes into the past tense.
3. Say so in the issue that links the page, and on the case's card in the audit.

## What must follow when one of the changes is made

A copy of a doc-note's text elsewhere has to follow a corrected doc-note:

- **Amos 8:13:** `py/near_aleppo/aleppo_availability.py`, in `_CLAUSE_KINDS`, has the doc-note's text word for word, and
  the near-Aleppo build stops at a text that it does not know.
- **2 Samuel 16:23:** the case `2S16-23` of `in/near-aleppo/qere-without-ketiv-mam-notes-en.json` and of
  `in/near-aleppo/qere-without-ketiv-readings.json`, and note 1 at this verse in `in/near-aleppo/doc-note-review.json`.
- **Psalms 17:14 and 39:13:** note 1 at each verse in `in/near-aleppo/doc-note-review.json`.
- **Psalm 39:13:** the row at this verse in `gh-pages/sheva-dagesh-editions/`, whose doc-note comes from MAM's data when
  `py/main_sd_editions.py export-comparison` is run by hand.
- **Leviticus 3:17 and Psalm 27:13:** the items on them in issues #425, #427 and #430 get their ticks only after the
  correction.

Chapter 2's footnote 53, on the legarmeh, also has six links with a right label and a wrong address. They are in #413, and
are no part of the change that its page proposes.

## How the evidence was made and checked

Claude Opus 5.6 sessions gathered it on 2026-12-28 and wrote the pages on 2026-12-29. The page on Ecclesiastes 1:17 was
revised four times on 2026-12-30, after Ben's questions about it. In the morning he asked, among other things, for the
photograph without its color, for the entries of Breuer's *The Biblical Text in the Jerusalem Crown Edition* at all five
places of the noun, and for other places where a vav was joined to the tav after it. In the afternoon he pointed out that
the page looked for a contradicting Masoretic note only beside the place itself, while such a note can stand anywhere in
the codex. He also asked for images that show the margins on both sides and the whole chanted word. In the evening he
looked for the noun in the *Masora Thesaurus*, and found no entry for either of its two forms. Before midnight he found
none for the spelling with one vav either, which MAM has at Ecclesiastes 1:17. He also agreed to drop a related question
that the page had asked: whether the doc-note at Daniel 5:7, and eleven others, lack an exclamation mark. That question
has a page of its own now, as is said above. On 2026-12-31 the page on Ecclesiastes 1:17 took in three details that only a
comment on its issue, #447, had: from which words on the doc-note would need other words if a question mark came, the day
on which Ben looked in Accordance, and a link to chapter 4's list of spellings on Hebrew Wikisource. That page had proposed
one question mark, at the spelling with two vav letters. Ben asked that morning whether both spellings should have one,
and how chapter 4 writes that elsewhere. A survey of its lists found two items that have it, at 2 Kings 17:31 and
Nehemiah 10:13, which the page had overlooked. The survey is in the audit's
[`NEXT-PASS-update.md`](../../doc/intro-doc-audit/NEXT-PASS-update.md), in that day's entry on Ecclesiastes 1:17. Ben then
settled the question, and the page was rewritten to say so.

- **Printed books.** One agent transcribed and translated the passages. A second agent transcribed the same images without
  seeing the first text. Every difference between the two was settled on enlarged images. Ten images have no
  transcription, and no second agent saw them: eight are in English, and two show Psalm 17:14 in printed Bibles.
- **Photographs of manuscripts.** Agents that did not know the questions described what 70 of the 74 photographs show.
  They noticed all of the seven images planted among them with a wrong label, and three false statements about what an
  image shows. The other four photographs, each of a Masoretic note, were transcribed twice. A page says what is seen
  in a photograph as Claude's judgment. Nine of the 74 came in on 2026-12-30, with nothing planted among them. That
  afternoon seven of the photographs were also cut again with more around them, and an agent that did not know the
  question looked at them anew.
- **Photographs that the pages do not show.** At Isaiah 59:19, Psalm 18:2 and Leviticus 3:17 the pages say in words
  what four more manuscripts have, since those photographs are not public. Claude looked at them on the evening of
  2026-12-29, and one of those agents described them too. MAM-private has a record of them.
- **What the page on Ecclesiastes 1:17 says of BHQ and the *Masora Thesaurus*** comes from Ben, who looked them up in
  Accordance. Claude has seen neither.
- **The page on the twenty doc-notes** shows no image. Its Masoretic notes are those of Breuer's entries on the twenty
  places in *The Biblical Text in the Jerusalem Crown Edition*. A second agent transcribed these entries without seeing
  the first text, and the two agreed on every note, place and page. The generator checks the notes against the characters
  that `printed-passages.json` declares for the book's entries. Its counts, of the doc-notes and of the exclamation marks
  in the Introduction's lists, were made by script on 2026-12-31, after that day's change at Ecclesiastes 1:17. Later that
  day a question from Ben about #448 led to a correction in the English of three notes. At Ruth 2:13 and Daniel 7:24 the
  note has no vav before `חס׳`, and so says only “nowhere else defective”. At Nehemiah 11:26 it has one, and says two
  things: “nowhere else [does this word occur], and [it is] defective”. That is Ben's choice of the same day, and the page
  on Ecclesiastes 1:17 has it too, for the codex's notes at 2:8 and 11:9.
  [`doc/masoretic-note-nowhere-else.md`](../../doc/masoretic-note-nowhere-else.md) has the sources.
- **What the pages say of WLC and UXLC** comes from the data files in `in/wlc412/` to `in/wlc422/` and `in/UXLC-39/`, and
  from UXLC's change records in `in/UXLC-misc/all_changes.json`.
- **The pages' statements** were checked against the sources by agents that had not written them, once in a first draft and
  again in their later words. The sentences that were added on the evening of 2026-12-29, on manuscripts that had not been
  seen before, rest on the agents' descriptions of the photographs. One agent read the first draft of every page as a
  newcomer would. On the afternoon of 2026-12-30 an agent that had not worked on the page on Ecclesiastes 1:17 compared its
  statements with the sources and its captions with the images. Each point that the agent raised was checked in its source
  before the page was changed.
