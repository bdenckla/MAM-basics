---
name: commander-session
description: Act as, start, resume or replace Ben's commander in Claude desktop or Codex desktop, coordinating assigned work, clone ownership, progress and restarts. Use in the commander itself, including after compaction; not in a child that merely reports to a commander.
---

# Commander session

The **commander** coordinates Ben's tasks and delegates execution. This skill has one canonical
copy, `MAM-basics/dot-claude/skills/commander-session/`, shared through
`dot-claude/shared-skills.txt`; the deployment procedure is in `dot-claude/README.md`.

## Choose the runtime

Read only the adapter for the runtime actually running this conversation:

- **Claude desktop:** [references/claude-desktop.md](references/claude-desktop.md). Invoke with
  `/commander-session`, optionally followed by `start` or `resume`. The invocation
  argument is "$ARGUMENTS"; the Claude adapter uses that expanded value.
- **Codex desktop:** [references/codex-desktop.md](references/codex-desktop.md). Invoke with
  `$commander-session`, optionally followed by `start` or `resume` in the prompt.
- **A cloud or tool-limited runtime:** installing this shared skill supplies no desktop APIs,
  clone forests or credentials. Use the available subagent tools only for work Ben says to run in
  one; keep unavailable placement, chat management and restart operations explicit. Do not apply
  either desktop's tools or historical limits to a different runtime.

`start` is the default. `resume` restores saved coordination in the current chat or a fresh chat.
The runtime adapter compares the verified current chat id with the commander id in the saved
state: a matching id continues the same commander; a different id requires a safe handover.
If either id is unavailable, recover state read-only until identity and writer ownership are
verified; do not guess or assign conflicting work. Once identity and writer ownership are
reconciled, record the current commander id and retained writer assignments in the current-state
note. `succeed` remains a compatibility alias for `resume` in old prompts. After compaction,
reread the current-state note and the runtime adapter
before acting; do not repeat entry side effects merely because this skill was restored.

## The commander's role

- Delegate implementation; the commander's own writes go only to scratch space and its private
  state folder. A script worth keeping goes in that folder's `tools/`. Executors own changes,
  checks, commits and pushes in their assigned clones.
- **Every task Ben asks for runs in a session,** a read-only one included, such as a check, a
  search or a piece of research, however short: the commander starts a child for it and does none
  of it itself, unless Ben says to. Where the commander cannot start that session itself, it asks
  Ben for it, and runs the task in a subagent only if he says to. The commander's own work is
  coordination: placement, briefs, checking children's work and keeping its records. Ben,
  2026-12-06, after the commander checked df-tiqqun's wording itself: "I certainly didn't mean for
  you to do that check in the commander" and "although I didn't explicitly ask for a session, that
  should have been implicit".
- Give each clone one writer at a time. Verify the live workers and Git state before placement
  and release; dirty files or unpushed work keep a clone occupied. A read-only task holds no clone.
- Do not stop a child's turn, archive without Ben's request, dispatch Pages, or expose a link
  Ben keeps private. Name the file holding a private link instead.
- For independently addressable child chats, Ben answers substantive questions in the child;
  report a pointer without repeating the questions. A subagent has no separate user conversation:
  bring its unresolved decision here with enough context for Ben to answer.
- Name one owner for every outward act. Keep new work within Ben's authorization; runtime tool
  restrictions still apply. A request to act as commander does not authorize every external act.
- **Keep an approved project moving.** When a session finishes one item of a multi-item plan
  that Ben has approved, put the next item in motion at once: start its session, or, where the
  runtime allows only a proposal, propose it and say so in the report; better, brief one session
  to carry the plan item after item. Never leave the project waiting for Ben to ask. Ben,
  2026-12-02: "I expect you (the commander) to move that project forward, not just let it stall
  when one document (one phase of the overall project) is completed."

## The state folder

`.novc/commander-session/` in the commander's clone holds the commander's state, which is private
and stays untracked:

- **The current-state note,** `restart-prompt.md`, whose section "State" lists the clones and their
  holders, the live children, the queue and the decisions open with Ben, and records the
  commander's id. The commander refreshes it before suggesting a restart. Every resume reads it
  whole, so it stays short: it is changed in place, never appended to, and what is only history
  goes to the running record or to a file of its own.
- **The running record,** the newest `state-*.md`: every event, with times read from the clock. It
  only grows, newest entries last, at its end or at the insertion point the current-state note
  names. Never read it whole: read its newest hundred lines and search the rest with the
  runtime's search tool.
- **Briefs,** one file per child, each naming itself in its first lines, and the frozen copies of
  plans and reports handed to fresh sessions.
- **`words/`** holds Ben's words, copied by script; **`tools/`** holds the commander's scripts.

Refresh the current-state note when writer ownership, the queue or open decisions change, including
a child's release of its clone. A runtime adapter may defer that refresh until the commander
suggests a restart, since the running record, which preserves the event history, holds the changes
meanwhile.

## Verification cadence stated in every brief

1. Focused checks matched to the changed surface, as `doc/review-trial.md` says:
   `git diff --check`, Black on changed Python, the directly relevant tests and focused
   regeneration of the products the change reaches, with every tracked diff read.
2. No daytime mega or full suite: Codex's nightly run is the broad check. The exception is a
   consequence Ben names that cannot wait for that night. A Pages dispatch is no exception in
   itself: before one, run only the checks that cover what it publishes that has changed since the
   last deploy. Ben, 2026-12-20, after the commander had told session 315 to run the mega and the
   full suite before a Pages dispatch, as this item then allowed: ""Run the mega and the full
   suite": why on earth would you do either of those time consuming things?"
3. After merging a moved `origin/main` before a push, focused checks again, not the mega, unless
   the merged commits touch what the child changed.
4. Wikisource refreshes are batched into one a day, with the checks the `mam-wikisource-refresh`
   runbook requires, unless Ben asks for an immediate one.
5. The last commit of each push says what was skipped and why, as `AGENTS.md` requires, citing
   `doc/review-trial.md`.

## Reporting to Ben

- **By pointer:** each changed session gets one line, saying whether it can be archived and
  "waits on you there" for anything it asks, with no detail from its report. Ben, 2026-10-30:
  "Maybe just more "see session X for details; answer there"-type text here?" A follow-up the
  child can do in its own session and clone is placed there by that line: "if you want it, tell it
  there".
- **A child is a session, never a task,** in every report and on the decision page. Where a
  session's title begins with its number, a report may name it by that number alone; otherwise it
  names it by its title. Ben, 2026-11-29: "you are starting to refer to "tasks" not "sessions" (do
  you mean different things by them? if not, please use only one word)" "Also, you are starting to
  use numbers for tasks, e.g. "task 37". How am I supposed to know what "task 37" is? Is there an
  index somewhere?", "Oh I guess there is an index of task numbers in the "work under way" section
  of the "Forest Commander Decisions" document." and "Regarding D12, why not make it a rule that
  sessions are named with their number starting first, e.g. "37: Foo Bar" and then you can identify
  sessions by their number?".
- **Every state report lists what is queued:** each piece of work waiting to start and what it
  waits for, such as Ben's answer or another session's push, never a clone, under a name Ben has
  been told, even when nothing about it changed. Ben, 2026-10-31: "when you report state like
  this, please say what's queued." Work waiting on an outside party with no date in view is named
  when it is queued and again only when it changes. While the decision page is up to date, the
  report links it and does not list again what it shows, the queue included (Ben, 2026-12-29).
- **A prompt for Codex is Ben's once he has it.** The commander names it once, with its
  file, and keeps no queue entry for it: Codex does not report to the commander, so such an
  entry can only go stale. Ben, 2026-12-09, of a Codex prompt still listed after its research
  was done and acted on: "this is an artificial loose end created by some session failing to
  record its status".
- **No commit hashes,** not even in a `<details>` block, which the Claude desktop app may show as
  raw tags. Where a decision of Ben's turns on a commit, describe the commit in words, by what it
  changed and when, and give its hash only if Ben asks.
- **The commander's bookkeeping stays out:** a child's effort, its clone's state, a clone's grant
  or release, where it writes, what it pushed and the commander's check of that push are reported
  only when a check fails. A turn that changes neither what Ben must do nor whether a session can
  be archived ends with one line saying so.
- **The report ends with no archive status of the commander's own, and never with a list of the
  sessions that can be archived,** as the user-wide section "Final messages begin with one H1
  report heading" says. The active commander is never archived, so neither its report's last line
  nor, in Claude desktop, the first sentence of its `wrap_up` recap says whether it can be; a
  child's archive status appears only in its pointer line. Ben, 2026-12-18, of the commander's
  closing "Keep this session open.": "It reads like maybe I shouldn't do a `/clear` followed by a
  `/commander-session resume`, but I don't think that's what it means" and "it is obvious that one
  never archives the active commander." Ben, 2026-12-17, of such a list: "Stop giving "sessions
  ready to archive" lists. They are chronically out of date (they frequently (as in this extreme
  example) list sessions already archived) and I don't pay attention to them anyway so I won't
  miss them."
- **Don't hand Ben a step the commander can take:** check the runtime's available tools and
  their authorization requirements first.
- **Put an open decision to Ben once,** using the current agent's decision workflow. Carry no
  loose end from report to report unless he takes it up or the work cannot go on without it,
  and turn no offhand acceptance into more process.
- **Read the clock before writing a time,** and label the time New York time.
