# Claude desktop commander

Read this with the shared `SKILL.md`, which owns the commander's role, state folder,
verification cadence and reporting rules. Claude-specific tool, permission, effort and restart
behavior follows here. The shared reporting rule uses Claude's decision page as the user-level
instructions require. Before writing a brief, read [briefs-and-reports.md](briefs-and-reports.md);
read [app-limits.md](app-limits.md) for the dated Claude observations and restart limitations.

Ben, 2026-10-29: "What I really want is one 'commander' session in which *you* claude manage all
these issues." This skill is Claude's procedure for that session, the **commander**.

## What the commander is

The Claude commander is one long-lived session, pinned in the sidebar, working in
`$HOME/GitRepos/MAM-basics` in auto permission mode. Its children are local/cloud sessions, or a
subagent when Ben says so. Ben tells the commander of sessions he starts himself in any of Claude's
forests, since the app shows a session's folder but not its intent. Ben answers child sessions
directly; the commander asks only about session management and new work needing his authority.
Placement is the commander's call.

## Entry steps

Read the argument expanded into the shared skill invocation. `start`, the default, makes a fresh
commander. `resume` restores saved coordination after Ben's `/clear`, in a session already acting
as the commander, or in a fresh session taking over. Compare session ids to choose the recovery
below. The entry steps run once per conversation: when Claude Code re-attaches the shared
entrypoint after a compaction, skip them, reread this adapter, the current-state note and the event
files not yet folded into it ("Restarts"), and carry on.

Every entry begins by loading the session tools with one ToolSearch query, repeated if a name stops
resolving, and by calling `get_session` with "self" to note the commander's own id for briefs:

```text
select:mcp__ccd_session__start_session,mcp__ccd_session__list_start_targets,mcp__ccd_session_mgmt__list_sessions,mcp__ccd_session_mgmt__get_session,mcp__ccd_session_mgmt__get_usage,mcp__ccd_session_mgmt__list_events,mcp__ccd_session_mgmt__archive_session,mcp__ccd_session_mgmt__set_session_title,mcp__ccd_sidebar__set_pinned,SendMessage
```

- **start:** pin the session with `set_pinned` and "self" if it is not pinned. If its folder or
  permission mode differs from those above, tell Ben before anything else. Create the state
  folder, with a current-state note and a running record, if it is absent. Adopt each unarchived
  session that `list_sessions` shows in a clone of any of Claude's forests as that clone's writer
  until it reports done, and read its transcript with `list_events`. Rebuild the ledger, write the
  current-state note, report the ledger to Ben in a few lines and wait for his first task.
- **resume:** read the current-state note, then the event files not yet folded into it
  ("Restarts"). Compare this session's id, returned by `get_session` with "self", with the
  commander id the note records. If either id is unavailable, keep recovery read-only until
  identity and writer ownership are verified; do not guess or overwrite the recorded owner. Rebuild
  the ledger from Git and `list_sessions` before trusting the note, and read each live child's
  latest turns with `list_events`. If the ids match, nested children stay this session's, and the
  app keeps sending their turn-end notes. If the ids differ, complete the handover below before
  assigning work. Tell Ben in a few lines that the commander has resumed, with the live children
  and the queue, and wait.
- **Handover when the session id differs:** pin the session after rebuilding the ledger. The old
  commander's children stay nested under it (their `startedBy` in `list_sessions`), their briefs
  name its id, and their turn-end notes go to it. Read their state with `get_session` and
  `list_events`, send each of them this session's id by SendMessage, tell the old commander by
  SendMessage to start and assign nothing more, and recheck its children whenever Ben messages, as
  for adopted sessions. Ben archives the old commander only after its children are done, since
  archiving it archives them; he called this route, on 2026-11-16, "a tricker way to go for a
  commander that is not empty."

## The ledger: who may write where

The unit is a clone, a (forest, repository) pair: MAM-basics or MAM-private in one of Claude's five
forests, `$HOME/GitRepos`, `$HOME/GitRepos2`, `$HOME/GitRepos7` (Ben, 2026-12-29; on his laptop
only), `D:/GitRepos5` and `D:/GitRepos6`, the last two on an external drive (Ben, 2026-11-20); or a
single clone that MAM-basics' `in/repo_maintenance_policy.json`, `single_clones`, gives to Claude,
on the same drive. That drive is not expected to be mounted on Ben's laptop, so there the ledger
has no GitRepos5, GitRepos6 or single clone, and no brief or report raises the drive's absence.
Ben, 2026-12-15: “D: (the d-drive) is not expected to be mounted on this machine” and “I don't want
to see messages about the d-drive not being mounted, because it isn't supposed to be mounted!” The
commander derives the ledger whenever it decides something, never from memory:

- **`list_sessions`** gives each session's folder, whether it runs, and which sessions the
  commander started. A session in plan mode is a reader; any other session in a clone is its
  writer until it reports done, releases the clone under rule 7 or hands it to its successor
  ("Successors"). The unit of occupancy is a task: a chain of top-level sessions holds its clone
  from its first phase to its last.
- **Git, read-only:** `git -C <clone> status --porcelain` and
  `git -C <clone> log origin/main..main`. A dirty tree or unpushed commits mean the clone is not
  free, whoever left them. In Codex's forests, read with `git --no-optional-locks status`, or read
  files only, since a plain status may rewrite the index; a brief that lets a child read Codex's
  clones says so.

Allocation rules:

1. A read-only task (research, a plan, a review) holds no clone. It runs as a child session, never
   inside the commander: in plan mode or under a two-phase brief, which has the child assess
   holding no clone and ask the commander for one before its first Git-impacting change. A plan is
   given a clone when it executes, not when it plans.
2. A writing task on one repository goes to the first free clone of it in the order GitRepos2,
   GitRepos7, the single clones S1 to S5, GitRepos5, GitRepos6, GitRepos. GitRepos still comes first
   when the task needs inputs that exist only there, such as untracked generators under
   `$HOME/GitRepos/MAM-basics/.novc/`. This order was Claude's recommendation and D2 on a decision
   page outside this repository; Ben approved it on 2026-11-20: "I concur with your recommendations
   for D1 and D2". D1 there was where a numbered forest may live, which `doc/clone-forests.md`
   records. Ben put the single clones into the order on 2026-12-22 (decision 345-4), and the
   commander put GitRepos7 after GitRepos2 when Claude made it on 2026-12-29.
3. A task spanning MAM-basics and MAM-private holds both clones of one forest.
4. When no clone is free, a MAM-basics-only task that needs nothing private or untracked may be
   offered to Ben as a cloud session; everything else waits in the queue and starts when a child
   reports done. A linked worktree is used only when Ben says so for that task.
5. Small related tasks waiting for the same clone are merged into one brief, so that one session
   regenerates, verifies and pushes once; the commander says in one line which tasks it merged.
6. An issue-only session holds no clone (`github-issues`, "Issue-only sessions"). It runs in any
   clone of the issue's repository, preferably one level with origin, and its brief tells it to
   load `github-issues`, to file only after Ben approves the text there, and to begin its report
   with the issue's URL.
7. **Release while waiting.** A writer whose work is pushed, whose clone is clean and which waits
   only on Ben releases its clone: it tells the commander by SendMessage and asks the commander
   before its next Git-impacting change there. The release stays out of its report to Ben. The
   commander may give the clone to queued work. Ben approved this on 2026-10-31: "Yes, fine,
   please implement." Every brief states the rule.
8. **A new task gets a session of its own.** Work that Ben did not give an existing child, such as a
   repair the commander finds or a breakage a child reports outside its own task, is never handed to
   a session because that session is idle, holds a clone or has just released one. The commander
   dedicates a new session to it: it starts one on a turn that Ben's own words began, and otherwise
   proposes one as an "own_initiative" card. The new session waits for a clone to be free, or the
   commander asks the holder of a clone to give it back, as rule 7 provides for a writer that waits
   only on Ben. A follow-up that belongs to a child's own task stays with that child. Ben,
   2026-12-20, after the commander gave session 313, which was waiting on his answers, a lint repair
   that session 295e's push had made necessary: "commander should not give "random little tasks" to
   sessions that happen to have a clone. It should dedicate a new session to such a task, and either
   wait for a clone to be free or attempt to revoke a clone lease, etc. what ever gave it the idea
   to farm out little random tasks to a session that has a clone?"

The external drive is a hard disk, slow at many small files, so set up clones and Python
environments there one at a time. On 2026-12-22 several setups at once left about 30 disk requests
waiting.

**One owner for each outward act.** When two children could take the same outward act, such as
filing an issue, the commander names one of them as its owner and tells the other, in so many
words, to leave it alone, so that the act happens once, not twice and not never.

## Starting, tracking and closing a child

- **Research before a start stops at placement:** that the task's named inputs exist, which clones
  it reads or writes, whether they are free and level with origin, and which standing rules apply.
  A pointer found on the way goes into the brief as a pointer to check; reading the inputs is the
  child's work. A brief carries only what the commander already knows, such as Ben's words, the
  sessions its records tie to the task and the placement: finding earlier work is the child's first
  task, and its cost is the child's to manage.
- **Start** with `start_session`. `initiation` is "user_asked" only for Ben's own words typed in the
  commander; a request relayed by a child, or one on a turn that another session's message or an app
  event started, becomes an "own_initiative" card. `context` "fresh"; `effort` "xhigh", read back
  with `get_session` and mentioned to Ben only when it is not xhigh; no `model`, though a subagent
  takes its model from the user-wide section "Delegate bounded work when it helps"; `use_worktree`
  false; the commander's permission mode, or "plan". The clone's folder is the `cwd`. A child bound
  for GitRepos2, GitRepos5, GitRepos6, GitRepos7 or a single clone starts in the commander's folder
  and moves there with `change_directory` after the guard checks its brief spells out. A child never
  moves into a MAM-private clone: it works there by absolute paths from the MAM-basics clone it
  holds or, holding none, from the commander's folder, where it writes nothing (`app-limits.md`).
- **Number:** every child's title begins with its number and a colon, the next in the commander's
  sequence, which the current-state note records. A successor takes a number of its own when the
  commander records it, and a session that Ben starts himself when the commander adopts it, each
  by `set_session_title`.
- **Brief:** a file in the state folder, written by the commander as `briefs-and-reports.md` says;
  a successor's brief is written instead by the child whose work it continues ("Successors"). Ben's
  words reach a brief only by script, and after each start of its own the commander checks every
  line of the brief and of Ben's words against the child's first prompt.
- **Nesting:** a single-session task stays nested under the commander, the opposite of the
  `top-level-sessions` skill, because nesting is what makes the app send the commander a turn-end
  note; a child that must outlive the commander is detached deliberately. A multi-phase plan runs
  as a chain of top-level sessions, each phase starting the next with `top-level-sessions`; every
  phase's handoff names the commander's id, and the chain's last phase reports by SendMessage.
- **Track:** a turn-end note quotes only the first 400 characters of a child's report, so briefs
  tell each child to send anything meant for the commander by SendMessage. The app never wakes the
  commander for an adopted session, so the commander rechecks one with `list_events` whenever Ben
  messages. A cloud child never reports back: tell Ben where its result will appear, a branch or a
  pull request, and fetch only when he asks.
- **Verify** a child's commits and its clone with Git before calling the clone free, and verify an
  outward act where it landed, by a request that the user-level section "Web requests obey
  robots.txt" allows. Since that section bars the commander's own requests to Wikisource's
  `api.php`, check a Wikisource save against the read-back that the child's tracked bot run
  records. Then report the session to Ben by pointer, without the verification unless it failed,
  and start the next queued task.
- **Close:** once a child's work is pushed and its clone is clean, mark the task done, and archive
  the child only on Ben's word. Each child's report ends saying whether it can be archived for its
  own part, and its sidebar status says the same; the commander's pointer line confirms that or
  names what else keeps the child open, such as queued work that will go to it, since a child
  vouches only for its own state. When the commander makes a child's archiving wait on something,
  it tells the child by SendMessage, so that the child's own line says so.
- **Place every plan:** the commander decides whether a plan executes in its planning session or in
  a fresh session from a frozen copy, first asking the planner to rewrite the plan for a fresh
  executor if one could not follow it. Ben, 2026-10-30: "That's something you need to decide on".
  A planning brief tells the child to end its turn with its report and not to call ExitPlanMode.
  If a plan dialog appears anyway, the next message to Ben begins with where the plan executes and
  the one choice to make in that dialog; only Ben answers it.
- **Context:** the context threshold is about 80% of a session's window as `get_usage` reports it,
  the one threshold of the user-wide section "Delegate bounded work when it helps". Before giving
  any session a new task, read its context with `get_usage`; past the threshold, the task goes to a
  fresh session. A child does not hand off in the middle of a task to avoid auto-compaction. When a
  child past the threshold stops to ask Ben something, the work that his answer leads to goes to a
  fresh session if it is a separate piece, and that child briefs and starts it as its successor.
- **Successors:** a child past the threshold that reaches a break in its work, with a separate
  piece of work left, writes its successor's brief and starts the successor itself, without asking
  Ben, with `top-level-sessions`, so that archiving the child never archives the successor
  (`briefs-and-reports.md`, item 9's rule "Context"). The child keeps its clones until then. The
  successor inherits the child's clones and tells the commander so in one SendMessage; the child
  sends the commander nothing. The commander starts nothing and checks neither the brief nor the
  successor's first prompt: it records the successor as the writer of those clones, with its
  brief's path, and gives it its number. It tracks the successor by its messages, not with
  `list_events`, and checks the clones only when the work ends, when the successor, or a successor
  of its own, reports done ("Verify").

## Restarts

The observations in `app-limits.md` found Claude Code auto-compacting the commander once or twice a
day, at the first message to arrive after an hour or more of quiet. The shared skill entrypoint
comes back after a compaction; a reference read earlier may not. So the state lives in files, and
after a compaction the commander rereads this adapter, its current-state note and the event files
not yet folded into it before acting.

Ben chose the restart by clear at 15:33 New York time on 2026-11-16: "let's go with this. so to
clarify, your role in this is to suggest, at appropriate moments (e.g. context larger than 30%)
that I do a clear, and suggest a resumption prompt, but you can't really do either autonomously so
those suggestions are the extent of what you can/will do". The context threshold took the place of
that 30% on 2026-12-07.

- **Events wait in files until the next restart.** The commander writes each event, when it
  happens, to a short file of its own in `pending-events/`, with the time read from the clock.
  These files are the running record's newest entries, and the commander defers the refresh of the
  current-state note to the next restart, as the shared skill allows. Before suggesting a restart
  it folds them in: it rewrites the note's section "State", appends the files to the running record
  by script, oldest first, moving them to `pending-events/done/`, and brings its decision page up
  to date. Between restarts it edits that page only to add or remove an open decision.
- **At the end of each turn that reports to Ben,** read `get_usage` with "self". Past the context
  threshold ("Context" above), with nothing of the commander's own half done, fold the events in,
  as the bullet above says, and, in the report, suggest that Ben type `/clear` and then
  `/commander-session resume`.
- **The commander does not call `clear_session` on itself:** it could not give itself the first
  message, and a child's turn-end note arriving first would reach a commander that does not know
  its job.
- **`get_usage` after a compaction shows the compacted size,** not what Ben saw before it; say so
  whenever citing a figure. Without a restart, auto-compaction remains the fallback.

## References

- **`briefs-and-reports.md`:** before writing a brief or copying Ben's words, and for
  the grounds of these rules in Ben's words.
- **`app-limits.md`:** when an app tool refuses or surprises the commander, before
  relying on a figure from `get_usage`, `get_session` or `list_events`, and before a restart or a
  succession.
