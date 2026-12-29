# Plan: publish the English Introduction to MAM on GitHub Pages

State: live. Hosting direction revised 2026-12-10. Ben authorized the offsite edition on
2026-12-22, beginning with a Chapter 4 pilot, and the other chapters later that day.
Phases 1, 2 and 3 and the first two steps of Phase 6 were executed 2026-11-22.

## Hosting decision, 2026-12-10

Ben's direction is to develop and maintain the full English translation as an edition on
MAM-basics' GitHub Pages site. Readers will have an English reading view and can open a facing
Hebrew view for comparison. Hebrew Wikisource remains the home and editing source for the full Hebrew
introduction. The edition will use the Hebrew mirror to bring that text into the comparison view.

Keep the existing Hebrew and English Wikisource abstracts in parallel. Targeted maintenance of
the abstracts remains in scope, including restoring a missing link. Work to expand or maintain the
full English introduction on English Wikisource is deferred indefinitely. The partial English
Wikisource draft and its mirror remain available as references. An AI-assisted translation for
the offsite edition can start independently and improve through successive reviews.

Added 2026-12-22: in the mirrors, the Hebrew and English abstracts now link to each other. This
plan does not record which link was missing, so nobody has marked that item done.

Avi Kadish may link the Hebrew Wikisource chapters to the offsite edition when it is ready. He
expects to handle any notices and links on the existing English Wikisource stubs himself.
The plan is tracked in [MAM-basics#375](https://github.com/bdenckla/MAM-basics/issues/375).

## Decisions of 2026-12-22

Ben answered three questions on a decision page on 2026-12-22, and added a policy:

1. **The introduction starts first, with Chapter 4 as a pilot.** The pilot settles the choices of
   step 1 below and drafts Chapter 4 facing its Hebrew. Ben reviews that chapter before the rest is
   drafted. Chapter 4 is the shortest chapter, about 6,700 Hebrew words, and has almost no English.
2. **Technical terms stay in unpointed Hebrew, with a transliteration on hover.**
   [english-translation-decisions.md](english-translation-decisions.md) gives Ben's words, the
   precedent and how to apply the policy.
3. **This plan was brought up to date**, in the passages below that name 2026-12-22.

Later that day Ben answered decisions 328-4 to 328-7 of the same page. His whole message, at 08:40
New York time:

> 4A 5A 6A 7A

Three of the four govern the edition:

1. **328-4, where the edition lives. Answered 4A:** a folder of its own, `mam-intro`, so that Chapter
   4 is at `https://bdenckla.github.io/MAM-basics/mam-intro/ch4.html`. It is short, and it does not
   tie an introduction to all of MAM to one of MAM's editions. The excerpts' present addresses keep
   working, and each will lead to its section once its chapter joins the edition. The choice not taken
   was a folder inside MAM-with-doc.
2. **328-5, the form in which the English is kept. Answered 5A:** text files in the same wiki markup
   as the Hebrew, one for each chapter, following the Hebrew chapter paragraph by paragraph. Ben can
   read and correct them as plain text. The web, paper and Kindle editions are all made from them. The
   choice not taken was Python modules, as the BHQ Job review and the excerpts are.
3. **328-6, what a page shows when the Hebrew has changed. Answered 6A:** the current Hebrew, with a
   short note on any section whose English is behind. The note goes away when the English is brought up
   to date. Each section's English records the Hebrew revision that it follows, and each refresh from
   Wikisource lists the sections whose Hebrew has changed. The choices not taken were the Hebrew that
   the English was made from, and the current Hebrew with no note.

The fourth, 328-7, is about sigla, and
[english-translation-decisions.md](english-translation-decisions.md) records it.

The Chapter 4 pilot raised three more, 328-8 to 328-10. Ben answered two of them at 10:00 New York
time the same day. His whole message:

> 328-9: B
>
> 328-10: sort of like A, but draft a github issue, not an email (probably would be about the same as
> an email, but the "medium" (email vs issue) may subtly influence the draft

1. **328-9, what the English has where the Hebrew has a mistake. Answered 328-9 B:** the correction,
   with a note on hover saying what the Hebrew has. The English is right at once. The two sides differ
   until Avi corrects the Hebrew, and then the note comes out. The choice not taken, which was the
   recommendation, was to keep the mistake until Avi corrects the Hebrew. The question arose from six
   mistakes of substance in Chapter 4, such as a wrong verse.
   [in/mam-intro-edition/README.md](../in/mam-intro-edition/README.md), “Corrections”, says how the
   English writes a correction and how the generator checks it.
2. **328-10, how the mistakes and slips reach Avi. Answered with a change to 328-10 A,** which was an
   email that a session drafts and Ben sends: a session drafts a GitHub issue instead. Nothing is filed
   until Ben has read the draft and said to file it. The choices not taken were that Ben tell Avi
   himself, and that the list wait until more chapters are translated.

   **328-11, whether the issue may be filed. Answered later that day: Ben files it himself,** and he
   has filed it, as [MAM-basics#407](https://github.com/bdenckla/MAM-basics/issues/407). The choice not
   taken was that a session file it. His whole message:

   > I file it myself; lately I'm liking the workflow where I do whatever editing is needed in the process of creating the issue myself; still sometimes when i'm in a rush I may ask you to "one-shot" file it for me though, I imagine.

   **On 2026-12-23 Avi approved #407's corrections, other than its “Signs and list items”,** and asked
   whether they could be made automatically. At Ben's word the bot made them that day, as
   [ws_bot_edit_history.md](../py/ws/ws_bot_edit_history.md) records under that date, and Chapter 4's
   English no longer has a note on any of the six mistakes. “Signs and list items” waits for Avi's
   decisions.

   **For the later chapters Ben decided otherwise,** on 2026-12-22 at 11:49, New York time, in the session
   that coordinates the translation. This replaces 328-10's wait for his word and 328-11 for every issue
   after #407: the session that translates a chapter files the issue on it, unassigned, and Ben edits it
   and then assigns Avi. His whole message:

   > all the translation sessions should feel free to create github issues ultimately intended for avi but not yet assigned to avi. I.e. no draft or approval process needed. Or rather, my final assigning of avi will constitute approval, i.e. i'll do any desired editing before assigning.

   Chapter 1's issue was [MAM-basics#408](https://github.com/bdenckla/MAM-basics/issues/408). Before Ben
   gave it to Avi, a session checked each of its 35 items against the sources, and on 2026-12-29 two
   shorter issues took its place, both unassigned:
   [MAM-basics#437](https://github.com/bdenckla/MAM-basics/issues/437), 29 small corrections, and
   [MAM-basics#438](https://github.com/bdenckla/MAM-basics/issues/438), 10 passages to reconsider. The
   year of the Ḥorev Tanakh, for which #411 points to #408, is item 10 of #438. Ben approved both texts
   that day, as decisions 81-1 and 81-2. His whole message:

   > I concur with all of your recommendations on the decision page.

   The same message answered 81-3, which applied 328-9 to four more mistakes of the chapter. The English
   corrects them now, as Ben decided. The choice not taken was that the English wait until Avi has
   corrected the Hebrew.

Later on 2026-12-22 Ben gave his first input on Chapter 4. Two of its four points are policies for the
translations, on gershayim and on abbreviated references, and
[english-translation-decisions.md](english-translation-decisions.md) records them. The other two are
about the edition's pages:

> Please use "links via arrow symbol" (perhaps distinguishing internal links (links within the same document) from external ones) instead of "links via underline" styling (but the "referent" of the link, i.e. the contents of the `<a>` element, should be distinctly styled. See precedents in other HTML. (The concept is that underlining often interferes with legibility.)
>
> Please make footnote callouts normal-sized and normally-vertically aligned, i.e. baseline-aligned, not superscript-aligned. That also means adding a space before them, i.e. "X[3]" becomes "X [3]". They should remain underline-styled, i.e. it doesn't make sense (to me at least) to give them "links via arrow symbol" treatment.

1. **Links have the site's arrow style,** which [html-styles.md](html-styles.md), “Arrow links”,
   describes: colored text with no underline, then an arrow that points down or up within the page and
   out of a box for another site. In the contents, the English and the Hebrew of an entry are now two
   links, each with its arrow.
2. **Footnote callouts** stand on the baseline at the text's size, after a no-break space, and are
   underlined. So does the number that opens each footnote and leads back to its callout.

Ben then answered the last two decisions, still on 2026-12-22:

1. **328-8, whether the other chapters may be drafted in the way of Chapter 4. Answered yes, with the
   changes above.** His words:

   > Yes, with the small feedback I've given (gershayim, link formatting, etc.) we can proceed, presumably in parallel, with translating other chapters (and updating existing translations)

   “Drafting the other chapters” below divides the work. The site's index now links the edition. The
   choices not taken were a yes to Chapter 4 as it stood before his input, and another look at a
   corrected Chapter 4 first.
2. **328-12, whether the `github-issues` skill should say that Ben usually files issues himself.
   Answered: not yet.** The skill stays as it is. His words:

   > I'm not sure enough about the new procedure (how often I'll want to file myself) to change this yet.

### One page opens the edition

Ben, 2026-12-22, at 11:37 New York time, of the site's index:

> If it is not already the plan, I advise that, on the main "Miqra according to Denckla" page, i.e. MAM-basics/gh-pages/index.html, the links to the few individual passages translated before today go away, replaced by a single link to an overall page offering navigation of the Introduction. Or maybe even the Abstract or whatever the "landing page" is (if there is one) on wikisource (or is chapter 1 (with navigation links) just the "landing page" on wikisource?) BTW the Abstract should not be translated afresh, as it already has an official (where by "official" I mean Avi-authored) translation on (English? Hebrew?) wikisource. this is distinct from the initial stab at a translation of chapter 1 (or was it another chapter) done by someone else, which is not at all official and we will certainly make our own

1. **One page opens the edition and navigates it,** `gh-pages/mam-intro/index.html`, whose source is
   `py/mam_intro/contents_page.py`. The site's index links it, and no longer links any chapter or
   excerpt. Hebrew Wikisource does have a landing page. It is the contents page, and neither the abstract
   nor Chapter 1: it lists the abstract, the five chapters and the appendices. This page has the same list. A
   chapter's page is linked when the chapter joins the edition, and until then the list says that it is not
   yet translated. On 2026-12-22 the last of them joined, so the page now says that this site adds an English
   translation, no longer that it is adding one chapter by chapter.
2. **The excerpts are listed under their chapters** until each chapter's English takes them in and their old
   addresses lead there, as decision 328-4 says. The last of them came off the list on 2026-12-22, so the
   page lists none now.
3. **The abstract is not translated afresh.** Avi Kadish has written it in Hebrew, on Hebrew Wikisource, and in
   English, on English Wikisource. “The abstract is a page of the edition” below says how the edition has it.
4. **The other English is not official, and the edition makes its own.** On English Wikisource that is the
   partial translation that this plan calls the draft. Its Chapter 1 is only a title. What it has is parts of
   Chapters 2 and 3 and of the appendices, and the guide to the data sheet.
5. **Avi Kadish's suggestions changed the page's layout and wording on 2026-12-23.** Ben, at 09:12 New York
   time that day, in the session that coordinates the work, with Avi's list as Ben edited it:

   > Please start a session to implement Avi's suggestions (from an email) (edited by me):
   >
   > 1. The pages with Hebrew on the left and the English on the right look good please do the same thing [here](https://bdenckla.github.io/MAM-basics/mam-intro/) (and enlarge the text).
   > 2. Rephrase: "This is the Introduction to MAM" (I'm not the only one who wrote it).
   > 3. Rephrase: "English Abstract" and "תקציר בעברית" with direct links to the two Wikisources.
   > 4. Delete "Avi Kadish wrote...". And then on the next line, in the middle, "Bilingual Hebrew-English Abstract" (or something like that).

   So the heading and each row of the list have the Hebrew on the left and the English on the right, and the
   page's text is larger than the other pages'. The opening sentence no longer says that the introduction is
   Avi's alone. The abstract's two titles lead to the two Wikisources, and the line in the middle under them,
   “Bilingual Hebrew-English Abstract”, leads to the edition's own page with both.
6. **Two of Avi's points reach the edition's other pages too.** Claude asked three questions on a decision page
   the same day, each with a recommendation. Ben's whole answer, at 10:47 New York time:

   > follow all your recommendations in the decision document

   - **350-1, whether to publish the site then. Answered yes.** By the time of his answer, `main` also had the
     English of Ruth's doc-notes, which the question had not named and which then waited for his decision 348-1,
     so the publishing was put to him once more, as 350-4. He answered “yes, publish now, Ruth's pages included”,
     and the site was published at 10:55 New York time. Chapters 1 to 3's update to Avi's Hebrew of 2026-12-20 and
     the new order of the columns on Ruth's page were pushed after that. Ben answered 350-5, whether to publish
     again for them, “yes, publish the site again now”, and the site was published at 11:11 New York time.
   - **350-2, whether the other pages should stop calling the introduction Avi's. Answered yes for the chapters
     and the appendices,** which now say “This is a chapter of the Introduction to MAM”. The abstract's page still
     says that Avi wrote the abstract in both languages, since that tells the reader that its English is not this
     site's AI translation. The choices not taken were to change both, and to change neither.
   - **350-3, whether the chapters' contents lists should have the Hebrew on the left. Answered yes.** So does the
     line at the top of each page that leads back to this one. A contents list has the headings' two columns, no
     bullets, and an indent for a section within a section. The choice not taken was to leave the English on
     the left.

### The abstract is a page of the edition

Later on 2026-12-22 Ben answered Claude's line “We'll link to both and translate neither.”:

> > We'll link to both and translate neither.
>
> We could consider *mirroring* both of them, for completeness, i.e. of course not adding our english translation but at least *having* both the hebrew and the original.

1. **The page is `gh-pages/mam-intro/abstract.html`,** whose source is `py/mam_intro/abstract.py`. It has Avi
   Kadish's Hebrew and English side by side, each as its mirror has it, with a link to each one's page and
   revision. It translates nothing and corrects nothing. The page that opens the edition lists the abstract
   first, and since 2026-12-23 links this page in a line of its own, under the links to the two Wikisources.
2. **Ben wrote “could consider”,** so he may still drop the page once he has seen it.
3. **The two abstracts are parallel versions of one text,** not a text and its translation, as the
   [evaluation](intro-en-evaluation-2026-11-22.md) says. The section map of Phase 6 says which sections go
   together. The check that holds each chapter's English to its Hebrew does not apply to them.
4. **The page shows the mirrors as they are now,** so a refresh of either mirror can change it. When a refresh
   changes a heading, the section map is brought up to date first. The generator raises until it is.
5. **What the comparison of the two turned up for Avi** is in
   [MAM-basics#409](https://github.com/bdenckla/MAM-basics/issues/409): seven mistakes, some questions
   and some small slips, in the two abstracts, the two contents lists and the appendices.

## Offsite edition and upkeep

1. The Chapter 4 pilot settles the source format, the edition's path on the site and the record of
   the Hebrew revision behind each translated section, as 328-4 to 328-6 above decide.
   [in/mam-intro-edition/README.md](../in/mam-intro-edition/README.md) describes the files and how
   they are kept. Use the Hebrew Wikisource mirror and its revision manifest as the source. The
   existing GitHub Pages excerpts, English Wikisource mirror and
   [evaluation](intro-en-evaluation-2026-11-22.md) are possible references. Credit the sources of any
   text reused.
2. Draft English against the Hebrew source. Review the translation for meaning, terminology,
   references and links before publication, and revise it as needed. Use the completed Phase 3
   work as a starting point for the choice of views. Check that both views work, including reader
   navigation, notes and links. Keep the reviewed English source available for a future
   [Kindle and paper edition](PLAN-kindle-and-paper-editions.md).
3. Periodically refresh the Hebrew introduction mirror using its
   [refresh procedure](../in/mam-ws-intro/README.md), compare the Hebrew revisions and identify the
   sections of the offsite edition affected by each change. Bring the refreshed Hebrew into the
   edition and draft corresponding English revisions for a human to review before publishing.
   The section map of Phase 6 covers only the partial English Wikisource draft. The offsite edition
   has an alignment of its own since 2026-12-22: it keeps a copy of the Hebrew that each English
   section follows, and each refresh prints the sections whose Hebrew has changed since.
4. Automated alignment and suggestions for English revisions are possible future work. The
   periodic review process can begin manually, and a schedule and automation design are open.

## Drafting the other chapters

Ben's yes to 328-8 lets the other chapters be drafted at the same time. The division below is Claude's,
of 2026-12-22, and so are its judgments of what to do first.

| Piece | Hebrew, Chapter 4 being 1 | English that exists already |
|:--:|:--:|:--:|
| Chapter 5 | 2.1 | the three passages that Chapter 4 shows |
| Chapter 2 | 4.3 | on this site, the excerpts on gray maqaf, on paseq and legarmeh, and on qamats qatan; on English Wikisource, two sections |
| Chapter 3 | 3.2 | on this site, the excerpts on געיה and on the Torah's missing sections; on English Wikisource, a partial translation |
| Appendices | 1.8 | on English Wikisource, a partial translation |
| Chapter 1 | 1.2 | on English Wikisource, a title only |

The sizes come from a count of unpointed Hebrew words by pattern, and are rough.

1. **The parser comes first.** The other chapters have wiki constructs that Chapter 4 lacks, such as
   headings of a fourth level, images, `{{מקור}}` quotations, gray maqaf, colored text, verse, links to
   verses whose label is in parentheses, and links to a weekly portion. `py/mam_intro/markup.py` and
   `inline.py` raise on each. One session teaches them all of these, and lists the English form of each
   in [in/mam-intro-edition/README.md](../in/mam-intro-edition/README.md), so that no two sessions
   change the parser at once. The page's list of signs, which describes Chapter 4's notation, is part of
   that work. Drafting can begin before it is done, but a page cannot be generated.
2. **Then the chapters, at the same time.** Each belongs to one session at a time, except that Chapter 2
   is long enough for two, each with its own run of sections. The mistakes, questions and slips that the
   second half's session found in its Hebrew are in
   [MAM-basics#411](https://github.com/bdenckla/MAM-basics/issues/411). Chapter 1 starts with the others, though Avi
   is still revising it. Ben, 2026-12-22:

   > Don't delay work on chapter 1; we have to just go with what we have and incur the cost of updates as they come in (or batched up)
3. **An excerpt is brought to today's policies when its chapter takes it in,** by whoever drafts that
   chapter. Its old address then leads to the section, as decision 328-4 says. Every excerpt has had this
   since 2026-12-22. The renderings of single doc-notes that
   [english-translation-decisions.md](english-translation-decisions.md), “Existing translations are kept
   up to date with the policy”, lists are still due for it.
4. **English Wikisource's partial translation** is a source to consult and credit, not a text to copy
   unread: the evaluation of 2026-11-22 found mistakes of substance in it.
5. **Not in the edition so far:** the technical guides and the manuscript indexes. Nobody has asked Ben
   whether they should join. The abstract and a contents page of its own joined on 2026-12-22, as “One page
   opens the edition” above and the section after it say.
6. **The appendices joined the edition on 2026-12-22,** all 45 sections of them. They were translated afresh from
   the Hebrew, and nothing of English Wikisource's partial translation was carried over. What the work turned up
   in the Hebrew for Avi is in [MAM-basics#412](https://github.com/bdenckla/MAM-basics/issues/412).
7. **Chapter 5 joined the edition on 2026-12-22,** all 32 sections of it. The mistakes, questions and slips that
   the work turned up in its Hebrew, and the links that miss their target, are in
   [MAM-basics#414](https://github.com/bdenckla/MAM-basics/issues/414), unassigned.
8. **The pages go to the site without waiting for Ben's review.** Ben, 2026-12-22, in the session that translated
   Chapter 5:

   > I have no plans to review these translations immediately. This session, and the overall project, is to get AI translations up served on GitHub pages ASAP.

   So the reviews that step 2 of “Offsite edition and upkeep” asks for before publication are the sessions' own
   proofreading and checks. That evening's dispatch of the Pages workflow put every chapter on the site.

**The translation keeps its clones.** Ben, 2026-12-22, of a session that gave its clone up and then asked
for it back:

> I feel like this translation work should just monopolize one or more clones, if constantly giving up clones and asking for them back is likely to consume a lot of resources such as time and/or tokens.
>
> also, if it helps work to proceed in parallel, feel free to create additional clones and/or worktress on the d-drive, which has copious space

So each chapter has a clone or worktree of its own, which passes from one of its sessions to the next.

**What the sessions share.** Each chapter has its own text files and its own small module, and the pages
and the links on the edition's opening page follow from those files. Sessions still meet in
`py/mam_intro/terms.py` and `sigla.py`, which hold one table each, so that a term has one spelling in
every chapter. On
2026-12-22 the terms that the other chapters are likely to need were put in, with every book of the
Bible in `verse_refs.py`. A session that needs another entry adds it in its alphabetical place, and
pushes it soon. When two sessions' additions conflict in a merge, keep both, unless they are the same
term under two keys: then keep the key that is on origin. Chapter 5 is shared too, because Chapter 4 shows
three passages of it: whoever drafts Chapter 5 keeps those passages' markers, and regenerates both pages.

## Origin, and whose words are whose

Written by Claude (Opus 5.5) on 2026-11-22, in a session that the commander session "Commander
for Claude's forests" (`local_a80ded65-f78e-4280-8493-9dab3b8c5686`) started at Ben's word. Ben
typed this in the commander at 09:37 New York time on 2026-11-22, as the commander's brief,
`intro-en-brief-2026-11-22.md`, copies it:

> start a session that will:
>
> 1. (perhaps in a sub-agent, to manage context bloat) download the fragments of an English translation of the Intro to MAM that exist on English Wikisource, downloading them to a git-tracked location that is in some sense (you choose the details of exactly in what sense) parallel to the git-tracked downloads of the Hebrew original Intro to MAM on Hebrew Wikisource.
>
> 2. that session (or a follow-up, or a sub-agent) will also evaluate that translation and suggest tweaks where it seems to fall short.
> 3. that session (or a follow-up, or a sub-agent) will create a thin (short) github issue regarding improving and expanding that translation on english wikisource, including perhaps uploading those few small snippets of translation that we only hold "privately" in mam-basics gh-pages (by "privately" I mean "not on English Wikisource (yet)". As usual this thin github issue will (or at least can, if needed) point to a "thick" plan in the "doc" dir of MAM-basics, usually recorded as one or more markdown files. the overall plan would be to maintain the translation in parallel, both on english wikisource and on mam-basics gh-pages. For one thing, there are some features of presentation that we can do in gh-pages that we can't do on english wikisource (like side-by-side presentation). BTW, does the current side-by-side allow closing/opening "sides" (all 3 modes: Hebrew, English, and bilingual?) […] well obviosly i've mentioned a lot of things here so I'll mention once again, please use sub-agents or separate sessions to handle these things (and perhaps judiciously use parallelism, i.e. where possible use parallelism)

The bracketed omission is one sentence pointing to a private precedent for the modes. Ben's
"Intro to MAM" is the introduction that `in/mam-ws-intro/` mirrors from Hebrew Wikisource. The
hosting decision above governs the current plan. The 2026-11-22 decision page,
`https://claude.ai/artifact/6q3B6d6QmYh8QxMeDG8uJB`, put the original decisions to Ben.
"Decisions" below records his answers.

## Where things stand on 2026-11-22

### The Hebrew introduction and its mirror

Hebrew Wikisource's introduction to MAM has thirteen pages, mirrored byte for byte in
`in/mam-ws-intro/` by `py/main_download.py fr-ws-intro`, with `manifest.json` recording each
page's revision. `in/mam-ws-intro/README.md` describes the mirror. Seven of the thirteen pages
end with an interlanguage link to English Wikisource, alone on its line: `root`, `summary`,
`ch1`, `ch2`, `ch3`, `appendices` and `data-sheet-guide`. The other six, `ch4`, `ch5`, the two
manuscript indexes and the two technical guides, have none.

### The English on English Wikisource

The seven linked English pages are subpages of `User:Dovi/Miqra according to the
Masorah/Introduction`, in the user space of Dovi, Avi Kadish's account. This session read
their article views on 2026-11-22, one at a time and at least five seconds apart, and nothing
else of English Wikisource but `robots.txt` and the policy pages below:

| Hebrew slug | English subpage | Revision | Last edited (UTC) | Rough words | What it holds |
|---|---|---|---|---|---|
| `root` | (the root) | 15106504 | 2025-06-01 09:17 | 430 | a contents list, and a note to the reader by the translator |
| `summary` | `/Abstract` | 15903740 | 2026-04-24 19:25 | 2,060 | the edition's English abstract |
| `ch1` | `/Chapter 1` | 14796317 | 2025-01-17 13:24 | 45 | a title only |
| `ch2` | `/Chapter 2` | 14796320 | 2025-01-17 13:24 | 1,450 | two sections, headed 4.6 and 9.1 |
| `ch3` | `/Chapter 3` | 14833310 | 2025-01-30 18:26 | 8,310 | a partial translation |
| `appendices` | `/Appendices` | 14796325 | 2025-01-17 13:26 | 3,190 | a partial translation |
| `data-sheet-guide` | `/Technical Guide to the Spreadsheet` | 14796335 | 2025-01-17 13:29 | 1,690 | the guide to the data sheet |

The word counts are rough counts of Latin-letter words in each rendered page, navigation
included. Chapters 4 and 5 have no English page. The root's note to the reader is signed by
Mitchell Powell. It describes the translation as a student's partial draft, made slowly with
online dictionaries and machine translation, and releases it under CC BY-SA. An eighth page
under the prefix, which the article views did not show, is a redirect: Phase 1's first refresh
found it (item 4 below). Four redirects matter here:

1. `User:Dovi/Miqra according to the Masorah/Information about this Edition`, which the Hebrew
   root's interlanguage link names, leads to the English root.
2. `User:Dovi/Miqra according to the Mesorah`, which the Hebrew root and summary link inline,
   leads to the edition's main English page, `User:Dovi/Miqra according to the Masorah`, outside
   the seven.
3. `User:Dovi/Miqra according to the Mesorah/Technical Guide`, which the Hebrew root links inline,
   leads to the Technical Guide.
4. `User:Dovi/Miqra according to the Masorah/Introduction/Technical Guide`, revision 14796336,
   which the English root's contents list links, leads to `/Technical Guide to the Spreadsheet`.
   Dovi's move of the guide from that title on 2025-01-17 left it behind. It is the one redirect
   under the prefix, and the English mirror holds it, under `technical-guide`, the slug of the
   Hebrew redirect to the Hebrew guide.

### The English held only in gh-pages

These English translations of the introduction are in `gh-pages/`, and none of the seven
English Wikisource pages holds them, as far as their section headings show:

| Page | Writes it | Hebrew source | English, with notes | What the page says of its English |
|---|---|---|---|---|
| `gh-pages/MAM-with-doc/misc/he_ws_intro_to_mam_gray_maqaf_1.html` | `py/author_misc/he_ws_intro_to_mam_gray_maqaf_1.py` | `ch2`, the gray-maqaf section's introduction and its first subsection | about 1,330 words | original to this project |
| `gh-pages/MAM-with-doc/misc/he_ws_intro_to_mam_pasleg.html` | `py/author_misc/he_ws_intro_to_mam_pasleg.py` | `ch2`, the paseq and legarmeh section, all six of its subsections | about 3,570 words | original to this project |
| `gh-pages/MAM-with-doc/misc/he_ws_intro_to_mam_gaya_text.html` | `py/author_misc/he_ws_intro_to_mam_gaya_text.py` | `ch3`, the section on this edition's meteg marks | about 960 words | AI-generated, not yet reviewed by a human |
| `gh-pages/aleppo/missing_sections_torah.html` | hand-edited | `ch3`, one paragraph | about 60 words | prepared separately |
| `gh-pages/aleppo/missing_sections_nakh.html` | hand-edited | `ch4`, one section | about 440 words | prepared separately |

Added 2026-12-22: a sixth page, `gh-pages/MAM-with-doc/misc/he_ws_intro_to_mam_qamats_qatan.html`,
joined them on 2026-12-04. `py/author_misc/he_ws_intro_to_mam_qamats_qatan.py` writes it from `ch2`'s
section on qamats qatan, and the page says that its English is AI-generated and awaits human review.

Added 2026-12-22: Chapter 3 joined the edition, with a new translation of the two passages of `ch3`. The addresses
of their two pages, `he_ws_intro_to_mam_gaya_text.html` and `missing_sections_torah.html`, now lead to the
chapter's sections, and `py/author_misc/he_ws_intro_to_mam_gaya_text.py` is gone.
The mistakes found in the chapter's Hebrew are [MAM-basics#410](https://github.com/bdenckla/MAM-basics/issues/410),
which a session filed, unassigned, on Ben's word of that day: “Yes, file it, but leave it unassigned.” All 47 of the
chapter's sections have English. One of them, רשימת הדפים לעשרת הדברות, shows a table of Chapter 2's, and takes
its English from there.

Added 2026-12-22: the first half of Chapter 2 joined the edition: all of its sections before the one on the
design of the poetic accents. Its sections on qamats qatan and on paseq and legarmeh are new translations, of which
the second keeps some of the wording of the excerpt that the site had. The addresses of the excerpts'
two pages, `he_ws_intro_to_mam_pasleg.html` and `he_ws_intro_to_mam_qamats_qatan.html`, now lead to
the chapter's sections, and `py/author_misc/he_ws_intro_to_mam_pasleg.py`, its two companions and its copy of the
Hebrew, and `py/author_misc/he_ws_intro_to_mam_qamats_qatan.py` are gone. The excerpt on paseq and legarmeh had three
images of the Leningrad Codex, three links to lists and two short explanations that the Hebrew does not have. By Ben's
decision 337-1 of that day (“A: put them in the edition, as you recommend”), they are in the edition, each at the
sentence that it illustrates, on the English side and marked as added in translation. The images are still in
`gh-pages/MAM-with-doc/misc/img/he_ws_intro_to_mam/`.
The mistakes found in the Hebrew of that half are
[MAM-basics#413](https://github.com/bdenckla/MAM-basics/issues/413), which a session filed, unassigned, on
Ben's word of that day to all the translation sessions.

Added 2026-12-22: the second half of Chapter 2 joined the edition: its 35 sections from the one on the design of the
poetic accents to the end, so the whole chapter has its English. The introduction and the first subsection of its
section on a secondary accent in a word that should have a maqaf, which the site had as an excerpt, keep some of
the excerpt's wording. The address of the excerpt's page, `he_ws_intro_to_mam_gray_maqaf_1.html`, now leads to
the section. `py/author_misc/he_ws_intro_to_mam_gray_maqaf_1.py` and its companion with the footnotes are gone, and
so are the five hand-saved copies of the Hebrew beside them, which the mirror has. The translator's own remarks in
that page's English, in gray brackets, are not in the edition. The mistakes, questions and slips found in the
Hebrew of this half are MAM-basics#411, which “Drafting the other chapters” above cites.

Added 2026-12-22: the address of `missing_sections_nakh.html` now leads to Chapter 4's section on the missing
places, which has its own translation of the same list. The page's English had additions of this site's, in
red: that the Twelve are the Minor Prophets, that Ezra includes Neḥemiah, and a note on the slightly different
ranges that the mgketer site gives for the torn leaf of Jeremiah 32. They are now in
`gh-pages/aleppo/index.html`. That place was the choice of Ben's commander session, so Ben may choose another.

Added 2026-12-23: Chapters 1 to 3 follow the Hebrew that Avi Kadish revised between 2026-12-17 and 2026-12-20. His
revisions changed 18 of their sections: one in Chapter 1, 16 in the first half of Chapter 2 and one in Chapter 3. The
English changed in 15 of the 18, and in each only where it no longer said what the Hebrew says. The slips that the
work turned up in the new Hebrew, all of them in Chapter 2, are
[MAM-basics#417](https://github.com/bdenckla/MAM-basics/issues/417), which a session filed, unassigned.

On 2026-11-22 the site index listed all five under "Excerpts from the Introduction to MAM". The
gray-maqaf English was already in this repository's first commit, `d86e5779`, a history-free snapshot of
an earlier repository, so its first author cannot be read here. Both of the first two pages'
English was revised or written in later commits with a Claude co-author trailer, starting with
`e53361e2` and `cad5700f`. No file here says who translated the two Aleppo pages. The unlinked
audit page `gh-pages/intro-doc-audit/index.html` also holds about 190 agent-written translations
of single sentences or fragments, for an audit rather than for reading.

### The side-by-side pages today

The three generated pages are fixed two-column tables, laid out by `he_en_table_wct` in
`py/mb_author/author.py`: Hebrew on the left at 40% and English on the right at 60%, with an
English label row over each section. `py/main_authored.py gen-misc` writes them. They have no
script, no control and no viewport tag, so a reader cannot hide either column, and a phone
shrinks the desktop layout. Every footnote anchor is in the Hebrew column, and the English
footnote links point to it. Some material exists only on the English side: the label rows, the
paseq page's images of the Leningrad Codex, and the gaya page's per-book tables and its notes on
the translation. The two Aleppo pages are fixed tables with the English on the left.

### What English Wikisource's policies say

A reading of ten policy and help pages on 2026-11-22 found the following. Each claim names its
page.

1. Translations made by Wikisource contributors belong in the `Translation:` namespace, under
   `{{Translation header}}`, and need an original on the source language's Wikisource that is
   backed by scans and complete through the translated part, with an interlanguage link to it
   ([Wikisource:Translations](https://en.wikisource.org/wiki/Wikisource:Translations)). The
   Hebrew introduction is a text born on Wikisource, with no scans, so whether it can have a
   `Translation:` work is an open question.
2. That policy allows one English translation per original. It sets no completeness or review
   requirement, but abandoned incomplete works may be nominated for deletion.
3. Wikisource does not generally host extracts or selected sections of a larger work
   ([Wikisource:What Wikisource includes](https://en.wikisource.org/wiki/Wikisource:What_Wikisource_includes)),
   and the same page lists introductions among annotations.
4. User space holds a user's incomplete or experimental subpages
   ([Help:Namespaces](https://en.wikisource.org/wiki/Help:Namespaces)). No page read says how
   long a translation may stay there, how it moves, or how other users should edit it.
5. None of the pages read mentions machine translation or AI-generated text.
6. `{{Bilingual}}` sets facing pages of one scanned bilingual book side by side
   ([Template:Bilingual](https://en.wikisource.org/wiki/Template:Bilingual)), and the guideline
   on multilingual texts is a proposed placeholder
   ([Wikisource:Multilingual texts](https://en.wikisource.org/wiki/Wikisource:Multilingual_texts)).
   Nothing sets a Hebrew Wikisource original beside its English.

### Wikimedia's robots.txt and Robot policy

Wikimedia's `robots.txt`, which `en.wikisource.org` and `he.wikisource.org` both serve,
disallows `/w/` to every user agent; the two copies read on 2026-11-22 differ only in their
sitemap line and in comments. That rule covers the Action API, `/w/api.php`, and
`/w/index.php`. The file's comment welcomes friendly, low-speed bots on article pages, but not on
dynamically generated pages. Wikimedia's
[Robot policy](https://wikitech.wikimedia.org/wiki/Robot_policy), last edited 2026-03-16, asks
every client to honor every directive of `robots.txt`. It also has an Action API section, which
sets the limits for an unauthenticated client: one request at a time, and fewer than five a
second. `fr-ws-intro`, `fr-wikisource` and the introduction bot already read Hebrew Wikisource
through the Action API under the same `robots.txt`, the downloaders with
`obey_robots_txt=False`. No recorded decision of Ben's covered that
on 2026-11-22. Phase 7 records the answer.

## Decisions

### Answered on the decision page, 2026-11-22

Ben, 2026-11-22, of the decision page's recommendations for the three decisions below: "I concur
with all three off your recommendations on the decision page."

1. **Decision 1: how the English mirror reads English Wikisource. Answered 1A**, the Action API
   as the Hebrew mirror uses it, within the Robot policy's Action API limits. The choices not
   taken were 1B, only URLs that `robots.txt`'s directives allow, that is the article view for
   the revision id and `/wiki/<title>?action=raw&oldid=<revision>` for the wikitext, and 1C,
   asking Wikimedia first, at the address the Robot policy gives. Phase 1 carried it out.
2. **Decision 2: three modes for the side-by-side pages. Answered 2A**, Hebrew, English and
   bilingual modes built once in the shared builder, with the Hebrew left where it is. The
   choices not taken were 2B, the same with the Hebrew on the right, and 2C, not now. Phase 3
   carries it out.
3. **Decision 3: the thin issue's text. Answered 3A**, the draft on the decision page, which
   points to this plan. It is filed as
   [MAM-basics#375](https://github.com/bdenckla/MAM-basics/issues/375), "Improve and extend the
   English translation of MAM's introduction".

### Decision 9, answered on the decision page, 2026-11-22

9. **Decision 9: the evaluation's Hebrew out of MAM's mark order. Answered 9A.** Ben,
   2026-11-22: "I approve 9A on the decision page". `py/tests/test_prose_mark_order.py` failed on
   27 lines of `doc/intro-en-evaluation-2026-11-22.md`, whose Hebrew quotations kept the
   mirrors' Unicode order, and that file is a finished record, which the
   `iterative-document-editing` skill keeps immutable apart from its pointer to its update. 9A
   made a one-time exception: those lines were passed through `give_std_mark_order`, which
   changes nothing on a rendered page, and the correction is recorded in the update file. The
   choice not taken was 9B, leaving the base as it was and exempting it from the lint by name.
   (The decision page's Decision 4, also answered, was about the user-level instructions, not
   this plan's Decision 4.)

### Disposition of Decisions 4–8, 2026-12-10

Decisions 4–6 concerned placing, editing and labeling a full English translation on English
Wikisource. They are deferred with Phases 4 and 5. Decision 7's proposal to use English Wikisource
as the source for the web edition is superseded by the offsite edition. Decision 8, about the
Hebrew downloaders' practice under Wikimedia's `robots.txt`, is separate, and is answered
(Phase 7).

## Phases from the 2026-11-22 plan

### Phase 1: the English mirror (executed 2026-11-22)

Ben's item 1. The mirror goes in `in/mam-ws-intro-en/`, beside the Hebrew one, refreshed by a
new `py/main_download.py fr-ws-intro-en`, separate from `fr-ws-intro` for the reason the Hebrew
mirror is separate from `fr-wikisource`: unrelated refresh rhythms.

1. Verify the checkout: `git rev-parse --show-toplevel`, `git rev-parse HEAD`, the branch and
   `git status --porcelain`; then fetch and fast-forward `main`.
2. Write `py/subcommands/download_wikisource_intro_en.py`, modeled on
   `py/subcommands/download_wikisource_intro.py`:
   - `_SLUG_TO_TITLE` declares the eight pages under the prefix, each under its Hebrew
     counterpart's slug, so `in/mam-ws-intro-en/ch3.mediawiki` translates part of
     `in/mam-ws-intro/ch3.mediawiki`: the seven of the table above, and the redirect of
     "The English on English Wikisource", item 4, under `technical-guide`.
   - A live-set check fails if the pages under the prefix gain or lose one. It lists the
     prefix with `list=allpages`, redirects included.
   - A pairing check fails unless each Hebrew page paired with an English page with text has
     exactly one interlanguage link, naming that page or a redirect to it, and every other
     Hebrew page has none. A redirect check fails unless the English redirect and the Hebrew
     redirect of `technical-guide` each lead to their own wiki's page of `data-sheet-guide`.
   - Metadata comes by title and then the exact bytes by revision id, one request at a time,
     at least five seconds apart, with `maxlag=1`. The pairing check resolves the Hebrew
     pages' interlanguage targets through a `ws_revision_api.ChapterClient` of its own, since a
     redirect and its target are one page under two titles, which a `ChapterClient` refuses.
     The declared pages' metadata comes from a query that follows no redirect, so that the
     declared redirect is read as itself, and their bytes from
     `ChapterClient.by_raw_revisions`.
   - It writes each page's wikitext byte for byte, and a `manifest.json` with the Hebrew
     manifest's `title`, `revid`, `timestamp` and `size`, plus `hebrew_title`, taken from the
     Hebrew manifest.
3. Register the subcommand in `py/main_download.py`, in its docstring's list and examples too.
4. Declare it in `NOT_IN_MEGA` of `py/tests/test_mega_coverage.py`, with a reason beginning
   "Claude-written proposal, not yet reviewed by Ben".
5. Write `in/mam-ws-intro-en/README.md`: the sense in which the mirror is parallel, its file
   table, its refresh command, Ben's Decision 1 quoted, its license and staleness, and the
   translator's note. Add a `DATA-LICENSES.md` row: CC-BY-SA 4.0, English Wikisource's terms;
   the translator's note also releases the English under the CC BY-SA license, naming no
   version. Add one sentence to `in/mam-ws-intro/README.md` pointing to the English mirror.
6. Run the refresh twice. The second run must leave a clean tree, which is the mirror's check.
   Read every mirrored file and the manifest, and compare each `size` with the bytes on disk.
7. Run Black on the changed Python, then
   `./.venv/Scripts/python.exe py/main_test.py py/tests/test_mega_coverage.py py/tests/test_tracked_filenames.py`.
8. Commit, naming the paths, with the message in a file. Fetch and merge `origin/main`, then
   push.

**Executed 2026-11-22** in `C:/Users/BenDe/GitRepos2/MAM-basics`, from `2f2a11bd`, in the commit
that records it here. The first refresh failed its live-set check: the listing found an eighth
page under the prefix, `/Technical Guide`, which the article views had not shown. One more
request read it as itself, a 102-byte redirect to `/Technical Guide to the Spreadsheet`. The
Hebrew mirror already holds its own redirect of the same slug "as the redirect it is", in the
words of `py/subcommands/download_wikisource_intro.py`, so the English mirror applies that rule
and holds this one under `technical-guide`, with step 2's redirect check. The seven pages with
text came at the revisions of the table above. The second refresh wrote the same bytes as the
first. Each `size` matched the bytes on disk, and no file holds a carriage return. Every mirrored
file was read in full: each is one complete wiki page, and each fits its row of the table
above. Three steps
beyond the list above follow from the mirror's being a verbatim capture, as the Hebrew one is:

1. `.gitattributes` keeps the line-final blanks of `ch2` (1 line), `ch3` (23) and `appendices`
   (1), as it keeps the Hebrew mirror's.
2. `doc/mam-normal-mark-order.md` records the 339 clusters of `ch3.mediawiki` in the other mark
   order.
3. `py/tests/test_h_dot_below_nfc.py` excludes the English captures by name, as it does the
   Hebrew ones, though none has a decomposed h with dot below today.

The focused tests of step 7, run with `py/tests/test_h_dot_below_nfc.py` and
`py/tests/test_entry_point_subcommands.py`, passed: 50 tests.

### Phase 2: the evaluation (executed 2026-11-22)

Ben's item 2. [intro-en-evaluation-2026-11-22.md](intro-en-evaluation-2026-11-22.md) compares each
English page with the Hebrew mirror and records each shortfall with a suggested tweak. Seven
parallel sub-agents read one slice each, from the article views of the revisions in the table
above. With its update file,
[intro-en-evaluation-2026-11-22-update.md](intro-en-evaluation-2026-11-22-update.md), it records
243 findings, 71 of them substantive, and five problems that run through the pages:

1. drift, since most of the English predates revisions of the Hebrew, including the data sheet's
   freeze on 12 September 2026 and a relabeled roster of sigla;
2. wrong verse references and names, such as Deuteronomy given chapters 40 to 44;
3. terms of art read as ordinary words;
4. an unfinished draft's query marks and garbled sentences;
5. terminology off the house rules.

The evaluation records findings about the Wikisource draft. The offsite edition can draw on
relevant findings while reviewing its own translation. Record any disposition of an evaluation
finding in the evaluation's update file.

Added 2026-12-22: 34 of the findings are about the draft's root page and Abstract, which both changed
on English Wikisource on 2026-12-06, after the evaluation. Recheck those findings against the current
mirror before acting on them.

### Phase 3: three modes for the side-by-side pages (executed 2026-11-22)

Ben's question, "does the current side-by-side allow closing/opening "sides" (all 3 modes:
Hebrew, English, and bilingual?)". The answer was no until this phase, which carries out 2A:

1. In `he_en_table_wct` and `_he_en_table_wci_row_pair` of `py/mb_author/author.py`, mark each
   Hebrew cell, English cell and label row with a class, and wrap the table so that one
   attribute on the page selects the mode.
2. Add a three-button control, Hebrew's own name, "English" and "Both", pinned at the top right
   with room kept for it, hidden until script runs, and with `aria-pressed` on the current
   button. Bilingual is the default and the view without script. The query `?view=he`,
   `?view=en` or `?view=both` names a mode, and nothing is stored. Print follows the mode on
   screen.
3. Give each column its own footnote ids, so that the English footnote links land on English
   copies of the notes. Today every anchor is in the Hebrew column, made by each generator's
   marker functions.
4. Show the material that only the English side has in the English and bilingual modes.
5. Ask `py/mb_misc/mb_html.py` for the viewport tag, which it adds only on request, and stack
   the bilingual columns on a phone, Hebrew above English.
6. Find where the pages' stylesheet, `gh-pages/MAM-with-doc/misc/style.css`, is authored before
   changing it, and keep any new script and style with it.
7. Regenerate with `./.venv/Scripts/python.exe py/main_authored.py gen-misc` and read the diff of
   all three pages. Check each mode at desktop and phone widths in a browser, since the change is
   script behavior.
8. Commit and push. `gh-pages/` is a published product, so the last commit pushed says which
   broad checks it skipped and why, as `AGENTS.md`'s products section requires.

**Executed 2026-11-22** in `C:/Users/BenDe/GitRepos2/MAM-basics`, from `e079f702`, in the commit
that records it here. A sub-agent wrote it; the session that started it reviewed the source
diff, repeated its checks of the pages, and committed it.

1. `he_en_gen_html_file` in `py/mb_author/author.py` writes the three pages with the viewport tag
   and the control. `he_en_table_wct` marks the cells `he-side` and `en-side`, and the label
   rows `he-en-label en-side`. The view is `data-view` on `body`.
2. English copies of the notes already existed, in the English cells of each page's notes
   table; only their ids were missing. `he_en_footnote_ref` and `he_en_footnote_mark` now give
   each side its own: `fnref-he-N` and `fn-he-N`, `fnref-en-N` and `fn-en-N`. The Hebrew ids
   were renamed from `fnref-N` and `fn-N`, which no link in this repository named.
3. The views are rules of `py/mb_misc/styles_authored.css`, the source of
   `gh-pages/MAM-with-doc/misc/style.css`. The script is `py/mb_misc/he_en_view.js`, which
   `py/main_authored.py gen-misc` copies beside the pages. `doc/html-styles.md` records both.
4. Two choices go beyond the design's words. The control is a band fixed across the top of the
   window, its buttons at the right, and the body keeps the band's height clear, so the band
   covers no text at rest and a footnote's target stops below it. And either language shown
   alone narrows the page to 40em, the width of the site's other prose pages.
5. Regeneration changed only the three pages, `style.css` and the new script. A script took
   each page's text at `e079f702` as the oracle: with the intended substitutions applied to it,
   it equals the new page apart from line wrapping, Hebrew included. On each page the ids are
   unique, every in-page link has a target, and every footnote link stays on its own side.
6. **Ben checked the views at desktop width.** The app's browser pane refused its page tools
   and screenshots on a local file, and a local server needs a launch configuration, which only
   Ben may ask for, so the session left the look in a browser to him. The script had passed
   `node --check` and a run against a stub page that exercised `?view`, `aria-pressed`,
   `replaceState` and the scroll that keeps the reader's place. Ben, 2026-11-22: "I took a look
   at desktop width and those pages look fine. I'm not that concerned about how they look at
   phone width." So the phone layout stays unchecked, by his choice. The pages reach the site at
   the next dispatch of the Pages workflow.

The focused tests over the touched surface passed, apart from `py/tests/test_prose_mark_order.py`,
which failed on Phase 2's `doc/intro-en-evaluation-2026-11-22.md`, as it had before this phase.
That file is a finished record; Ben's answer to Decision 9 below let its Hebrew be put in MAM's
mark order, and the lint now passes.

### Phase 4: fixes to the English Wikisource draft (deferred 2026-12-10)

The broader fixes proposed in the evaluation are deferred with maintenance of the full English
Wikisource draft. The hosting decision keeps targeted maintenance of the abstracts in scope.

### Phase 5: upload the GitHub Pages excerpts to English Wikisource (deferred 2026-12-10)

Uploading the excerpts was part of the earlier plan to expand the full draft on English
Wikisource. The offsite edition can consult the excerpts during drafting and review.

### Phase 6: map the English Wikisource draft to the Hebrew (steps 1 and 2 executed 2026-11-22)

1. Keep a tracked section map, with each English section and the Hebrew section it translates,
   starting from the evaluation's section maps. A lint fails if a mapped heading is gone from
   either mirror.
2. On each `fr-ws-intro` refresh, list the mapped English Wikisource sections whose Hebrew
   changed. The refresh derives the list from the mirror diff.
3. Comparing offsite output against the English Wikisource mirror is superseded by review of
   the offsite translation against its Hebrew source. Read any English mirror refresh diff
   as part of maintaining that capture.
4. Rendering the full offsite edition from the English Wikisource mirror is superseded by the
   maintained English source described under "Offsite edition and upkeep".

**Steps 1 and 2, executed 2026-11-22** in `D:/GitRepos6/MAM-basics`, which the commander
assigned, from `9abf4daf`, in the commit that records them here. The commander's brief for them,
`intro-en-phase-6-brief-2026-11-22.md` in its state folder, also asked for Ben's browser check to
be recorded in Phase 3's item 6, which `9abf4daf` had already done.

1. **The section map is `in/mam-ws-intro-en-section-map.json`**, which
   `in/mam-ws-intro-en/README.md`, "The section map", describes field by field. It is JSON for
   three reasons:
   - Two programs read it, the lint and the drift list, and an English section can name several
     Hebrew sections, so it needs a structure that a program reads without a parser of its own.
     A Markdown table would need one, and would set Hebrew and English in bidirectional cells. A
     Python module would mix the judgments with code.
   - Its Hebrew must be written by script, and a JSON file is easily rewritten by one.
   - The repository's JSON writer, `file_io.json_dump_to_file_path`, writes it deterministically,
     so a scripted edit changes only what it means to.

   It sits in `in/`, beside the two mirrors rather than in either of them. Their directories hold
   captures in Unicode's mark order, which the mark-order rule exempts, and the map is authored,
   in MAM's order.
2. **What the map holds.** The 68 sections of the seven English pages with text, the redirect
   having none: 7 leads and 61 headings. Their coverage is 34 full, 30 partial and 4 none. They
   name 65 distinct Hebrew sections, 74 times, on the seven paired Hebrew pages. Two sections of
   the Abstract name sections of the Appendices, which is where their Hebrew is.
   - A section is a heading's own text, up to the next heading of any level. So the evaluation's
     rows were regrouped wherever they split one of the mirrors' sections or joined several.
   - The coverage is the evaluation's, except where its word was none of the three. The two
     Appendices sections that it called "summary", and Chapter 2's section 9.1, which it called
     "full, except its two footnotes", became partial. Chapter 1's "full for the title, none for
     the body" became full for the lead, which holds the title. Two entries had no row in the
     evaluation, the Appendices' title and its notes, and their notes say that their coverage is
     Claude's reading. Every such entry's note says what the evaluation said.
   - Chapter 3's five Hebrew book lists have no headings of their own. So the six English
     sections from "The Letter Text of the Leningrad Codex" to "Book of Deuteronomy" name the one
     Hebrew section that holds the lists, and a change in any list flags all six.
3. **The reader**, `py/ws/ws_intro_en_section_map.py`, names a heading by its text as a reader
   sees it, through a closed dispatch. It recognizes runs of two, three or five apostrophes,
   internal links, and external links with a label. It recognizes no template, tag or entity in a
   heading, raising on any, and it refuses a page holding anything that could hide a heading or
   fake one, such as a comment or a nowiki element that spans lines. Of the fourteen pages that
   the map reads, one Hebrew heading holds links, the Appendices' subsection on the Leningrad
   Codex, and two English headings hold italics. No heading holds a template, and no page holds
   what the reader refuses.
4. **The lint**, `py/tests/test_intro_en_section_map.py`, has four tests. An English page's
   entries must be exactly its lead and its headings, in order. Each Hebrew heading that the map
   names must be on its page exactly once. Each evaluation slice that an entry cites must be in
   the evaluation. And the whole map must be in MAM's mark order. The first test goes beyond
   step 1's words: it also fails on an English section that the map lacks, since without that the
   map would not stay a map of each English section.

   Its **negative control** was a scratch script that ran the four tests over a scratch copy of
   both mirrors and the map, with `paths.in_dir` pointed at the copy. The unchanged copy passed.
   Five copies, each changed by script, each failed the test meant to catch the change, and the
   failure named it:
   1. a Hebrew heading renamed, Chapter 3's section on conjoined words, at line 244;
   2. an English heading renamed, Chapter 3's "Conjoined Words in the Torah";
   3. that Hebrew heading repeated at the end of its page;
   4. an English heading added to the Appendices;
   5. a word in Unicode's mark order, copied from the English Chapter 3, put into the map.
5. **The drift list runs inside `fr-ws-intro`**, in `run()` of
   `py/subcommands/download_wikisource_intro.py`, after the mirror is written. The introduction
   bot's saving run calls the same function, so its runs print the list too. The refresh holds
   both the text it replaces and the text it writes. So the list costs no request and no Git call.
   It comes after the write, so a map out of step with the mirror fails the run loudly without blocking the
   refresh. The list is printed, not tracked: a tracked list rewritten by each run would break the
   mirror's check that a second refresh over an unchanged wiki leaves a clean tree.
   `in/mam-ws-intro/README.md` asks for the list in the refresh's commit message, so Git's history
   keeps it.
6. **The drift list's first output came from a replay.** A refresh's diff is a task of its own,
   so this task ran no refresh. A scratch script gave `drift` the Hebrew mirror of each of the
   twelve latest commits that changed `in/mam-ws-intro/`, against that commit's first parent's.
   The map was in step with every one of them. Six lists were empty: the latest commit,
   `d3f52187`, changed only the mirror's README, and the latest refresh, `5b5c5c58` of 2026-11-07,
   changed only the Leningrad index. The other six named these candidates:
   - `7f43a3c8` of 2026-11-06, which corrected UXCL to UXLC and linked tanach.us on seven pages:
     12, the Abstract's "1. Free Content License" and 11 sections of the Appendices, each with a
     one-line change;
   - `55f5c399` of 2026-11-02: 4, Chapter 3's "Text of the Letters in the Torah" and "Summary of
     Results", and the Appendices' "The Two Main Manuscripts which Underlie the Biblical Text"
     through two of its counterparts;
   - `64494043` of 2026-11-06: 2, the Appendices' "Additional Manuscripts (Tiberian and
     Yemenite)" through two of its counterparts;
   - `f82138dd` of 2026-10-29: Chapter 2's "4.6 Ḥatafim in Non-Guttural Letters";
   - `0cb9332a` of 2026-10-28: the Appendices' "Stages in the Development of the Project";
   - `2716f633` of 2026-10-18: the Appendices' "Printed Editions (Not Based on Tiberian
     Manuscripts)".

   An offline run of the refresh's own drift-list functions, with the mirror's text standing in
   for the download, printed the empty list. With one line of a mapped section changed, and then
   with a mapped heading renamed, it printed that candidate.
7. **Unchanged outputs:** nothing that the mega writes changed, and nothing under `gh-pages/`.
8. **Checks:** Black on the five changed Python files, `git diff --check`, and `py/main_test.py`
   over the new lint and fifteen tests of the touched surface, all 98 passing:
   `test_prose_mark_order`, `test_prose_conventions`, `test_tracked_filenames`,
   `test_h_dot_below_nfc`, `test_entry_point_subcommands`, `test_mega_coverage`,
   `test_product_scopes`, `test_explicit_time_zones`, `test_stderr_error_handler`,
   `test_sibling_reach`, `test_no_machine_paths_in_artifacts`, `test_receipt_update_links`,
   `test_cgj_between_marks`, `test_wikisource_special_page_download` and
   `test_main_download_fr_wikisource`. The new lint also passed with Python's UTF-8 mode off. The
   mega and the full suite are left to the nightly run, as `doc/review-trial.md` says.

### Phase 7: the Hebrew downloaders under Wikimedia's robots.txt (answered 2026-11-23)

Decision 1 decided only the English mirror, and `fr-ws-intro`, `fr-wikisource`, the special-page
download and the bots raised the same question. The rule that Ben approved on 2026-11-23 answers it:
a tracked command keeps the robots.txt setting its own code gives it. "Web requests obey robots.txt"
in `dot-Codex/user-wide-AGENTS.md` states the rule and names the Wikisource download's
`obey_robots_txt=False`. On 2026-12-22 Ben confirmed that the rule is his answer here. No work remains
in this phase.

## Checkouts, interpreters and skills

- **Checkout** Use a full MAM-basics clone in a forest the executing agent owns. The original
  plan was written in `C:/Users/BenDe/GitRepos2/MAM-basics` at `45a975f7`. Begin implementation
  from `main` containing this revision of the plan. The executor verifies the checkout root,
  HEAD, ancestry, branch and status before editing and owns integration.
- **Interpreter** Run `./.venv/Scripts/python.exe` from the full clone's root. For a linked
  worktree, follow the linked-worktree procedure and use the home clone's interpreter.
- **Skills:** `hebrew-prose`, with its `references/mam-basics.md`, for any English rendering of
  the introduction; `iterative-document-editing` for this plan and the evaluation's update;
  `github-issues` for the issue that points here.
- **Verification** Follow [the review trial](review-trial.md). Run `git diff --check`, Black on
  changed Python files and focused tests via `py/main_test.py`. Run any affected generators and
  read their tracked diffs. Check both reading views, their links and the source revision record
  before publishing. The mega and suite normally run nightly.
- **Commits:** on `main`, naming their paths, messages in files; fetch and merge `origin/main`
  before each push; never rewrite history.
- **Privacy:** MAM-basics is public. Nothing from MAM-private goes into it.
- **Publication formats** The [Kindle and paper plan](PLAN-kindle-and-paper-editions.md) covers
  those formats and waits for the reviewed offsite translation.
