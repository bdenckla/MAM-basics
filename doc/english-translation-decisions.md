# Decisions governing the English translations of MAM's doc-notes and introduction

State: live. Written by Claude (Opus 5.6) on 2026-12-22, from Ben's answers that day.

This file holds the decisions that both translations share or are likely to, and the ones about the
doc-notes. The introduction's plan is [PLAN-english-intro.md](PLAN-english-intro.md), and the
doc-notes' is [PLAN-english-doc-notes.md](PLAN-english-doc-notes.md), which Ben approved on
2026-12-22 and closed on 2026-12-30.

## Technical terms stay in unpointed Hebrew, with a transliteration on hover

Ben, 2026-12-22:

> Regarding the topic of technical terms transliterated vs kept in unpointed hebrew: I think it was mentioned above that I'm leaning towards unpointed hebrew for doc-note translations, and I'd like to (a) record that as the decision of record (although with hover-transliterations) (b) extend that policy to the introduction translation as well. I'd also like to mention that I think the BHQ Book of Job review is the best precedent here, unless I'm misremembering.

So this is the decision of record for both translations. The Hebrew names of accents, points and
other marks, and the Masorah's other technical terms, appear in the English as unpointed Hebrew, and
hovering over a term shows its transliteration. MAM-basics#258 asked the question for the doc-notes.
The name of the Yemenite codices, תיג׳אן, has a hover that says what they are: see its own section
below.

**The precedent** is the BHQ Job review, as Ben remembered. Its prose writes דחי, טרחא, געיה, מקף and
the names of vowels in unpointed Hebrew, as in "ב lacks געיה in μL" on
`gh-pages/book-of-job/jobn-details/0520.html`, and `doc/boj-quirkrec-comments.md` states its rule.
None of its terms has a transliteration on hover, so that part is new.

**Applying it:**

1. Write each term as a `$` placeholder, as `py/mb_author/author.py` does, so that one table gives its
   Hebrew and its hover. Ben suggested placeholders in MAM-basics#258 on 2026-04-07.
2. The Hebrew keeps the font of the text around it, as `author.unpointed` renders it. The hover's
   spelling is the house transliteration that the `hebrew-prose` skill gives.
3. For a plural, pluralize an English noun, as in "געיה marks". Ben's comment of 2026-04-07 on
   MAM-basics#258 gives this practice too.
4. The Chapter 4 pilot's table of terms, which Ben reviews with the chapter, shows which words count
   as technical terms.

**On paper and Kindle**, where a reader may have no hover, the edition needs a printed list of the
terms with their transliterations. Ben, 2026-12-22, of that list:

> Good point. This can be handled in front matter or back matter.

**Not yet converted:** the excerpts of the introduction already on the site, most of which
transliterate their terms. They are to be converted as they join the introduction's edition.

## Sigla appear as they do in the Hebrew, with a hover in the reader's language

Ben, 2026-12-22, of how sigla appear in English, the presentation question of MAM-basics#257:

> I would lean towards presenting them exactly as they appear in the Hebrew, but I would suggest that they have hover-translations appropriate for an English-speaking audience. I also suggest that in the Hebrew, they have hover-expansions added appropriate for Hebrew readers. E.g. Aleppo Codex is the hover for א in the English context but כתר ארם צובה (or however it is spelled) would be the hover for א in the Hebrew context.

Ben calls this a leaning and suggestions, so it is the direction for new work until he says
otherwise. A siglum keeps its Hebrew spelling in the English, unchanged. Its hover in the English is
an English explanation, and its hover in the Hebrew is a Hebrew expansion. For א, the hovers are
"Aleppo Codex" and כתר ארם צובה, which is how the introduction's appendices spell it.

**Whole-word sigla are translated.** Ben's November instruction, that a doc-note's דפוסים be
translated as "the printed tradition", met this direction, so decision 328-7 asked whether a siglum
that is a whole word also stays in Hebrew. He answered 7A at 08:40 New York time on 2026-12-22, in a
message that was, whole, "4A 5A 6A 7A". Whole words are translated, and letters and abbreviations stay
in Hebrew:

- The letters and abbreviations, such as א, ל and מג״ה, stay in Hebrew with their hovers.
- The whole words, such as דפוסים, קורן and ברויאר, become "the printed tradition", Koren and Breuer.
  They are part of the note's sentence and take prefixes such as ב and ו. Since 2026-12-30 one whole
  word, the name of the Yemenite codices, stays in Hebrew, as the next section says.
- For example, a note that says `=ל ובדפוסים` becomes "MAM has the same as ל and the printed tradition".

So the instruction of 2026-11-18 stands, in the `hebrew-prose` skill's `references/terminology.md`,
"MAM's דפוסים is "the printed tradition"". The choice not taken, 7B, kept every siglum in Hebrew.

- [sigil-decoding.md](sigil-decoding.md) is the authority for what each siglum means, and the
  introduction's appendices are the first source for its Hebrew expansion. Keep one table with both
  hovers for each siglum.
- The Hebrew hovers are new work. On 2026-12-22 the doc-notes on MAM-with-doc's pages give sigla no
  hover.
- On paper and Kindle, the printed list covers the sigla too.

**A siglum in a quotation looks like any other siglum.** Yeivin's and Breuer's books set their sigla in a
type of their own. At Daniel 3:5 the English had most of Breuer's in bold, as the Hebrew did, until 2026-12-30.
That day, question 96-6 on a decision page asked how our two Hebrew editions should show the sigla of such
quotations, and said that the English needs nothing like it: a siglum there stands out already, as Hebrew
letters among English words, and shows its source's name on hover. Ben's answer, “96-6B”, was a monospaced
font for MAM-with-doc and the near-Aleppo edition, so the bold left the English.

## The name of the Yemenite codices stays in Hebrew, and its hover says what they are

MAM calls the Yemenite codices of the Bible תיג׳אן, and one of them a תאג׳, the Arabic for a crown. Until
2026-12-30 the English of both translations transliterated the two words, with a bar over each long vowel.
Ben, that day:

> I don't like the over-bars in tījān, i.e. I don't like the technical transliteration style. I would prefer to just leave it in Hebrew, possibly with a hover explanation of what it is (not just a transliteration, i.e. don't just hover-explain it as tījān  or tijan).

So this name is an exception to the two sections above: it is a whole word that is not translated, and a term
whose hover is more than a transliteration.

1. **An English text writes it as a term:** `$tijan`, or `$taj` for one codex. `$al_taj` is אלתאג׳, the Aleppo
   Codex's name in Arabic, which both translations have in a quotation.
2. **Its hover says what it is,** and only then gives the word in plain Latin letters: “Yemenite manuscripts of the
   Bible, known for their accuracy (tijan, Arabic for “crowns”)”. `EXPLANATIONS` in `py/mam_intro/terms.py` has the
   hovers of the three.
3. **It always has its geresh.** The introduction's Hebrew nearly always has the geresh in תיג׳אן, and the
   doc-notes' Hebrew seldom does.
4. **A book's title keeps a transliteration, without the bars:** *Maḥberet ha-Tijan*, and *Keter Torah, Taj*.
5. **No transliteration of ours has a bar over a vowel.** Bars stay only in the title of an article, Weinberg's
   “The Qamāṣ Qāṭān Structures”, and where the Hebrew itself has them, as in the Latin word cōdex.

Both translations were brought to this the same day, and so were the pages that show a single doc-note. This
site's copy of the introduction's English abstract, whose words are English Wikisource's, still has “Taj”.

## Words stand between a siglum and its Hebrew

In the Hebrew, a siglum and the word that it has often have only a sign between them, as in `ל=X`. In an
English line the sign shows no direction, so the order of the Hebrew on its two sides is challenging to follow.
Ben, 2026-12-28:

> I'm noticing that many (though perhaps not all) cases stem from the following problem: Hebrew of different sorts, e.g. a sigil, a word (or worse, a phase) of pointed Hebrew, a word like מקף, are separated by only punctuation from each other. E.g. typically a sigil (or comma-separated sigil list) is only separated from a span of pointed Hebrew by an equals sign. And this punctuation has neutral direction (maybe not always literally neutral in terms of BiDi but in terms of reader perception).
>
> So what if we tried to avoid such situations by, for example, always using "has" or "have" or "has the same as" instead of equals. Phases like "(מקף)" could be expanded to "(with a מקף)" or similar.

This is a choice of notation, and the signs that the English had until then were a choice too. Ben said of them
that day, “it is certainly not a bug”, and of the situation, “it is challenging”.

A session tried his idea on both translations, and asked four questions on a decision page, each with a
recommendation. Ben answered all of them at 19:44 New York time. His whole message:

> I concur with all of your recommendations.

| Number | Question | Answer | Choices not taken |
|---|---|---|---|
| 83-1 | In the introduction's English, should a word or an equals sign join a siglum to its Hebrew? | **D.** A word, as in “ל has …”. Words also stand in place of a slash or a bracket between two sources, and open a bare remark, as in “(with a מקף)” | The equals sign stays. A: a siglum and its Hebrew are two pieces, as they were. B: they are one right-to-left piece. C: everything between two English words is one such piece |
| 83-2 | And in the English doc-notes, a word or an equals sign? | **D.** A word, as in “ל has …” and “MAM has the same as ל”. This changes 347-2 of the doc-notes' plan | The equals sign stays, as in A or B of 83-1 |
| 83-3 | May two skills take two texts on this? | **A.** Yes, both. A page copies a translation's line with its markup, says `decision-pages`. An English word stands between two pieces of Hebrew of different sorts, and what is one item is one right-to-left piece, says `references/rendered-prose.md` of `hebrew-prose` | B, only the first text; C, neither |
| 83-4 | Should the 30 Hebrew words, quotations and sigla that are out of order inside be put right? | **A.** Yes, all 30 | B, no |

So the policy is:

1. **An English word stands between a siglum and its Hebrew,** and between any other two pieces of Hebrew of
   different sorts where a word improves the English. Each translation's README has its wordings, under “Words for
   the notation”: `MAM-doc-notes-en/README.md` and `in/mam-intro-edition/README.md`.
2. **The signs ? and ! stay** beside their siglum, each with a hover, and so does the introduction's asterisk.
3. **Each lemma stays where it is.** At 1,378 places a doc-note's lemma stands right beside a siglum, and only its
   color and size part the two.
4. **What is one item is one right-to-left piece,** such as a quotation of several words, a word with a plus sign
   in it, or a siglum with its brackets.

Both translations were brought to this policy the same day, and so were the renderings of single doc-notes that
“The English of single doc-notes”, below, lists.

## WLC and UXLC for המקליד and הקלדה

MAM's notes have two common nouns for the digital transcription of the Leningrad Codex from which MAM
began: המקליד, “the transcriber”, and הקלדה, “the transcription”. At first the doc-notes' English
translated each as it stands. Ben, 2026-12-26:

> […] I have always felt this terminology is unnecessarily confusing in the Hebrew, and though I don't think we should contemplate a change to the Hebrew (at least not at this time), perhaps we can improve the situation in the English.
>
> […] in the context of citing WLC version numbers, I find it hard to see why we don't just call this edition "WLC". Not only are "the transcriber" and "the transcription" weirdly generic, but also it is weird the way we alternate between them.

He answered four questions about it the same day, and [PLAN-english-doc-notes.md](PLAN-english-doc-notes.md)
has them, as 63-1 to 63-4. So the policy is:

1. **Both words are “WLC”,** the Westminster Leningrad Codex, with a version where the Hebrew gives one:
   “WLC 4.14”.
2. **“UXLC” stands where only UXLC can be meant.** The Unicode/XML Leningrad Codex began from WLC 4.20,
   and has corrected words and added notes since. Two doc-parts could mean either, as far as WLC 4.20 and
   4.22 could show: Psalms 18:7 has “UXLC”, and Zephaniah 3:17 “WLC”. WLC 4.12 to 4.18, which came that
   evening, bear both out.
3. **WLC may itself correct, remark and decide,** as other editions do in the English: “WLC corrected it
   without remarking on it”.
4. **A version that the Hebrew leaves out goes into square brackets,** if what the doc-part says is not
   true of the newest WLC: “WLC [up to version 4.20]”. A note that WLC has since dropped gets the last
   version that has it: “WLC’s note [up to version 4.14]”.
5. **Each “WLC” and “UXLC” of a doc-note has a hover,** which says what the Hebrew has. The introduction's
   appendices define the two names beside the two Hebrew words.
6. **The siglum ל-מקליד keeps its Hebrew letters,** as every siglum does. Its hover is “the Leningrad Codex
   as WLC or UXLC has it”.

The Hebrew stays as it is.

The policy holds wherever a session translates a doc-note, in chat or in an issue too (63-5, the same
day). So the `hebrew-prose` skill has it in brief, in its `references/terminology.md`, “MAM's המקליד
and הקלדה are "WLC" or "UXLC"”.

The existing translations were brought to this policy the same day: the doc-notes' English, the renderings
of single doc-notes that “The English of single doc-notes”, below, lists, and the introduction's
definition. Elsewhere the introduction needs no change, since its Hebrew says הקלדת וסטמינסטר, “the
Westminster transcription”, which names the edition. Its chapter 3 quotes a doc-note's הערת המקליד and
translates the two words literally, to explain them.

## A shelf mark of St. Petersburg stands without its city

MAM names some manuscripts of the National Library of Russia by the city and a shelf mark, as in
`פטרבורג-EVR-II-C-1`, and so did the English of both translations. Ben, 2026-12-30:

> Please start a session that will investigate the feasibility of dropping, in the English translation, "St. Petersburg" from manuscript identifiers like "St. Petersburg EVR II C 1", leaving only "EVR II C 1". Perhaps at some point in the future the Hebrew equivalent could be dropped, but I don't want to "go there" now. For one thing I'm a little afraid of BiDi issues since this would change the string from starting with a Hebrew letter (פ) to starting with a Latin one (E).

The session tried it in a copy of the repository, and asked question 108-1 on a decision page: should our
English leave out the city, and where? Ben's whole answer that evening was “108-1A”, the option that the
session recommended. So the policy is:

1. **The text has the shelf mark alone,** “EVR II C 1”, in the doc-notes and in the introduction's chapters.
2. **The city stays where a name is explained:** in the hovers and the tables of sigla, as in “St. Petersburg
   EVR II B 10 (Torah)” for ל3, and in the introduction's list of manuscripts, as in “Ms. Saint Petersburg, EVR
   II B 8”.
3. **In a doc-note, “EVR” has a hover,** which names the library and the city, and says that MAM's notes
   usually name the city too.
4. **A manuscript of another city keeps its city,** as in “Cairo 13”, since only a number would be left without
   it.

The choices not taken: B, the same with no hover; C, no city anywhere, not even in the tables of sigla and the
list of manuscripts; and D, the city everywhere, as it was.

What the session found, counted at `3fad8ec7d`:

- The city stood 98 times in the doc-notes, in 75 doc-parts, before 15 different shelf marks, and twice in
  chapter 3 of the introduction. At one of the 98, Deuteronomy 16:2, the Hebrew has no city, and the English had
  added it.
- Without the city, each shelf mark still names one manuscript. Nothing else in either translation has EVR in its
  name, apart from that library's Leningrad Codex.
- Six of the 15 are not in the introduction's list of manuscripts, so without the hover neither translation
  would say where they are: EVR I B 59, EVR I B 85, EVR II B 26, EVR II B 81, EVR II B 93 and EVR II B 115.
- BHQ on Job, Golinets (2013) and Yeivin's *Introduction to the Tiberian Masorah* name the city where they
  explain a manuscript's name, and not at each mention.

[The results page](https://claude.ai/artifact/8ZuFqvVKEdkeND5es5QRzG), private to Ben, has the rest.

Both translations were brought to this at once, and so was the one single doc-note that had the city, in
`doc/intro-doc-audit/human-review.json`. Two pages of `gh-pages/intro-doc-evidence/`, on Numbers 22:5 and
Deuteronomy 5:13, keep the city in a doc-note's English that they quote as it was. The Hebrew stays as it is.

## Quoted notes on a qere without a ketiv, or the reverse, have no explanation

Where a doc-note quotes a Masoretic note, the English as a rule puts a translation after it, in square brackets
and quotation marks. A note that says that a word is read aloud but not officially written, or officially written but
not read aloud, has none. Ben began with the one at 2 Samuel 8:3 on 2026-12-29, pasting the opening of the English
doc-part:

> spawn a session removing the explanation "is read and not written" in ל-קרי, ק-קרי, ש1-קרי, או״א(97) have “פְּרָֽת קרי ולא כתב” [“is read and not written”]

Six other places had an explanation of this kind: the doc-notes on 2 Kings 5:18 and on Ruth 3:5, 3:12 and 3:17,
and the items on Ruth 3:5 and 3:17 in chapter 5 of the introduction. Question 91-1, of the same day, asked whether
they should lose it too. Ben chose option A:

> remove all six, as you recommend. we assume a reader for whom קרי and כתיב (and those words connected by ולא as in "כתב' ולא קרי'") are comprehensible when left in Hebrew. In addition, the seemingly-simple-but-in-fact-not-so-simple meanings of "read" and "written" in this context require fairly expert interpretation, i.e. putting them in English doesn't do a whole lot to help the beginner anyway. ("Read" meaning more like "recited" or "read out loud" or "in the oral tradition" and "written" meaning more like "written in unpointed scrolls or in the body-text (as opposed to the margins) of pointed codexes".

So none of the seven places has an explanation now, and no such note that is translated later gets one. Two things
stay, as the page with the question said:

1. **The translation of MAM's own words.** “Read aloud but not [officially] written” translates נקרא ולא נכתב in
   the doc-notes, and “[read aloud but not [officially] written]” translates [קרי ולא כתיב] in the two items of chapter
   5. Until 2026-12-31 both were “read and not written”: see the next section.
2. **The translation of other quoted notes,** such as “no other is defective” at Jeremiah 49:8, and
   “the קרי is עבדך” at Ezra 4:11, where a word is written in one way and read in another.

## “Read aloud but not officially written”, “officially written but not read aloud”

Question 111-1, of 2026-12-31, asked which places should follow Ben's definitions of ketiv and qere. Its page proposed
to leave the English of two phrases as it was, for a word that has only a qere or only a ketiv. Ben changed them in
three messages of that day:

> add "aloud" to “Read but not written” and “written but not read”, yielding “Read aloud but not written” and “written but not read aloud”

> Can't vav mean both "and" and "but", depending on context?

> in addition to the "and" vs "but" question, I feel that it would be useful to insert "officially" in these two short-form definitions, i.e. "read aloud but not written" becomes "read aloud but not officially written" and "written but not read aloud" becomes "officially written but not read alound"

So the policy is:

1. **“Aloud”** is part of what נקרא and קרי mean here, as Ben explained on 2026-12-29, in the section above. A
   translation has it without brackets.
2. **“But”.** Both translations had “and” in these phrases, as the English of the ו of ולא. A ו is “and” or “but” by its
   context, and here the context asks for “but”: one would expect a word that is read aloud to be written, and a word
   that is written to be read aloud. Likewise נקרא ולא מיתרגם, which chapter 3 quotes from the Mishnah, is “read but not
   translated”. Where ולא sets what is so against what is not so, “and not” stays, as in
   `with a $xiriq and not with a $shewa`.
3. **“Officially”** says what “written” means here. Ben's words of 2026-12-29, in the section above, are “written in
   unpointed scrolls or in the body-text (as opposed to the margins) of pointed codexes”. The Hebrew has no word for it,
   so a translation has it as `{{added|officially}}`, in gray square brackets, by decisions 87-3 and 87-4. The site's
   own prose has it without brackets.

So in both translations נקרא ולא נכתב and [קרי ולא כתיב] are “read aloud but not [officially] written”, and the reverse,
which is נכתב ולא נקרא, is “[officially] written but not read aloud”. Chapter 2's “the כתיב, which is not read” is said
of every ketiv, and stays.

Everything was brought to this the same day: six doc-notes, and a seventh, at 2 Samuel 8:3, whose שאינה נכתבת is
“which is not [officially] written”; 13 places of the introduction, 11 of them in chapter 5; the single doc-notes in
`doc/intro-doc-audit/human-review.json` and in
`in/near-aleppo/qere-without-ketiv-mam-notes-en.json`; the English of what the evidence page on 2 Samuel 16:23 quotes;
and the site's own prose. The Hebrew stays as it is. The definitions themselves are in the `hebrew-prose` skill's
`references/terminology.md`, “Ketiv and qere”.

## “aka” joins two names of one sign

Ben, 2026-12-29, with an example from the introduction's chapter 2:

> please spawn a session regarding my preference for "aka" rather than "or" in contexts such as "a מתג (or געיה)". My issue with "or" is that it could suggest that these are two alternative signs, rather than what they are, which is two alternative names for the same sign.

So in both translations “aka” joins two names of one sign, and “or” joins two signs, as in “גרש or גרשיים”. Where
a word such as “called” already says that they are names, “or” may stay. Chapter 3 has such a place, on the געיה:
`also called “מאריך” or “מעמיד”`.

Four places of the introduction were plain, since the Hebrew has only parentheses there and “or” was the
translation's own. They were changed the same day:

| Place | It had | It has |
|---|---|---|
| Chapter 1, on the documentation of the text | a געיה (or מתג) | a געיה (aka מתג) |
| Chapter 2, on a חטף קמץ in the Aleppo Codex | a קמץ קטן (or קמץ חטוף) | a קמץ קטן (aka קמץ חטוף) |
| Chapter 2, on a prayer book that marks the stress | a מתג (or געיה) sign | a מתג (aka געיה) sign |
| Chapter 5, a footnote on קמץ קטן in the section on Psalms | a קמץ קטן (or קמץ חטוף) | a קמץ קטן (aka קמץ חטוף) |

The doc-notes have no such place: none of the 91 uses of “or” in their English joins two names of one sign.

At 20 more places of the introduction “or” joined two names of one thing, but each raised a doubt. At five the thing
was a sign, but the Hebrew itself has או, or the words are a quotation of Yeivin. At 15 the thing was a manuscript, a
transcription or a song. A session asked two questions on a decision page. Ben answered the same day:

> 88-1B and 88-2A but 88-2A should reflect the decision of 88-1B in that usually the meaning of "or" is clear in the case of manuscripts and editions. While I don't mean to *forbid* the use of aka in the context of a manuscript or edition, I think it would rarely, if ever, be needed.

| Number | Question | Answer | Choices not taken |
|---|---|---|---|
| 88-1 | Should “aka” also replace “or” at these 20 places? | **B.** Only at the five with a sign | A, at all 20, which Claude recommended; C, at none of them |
| 88-2 | May the `hebrew-prose` skill take a text with the rule? | **A.** Yes, with what he says here of manuscripts and editions | B, no |

So “aka” joins two names of one sign whatever word the Hebrew has. The five places were changed the same day. The one
in chapter 5 has the words that chapter 3 has for the same sign:

| Place | It had | It has |
|---|---|---|
| Chapter 2, the item on the 14 verses | “מרכא כפולה” or “תרי טעמי” or “תרין חוטרין” | “מרכא כפולה” aka “תרי טעמי” aka “תרין חוטרין” |
| Chapter 2, the item on the 16 verses | “קרני פרה” or “פזר גדול” | “קרני פרה” aka “פזר גדול” |
| The same item, on the conjunctive | “ירח בן יומו” or “גלגל” | “ירח בן יומו” aka “גלגל” |
| Chapter 2, in a quotation of Yeivin | פסק, or פסיק, is a vertical line | פסק, aka פסיק, is a vertical line |
| Chapter 5, on the inverted נ | the inverted, or set-apart, נ (׆) is found | the inverted נ (׆), also called מנוזרת (“set apart”), is found |

At the other 15 places, one in chapter 2, one in chapter 3 and 13 in the appendices, “or” stays. “Aka” is allowed
between two names of one manuscript or edition, but it is rarely, if ever, needed there. The skill has the rule in
`references/terminology.md`, “Two names of one sign take "aka", not "or"”.

## No explanation follows רפה, and what only the English has is gray

The doc-notes' English had “[soft]” after the term רפה at 21 places, and “[silent]” at one more. The Hebrew has
neither word. Ben, 2026-12-29, of “the ד is רפה [soft]” at Proverbs 6:5:

> Do the square brackets indicate something added in the English, i.e. not present in the original? Why is it felt that a translation of רפה (rafeh) is needed? I'm not sure a translation is needed, and if one is needed, I would prefer "without dagesh" to "soft", I think.

A session asked three questions on a decision page, each with a recommendation. Ben answered them at 12:26 New York
time:

> Follow your recommendations for 87-1 and 87-2. For 87-3, I choose B rather than your recommendation. I assume that the gray will be implemented via a `class` whose name gives some indication of the semantics, and that `class` will be styled gray? That has the advantage (perhaps not currently present?) of having semantic encoding of the distinction between the two types of square-bracketed material.

A fourth question was about the introduction. Its English had eleven square brackets that its Hebrew does not have, and
they were black, as the Hebrew's own brackets are. Ben answered at 17:06 New York time on the same day: “87-4A”.

| Number | Question | Answer | Choices not taken |
|---|---|---|---|
| 87-1 | What should follow רפה where a doc-note says that a letter is רפה? | **A.** Nothing | B, “[without a דגש]” after it; C, “without a דגש” in place of it; D, nothing in the line, and the meaning in the hover; E, “[soft]”, as it was |
| 87-2 | What should the English have where it says “soft” without brackets? | **A.** The term רפה | B, what the letter lacks; C, “soft”, as it was |
| 87-3 | Should the doc-notes' first page say what square brackets mean? | **B.** Yes, and the brackets that the English adds are gray | A, a line on the first page alone, which Claude recommended; C, nothing |
| 87-4 | Should the eleven brackets that the introduction's English adds be gray too? | **A.** Yes, as in the doc-notes, without the words “Added in translation:” | B, gray, with those words; C, black, as they were; D, the seven that only translate or transliterate a word taken out, and the other four gray |

So the policy is:

1. **The term רפה stands alone,** as other terms do, with its transliteration on hover. “Soft” stands for it in
   neither translation. It does not stand for רפויה or רפות either, which say of a letter that it is רפה.
2. **What only the English has is gray, in square brackets.** Both translations write it as `{{added|…}}`, and on the
   pages its class is `added`.
3. **This site's own remarks and images in the introduction also say “Added in translation:”,** by its decision 337-1.
   Chapter 2 has four such remarks, which are written as `{{added remark|…}}`, and three such images, which are
   written as `{{added image|…}}`.
4. **Any other square bracket in the English is one that the Hebrew has,** such as “[after correction]”. In the
   doc-notes, `check` counts them on both sides. In the introduction, a comparison of the two sides of its pages on
   the day of the decision found two exceptions. For the second such word of a verse, the Hebrew types the number right
   after the verse, as in כו,ז2, and the English has “(26:7) [2]”. There are 17 such numbers. And at three places the
   Hebrew has only the closing bracket of a pair, and the English has both.

That day the data of the doc-notes had 204 additions, apart from the sigla of the next section. Six of them, each the
translation of a quoted Masoretic note within one of the Hebrew's own square brackets, had parentheses until then, and
have square brackets now, as the others do.

Three more things changed with 87-4:

1. In note 14 of chapter 1, Ibn Ezra's two phrases stood in translation, each with a word of his Hebrew in the bracket.
   Now his Hebrew stands in the sentence, and the translation is what the English adds.
2. The appendices had a twelfth bracket, “5771 [2011]”. The Hebrew has that year too, without a bracket, so it was no
   addition, and the English now has “5771, 2011”.
3. The audit page had eight such brackets in its translations of the introduction, as in “Ecclesiastes 5:17 [linked to
   4:7]”. They are gray too.

The results page, https://claude.ai/artifact/5bhUnW8s3zhvBa2HshQedS, which is private to Ben, shows the passages whole.
Its findings, in short:

1. **“Soft” did not fit.** At six of the 21 places the letter is ל, ש, נ or ק, which does not have a hard sound and a
   soft one. At Genesis 26:15 the doc-note itself says what the term means: that there is no דגש in the letter ל.
2. **The square brackets of the doc-notes.** Of the 204 additions, 109 translate quoted words, such as those of a
   Masoretic note, 25 say which versions of WLC a doc-note is about, 14 begin with “that is”, and 56 are other words. Of
   the Hebrew's own 159 pairs, the English has 154. Four, at Numbers 10:35 and 22:17, only fill in the letters of a
   word, as in בוא[ו]. The fifth is in a doc-note on a seder, before Numbers 18:25, that our pages leave out.
   [square-and-round-brackets-in-doc-notes.md](square-and-round-brackets-in-doc-notes.md) says what the 159 are for.
3. **Curly brackets are almost only in the Bible's text.** With his answer to 87-3, Ben asked whether they are used, “in
   case we need some other kind of bracketing in the future”. They stand around the letter that names a parashah break:
   the text of MAM-with-doc has {פ} 1,571 times and {ס} 1,982 times. One doc-note has a pair, at Deuteronomy 20:1. It
   quotes {ס}, the sign with which Dotan's edition, *BHL*, marks a doubtful seder, and our pages leave that doc-note
   out too. The introduction quotes the same sign in a footnote of chapter 3. It also has the sign of a parashah break
   once in chapter 2 and twice in chapter 3. Its samples of wikitext have curly brackets as well.

## A quotation of *Meʾorot Natan* names its siglum

In the Torah, MAM's doc-notes quote *Meʾorot Natan* between the signs < and >, at 124 places
([angle-brackets-in-doc-notes.md](angle-brackets-in-doc-notes.md) lists them). Most of the quotations
are a question about the Aleppo Codex that Jacob Saphir sent to Aleppo in 1857, with the answer of Menashe Setihon,
who looked in the codex. So at Exodus 28:20 the Hebrew has `<סגול? לא כן אלא צֵרי>`. On 2026-12-29 Ben asked for an
explanation of the signs, which were new to him. The session that gave it asked, as question 90-1 on a decision page,
whether and where the English should explain them. He answered at 12:47 New York time:

> Regarding 90-1, to me the problem with angle-bracketed phrases such as סגול? לא כן אלא צֵרי and its translation stems from the fact that to me, a "א(ס)=" or "א(ק)=" is missing, i.e. the reader has to do too much work to understand what the angle-bracketed phrase refers to in the preceding sigil list. So ideally we'd fix that in the original but that would probably be to many places (though you are not clear whether in counts such as "wherever Meʾorot Natan is quoted, at 124 places." you're including cases where "א(ק)=" is present). So for now I'd say 90-1C is the closest but instead of
>
> <[Saphir asked:] with a סגול? [Setihon answered:] Not so, but with a צירה
>
> I'd suggest
>
> <[א(ק):] with a סגול?  Not so, but with a צירה
>
> (removing "[Setihon answered:]")

| Number | Question | Answer | Choices not taken |
|---|---|---|---|
| 90-1 | Should the English edition explain the signs < and >, and where? | **C, with the siglum instead of the words.** In each doc-note, the siglum stands before the question, and nothing before the answer | A, in the key to the doc-notes and in a hover at each quotation, which Claude recommended; B, in the key alone; C as it was asked, with “[Saphir asked:]” and “[Setihon answered:]”; D, nowhere |

As the message says, the count of 124 did not show how many of the places already had a siglum. This does:

| What the Hebrew has | Places | The English |
|---|---|---|
| The siglum inside the signs, as א(ס)= | 61 | The same: “<א(ס) has a צירה? Yes>” |
| The siglum, or the title of the book, in the words before the quotation | 7 | The same, with nothing added |
| The siglum only in the list of sources before the signs | 49 | The siglum added inside the signs that day: “<[א(ס):] with a רביע? Not so, but with a זקף קטן>” |
| No such siglum: the list has א(ק) instead | 7 | א(ס) added inside the signs, by decision 90-4 below: “<[א(ס):] with a סגול? Not so, but with a צירה>” |

So the policy is: **a quotation of *Meʾorot Natan* has its siglum inside the signs, unless the words before the
quotation name the source.** Where the Hebrew leaves the siglum out, the English adds it, as `{{added|{א(ס)}:}}`.

The last seven places are Exodus 28:15, 28:18, 28:20, 28:41, 32:2, 32:3 and 33:11. Ben's example has א(ק), Kimchi's
notes, as the list there does, but the words are Saphir's and Setihon's. So the session asked about them, and about
MAM's Hebrew, on the same page, with a recommendation for each question. Ben answered at 16:58, New York time, on the
same day:

> I concur with all of your recommendations on the decision page

| Number | Question | Answer | Choices not taken |
|---|---|---|---|
| 90-3 | Should Avi be asked about the siglum at the seven? | **A.** Yes: item 11 of #424 asks whether the list should have א(ס,ק) | B, no |
| 90-4 | Which siglum should the English add at the seven, for Saphir's list or for Kimchi's notes? | **A.** א(ס), which says whose words they are | B, א(ק), which matches the list; C, nothing until Avi has answered |
| 90-5 | Should MAM's Hebrew get the siglum too, where it is missing? | **A.** Yes, if Avi agrees: item 12 of #424 asks whether Ben's bot should add it | B, yes, without asking Avi; C, no |

Where MAM's Hebrew gets the siglum, the English says “א(ס) has …”, without brackets, as at the 61. Hebrew Wikisource
already had it at four of the 49 on 2026-12-29: Genesis 41:50, Exodus 21:35, Numbers 21:4 and Deuteronomy 2:10. The
data here still had the text of 2026-12-21. Question 90-2 was about the signs themselves:
“[Quotations have single guillemets](#quotations-have-single-guillemets)”.

## Abbreviations have true gershayim and a true geresh

Ben, 2026-12-22, in his first input on Chapter 4 of the introduction:

> Please use true gershayim not ASCII double quote in abbreviations such as כתי"ל. This holds for the Hebrew side as well as the English. MAM doc-notes in MAM-with-doc are a precedent. I.e. we treat ASCII double quote as a convenient encoding (convenient for the person inputting/typing), not a literal request for an ASCII double quote. In fact, we treat it as a "shorthand" for Unicode HEBREW PUNCTUATION GERSHAYIM.

So a page shows כתי״ל on both sides, while its source may keep the ASCII double quote. In the
introduction's edition, `py/mam_intro/gershayim.py` makes the change as the page is written. A double
quote that marks a quotation is no abbreviation's, and stays as it is.

An ASCII apostrophe that abbreviates, as in עמ', stayed as it is typed until 2026-12-29. That day Ben
asked another session to

> spawn a session investigating whether we can tell, with low change of false positives, when ASCII single quote (apostrophe) is being used as a shorthand for Hebrew punctuation geresh, as in both uses in "with the note ית' י'". (We do something similar, treating many (but not all!) cases of double quote as shorthand for Hebrew punctuation gershayim.)

The new session, 89, found that a program can tell.
[geresh-typed-as-apostrophe.md](geresh-typed-as-apostrophe.md) keeps the findings. Session 89 asked
two questions on a decision page, each with a recommendation, and Ben answered at 13:17, New York
time:

> I concur with both of your recommendations on the decision page.

| Number | Question | Answer | Choices not taken |
|---|---|---|---|
| 89-1 | Should our pages have a true geresh where MAM types an apostrophe for one? | **A.** Yes, in the introduction and in all our pages of doc-notes | B, yes, but only in the introduction and the English doc-notes; C, no |
| 89-2 | Should the Hebrew doc-notes also have true gershayim in the 364 abbreviations that still have a typed double quote? | **A.** Yes, by the rule that the introduction and the English doc-notes use | B, no: keep the closed list that MAM-with-doc had |

So the policy is:

1. **On our pages of the introduction and of the doc-notes, an abbreviation has a true geresh or true
   gershayim,** in the Hebrew and in the English. The Hebrew doc-notes are in MAM-with-doc and in the
   near-Aleppo edition. `py/mam_intro/geresh.py` and `py/mam_intro/gershayim.py` tell an
   abbreviation's mark from a quotation's by rule, as a page is written.
2. **MAM's text and our data keep the marks as they are typed.** So `he` in `MAM-doc-notes-en/` is as
   it was, and the English may be typed with either sort of mark. MAM-basics#432 asks whether Ben's
   bot should put the true marks into MAM's text now and then.
3. **A new word is judged when it comes.** `out/geresh-words.json` lists the words that have a geresh
   on these pages, and the quotations whose closing mark could pass for one. So the diff of a refresh
   from Wikisource shows what the rule did with text that is new to it.
4. **After a word's last letter, a mark is gershayim too at three kinds of places,** since 2026-12-30.
   MAM's quotations from *Meʾorot Natan* have it there, as in `בק" [בקו"ף]` at Numbers 22:17, “under the
   qof” ([angle-brackets-in-doc-notes.md](angle-brackets-in-doc-notes.md), “What Ben decided”).
   `py/mam_intro/gershayim.py` names the three. It goes by what stands around the mark. So where our
   English quotes such a word by itself, the English has the true mark typed, as in `{h:הפ״}`.

## Quotations have single guillemets

Around a quotation, such as the words that a manuscript has, MAM's Hebrew types the signs < and >, and the English
keeps them. They stand for the single guillemets ‹ and ›, which MAM has too, at ten places
([angle-brackets-in-doc-notes.md](angle-brackets-in-doc-notes.md)). On 2026-12-29 a decision page asked whether our
pages should show guillemets for the typed signs, and at first the Hebrew doc-notes were to keep those. Ben wrote at
12:51, New York time:

> Why do you say "The Hebrew doc-notes would still have < and >"? Why wouldn't we use true single guillemets in both Hebrew and English? What does this have to do with whether Taamey D supports them? Yes, it would be nice if Taamey D supported them, and we will get around to that, but I don't see that as blocking, since the rendering agent will fall back to a font that does support them, as it does in the handful of cases that use single guillemets already.
>
> Once we decide on this and the geresh punctuation issue, a question confronts us, and should be recorded as its own github issue: should we, while continuing to accept typed shorthands, pursue a policy of replacing them (every once in a while) with their real Unicode counterparts?

So the session recommended guillemets in the Hebrew and in the English, and Ben agreed with it at 16:58, in the words
that “A quotation of *Meʾorot Natan* names its siglum” quotes above:

| Number | Question | Answer | Choices not taken |
|---|---|---|---|
| 90-2 | Should our pages show ‹ and › where MAM has the typed signs < and >? | **A.** Yes, in the Hebrew and in the English | B, no: keep < and > in both; C, “ and ” in the English, and < and > in the Hebrew |

So the policy is:

1. **On our pages of the introduction and of the doc-notes, a quotation that is typed between < and > stands between
   ‹ and ›,** in the Hebrew and in the English. `py/mam_intro/guillemets.py` finds the quotations by rule, as a page
   is written.
2. **MAM's text and our data keep the signs as they are typed.** The last part of Ben's message, on replacing typed
   characters in MAM's text now and then, is MAM-basics#432.
3. **What is no quotation shows as it is typed.** In the introduction that is a web address between the signs, the tags
   of an example of wikitext, and the sign > by itself between a ketiv and its qere, as in בנהר > בנהר פרת.

## References to verses are abbreviated where the Hebrew abbreviates them

Ben, 2026-12-22, in the same message:

> BCV (book-chapter-verse) references that are abbreviated on the Hebrew side appear in full (unabbreviated) form on the English side. Please use analogous abbreviations on the English side.

So the English shortens a reference where the Hebrew does, and as much:

- Where the Hebrew abbreviates the book, so does the English: "2 Kgs. 15:15" for `מל"ב טו,טו`. The
  short names are the ones that the site's prose already uses, the OSIS abbreviations with a period
  where they cut the name short and a space after a numeral. So the Song of Songs, שה"ש, is "Song".
- Where the Hebrew leaves the book out, as in a list under the book's own heading, so does the English:
  "17:12".
- Where the Hebrew writes the book's name whole, so does the English: "Jeremiah 31:17".

Leaving the book out, and not only abbreviating it, is Claude's understanding of "analogous". Ben has
yet to see it on the page.

## Wording that recurs in the introduction

Ben gave three corrections on 2026-12-22, in a session that was no longer working on the chapter and
relayed them. Each holds for every chapter of the introduction.

**הכתר is "the Aleppo Codex".** Ben:

> הכתר should not be translated as (lowercase) "the codex"; IMO it should be The Crown or The Aleppo Codex

He left the choice between the two names open. The English has "the Aleppo Codex", which already stood
for כתר ארם צובה throughout Chapter 4. "The Crown" would be a second name for the same manuscript, and
close to the Jerusalem Crown, an edition that the chapter also names. Where a sentence would repeat the
name too often, "it" or "its" may serve, but not "the codex".

**תיבה is usually "word".** Ben:

> תיבה: often "word" is fine, without worrying about whether an atom or a chanted word is meant

So "word" is the usual English, even where an atom of a maqaf compound is meant, as in "$maqaf after a
word with a conjunctive". This is an exception, for this translation only, to the `hebrew-prose` skill's
rule to name the unit. Write "chanted word" only where "word" would point the reader at the wrong one.
Chapter 4 has two such places, both in its list of Ecclesiastes: 2:1, where the second chanted word of
לכה־נא אנסכה is the third atom, and 4:8, where the first chanted word is the whole of גם־זה. The doc-notes
at the same two verses speak of the same words, so their English has "chanted word" too.

**תיבה מורכבת is "a compound word".** Ben:

> תיבה מורכבת: I think "compound" is better (or at least is our standard) rather than "composite" (we're talking about a maqaf compound, right?

Not quite a maqaf compound. Chapter 4 says תיבה מורכבת of the name at Zechariah 7:2, which MAM has as one
atom, שראצר, and ל as two joined by maqaf. The word has two parts, whichever way it is written. So write
"a compound word", and not "a maqaf compound", which would describe the spelling that MAM does not
adopt. Likewise, שמות מורכבים are "compound names". The title of Yosef Ofer's article in *Textus* 21
keeps his own "Composite Words".

## Existing translations are kept up to date with the policy

Ben, 2026-12-22, of converting the excerpts already on the site:

> Yes, not only in this case but in general, as translation policy evolves, existing translations should be kept up to date.

So a change of translation policy includes the work of bringing the existing translations to it: the
introduction's excerpts and edition, the doc-notes' English, and the pages that translate single
doc-notes. Whoever records a change here also records which translations do not follow it yet.

On 2026-12-22 these did not:

1. The introduction's excerpts on the site, as “Not yet converted” above says.
2. The same excerpts, of which the four that faced their Hebrew had ASCII double quotes in
   abbreviations: 31 in `he_ws_intro_to_mam_gaya_text.html`, 26 in `…_pasleg.html`, 25 in
   `…_qamats_qatan.html` and 3 in `…_gray_maqaf_1.html`. They too are to be converted as they join the
   introduction's edition, as the first of them did on 2026-12-22 with Chapter 3, and the other
   three the same day with Chapter 2.

### The English of single doc-notes

The pages that show a single doc-note in English were all brought to the policy on 2026-12-22, each
translation checked against its Hebrew. `py/mb_misc/doc_note_english.py` renders that English. It
takes the terms and the sigla from `py/mam_intro/terms.py` and `py/mam_intro/sigla.py`, and raises
where the English has a siglum or a quoted Hebrew word that the note's Hebrew lacks. A new rendering
of a doc-note goes through it.

Since 2026-12-23 the English of doc-notes is data, in `MAM-doc-notes-en/`, whose README has the settled
wording of what recurs. The page on `דחי` with a stress helper, the pages on MAM's notes on five words
with `תלישא גדולה` and on Psalms 17:14, and the note at Ezekiel 20:31 on the page of almost-errors take
their English from there. These renderings are outside the data, so a change to the data does not reach
them. Each was compared with it once, the last of them on 2026-12-25, and agrees with it in substance:

1. `in/near-aleppo/qere-without-ketiv-mam-notes-en.json`, which words the notes as sentences for its
   page;
2. `py/near_aleppo/doc_daniel_sheva.py` and `py/near_aleppo/doc_genesis_ketiv.py`;
3. `doc/near-aleppo-avi-ketiv-investigation.html`, the note at Ecclesiastes 9:4. The page is written
   by hand, so its English was made once with the module's `html` and pasted in;
4. the doc-notes' panels of `doc/intro-doc-audit/human-review.json`, and the translated quotations
   of four records of `doc/intro-doc-audit/adjudications.json`.

On 2026-12-28 the third and the fourth were brought to the words of decision 83-2, above. The first and the
second had words there already. On 2026-12-29 six additions were marked as such, by decision 87-3:
five in the fourth's panels, and one in the second, on Genesis 43:28. The first and the third had none. On
2026-12-31 decision 111-1 added “[officially]” at four places of the first and at two of the fourth. The
fourth's panel on 2 Samuel 8:3 had the Masoretic note that it quotes in English, “is קרי and not written”.
By decision 91-1 the note is in Hebrew there now, as in the data.

Two choices in them were session 341's. Ben approved the first on 2026-12-22, as decision 347-2 of the
doc-notes' plan, and changed it on 2026-12-28, with decision 83-2. He has not ruled on the second:

1. The English kept the notes' notation. “X = Y” said that source X has Y, and a note that opens with “=” opened
   with “MAM =”. Now words say both. The signs ? and ! stay beside their siglum, each with a hover.
2. The policy covers a translation of a note, and a summary that its page calls one. A page's own
   prose that reports what a note says is not a translation, and keeps its terms in transliteration
   and its sources' names in English, as `in/stress-helpers/koren.json` does.

These do not follow the policy yet:

1. The introduction's passages on the same audit page, in the same `human-review.json`. They are the
   introduction's English, not a doc-note's.
2. The `translation` fields of `in/explicit-xataf-extras-annotations.json`, brief summaries of notes
   in a data file, which no page shows.

## The Accordance English of the doc-notes is a private check only

Ben, 2026-12-22, chose option 2B of the decision page's question "How may the Accordance English of
the notes be used?". The archived private repository MAM-for-Acc has an English translation of the
notes as they stood in October 2023, with no record found of its translator or of terms for
publishing it. Draft every doc-part afresh, then compare the draft with the older English where there
is one. A disagreement shows where to look. Publish none of the older English.

## The doc-notes' English is data first, and its first use is a MAM-with-engdoc edition

Ben, 2026-12-22:

> Also in case it is not mentioned somewhere, in addition to translating the doc-notes "abstractly", i.e. translations ending up in a JSON sidecar or similar, I would like a "MAM-with-engdoc" edition to be the first use of these translations. The idea is that it is just like MAM-with-doc but its doc-notes are in English.

So the English of the doc-notes is data of its own, apart from any edition: `MAM-doc-notes-en/`, which has
been one of MAM-basics' data products since 2026-12-25, under MAM's license, CC BY-SA 4.0. The first edition
to use it is `gh-pages/MAM-with-engdoc/`: MAM-with-doc, with the doc-notes in English. The edition's name is
Ben's working name, in quotation marks above. [PLAN-english-doc-notes.md](PLAN-english-doc-notes.md) has his
decisions on both, as 347-3 to 347-6 and 54-2 to 54-4.

## The introduction comes first

Ben, 2026-12-22, chose option 1A of the question "Which translation work should start first?": the
introduction, with Chapter 4 as a pilot. The doc-notes waited behind it. Their plan,
[PLAN-english-doc-notes.md](PLAN-english-doc-notes.md), was written and approved on
2026-12-22, once the introduction was finished. Ruth came first, and Ben approved it on 2026-12-23. Since
2026-12-25 every book is in English, but for one doc-part, the first on Exodus 36:21. MAM-basics#256 is
their umbrella issue.
