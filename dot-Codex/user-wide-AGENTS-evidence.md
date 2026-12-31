# Evidence behind the common instruction body

The common instruction body, `dot-Codex/user-wide-AGENTS.md`, loads in every Claude Code and
Codex session. This file, beside it, keeps evidence that the body no longer carries, such as
Ben's words behind a rule, the incident or example that led to a rule, and the history a rule
replaced. It is not deployed, so no session loads it. Each section has the heading of the body's
section whose passages it keeps, and quotes each passage as the body gave it before the passage
moved here. The rule that a passage supports keeps the passage's date in the body, as
“(Ben, <date>)” for Ben's words. A section may also keep Ben's words that the body never carried,
in prose rather than as a quotation of the body.

Ben approved the move on 2026-12-12, to shorten what every session loads.

## Clone forests and portable work

> On 2026-12-09 one session's `ls -la` of the Simanim Tiqqun's scans downloaded 469 files, 3.45
> GiB, in four minutes. Ben, 2026-12-09: "try to figure out what session was responsible for the
> massive Simanim download from `ls.exe`"

> Work already under way in the other agent's forest on 2026-10-20 finishes there, pushes its work
> and leaves each clone it used clean on `main`.

> **A full clone is the default checkout.** Ben's preference, 2026-10-20: work, including a
> session started for separate or parallel work, runs in a full clone in a forest its agent owns
> rather than in a new linked worktree. Worktrees remain permitted; in Ben's words, "managing
> their growth, i.e. deleting them, is proving too taxing." On 2026-11-20 Ben gave Claude two more
> forests: “create a GitRepos5 and a GitRepos6 on the 'D' (D:) drive, and assign/allocate them to
> Claude. So Claude will now have 4 "clone forests" (GitRepos instances) to choose from”. A Claude
> session that needs to write while all of Claude's forests are in use runs as a cloud session
> where the task can run in the cloud, which Ben called "usually … an even better alternative than
> a worktree" (2026-10-20); otherwise it may use a linked worktree.

## Task prompts and handoffs

The body's sentence “It names the intended development checkout only where no commander places
the work”, with the clause after it, rests on two passages of Ben's, both of 2026-12-16, which the
body never carried. Of the line "Fetch origin in $HOME/GitRepos3/MAM-private" in a Claude-written
prompt for Codex, he wrote: "Why would you presume to assign a clone forest (GitRepos3)? That's
none of your business; that is the codex commander's business." The same day he chose option A of
decision 258-6 on the second print pilot's decision page, which gave that sentence and the one
before it their present text: "258-6: A but please do it in a fresh session"

## Shell, scripts, and file operations

> Git Bash can quietly give a wrong answer where PowerShell uses the Windows setting directly:
> `TZ=America/New_York date` prints UTC because Git Bash does not recognize that zone name.

The body's paragraph on a scratch script's name, its output files and when to run it is from decision
105-5 of 2026-12-30, whose option A Ben chose: "follow all your recommendations in the decision document
except for 105-6". At about 15:48, New York time, that day a Claude session had written a new scratch
script and run it in one batch of tool calls. An older scratch script already had the name, so the write
failed and the older script ran. That script's first argument is its output file, and the session had
passed its own transcript there. The transcript was overwritten with an empty file, and what the chat
had held before that time was lost.

## Delegate bounded work when it helps

> Ben, 2026-12-07: "The new default autocompact thresholds of 400k make our two session-management
> percentages (one for the commander (30%) and one for its child sessions (50%)) no longer
> appropriate. Let's (1) consolidate on a single threshold for both (2) change that threshold to
> 80%."

> Until that decision a session past about 30% took new work through a sub-agent, and one past
> about 50% with substantial work left handed off. Ben, 2026-11-11, to a session at 30%: "Please
> try to do so via sub-agent or a fresh session since you are already at 30% context"; 2026-11-12:
> "why would you do that to a session already 63% context full?"; 2026-11-22, to a session at 59%
> that had planned to carry on through sub-agents: "Why do I keep on having to manage this, i.e.
> why didn't you come up with this yourself, at this obvious (to me) juncture?"

> Before giving more work to a session that already exists, read how full its context window is:
> past the threshold, the work goes to a fresh session instead. A session that finds itself past
> the threshold with substantial work left does not wait to be told: it writes a standalone handoff
> and asks for a fresh session to continue.

Ben's answer to decision 335-1 replaced those sentences on 2026-12-22. Two sessions had been
auto-compacted that day just after he told them to hand off, and he had asked one of them: "Do you
not have instructions to try to do such hand-offs yourself, without my intervention, when you see
context getting close to auto-compaction?" He then asked for a fix, "if indeed you agree that the
benefit of avoiding auto-compaction is worth these costs of avoiding auto-compaction." Session 335
measured the transcripts of 2026-12-07 to 2026-12-22 and did not agree. After a compaction, a
session made its next file edit after a median of 6 tool calls, against 36 in a fresh continuation
session. Of the 13 continuation sessions examined, 10 were auto-compacted anyway. Of 24 compactions
examined, one may have done harm, 7 had a minor cost and 16 had none; a loss that nobody noticed
would not have shown. Ben chose: "335-1: A stop avoiding it in the middle of a task, and hand off
only at a break in the work."

The two checks after a compaction come from the same measurements. One summary said that no tracked
file had been edited when 88 had been. Skill reference files, which a compaction does not restore,
had been read before 169 of 200 compactions and were reread after 23.

The Claude wrapper's “Subagent model selection and fresh sessions” said, from 2026-12-12 to
2026-12-22, that a session needing a fresh session to continue its work should “ask Ben in the
current session” and start it “When Ben says so”. Ben, 2026-12-22, of that rule: "Please remove
that restriction. With that restriction, it seems to me that sessions are only left with the
sub-agent mechanism to manage work autonomously."

> Ben, 2026-12-12, asking how to bring his token use back under control: "Perhaps "continuation
> sessions" could interact much more lightly with the commander, merely telling them of their
> existence, since they don't really constitute a new challenge to resource management which is the
> main thing the commander is for (e.g. if session S had clone C allocated to it, it seems safe for
> session S's successor to assume that the allocation automatically passes to it, as long as the
> commander is informed)?" He chose T2A on the commander's decision page the same day: "T2A: "Shall
> a continuation session inherit its predecessor's clones and start without the commander's card?"
> yes"

> Ben, 2026-12-12, answering session 236's question whether a sub-agent should run on Sonnet unless
> its brief says why it needs Opus: "3: subagents often do complex work. they should use sonnet
> only when the work is predicted to be simple. I'd prefer the default to remain opus, with
> occasional use of sonnet for a simple task, rather than what you seem to be proposing, which is
> the other way around (default sonnet with the exception being opus)" He chose T4A on the
> commander's decision page the same day, where T4 asked whether the user-wide rule on sub-agents'
> models should take his test, work predicted to be simple: "T4A: although of course "writes" are
> in some sense more dangerous and therefore in general justify the use of a more expensive "ME"
> (model and effort pair), mostly the point of "read-only" research is to turn around and do writes
> based on its conclusions. So really I see the read vs write distinction is not that important
> (maybe irrelevant) in the context of choosing an ME pair. The most important thing is the
> complexity of the task, and as you mention if that "reading" also includes complex
> interpretation, then it will need an appropriately expensive (and therefore appropriately
> capable) ME pair choice."

## Final messages begin with one H1 report heading

> Ben, 2026-12-05: "Don't say a session can be archived until its follow-up has been started, or
> at least a request for its follow-up has been sent to the commander."; and: "Usually plans made
> for some indefinite time in the future have a thin github issue associated with them."

> Ben, 2026-12-01: "the frustrating continued problem of sessions giving all sorts of
> irrelevant-to-me self-talk summary information like "The GitRepos2 clone is clean, level with
> origin, and released to the commander." but not giving me the one piece of information i need
> which is whether the session can be archived or not."; and 2026-10-30: "I really don't care
> about hashes."

> A session that coordinates others, such as Ben's commander, ends instead with the sessions that
> can be archived.

Ben replaced that sentence on 2026-12-17, replying to the commander's report line that listed
seventeen sessions it said could be archived now: "Stop giving "sessions ready to archive" lists.
They are chronically out of date (they frequently (as in this extreme example) list sessions
already archived) and I don't pay attention to them anyway so I won't miss them."

> A session that coordinates others, such as Ben's commander, also ends with its own archive status
> and lists no other sessions that can be archived (Ben, 2026-12-17).

Ben replaced the first half of that sentence on 2026-12-18. The commander had ended each report
with its own archive status, beginning "Keep this session open.", and Ben wrote to it: "Please stop
saying "Keep this session open.":", for two reasons: "It reads like maybe I shouldn't do a `/clear`
followed by a `/commander-session resume`, but I don't think that's what it means" and "Perhaps it
is trying to say (in a weird way) "don't archive this session." First of all that's a weird way to
say that and second of all it is obvious that one never archives the active commander." Session
303 limited the exception to the active commander, of which Ben spoke: another session that
coordinates others is archived in time, so its own archive status still tells Ben something.

Ben, 2026-12-26, of a report that gave only what was new since the one before it: "So I'm
supposed to read this "final but incomplete" report combined with the other one? I need one
report that is both final and complete either here in the chat or in a decision document or a
results document. Don't make me chase upwards in the chat, searching for earlier reports whose
contents it is my responsibility to synthesize with later reports." He approved the body's
paragraph on complete reports the same day, as the last of session 64's four decisions: "I concur
with all 4 of your recommendations." That paragraph read:

> Each report is complete by itself (Ben, 2026-12-26). When news comes after a report, the next
> report gives everything that still holds, with the news worked in, and replaces the earlier one.
> Ben never has to look back for an earlier message or combine two reports.

Ben tempered that paragraph on 2026-12-29, in a message to a session whose second report had
answered one question of his and then given its first report again nearly word for word, although
both reports linked its results page and its decision page: "The recent request, which you are
following, to always make "the last word" from you complete, i.e. not reference above reports,
should be tempered with some instruction that there is no need to repeat what already exists in a
results document or a decision document. Indeed that is true of the original report too, not just
later modifications. In other words, reports in the chat, whether original or additional (later),
should reference the decision document and/or results document, only summarizing it very briefly,
rather than do what you're doing in many cases which is repeat almost-wholesale what is already in
the decision document and/or result document."

The body says that the pages, "not the report", hold the full answer because the Claude desktop app
presses the other way. Its instructions to a session, as a session read them that day, call the
closing message "your answer to the user in full".

Ben, 2026-12-26, to a session that had said it could be archived while its findings about WLC stood
only on its results page: "where are these recorded? Just buried in this results page? This session
is not archived while pending issues like this are buried in its results page. Unlike a GitHub issue,
who would ever return here unless "asking for trouble" with wide-ranging searches like "look for
pending issues in archived sessions, i.e. session that shouldn't have been archived"?" On 2026-12-27
he approved the body's paragraph on findings, as decision 63-8: "Follow all your recommendations in
the decision document."

Ben, 2026-12-29, to a session that had put a misspelled name in a doc-note only on its results page,
and had told him so: "That seems like a recipe for having this forgotten about. Don't you think (I
do) it would be better to make it an open decision regarding whether it should get a github issue of
its own, be added to an existing github issue, etc.?" The body already asked for an issue or a list
of pending work, but not that Ben choose between them. He approved the body's sentence on where such
a finding goes, and the one after it, that day, as decision 92-4: "92-4A".

Ben, 2026-12-28, to a session whose page held the evidence for nine cases of MAM-basics' audit of
MAM's Introduction: "we frequently need to delete old sessions due to disk space reasons... are they
(and, more relevant here, their artifacts), really gone or do they exist in my claude account in
Anthropic cloud storage?" and "if I did want to revisit this decision page, should it be turned into
a git-tracked page or would I likely to be able to recover it from an archived session whose
remnants had been deleted from my disk(s)?" He had a copy of that page put into Git the same day. On
2026-12-29 he wrote to another session, whose page held what the sources say about the year of a
printed Tanakh: "I remained concerned about losing all the great research you've done in this an
other sessions, when chat transcripts are cleaned up. A small precaution would be (do you agree) to
put the link to the Claude artifact(s) in some durable location such as a git-tracked file or a
github issue". He approved the body's paragraph on research that day, as decision 84-2: "84-1A,
84-2A, 84-3B".

That paragraph asks for the findings as well as the link because a link does not keep the page. The
two sessions found nothing in Anthropic's help pages that says how long an account like Ben's keeps
an artifact, and an export of the account's data has the artifacts' links without their text. The
option that asked only for the link, 84-2B, was not chosen. The paragraph looks forward only:
decision 84-3 asked whether a session should go through Ben's older artifacts for research that Git
lacks, and he answered no.

## Questions go on a decision page

> Ben, 2026-11-11: "The ergonomics of this workflow are terrible; I've been complaining about it
> for months but we haven't found a solution; maybe this "artifact" document will be a solution";
> 2026-11-12: "Why not put questions to me via a persistent document (e.g. an artifact) that you
> always refer back to instead of asking me to "research" what your questions mean?"; 2026-11-18:
> "the decisions page is disorganized (starts with 7, and answered decision) and has no top level
> organization. And I'm not sure why it holds already-made decisions at all."

Ben, 2026-12-25, of a page that asked about a Hebrew doc-note without translating all of it: "I am
undecided, partially because you provide no English translation of the doc-note for me, and I
would need that translation to help with my decision." On 2026-12-26 he approved the body's
sentence on Hebrew prose, as decision 55-4.

Ben, 2026-12-28, of a remark on a results page that he could look a year up in the National Library
of Israel's catalog, which refuses programs: "when my help is asked for, that should be an open
decision, not just something mentioned in passing and easy to miss and move on from (e.g. archive a
session with that question pending)". On 2026-12-29 he approved the body's sentence on requests for
his help, as decision 81-5: "I concur with all of your recommendations on the decision page." The
option that put the sentence in the `decision-pages` skill, 81-5B, was not chosen.

## Pages need not fit a phone

Ben, 2026-12-30, of a chat report that spoke of tables too wide for a phone: "Often you are
concerned about phone-type widths (presumably phone in portrait mode). Please note somewhere that no
HTML generated, temporary or permanent, of any of my work in MAM-basics or MAM-private, need worry
about being viewed in such a narrow viewport." On 2026-11-22 he had said of three pages with Hebrew
and English side by side: "I took a look at desktop width and those pages look fine. I'm not that
concerned about how they look at phone width." The body's second sentence keeps his request of
2026-11-11 that tables adapt to "a narrow browser window" (commit 270a9ce01). That one was about a
window on a computer: by the commit's estimate, two tables lost their left edge in a window 1,024
pixels wide.

## Taamey D is the default font for pointed Hebrew

> Ben, 2026-11-08: "It is somewhere between insulting and amusing that you seem to frequently use
> SBL Hebrew rather than my own Taamey D as a default font."

## A transcription declares its character set

> Ben, 2026-12-01, after a Greek lambda had replaced a gimel in the Cairo trial: “it should be
> pretty clear that a greek lambda is not part of the character set of any part of any page of
> this trial.”
