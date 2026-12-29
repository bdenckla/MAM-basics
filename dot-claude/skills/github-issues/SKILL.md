---
name: github-issues
description: Ben's rules for reading, filing, commenting on, editing, closing, reopening, relabelling, reassigning, or citing GitHub issues. Use for any issue operation, for issue citations whose tracker could be ambiguous, whenever filing an issue or offering to file one comes up, and before drafting any text that Ben or a session will post to GitHub, such as an issue, a pull request's description or a comment.
---

# GitHub issues

Load the reference for the requested operation before touching GitHub. These rules apply
throughout:

1. Every `gh issue` command names its repository with `--repo bdenckla/<repo>`, or with
   `--repo charlesLoder/leningrad-codex-tei` under the one filing exception that
   `references/reading-and-writing.md`, section 2, item 2, records.
2. On Ben's machines, `gh` acts through Ben's account; cloud authentication is discovered
   separately. Every issue, comment, body edit, or state-change comment
   written by a session says that it is agent-written and gives the date.
3. Multi-line issue text is written to a uniquely named UTF-8 file in a gitignored scratch
   directory and passed with `--body-file`. Never use stdin, a here-document, a PowerShell
   here-string, `--edit-last`, or `--delete-last`.
4. Do not file an issue for an idea Ben did not ask to pursue, and do not offer to file one.
   Say the idea in the conversation and stop.
5. GitHub drops every mark of a letter that carries four or more combining characters (in
   every case seen, a COMBINING GRAPHEME JOINER among them) from an issue's or pull request's
   description, however it is posted, and an edit that puts them back loses them again; letters
   with three keep theirs. Check every text meant for GitHub, one drafted for Ben to post
   included, for such letters before it is posted, and show such an atom in an image of the
   source itself, with words beside it. `references/reading-and-writing.md`, section 3, gives
   the cases.
6. Show every qamats qatan in text meant for GitHub in an image of the source, or in styling
   that no reader can miss, or both. GitHub's Hebrew is small, and its font draws a qamats
   qatan almost exactly like a qamats gadol. `references/reading-and-writing.md`, "Qamats
   qatan", gives the styling that GitHub keeps and Ben's words.
7. Where a doc-note of MAM is at issue, name its verse in plain words and link it to MAM with
   doc, as in `Psalms 73:1: [mwd](…)`. Add `[ws](…)`, the chapter on Wikisource, only where the
   reader is asked or invited to edit there by hand: a tick that lets Ben's bot make the edit
   needs none. `references/reading-and-writing.md`, "The link for a doc-note", gives the command
   that prints both links, and Ben's words.

## Route by operation

- **Claude cloud session:** read `references/cloud.md` before a live operation. Citation and
  authorship rules apply even when the requested tracker or transport is unavailable. Use the
  complete REST read there when the cloud proxy restricts `gh issue`'s GraphQL transport.
  The required issue-body editor remains unavailable under that restricted proxy.
- **Read, file, comment, or correct an open issue body:** read
  `references/reading-and-writing.md`. A full read uses
  `gh issue view <number> --repo bdenckla/<repo> --json title,state,labels,body,comments`.
  Additions and corrections to closed issues are comments. Only a stale fact in an open
  issue's body is corrected in place, through MAM-basics'
  `py/main_github_issue_edit.py` procedure.
- **Close, reopen, relabel, or reassign:** read `references/state-changes.md`. Post a comment
  saying why as part of the act; the timeline event records no reason. Never close, or suggest
  closing, an issue until its work is both committed and pushed.
- **Write or audit citations:** read `references/citations.md`. A bare `#NN` is meaningful only
  in a repository-defined context. In cross-repository prose, name the repository. In a GitHub
  issue or comment, link another repository's issue with its full URL. Never let a non-issue
  number render as an issue link.
- **Audit, migrate, or interpret MAM-basics citations:** also read
  `references/mam-basics-trackers.md`. That reference carries the collision history, evacuated
  tracker exceptions, and data-rendering traps that do not belong in every issue task.

## Issue-only sessions

A session started only for issue operations changes no Git state. It never commits, stages,
switches, stashes, resets, cleans, merges, fetches, pulls or pushes, and it writes files only in
its scratch directory or a `.novc/` folder. Read-only Git is fine; origin's current state comes
from `gh`, not `git fetch`. Such a session holds no checkout, so it may share one that another
session is writing in. It runs outside Claude Code's plan mode, because filing is not read-only
work. Ben, 2026-10-30: "should not need to do any git-impacting actions, and therefore should
not do any git-impacting actions, using, if it needs to write any files, either its scratchpad
or a .novc folder in some repo".

## Canonical copy

This skill is canonical at `MAM-basics/dot-claude/skills/github-issues/` and is shared with
Codex through `dot-claude/shared-skills.txt`. Change the canonical copy first, then use the
deployment procedure in `dot-claude/README.md`. The common user-wide instruction body keeps only
the conversation-level rules and a pointer here. Codex loads that body from
`~/.codex/AGENTS.md`; Claude Code imports it through `~/.claude/CLAUDE.md`.
