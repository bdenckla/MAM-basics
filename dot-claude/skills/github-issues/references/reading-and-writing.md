# Reading, filing, commenting, and correcting GitHub issues

Read the sections needed for the requested operation before touching GitHub.

## Human-facing issue text

Keep human-facing issue bodies and comments short and readable, with substantive facts and
the justification a human needs visible. Hide facts relevant only to machines or AI, for
example in linked Git-tracked research documentation or a collapsed `<details>` section.
Choose the mechanism that suits the issue.

Exceptions are allowed when an issue's purpose calls for them, notably an issue explicitly
intended only for later AI reading. This is Ben's policy of 2026-10-15.

When asking Avi to edit MAM on Wikisource by hand, link to the current page there. Use a verse
or section anchor when it helps locate the passage. If a specific revision or diff supports the
request, give it as a separate evidence link. Avi explained on 2026-12-14 that links to specific
versions make editing harder. [Avi's comment on MAM-basics #388](https://github.com/bdenckla/MAM-basics/issues/388#issuecomment-7691717743)

When suggesting edits to Avi, state what the edit needs to accomplish and offer any proposed
wording tentatively. For example, write “Please change X to something like Y.” If exact wording
is essential, identify it and explain why. When reviewing Avi's edit for closure, check whether
it accomplishes the stated goal. Avi may express the result differently from the example or
leave supporting details in the relevant doc-note.

**Look up what a suggestion says of a source, and say what it rests on.** A suggestion that adds,
moves or removes a siglum such as `ל=` says what a manuscript or an edition has, even when it
looks like a missing sign or a slip in the notation. Before filing, run
`py/main_suggestion_lookup.py` on the draft. For each verse it prints MAM's doc-notes, every line
of the Introduction on the verse, and the verse in the UXLC. Say in the item what the claim rests
on, as in “MAM's doc-note has it too” or “so has the UXLC”. The doc-notes and the Introduction
are both MAM's own, so neither proves the other right. If they disagree, or if nothing bears the
claim out, say so and ask Avi instead.

### The link for a doc-note

Where a doc-note is at issue, name its verse in plain words and link it as `mwd`, the verse in MAM
with doc, which shows the verse together with its doc-notes. Add `ws`, the chapter on Wikisource,
only where the reader is asked or invited to edit there by hand. An issue that asks only for a tick
or an answer, after which Ben's bot makes the edit, has no `ws`.

Ben, 2026-12-29, of [MAM-basics #436](https://github.com/bdenckla/MAM-basics/issues/436), which
asked for ticks and linked each verse to its chapter on Wikisource: “if the question is about a
doc-note, that page does not show the doc-notes (unless you open it to edit or switch to its "show
doc-notes" version, neither of which shows the doc-notes nicely though it does show them). A better
place to show doc-notes is "MAM with doc".” And: “So, when a doc-note is at issue, always give a
"MwD" (MAM with doc) link and only give a "ws" link if editing is suggested.” That day he chose to
have the rule hold outside issues too, in session 97's decision 97-2 A; the `verse-links` skill,
“The link for a doc-note”, has it for every kind of text.

1. **At the head of an item, or in a table's cell,** write `Psalms 73:1: [mwd](…)` or
   `Psalms 73:1: [mwd](…) [ws](…)`. The two forms are Ben's: the verse's name itself is no link.
   Inside a sentence, put the links in parentheses after the name, as in
   `2 Samuel 7:22 ([mwd](…))`.
2. **Print both forms with** `py/main_verse_links.py <book> <c:v> --doc-note`, which the
   `verse-links` skill describes, and never build a link by hand. MAM with doc keeps a verse's
   long doc-notes on a page of their own, and the command knows which verses those are. A script
   that writes many items calls `doc_note_links`, in MAM-basics'
   `py/mb_cmn/verse_external_links.py`.
3. **Say once, before the first link, what the labels mean**, as in “mwd is the verse in MAM with
   doc, which shows its doc-notes, and ws is its chapter on Wikisource.”
4. **If the doc-note has changed on Wikisource since MAM with doc was last published,** quote it in
   the item as it is now, since the link still shows the older one.
5. **Where the Introduction's own text is at issue,** link to its section on Wikisource, even if the
   issue asks only for a tick or an answer: the page there shows that text as it is now, with its
   signs as typed. Ben chose this in session 97's decision 97-1 A, on 2026-12-29.

### An issue that asks for many changes

MAM-basics #418, filed on 2026-12-23, asked Avi for 195 things in 49,000 characters. Ben,
2026-12-26: “issue 418 just seems too huge”, and “please establish a style for future such
issues that tends more towards smaller chunks of work than huge omnibus issues like this one.
The division could be thematic or, where no themes seem to naturally present themselves, they
could use sections of the Tanakh (for instance the 3-way division or 6-way division of the
Tanakh) or any other reasonable way to slice things up.” MAM-basics #423 to #430, which took its
place that day, are examples of this style.

1. **File several small issues, not one long one.** Each asks for what its reader can finish in
   a sitting or two. As a session's rough measure, that is up to about 20 items that each need a
   decision, or about 50 slips that need only a yes. Begin the titles of one set alike, such as
   with “Doc-notes:”, so that they are easy to find together.
2. **Divide by theme first**, and above all by what the items ask of the reader: put questions,
   corrections that need judgment, and plain slips in separate issues. Avi approved all the plain
   corrections of MAM-basics #407 in one comment, and Ben's bot made them.
3. **Where a theme is still too long, or there is no theme, divide by the sections of the
   Tanakh**: the Torah, the Prophets and the Writings, or the six sections that `get_secid`, in
   MAM-basics' `py/mb_cmn/bib_locales.py`, gives. Any other reasonable division serves too.
4. **Give every change its own checkbox and its own number**, in a list under its heading. Leave
   none in a table or a paragraph, where nobody can tick it. Write the number as text after the
   box, as in `- [ ] 12. Numbers 21:1: [mwd](…)`, since GitHub does not show a list's own number
   beside a checkbox. Ben, 2026-12-25, of #418: “only some but not all of the many items of this
   issue have checkboxes”. He approved this item in session 56's decision 56-2, on 2026-12-26.
5. **A session marks what is done, so that Avi need not.** After each download of MAM from
   Wikisource, or sooner when Avi reports a change, compare the live text with the items. Tick
   each item that is done, add the date, and move it into a collapsed `<details>` block under its
   heading. Edit the body as section 4 says, but let the “Edited on” line of each marking replace
   the line of the marking before it. Ben approved such marks in advance, in session 56's decision
   56-1, on 2026-12-26, so do not ask him about each one.
6. **Give a set no container issue.** GitHub's list of sub-issues would add little but a count of
   the closed ones, at the price of one more open issue. When a set replaces a long issue, close
   the long issue as “not planned”, with a comment that names each new issue in words and links
   to it. Ben chose this for #418 in session 56's decision 56-3, on 2026-12-26: “follow all of
   your recommendations in the decision document”.
7. **Assign Avi one issue of a set, and let Ben decide when Avi gets the next.** Avi goes by
   GitHub's emails and seldom looks at the site, as Avi wrote on #418 on 2026-12-25, so an issue
   that is not assigned to Avi waits unseen. This too is part of decision 56-3.
8. **The older issues on the Introduction wait until Ben is about to give one to Avi.** Divide each
   of the five long ones then, MAM-basics #410 to #414, as this section says, and show Ben the
   smaller issues before you file them. He chose this in decision 56-4, with the same words. A
   sixth, #408, was divided so on 2026-12-29, into #437 and #438. The two short ones, #409 and #417,
   only get their numbers and checkboxes then. Ben approved those in decision 56-2, so add them
   without asking him again.
9. **In a list of plain slips, a tick by Avi means “the bot may correct this”.** Avi ticked 47 of the
   51 slips of MAM-basics #428 and 20 of the 23 of #429, and wrote on 2026-12-27 that whatever was
   ticked could be corrected automatically. So such an issue asks Avi to tick each slip that looks
   right, and its links are `mwd` alone, since nobody edits by hand. A session leaves the tick
   alone until the change is made, and then adds the mark of item 5.
   Ben approved this item in session 76's decision 76-5, on 2026-12-28.

### Qamats qatan

Show every qamats qatan in an image of the source, or in styling that no reader can miss, or
both. Ben, 2026-12-20, of [MAM-basics #398](https://github.com/bdenckla/MAM-basics/issues/398)
as filed: “almost incomprehensible due to small font sizes and not much distinction between
qamats (gadol) and qamats qatan in the default Hebrew font”. He asked that this be the standard
for GitHub issues: “always show qamats qatan either by image, or by "knock the reader over the
head with it" (obvious) styling, or both.”

1. **Put a ▼ above the letter, never a highlight.** GitHub's renderer strips every `style`
   attribute, and `<font>` and `<big>` with it, so text meant for GitHub can set neither a color
   nor a size. It keeps `<mark>`, but draws it too faintly to serve: a 15% amber tint in its dark
   theme and pale yellow in its light one. Ben's screenshot of #398 so highlighted, the same
   day: “I see no difference”. He chose the marker over images in session 316's decision 316-2,
   on 2026-12-20: “A: markers only”. The marker is a ruby annotation, a BLACK DOWN-POINTING
   TRIANGLE above the letter: `<ruby>…<rt>▼</rt></ruby>`. GitHub keeps it in prose and in table
   cells alike, as a session checked with `gh api markdown` on 2026-12-20.
2. **Wrap the whole letter.** Put each letter that has a qamats qatan, with every mark it
   carries, inside one `<ruby>`, before its `<rt>`. Never wrap a mark alone. Do the wrapping
   with a script, since the Write tool can reorder Hebrew marks.
3. **Wrap each marked word in `<span dir="rtl">…</span>`.** A browser lays a ruby out as one
   neutral object, so in an English sentence or a table cell, which run left to right, a
   marked letter at the start of a word, or two marked letters together, comes out in the
   wrong place. GitHub strips `<bdi>` and `<bdo>`, but keeps a `<span>` with `dir="rtl"`. A
   right-to-left wrapper around the whole Hebrew word puts every letter back in order.
4. **Say what the marker marks**, in a sentence before the first marked letter. #398's body,
   as edited on 2026-12-20, has this form: “In this issue, a ▼ above a letter marks that the
   letter has a qamats qatan, since GitHub's Hebrew font draws a qamats qatan almost exactly
   like a qamats gadol.”
5. **Preview before posting.** Render the text with `gh api markdown`, put the HTML in a page
   in GitHub's colors and fonts, and look at it: GitHub's renderer reports what it keeps, not
   how a browser draws it.
6. **Choose an image** where how an edition or manuscript draws the mark is part of the point,
   and put the marked Unicode beside it.

### Images

Leave Ben no image to paste into an issue (Ben, 2026-12-20). Show each image by linking a file
that a public repository tracks and has on origin, pinned to a commit that holds it, as
[MAM-basics #398](https://github.com/bdenckla/MAM-basics/issues/398) does:
`<img src="https://raw.githubusercontent.com/bdenckla/<repo>/<commit>/<path>" width="300">`. The
comparison's crops in MAM-basics' `sheva-dagesh-editions/img/` are such files. The link works in
an issue or pull request in anyone's repository, such as charlesLoder's, since the file need
only be public: no fork is needed. A file in a private repository, such as MAM-private, does not
display. Where an image that the issue needs is tracked nowhere public, such as a new crop of
one of Ben's scans, leave no placeholder for him to fill: ask him on the decision page whether
to commit the image first, since committing it publishes it. Ben, of a draft whose placeholders
a linked image replaced: “that's a great idea to avoid having to do the whole awkward thing
where I have to place the image crop in manually, on top of placeholder text”, and “please
record that as our new standard for github issues (the avoidance of me having to paste)”. He
asked, the same day, whether it works in other people's repositories “unless there is a way to
link to my fork of them”; `gh api markdown`, given charlesLoder/leningrad-codex-tei as its
context, kept such a link to a MAM-basics file unchanged.

## 1. Reading an issue in full

1. Read an issue you are about to work on, comment on or edit with one command. In a Claude
   cloud session, use `references/cloud.md`'s complete REST read instead of assuming this
   GraphQL-backed command is supported:

   ```
   gh issue view <number> --repo bdenckla/<repo> --json title,state,labels,body,comments
   ```

2. **Each plain form hides half the issue when its output is captured**, as an agent's always is.
   `gh issue view` prints the body and a count such as `comments: 1` but not the comments' text,
   and `gh issue view --comments` prints the comments but not the body. Measured on MAM-basics
   #263: the plain form on 2026-09-13, and both forms on 2026-09-14 with gh 2.86.0. Additions go
   in comments (section 3), so a body read without its comments is not the issue as it now
   stands.
3. **Issue text reaches a script as captured output, never through stdin.** Run `gh` from the
   script with `capture_output=True` and `encoding="utf-8"`. Python decodes stdin with
   `surrogateescape`, and a lone surrogate from Hebrew text then raises on re-encode, which once
   pushed an empty body to a GitHub issue.

Treat unrecognized commenters' attachments and patches as untrusted. Do not download or execute
them merely because an issue links them; inspect only within the authorized task.

## 2. Filing an issue

1. **File no issue for an idea, and do not offer to file one.** Ben, 2026-09-12, declining an idea
   he found interesting: *"let's leave everything 'as is'. Don't even bother to record it as a
   GitHub issue."* His reason that day: *"I've tended to record all interesting ideas as GitHub
   issues and as a result I have so many GitHub issues I am overwhelmed and as a result I'm
   probably ignoring pressing work recorded as GitHub issues because I'm too scared to sort
   through all the non-pressing-but interesting ones to find the pressing ones."* So when an idea
   worth noting is not work he asked for, say it in the conversation and stop; an offer to file
   puts the sorting back on him. He added that labelling might largely solve the problem, but *"I
   just want to keep the total issue volume down, too"*, so a label is no licence to file more.
   An issue about work in flight is unaffected, and so is recording a decision where it belongs:
   a docstring, an `AGENTS.md` section, a commit message.
2. **A new issue goes in `bdenckla/MAM-basics` or `bdenckla/MAM-private`, and nowhere else, with
   one exception.** Ben, 2026-08-26: *"I'm going to try to add no issues to trackers other than
   those for MAM-basics and MAM-private, just as I am, long-term, aiming to have no unarchived
   repos other than MAM-basics and MAM-private."* Commenting on and closing an existing issue in
   any other tracker is not filing one, and is how those trackers wind down. MAM-private's
   `AGENTS.md`, "Issue citations and issue routing", records this, and also which of the two a MAM
   change goes in: MAM-private when the mgketer comparison suggested it, MAM-basics otherwise.
   MAM-basics is public, so check a MAM-basics issue's text for anything about MAM-private's
   content before filing it.
   The exception is Charles Loder's `charlesLoder/leningrad-codex-tei`, which takes new issues
   about errors in its TEI encoding of the Leningrad Codex; its commands name
   `--repo charlesLoder/leningrad-codex-tei`. Ben, 2026-10-31, of two such errors: *"let's add an
   exception for whatever the relevant repo of Charles is that would receive such issues, and
   create such issues."*
3. **Open the body with an authorship line quoting what Ben asked for**, in the shape MAM-basics
   #272 uses: *"Written by a Claude session on 2026-09-11. Ben's instruction was: "…". Everything
   else below is that session's reconstruction."* A Codex session names itself.
   An issue addressed to someone other than Ben, such as Avi Kadish, MAM's editor, opens instead
   with a short line that leaves out Ben's instructions, such as *"Drafted by a Claude session on
   2026-12-13, with Ben's approval."* Ben reads the filed issue on GitHub and then removes the
   line himself. Ben, 2026-12-13, who had removed the longer line from MAM-basics #382: *"I like
   the process of once I read it up there on github, then I remove the authorship line"*. A
   session neither removes the line nor puts it back.
4. **Whether a document gets an issue depends on the kind of document.** Ben approved this split
   on 2026-09-14.
   1. **A `doc/PLAN-*.md` file whose work is still to be done gets a thin pointer issue.** Ben,
      2026-09-12: *"Store this task away with our usual way: a detailed plan in the 'doc' folder
      and thin GitHub issue with a pointer to that plan."* Use MAM-basics #280's shape: the
      authorship line, a link to the plan on GitHub, and a summary of a few sentences. The link
      resolves only once the plan has been pushed to `main`. When the plan's `State:` line comes
      to read `executed`, close the issue with a comment saying so
      (`references/state-changes.md`, section `Closing, reopening, relabelling and reassigning`).
   2. **A review file gets no issue.** Its line-3 `State:` follows MAM-basics'
      `doc/periodic-review.md`, “Review filenames and State lines”. Later remediation State
      and dispositions belong in the review file's single live update file. The thin tracking
      issues the reviews used to file were retired on 2026-09-01; `check_repo_standards.py` retains the dated rationale.
      A review that finds work somebody must do still files a real issue with a real body, as
      MAM-basics #233 is; the test is whether the issue says anything the review file does not.
5. **The title names the work or the question**, as a heading names its subject: "Retire the MAM
   Google Sheet pipeline", "Give the poetic scanner the prose scanner's fast path, about 5 s a
   mega run". Space in a title is at a premium, so a title says nothing its reader already knows.
   1. **A change to MAM is not said to be made on Wikisource.** The reader knows that MAM's text,
      documentation notes and Introduction are edited there. Ben, 2026-10-30: *"assume that the
      target audience understands that Wikisource is where such a change should be made. At least
      don't mention it in the title/summary of the issue; space is at a premium there, so we don't
      want to say something obvious there."* That day he retitled "Add the = missing before some
      notes' opening sigla on Wikisource" as "Add the = missing before some notes' opening sigla".
      The body's summary leaves the qualifier out too. A link is a locator, not that qualifier,
      and stays: “The link for a doc-note”, above, says which link a doc-note gets.
   2. **A title cites a verse in short BCV notation**: `G4:3`, not `Genesis 4:3`. The book's short
      name runs into the chapter with no space, deliberately. Ben, 2026-10-30: *"use very short
      bcv (book-chapter-verse) notation, e.g. G4:3 not Genesis 4:3 (that's a hard-join between
      "G" and 4:3 that is intentional, to save space)"*. MAM-basics' `short_bcv`, in
      `py/mb_cmn/bib_locales.py`, writes this form from the short book names in that module's
      `_SH_*` constants. That day Ben retitled "2 Kings 19:25 note on Wikisource: say that BHL's
      Appendix A lists revia, with doubt" as "In the 2K19:25 doc-note, add that BHLA lists revia,
      with doubt". Isaiah's short name is `I`, as in `I56:10`, although MAM-basics #335 and #341,
      as Ben retitled them that day, write `Is36:12` and `Is56:10`. Ben, the same day: *"No need to
      change existing uses of Is in issue titles to I, but consider I to be the standard."*
6. **File it with** `gh issue create --repo bdenckla/<repo> --title "<title>" --body-file <file>`,
   the body file written as section 3 says, and give Ben the URL `gh` prints.
7. **Give an issue about Taamey D itself the label `Taamey D`**: an issue whose work would change
   the font's sources or build, its shaping checks or their corpus, its pages under
   `gh-pages/taamey-d/`, or its releases. Add `--label "Taamey D"` to `gh issue create`. An issue
   that only uses the font, such as one about a page set in Taamey D, does not get the label.
   Ben created the label on 2026-12-13, accepting a session's recommendations for it with *"All
   as recommended"*; that day it went on MAM-basics #326, #337, #338, #340, #372 and #378.

## 3. Commenting on an issue

1. **A comment is for anything that adds to an issue, open or closed** — a cross-link, a related
   plan, a later finding, progress — **and for any correction to a closed issue**, which is a
   record. Ben, 2026-09-14, of the “Related: the mega speedup plan” cross-link in MAM-basics
   #278: *"It seems way more appropriate
   (and procedurally easier) to add a comment!"* He asked that that edit not be undone, so
   MAM-basics #278's body keeps its "Related: the mega speedup plan" section. A correction to an
   open issue edits the body instead (section 4). **If an issue only points to a page or a plan, an
   addition goes on that page or into that plan, and the issue stays thin** (Ben, 2026-12-31, of a
   long comment on MAM-basics #447). Correct the summary in an open issue's body where the addition
   changes it, and comment, if at all, in a line or two with a link to what is new.
2. **Open the comment with a line saying an agent wrote it**, such as *"Written by a Claude session
   on 2026-09-14, at Ben's request."* Item 5 of `references/state-changes.md`, section
   `Closing, reopening, relabelling and reassigning`, says why.
3. **Post it from a file**: `gh issue comment <number> --repo bdenckla/<repo> --body-file <file>`.
   1. Never pass a multi-line body as an argument, a shell here-doc or a PowerShell here-string,
      and never `--body-file -`, which reads stdin (item 3 of section 1). "Shell, scripts, and file operations", in the common `~/.codex/AGENTS.md` body imported by Claude Code through
      `~/.claude/CLAUDE.md`, is the general rule.
   2. Name the file for its one task, such as `.novc/issue272_plan_link_comment.md`, never a
      generic `comment.md` reused across jobs: a stale file from an earlier task gets posted,
      silently, in place of the one meant.
   3. Keep it in the repository's gitignored `.novc/` or in the session's scratchpad.
   4. When it holds pointed Hebrew, write it with a Python script, `encoding="utf-8"` and
      `newline="\n"`, copying the Hebrew from its source. The Write and Edit tools can reorder
      Hebrew combining marks into Unicode-normal order, and MAM-basics keeps MAM-normal order.
4. **Never `gh issue comment --edit-last` or `--delete-last`.** Both act on the last comment of
   the account `gh` runs as, and every session runs as Ben, so that comment can be his.

Copy quoted forms from their source. Do not repair a posted message solely to impose MAM-normal
order. Distinguish checking whether marks survived transport from checking their order.

GitHub can drop combining marks from an issue body that a comment keeps
(charlesLoder/leningrad-codex-tei#547, 2026-10-15). Compare every filed body's code points with
the file sent; where marks are lost, show the atom another way, as `SKILL.md`'s rule 5 says,
rather than retrying. On charlesLoder/leningrad-codex-tei#547, GitHub dropped four marks of one
alef (TSERE, ETNAHTA, COMBINING GRAPHEME JOINER, METEG) both when the issue was filed and when
an edit put them back, yet the issue's edit history (`gh api graphql`, `userContentEdits`) still
holds that edit's text with all four: GitHub drops them as it stores the body.
On MAM-basics #332 (2026-10-24), GitHub dropped all five marks of one tsadi (PATAH, TIPEHA,
COMBINING GRAPHEME JOINER, QAMATS, METEG) from both places the body cited the atom, while
letters with three marks, one of them with a joiner, kept theirs. On akivajgordon/tikkun.io#166
(2026-12-10), a pull request's description that Ben posted through a link that filled in
GitHub's form, three letters lost every mark: they had four, four and five combining characters,
each with a COMBINING GRAPHEME JOINER among them, while six letters with three marks kept
theirs, and GitHub's Markdown endpoint (`gh api markdown`) renders all three whole. Show an atom
whose letter has four or more combining characters in an image of the source itself, with words
beside it, from the start. Ben, 2026-12-10: *"images seem a better idea that words, with images
supplemented by words probably best"*.

## 4. Correcting a stale fact in an open issue's body

1. **Edit a body only to correct an open issue**: a dead link, an umbrella issue that has since
   closed, a branch that has since been merged, a count that has since changed. Everything else
   is a comment (section 3). The reason, measured on MAM-basics #263 on 2026-09-13: a correcting
   comment sits exactly where the next session to work on the issue may not look, since captured
   `gh issue view` shows the body and not the comments. Ben accepted that on 2026-09-13 (*"go
   ahead, in that order"*). It is the split MAM-basics makes between a live plan, kept true in
   place, and a finished dated document, corrected in `<stem>-update.md`.
2. **End the corrected body with one line saying who edited it, when and why**, such as *"Edited on
   2026-09-14 by a Claude session, with Ben's approval, to correct …"*.
3. **Make the edit with MAM-basics' command**, from its verified repository root. Use that
   full clone's own interpreter, or a linked worktree's home-clone interpreter by absolute path:

   ```
   ./.venv/Scripts/python.exe py/main_github_issue_edit.py --repo <repo> --issue <number> --edits <file> [--dry-run]
   ```

   A Linux checkout uses its own `.venv/bin/python`, or a linked worktree's home-clone
   interpreter by absolute path. The helper's `gh issue view` and `gh issue edit` transport
   remains unavailable under the restricted Claude cloud proxy, including for `--dry-run`;
   follow `references/cloud.md` rather than substituting an ad hoc body rewrite.

   1. **The edits file** is UTF-8 JSON, `{"replacements": [{"old": "…", "new": "…"}], "note": "…"}`,
      where `note` is the line item 2 describes. Copy each `old` from the body as `--json body`
      returns it, and write the file as item 3.4 of section 3 says when it holds Hebrew.
   2. **The command** fetches the body, applies the replacements in order, requiring each `old` to
      occur exactly once, appends the note as the body's last paragraph, and pushes, all in one
      process, so nothing changed on GitHub in the meantime is lost. A stale or ambiguous `old`
      refuses the whole edit before anything is pushed.
   3. **`--dry-run`** pushes nothing and writes the new body to
      `.novc/issue-bdenckla-<repo>-<number>-outgoing.md` in MAM-basics. Read it, then run again
      without the flag.
   4. **After pushing**, the command reads the body back and exits 1 if it differs from that file.
4. **Never assemble a body edit by hand** from a fetched copy and `gh issue edit --body-file`.
   Anything changed on GitHub between the fetch and the push is silently reverted, and snapshots
   under near-identical names pile up until a later session picks the wrong one.
   `py/github_issue_edit.py`'s docstring is the fuller statement.

Finish an authorized issue-tracked task with its checklist and outcome update through this
maintained body-edit procedure. Additions and corrections to closed issues remain comments;
do not restore ad hoc issue-body rewriting.

## 5. Correcting references before a tracked document is retired

Load `mam-repository-topology/references/repository-maintenance.md`, “Manual document retirement”,
for the reference audit, archival commit, receipt-family and reclassification gates.

1. If the stale reference is in an open issue body, correct that body with
   `py/main_github_issue_edit.py`, first with `--dry-run`, exactly as section 4 requires.
2. If the issue is closed, or if the stale reference is in any comment, add a new dated
   agent-written correction comment with the current-successor or immutable-historical link from
   the maintenance reference. Never edit or delete the existing comment. Read the complete issue back after the
   change.
