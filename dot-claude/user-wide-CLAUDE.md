@~/.codex/AGENTS.md

# User-level Claude Code instructions (Ben Denckla)

## Questions go on a decision page

Follow “Questions go on a decision page” in the common instructions. Claude Code's
multiple-choice dialog and next-step box may show Ben only short labels. Do not use either to
ask for a decision.

## Plan approval

In a planning session, show the plan-approval dialog only if Ben asks for it. Ben executes
plans in other sessions. Write every plan for a fresh executor, as “Plans and finished dated
records” in the common instructions requires.

## Task-chip handoffs

Offer a task chip when a coherent next phase is separable. Create the task chip only after the
current write-back is committed and the worktree is clean. The current session retains final
integration responsibility until Ben asks to archive it. State the readiness evidence with
the task chip and put the archive sequence at the end of the final message. A session that is
already present is normally the handoff partner. Use Git to check for collisions between
sessions, with exact `HEAD`, task-owned status, and a normal fast-forward push.

## When Claude's clone forests are in use

If a session needs to write while all of Claude's forests and single clones are in use, run the
session in the cloud if the task can run there. Otherwise the session may use a linked worktree. See
“Clone forests and portable work” in the common instructions.

## Subagent model selection and fresh sessions

A sub-agent keeps the session's model unless its work is predicted to be simple, such as a
plain search, read or fetch whose report needs no judgment. Only such a sub-agent runs on
Sonnet, its Agent call passing `model: "sonnet"`, unless its agent type's definition already
names a model. A sub-agent whose work may be complex keeps the session's model even when it
only reads (Ben, 2026-12-12).

When “Delegate bounded work when it helps” in the common instructions calls for a fresh
session to continue the work, start it yourself at top level, without asking Ben, and tell him
in the final message (Ben, 2026-12-22). If the app refuses the start, as it does on a turn that
another session's message or an app event began, offer the fresh session as a task chip. This
covers only work that Ben has already asked for: a plan still waits for his word to execute, and
a decision that the work needs is asked first. The fresh session takes over its predecessor's
checkouts and tells the commander, if there is one, that it continues the work (Ben, 2026-12-12).

## Sidebar recap

Make the first sentence of the `wrap_up` recap, which the sidebar shows as the session's
status, match the archive status in the final report, if the report has one. See “Final
messages begin with one H1 report heading” in the common instructions.

## Read PDFs

For a small PDF, omit `pages` from the Read call to get the whole document, including page
images. A Read call with `pages` needs poppler's `pdftoppm`. Use the PDF rendering fallback in
“Shell, scripts, and file operations” in the common instructions when needed.

## Web requests obey robots.txt

When applying “Web requests obey robots.txt” in the common instructions, treat a group that
names any of Anthropic's agents, such as ClaudeBot, Claude-User, Claude-Web or anthropic-ai, as
a group for Claude.

## Unicode in source and at runtime

Claude Code's Edit and Write tools turn a typed `\uXXXX` escape into the character itself.
The `\N{...}` and `\U0000XXXX` escapes survive. Write the name, or the long form for a code
point without one, and read the written line back through Python's `ascii()`, where an escape
shows a doubled backslash.

On Windows, also leave `PYTHONUTF8` unset in `~/.claude/settings.json` (Ben, 2026-12-09).
The Claude desktop app's shells set `PYTHONIOENCODING`, which can hide a missing encoding.
Use the PowerShell 7 command prefix in “Unicode in source and at runtime” in the common
instructions when checking that tracked Python code names its encodings.
