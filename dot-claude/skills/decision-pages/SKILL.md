---
name: decision-pages
description: Ben's layout rules for a decision page, the page that holds the decisions Ben must make, and for the results page that goes beside it, with what a chat report leaves to those pages. Use whenever you build or revise a decision page or a results page for Ben, decide what goes on one, or write a chat report that links one.
---

# Decision pages

The user-wide rule "Questions go on a decision page" governs; this skill adds what comes before
the page, the page's layout, and what the chat report leaves to the pages.

## Ask Ben for a missing fact before putting a choice to him

When a fact that bears on a choice is missing and Ben can supply it by hand, such as a wiki
page's history that robots.txt bars an agent from reading, ask him for it first. Give the link,
and say exactly what to copy. Put the choice to him only once the fact is in, never with a
remark that the fact was not seen. Where something may have been lost, follow every reasonable
path to the facts before proposing any act.

Ben, 2026-12-29, of a page that recommended an edit and said further down that the page's
history had not been seen: "when there is important information that I could provide manually,
please ask for it rather than making a proposal with an "apology" buried in it about how you
could not do needed (or at least desired) research"; and, since a correction had been lost, "we
should pursue all reasonable paths to collect information rather than jump to proposing
actions".

## Results go on a results page

Nothing comes before the open decisions. Results, such as the answers to the question that
began the work and the evidence behind them, go on a separate results page that the decision
page links to; a decision on the page keeps only what bears on it.

Ben, 2026-12-20, of a decision page that began with three sections of results, (a) to (c):
"please start decision pages with decisions, not all this stuff" and "in fact (a), (b), and (c)
should probably be on a "results" page, not a decision page. you are frequently using decision
pages as "everything pages", in particular including results as well as decisions on them,
which I think is a bad idea". He put the rule here rather than in the user-wide body: "I don't
want this stuff clogging the user-wide file."

## The chat report points to the pages

By the user-wide section "Final messages begin with one H1 report heading", the pages, not the
report, hold the full answer. A report that goes with a results page or a decision page has only:

1. the direct answer, in a sentence or two, with the results page's link;
2. each open decision's number and question, with the decision page's link. The options, the
   recommendation and the reasons stay on the page;
3. what no page holds, such as the answer to a question that Ben has just asked, or a mistake
   that the session made;
4. the archive status.

The other findings, the figures and the sources stay on the results page. A short answer needs no
page: the report gives it.

Ben, 2026-12-29, of chat reports that repeated their pages: "reports in the chat, whether original
or additional (later), should reference the decision document and/or results document, only
summarizing it very briefly, rather than do what you're doing in many cases which is repeat
almost-wholesale what is already in the decision document and/or result document."

## An option's consequences are what bears on the choice

The user-wide rule asks for each option and its consequences. An option's consequences are what
bears on the choice. How the change would be carried out, such as the files, records and checks
it touches, goes in the executor's notes, not on the page.

Ben, 2026-12-20, of a paragraph listing the files, records and lints an option would touch: "Is
there even a decision I need to make somewhere in that mess, or are you just talking to
yourself?"

## A line of a translation is copied, not rebuilt

A results or decision page that shows a line of the English edition of MAM's Introduction, or of
the English doc-notes, copies that line's HTML from the generated page, with its `bdi`, `abbr`,
`lang` and `dir`, and uses the same font. The page adds no isolation and changes no order of its
own. If the order of such a line is hard to follow, that is a question about the translation:
raise it there, and change nothing on the page.

Ben, 2026-12-28, of such a line on a results page: "decision documents should inherit the same
"smarts" as the translation (wouldn't this be taken directly from the translation?)"

## A doc-note's link shows the doc-note

On a decision page, link a MAM doc-note to its English edition, MAM-with-engdoc. On a results page
and in the report, link it to MAM with doc, or to the English edition where the English is at issue.
Link the chapter on Wikisource, whose page does not show the doc-notes, only where somebody is asked
or invited to edit there by hand. The `verse-links` skill, “The link for a doc-note”, has the command
that prints the links, and the rest of the rule.

Ben, 2026-12-29, of an issue that linked each verse to its chapter on Wikisource: "A better place to
show doc-notes is "MAM with doc"." That day he chose to have his rule for issues hold wherever a
session links a doc-note, in session 97's decision 97-2 A. On 2026-12-30 he asked of a decision page
that linked to MAM with doc: "In the decision document, can you give links to mwed (MAM-with-engdoc)
rather than MAM-with-doc (mwd) please?" That day he chose to have it hold for every decision page, in
session 101's decision 101-9 A.

## Canonical copy

This skill is canonical at `MAM-basics/dot-claude/skills/decision-pages/` and is shared with
Codex through `dot-claude/shared-skills.txt`. Change the canonical copy first, then use the
deployment procedure in `dot-claude/README.md`.
