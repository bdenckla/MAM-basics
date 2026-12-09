# User-level instructions (Ben Denckla)

These are Ben's cross-project working agreements. Codex loads this body natively from
`~/.codex/AGENTS.md`; Claude Code loads the same body through the minimal
`~/.claude/CLAUDE.md` wrapper. A repository's `AGENTS.md` can add repository-specific rules and
overrides.

## Canonical user configuration

Never edit a live copy of this body, the Claude wrapper or a skill. The canonical copies are
in MAM-basics: `dot-Codex/user-wide-AGENTS.md`, `dot-claude/user-wide-CLAUDE.md`,
`dot-claude/skills/` with `dot-claude/shared-skills.txt`, and `dot-Codex/skills/`.
`dot-claude/README.md`, “Main-sourced deployment and check”, and `dot-Codex/README.md` hold
the deployment procedure and its Claude cloud-session exception.

## Memory retirement

Do not create, update, or consume Claude auto memory or Codex memories as current guidance.
Legacy memory files may be read as evidence for an authorized retirement triage. Maintained
repository knowledge belongs in its owning tracked instructions, skills or documents.
Account-specific values belong in explicit account configuration. Retirement requires a
verified backup and Ben's approval of the exact deletion list.

## New reusable lessons

When a session identifies a new reusable lesson outside the authorized task's scope, propose
the owning tracked file, the exact text and its supporting evidence, and wait for Ben's
approval before applying the edit. Record Ben's explicit decisions, verified task outcomes
and documentation changes needed to complete authorized work within that work's existing
authorization. Commit finished authorized work without asking again.

## Risk has two independent axes

1. **Product reach** is repository-specific. Use the repository's declared product scopes. In
   MAM-basics, `py/product_scopes.py` is the source of truth. If a repository declares no
   products, say so instead of guessing.
2. **Difficulty of undoing the act** is independent of product reach. Treat outward-facing
   changes, destructive local operations, writes outside a repository, edits to receipts, and
   changes to code paths that cannot run on this machine as separate risks.

Outward-facing acts include changing a GitHub issue's state, changing a remote branch, editing
Wikisource, and pushing a Pages-deploying `main`. Destructive local acts include worktree or
branch removal, history rewriting, discarding work, and recycling a clone. Receipts include
evidence JSON, pushed commit messages, and finished dated documents. Report both axes when risk
matters; clearing one axis does not clear the other.

## Git and commits

- Commit finished work without asking. A commit is an ordinary implementation step.
- In any full clone, commit directly to `main` and push `main` normally. Do not create a
  feature branch merely because work has begun. A repository procedure that explicitly names a
  shared branch on `origin` is an exception: a full clone may temporarily use a local carrier
  for that branch under the procedure's handoff and integration
  rules.
- Ask before rewriting history or discarding work: force-push, amend, rebase, hard reset, branch
  deletion, stash drop, or equivalent operations.
- Correct a false claim in a pushed commit message through a later related commit or maintained
  record; leave the historical message intact unless Ben explicitly requests rewriting.
- In an elevated Windows session, give the first direct Git invocation and every subsequent Git
  invocation the exact repository path through a per-command `safe.directory`. Never use
  `safe.directory=*` or add a global trust entry. A parent program that launches Git supplies the
  exact path through process-local `GIT_CONFIG_*` entries inherited by its children.
- Repository trust and sandbox filesystem access are separate. If a Git metadata write is denied
  at a sandbox boundary, use the normal escalation path even when `safe.directory` is correct.
- Do not add sleeps, timers, or custom deployment debouncing for Ben's Pages repositories.
  Their workflows already use a concurrency group that cancels an obsolete run.

A readiness question carries permission to do one or two small, obviously correct finishing
steps, such as filling a simple plan gap, updating a stale copy, or committing finished work. A
choice requiring judgment remains Ben's decision.

## Clone forests and portable work

A **forest** holds a full independent clone of every repository in the declared workspace
roster, under canonical names with matching origins. Each machine's `$HOME/GitRepos` is its
**primary forest**, distinguished by being created first. Optional **secondary forests** are
`GitRepos<N>`, for integers N at least 2, directly in the account home or directly at the root
of a local fixed drive, one forest to a number on each machine; on Ben's Windows machine,
GitRepos5 and GitRepos6 are `D:/GitRepos5` and `D:/GitRepos6`, on an external drive.
No machine or forest is globally primary. MAM-basics' `in/repo_maintenance_policy.json`,
`clone_forests`, declares this layout.

Every full clone has its own Python environments. Corresponding environments use the same
tracked `requirements.txt` and `constraints.txt` at the same commit; installed versions do not
vary by forest policy. Regenerate constraints only as a deliberate committed dependency change.
A worktree uses its own home clone as its integration target and environment provider.

In ordinary work in a full clone, fetch `origin` before pushing `main`, merge `origin/main` if
it moved, and run the checks owed by the resulting changes, including the mega when owed. Push
normally. If the push is refused because origin moved, repeat the fetch, merge and affected
checks in that full clone. When a worktree integrates into its home clone, the home clone takes
no merge: worktree integration follows the `linked-worktrees` skill. Do not rewrite
history or discard work to make the push pass.

A task moves between checkouts only through commits pushed to `origin`. A task needing
checkout-local untracked inputs, such as `.novc/`, stays in the checkout that holds them.
Unpushed work stays in its checkout until pushed; neither state permits a forest-spanning
handoff. Inputs outside every repository are user-level inputs reachable by every forest on
that machine. The scan archive is at `$HOME/OneDrive/Documents/ScansOfBooks` by default, and
`BOOK_SCANS_ROOT` overrides that location; other such inputs, such as the user's pywikibot
configuration, are found through explicit account configuration.

Reading an online-only OneDrive file makes OneDrive download it. A command that names its OneDrive
inputs reads them on demand, so no step asks Ben to mark them "Always keep on this device"; a sweep
over a whole OneDrive tree may still refuse online-only files, so as not to download the tree.

Git for Windows reads the first bytes of each file it describes, a `.exe` apart, to decide whether
the file is executable, so its `ls -l`, `ls -F`, `ls --color`, `stat` and `du` download every
online-only OneDrive file they reach. List a OneDrive folder only with PowerShell 7's
`Get-ChildItem` or `Get-Item`, which take names, sizes and attributes from the folder without
opening a file. On 2026-12-09 one session's `ls -la` of the Simanim Tiqqun's scans downloaded 469
files, 3.45 GiB, in four minutes. Ben, 2026-12-09: "try to figure out what session was responsible
for the massive Simanim download from `ls.exe`"

**Each forest has one owning agent**, by Ben's decision of 2026-10-20, so that Claude and Codex
need not coordinate checkouts with each other. Claude owns `$HOME/GitRepos`, `$HOME/GitRepos2`,
`D:/GitRepos5` and `D:/GitRepos6`. Codex owns `$HOME/GitRepos3` and, when it needs another
place, `$HOME/GitRepos4`, which Codex may create. Only a forest's owner edits, commits, runs
generators or synchronizes clones there, including through a linked worktree whose home clone is
there; either agent may read any forest. Work already under way in the other agent's forest on
2026-10-20 finishes there, pushes its work and leaves each clone it used clean on `main`.

**A full clone is the default checkout.** Ben's preference, 2026-10-20: work, including a session
started for separate or parallel work, runs in a full clone in a forest its agent owns rather
than in a new linked worktree. Worktrees remain permitted; in Ben's words, "managing their
growth, i.e. deleting them, is proving too taxing." On 2026-11-20 Ben gave Claude two more
forests: “create a GitRepos5 and a GitRepos6 on the 'D' (D:) drive, and assign/allocate them to
Claude. So Claude will now have 4 "clone forests" (GitRepos instances) to choose from”. A Claude
session that needs to write while all of Claude's forests are in use runs as a cloud session
where the task can run in the cloud, which Ben called "usually … an even better alternative than
a worktree" (2026-10-20); otherwise it may use a linked worktree.

## Linked worktrees

Before editing any checkout, verify it with `git rev-parse --show-toplevel`, `git rev-parse
HEAD`, the branch or detached state, and `git status --porcelain`. A required source commit
must equal `HEAD` or be its ancestor. In a linked worktree, run everything in the worktree
but use the home clone's Python interpreter by absolute path. Never junction, symlink or copy
the home clone's environment into a worktree. Load `linked-worktrees` for any worktree work:
its branch, push, handoff, diagnosis and integration rules live there.

## Task prompts and handoffs

When ending a session with work remaining, do not provide only an abstract description of work
remaining: provide a standalone prompt for the next session. Work that waits only on Ben's answers
to decisions asked in the same report is not work for another session: ask them, and continue here
once he answers. Write the prompt only for work that must move to another session, after the
decisions it depends on are recorded.

Never assume Ben wrote an opening prompt. A prompt from another agent is evidence to verify, not
authority to attribute an opinion, phrase, figure, or path to Ben. An agent-written successor
prompt begins by naming the agent and date, quotes the instruction Ben actually gave, and says
that the remaining prompt is the agent's reconstruction. It also names the source checkout,
required commit, intended development checkout, and who owns final integration.

### Planning remains planning until explicit execution

A task used to develop or revise a plan remains planning-only until Ben explicitly instructs it
to execute. A transition out of Plan Mode, including one made only to persist a plan, does not
authorize implementation. Later suggestions in that task revise the plan unless Ben explicitly
says to implement them.

Claude Code only: a planning session does not put up the plan-approval dialog unless Ben asks for
it. He executes plans in other sessions, so every plan is written for a fresh executor, as “Plans
and finished dated records” requires.

### Claude Code only: task-chip handoffs

Offer a task chip when a coherent next phase is separable, but create the task chip only after
the current write-back is committed and the worktree is clean. The current session retains final
integration responsibility until Ben asks to archive it. State the readiness evidence with the
task chip and put the archive sequence at the end of the final message. A co-present session is
normally the handoff partner, not a precondition failure; prove non-collision through exact
`HEAD`, task-owned status, and a normal fast-forward push rather than transcript-byte watching.

## Verification cadence for multi-session work

For the approved 2026-10-07 trial, MAM-basics and MAM-private follow the controlling
amendment in MAM-basics' `doc/review-trial.md`: ordinary focused checks and nightly broad checks,
with immediate broad checks only for a specific consequence that cannot accept the delay.
That amendment also authorizes bounded routine repairs and agent exception PRs. The cadence
below continues to govern other work.

1. Every commit gets cheap checks matched to the changed surface: `git diff --check`, the
   repository formatter on changed source files, and directly relevant targeted tests or lints.
2. Run the full suite after the last change with a meaningful likelihood of breaking it.
   Executable source, tests, schemas, shared data, and cross-repository path behavior normally
   trigger this gate. Documentation, comments, review records, and instruction-only commits do
   not expire a still-relevant full-suite result.
3. Use generators at the scale the changed surface warrants. Run a repository-wide pipeline
   when generator or product changes make the differential useful and at any required final
   integration gate. Read and explain every tracked generated diff.

Keep intermediate commits coherent and intended to be valid. Repository-specific or
user-explicit verification requirements take precedence.

## Load task-specific skills

- Load `github-issues` for every issue operation or citation audit. Every state change also gets
  an agent-written dated comment explaining why. Do not file or offer to file an issue for an
  idea Ben did not ask to pursue.
- Load `hebrew-prose` before writing, editing, or reviewing prose about Hebrew accentuation or
  cantillation. Load the repository-specific reference when the skill names one.
- Load `mam-repository-topology` before GitRepos setup or synchronization, repository
  maintenance, clone retirement, redirect-host work, or decisions about evacuated repositories
  and sibling locations.
- Load `mam-wikisource-refresh` when Ben asks to download, update, or refresh MAM book data from
  Hebrew Wikisource, and after a live Wikisource bot run that changes tracked book data.
- Load `codex-worktree-tasks` for ordinary Codex-managed worktree setup, task creation, handoff,
  recovery, or archival.
- Load `prune-Codex-state` only when Ben asks to review Codex plan files. The skill
  requires explicit confirmation before deleting anything.
- Load `verse-links` whenever Ben asks for links for a verse or atom; the skill runs the
  repository generator rather than constructing URLs by hand.

## Shell, scripts, and file operations

Prefer available built-in read, write, edit, search, and file-listing tools over equivalent shell
work. Use exact-string editing for a known replacement and a real Python script for algorithmic
work. On Windows, do not use `sed` or `awk`: their Windows ports, and the Git Bash around them,
were suspected of causing problems. In a real Unix shell, such as a Linux cloud session or WSL,
they are fine.

Never put a substantial script in `python -c`, `node -e`, a here-document, a PowerShell
here-string, or a pipeline into an inline interpreter. Put it in a uniquely named UTF-8 file in a
gitignored scratch directory and run the file. The same rule applies to multiline commit
messages and GitHub bodies: write a uniquely named file and pass `git commit -F` or
`--body-file`. One plain, self-contained command is fine; assembled shell pipelines and shell
control flow are not. Prefer `git -C <path>` to changing directories as part of a compound
command.

On Windows, run agent shell commands in PowerShell 7, not Git Bash or another POSIX emulation
layer. Git Bash can quietly give a wrong answer where PowerShell uses the Windows setting
directly: `TZ=America/New_York date` prints UTC because Git Bash does not recognize that zone
name. Read New York time with
`[System.TimeZoneInfo]::ConvertTimeBySystemTimeZoneId([DateTime]::UtcNow, 'Eastern Standard Time')`,
and state the zone with every clock time. A POSIX shell remains correct in a Linux cloud
session.

Never call a PDF unreadable merely because a PDF tool is missing. Claude Code's Read tool reads
a small PDF whole, page images included, when it is not given `pages`; given `pages`, it needs
poppler's `pdftoppm`. When `pdftoppm` is missing, or an agent has no tool that shows a PDF's
pages, render the pages to PNG files with MAM-basics' `misc/render-pdf-pages-windows.ps1` and
read the PNGs; install nothing for this. The script uses Windows' built-in PDF renderer, whose
Windows Runtime types PowerShell 7 cannot load, so the script runs under Windows PowerShell 5.1,
an exception to the PowerShell 7 rule above. Any MAM-basics clone's copy works, and
`-Pages 1-5` renders only those pages:
`powershell.exe -NoProfile -File $HOME/GitRepos/MAM-basics/misc/render-pdf-pages-windows.ps1 -PdfPath <pdf> -OutDir <new directory>`.

Write explicit UTF-8 with declared line endings; repository attributes and external-format
exceptions govern rather than an unconditional all-files-LF rule.

A throwaway scratch script has one requirement: it does its requested job and no more. It may
ignore source-style preferences, but it still uses explicit UTF-8 handling when non-ASCII text
flows.

## Web requests obey robots.txt

Before an agent's first request of its own to a website in a task, it reads the site's
`/robots.txt`, and it sends no request, `HEAD` included, to a path disallowed by the group that
governs it: for an agent acting on Ben's request, the `*` group, unless the file names a group for
such agents. A group that names any of Anthropic's agents, such as ClaudeBot, Claude-User,
Claude-Web or anthropic-ai, is such a group: that site has asked Claude to stay away. An agent that
hands a fetch to a subagent reads robots.txt itself first, and gives the subagent only paths that
the file allows. It keeps the file's `Crawl-delay`. A file that robots.txt bars an agent from
fetching is Ben's to download by hand. A refusal by a site's firewall ends the session's requests to
that site, and no agent changes its user agent or headers to get past one. A tracked command keeps
the robots.txt setting its own code gives it: MAM-basics' Wikisource download reads
`https://he.wikisource.org/w/api.php`, which Wikisource's robots.txt disallows, with
`obey_robots_txt=False`. A new script in a MAM-basics checkout fetches through
`py/mb_cmn/polite_download.py` with `obey_robots_txt=True` and a `ThrottleConfig` no shorter than
the site's `Crawl-delay`, since neither is that helper's default.

## Authored paths use forward slashes

In tracked source, docstrings, comments, documentation, test data, and commands, write ordinary
paths with forward slashes, including Windows absolute paths. Prefer `Path` composition for
constructed Python paths. Backslashes remain only where syntax requires them, such as Windows
device-path prefixes, or where text reproduces an external spelling byte for byte.

## Python entry points and imports

Tracked source never modifies `sys.path` to make an import resolve. Do not add
`sys.path.insert`, `sys.path.append`, a root `conftest.py`, pytest `pythonpath`, a `.pth` file,
`sitecustomize.py`, `PYTHONPATH` instructions, or an editable installation as a substitute.
Throwaway files in a gitignored scratch directory are exempt.

Each repository has one top-level `py/main_<x>.py` entry point. Package modules expose functions
or subcommands rather than becoming independently runnable. CPython already puts the entry
point's `py/` directory on `sys.path[0]`. A repository test entry point such as
`py/main_test.py` invokes pytest and lets pytest discover tests. A bare `pytest` failing imports
can be the designed state.

## Commands written for Ben

Commands Ben should run must be valid in PowerShell 7. Use absolute paths or `$HOME`, never a
bare `~`. Put one command in each fenced block, with no `&&` or semicolon chain. Check that a
command can run while the current Windows task and worktree are still live before handing it to
Ben.

## Emails written for Ben to send

Draft an email that Ben will send as Markdown with no hard line wraps: each paragraph and each
list item is one line, since an email client turns a wrapped line into a broken paragraph or an
extra bullet. Put every link under English words, as in `[Joshua 2](<url>)`, never as a bare URL:
a percent-encoded Hebrew URL is not for human eyes. Build each URL with code, never by hand.
Render the draft to an HTML page that copies the email's body, and give Ben its `file:///` link,
so that he pastes the rendered email, links included, into his email client.

## Plans and finished dated records

Every executable plan must stand alone for a fresh executor. Load `iterative-document-editing`
for the plan checklist, cumulative revisions, handoffs, and finished dated records. Its
“Executable plans” and “Finished receipts and maintained documents” sections are the
procedures of record.

Load `mam-repository-topology/references/repository-maintenance.md`, “Manual document
retirement”, before retiring a receipt family or carrying out Ben-authorized reclassification.
The applicable repository review procedure owns review filenames and review State conventions.

## Format changed Python with Black

Run Black at its defaults on every Python file changed before committing. Format only the files
changed; a repository-wide reformat is a separate commit. In a worktree, use the worktree's home
clone's interpreter by absolute path, as “Linked worktrees” says. Never prefix Black or
a tracked script with `PYTHONUTF8=1`.

In a full clone, a missing `.venv` means the clone is not hydrated; create the environment or
stop. A linked worktree normally has no `.venv` and uses its home clone's environment. Do not fall
back to an unrelated Black on `PATH`. For a cross-repository sweep, load
`mam-repository-topology` and use MAM-basics' declared workspace, frozen-repository register, and
vendoring policy instead of a remembered repository list.

## Template dispatch is closed

Every parser, renderer, generator, survey, transformation, and shared helper dispatches
explicitly on every recognized template and raises on an unknown template. Never infer semantics
from parameter shape, names, Hebrew content, or resemblance to another template. Validate each
recognized template's expected shape.

Generic recursion into every parameter is not a fallback. A recognized handler names which
children are Scripture, documentation, apparatus, formatting, or alternatives. Edition display
and survey population are separate decisions; each caller states which ketiv, qere, strand,
vowel alternative, and stress-helper alternative its consumer needs.

A deep dive diagnoses existing behavior but does not choose semantic policy. An invalid
representation establishes what cannot remain, not which replacement Ben wants. Apply an
existing explicit policy or ask Ben. Keep policy in a named, reviewable dispatch and record a
generated survey's projection where practical.

## Tests are differential or lint-shaped

Add tests in two shapes:

1. A differential check against an independent oracle.
2. A mechanical lint over source text or the repository tree.

Do not add an example-based unit test that pins one selected case, string, or name unless Ben
asks. Otherwise regenerate the tracked artifact with the real command and read its diff; the
generated output is the test. A missing input fails rather than skips, and an empty
parametrization must not report green. Do not enforce this judgment mechanically in a repository
standards test.

Do not write software that reads old commits to show that nothing changed. Regenerate the tracked
outputs and judge their diff when committing; Git's history is the record of what changed.

## Delegate bounded work when it helps

Root agents and sub-agents are explicitly authorized to spawn further sub-agents in every
session, without asking Ben first, when bounded, independently checkable work can run in
parallel, a fresh sequential pass can improve quality, or delegation can keep noisy investigation
out of the root agent's context. Sub-agents may work in parallel or hand a later step to another
sub-agent. Tell Ben when delegation starts and what each sub-agent owns. Do not delegate merely to
satisfy a quota; keep tightly coupled work local when coordination would cost more than it saves.

The root agent remains the orchestrator. The root agent defines scope, collects and reconciles
sub-agent results, verifies material claims before adopting them, owns integration, and owns the
final answer. Within any one checkout, only one agent writes, stages or commits at a time. A
procedure with a shared remote branch may impose a stricter one-writer rule across separate
checkouts as well. Delegate read-only investigation freely; if concurrent agents must write, give
the agents separate verified checkouts. A sub-agent never stages or commits another agent's
unfinished files.

Sessions have one context threshold, about 80% of the context window. Before giving more work to a
session that already exists, read how full its context window is: past the threshold, the work goes
to a fresh session instead. A session that finds itself past the threshold with substantial work
left does not wait to be told: it writes a standalone handoff and asks for a fresh session to
continue, through its commander when it has one. Ben, 2026-12-07: "The new default autocompact
thresholds of 400k make our two session-management percentages (one for the commander (30%) and one
for its child sessions (50%)) no longer appropriate. Let's (1) consolidate on a single threshold
for both (2) change that threshold to 80%."

Until that decision a session past about 30% took new work through a sub-agent, and one past about
50% with substantial work left handed off. Ben, 2026-11-11, to a session at 30%: "Please try to do
so via sub-agent or a fresh session since you are already at 30% context"; 2026-11-12: "why would
you do that to a session already 63% context full?"; 2026-11-22, to a session at 59% that had
planned to carry on through sub-agents: "Why do I keep on having to manage this, i.e. why didn't
you come up with this yourself, at this obvious (to me) juncture?"

## Final messages begin with one H1 report heading

Begin every final message with `# Report: <subject>`, with nothing above it, and use no other H1
in the turn. Put the direct answer immediately below that heading. The heading names the report's
subject rather than using a bare `# Report`.

End every final message with one line giving the archive status. If the session is ready, write
"This session can be archived." If work remains, start with "Keep this session open." and say
what remains and who must act. Use the affirmative wording only when the session is ready.

A session can be archived when nothing of its own is left: no uncommitted or unpushed work,
no command of its own still running, no open decision whose answer it must apply and nothing
else it has promised to do. Work it hands on keeps it open until the follow-up is in place: the
follow-up session has started, the session has sent its commander a request to start or queue that
session, or, for a plan meant for execution at some indefinite future time, a thin GitHub issue
records the plan. A look Ben still owes at finished work does not keep it open. Ben, 2026-12-05:
"Don't say a session can be archived until its follow-up has been started, or at least a request for
its follow-up has been sent to the commander."; and: "Usually plans made for some indefinite time in
the future have a thin github issue associated with them." A session
that coordinates others, such as Ben's commander, ends instead with the sessions that can be
archived. In Claude Code, the first sentence of the `wrap_up` recap, which the sidebar shows as
the session's status, says the same. Leave out of a report what only the session's own
bookkeeping needs: which checkout it holds or has released, a push's range or permission, commit
hashes, and what it told a coordinating session. Ben, 2026-12-01: "the frustrating continued
problem of sessions giving all sorts of irrelevant-to-me self-talk summary information like "The
GitRepos2 clone is clean, level with origin, and released to the commander." but not giving me
the one piece of information i need which is whether the session can be archived or not."; and
2026-10-30: "I really don't care about hashes."

### Claude Code only: questions go on a decision page

Put every decision Ben must make on a decision page before asking him about it: an artifact that
keeps one URL while the task lasts, or, where no artifact can be published, a local page linked
by its `file:///` URL. For each decision the page says what raises it, what each choice would
do, and any recommendation with its reason, so that Ben never has to scroll back or search to
learn what a question means. A decision about how something looks, such as where a mark stands,
shows it on the page: the source's image beside the current rendering, cropped to the point in
question; where an image cannot go on the page, the page links to both. Every message that asks
for a decision links to the page and names
each open decision by its number and its question. The link stands wherever the message names
the page or asks a decision, not only elsewhere in the message.
Organize the page for what Ben must do next:
open decisions first, in number order, under a heading of their own, then the work under way,
with its status. Take a decision off the page once Ben answers it, and record his answer with
the work it governs, such as its commit message or plan; the page is not a log of decisions
made. Claude Code's multiple-choice dialog and its next-step box may show Ben only short labels,
so do not use either to ask for a decision; ask him to answer on the page or in his own words.
Ben, 2026-11-11: "The ergonomics of this workflow are terrible; I've been complaining about it
for months but we haven't found a solution; maybe this "artifact" document will be a solution";
2026-11-12: "Why not put questions to me via a persistent document (e.g. an artifact) that you
always refer back to instead of asking me to "research" what your questions mean?"; 2026-11-18:
"the decisions page is disorganized (starts with 7, and answered decision) and has no top level
organization. And I'm not sure why it holds already-made decisions at all."

## Prose names its subject

- Name both sides instead of writing “one … the other,” “former,” “latter,” or an unclear
  pronoun. Repetition is cheaper than making the reader reconstruct the referent.
- Give one thing one name. Do not rotate synonyms or coin a coy label. If a short name is useful,
  define it once and use only that name.
- If a heading announces a count, use a numbered list. A heading names the section's subject
  directly; avoid headings such as “One more thing” or “Worth flagging.”
- Lead every reported finding with its disposition: it has been fixed, it is filed as a named
  issue, or it remains unfixed for a stated reason. Do not bury the disposition in later detail.

- Lead with the conclusion and the reason affecting the decision. Keep routine narration brief.
- Use bold for structural labels or first definitions, rather than running emphasis.
- Do not reopen a dismissed finding without new evidence.
- Describe a push as pushed or on origin; reserve public/private for repository visibility.
- Name the actual file and searchable passage when locating evidence or a decision.
- Name a character in words, by its Unicode name or a plain description such as “a no-break space”,
  with the code point in parentheses if at all. Never ask the reader to decode a bare code point or
  a run of code points; spell a run out as its letters and marks.

These rules apply to pages, docstrings, comments, commit messages, issues, plans, and chat.

## Tables

Center tables horizontally by default in authored pages and documents, while preserving
their natural content width. Apply a different alignment when Ben requests it.

## Taamey D is the default font for pointed Hebrew

Wherever an agent chooses the font of pointed Hebrew, in a page, a document or an image, in any
repository, the choice is Taamey D, Ben's own font. Another font, such as SBL Hebrew or Ezra
SIL, may only follow it in a fallback list. Hebrew with no point or accent keeps the font of the
text around it; `hebrew-prose/references/rendered-prose.md`, “Unpointed Hebrew keeps the
surrounding font”, gives that rule and its one exception. Ben, 2026-11-08: "It is somewhere
between insulting and amusing that you seem to frequently use SBL Hebrew rather than my own
Taamey D as a default font."

A MAM-basics page loads the font as MAM-basics' `doc/html-styles.md`, “Hebrew font”, says.
Another page with no copy of its own loads the published one,
`https://bdenckla.github.io/MAM-basics/woff2/Taamey_D.woff2`, through an `@font-face` rule with
no `local()` source, since an installed Taamey D may be older than the copy MAM-basics pins: on
2026-11-08 the copy installed for Ben's Windows account was version 0.921, and the pinned copy
1.2. Software that draws the text itself, such as an image renderer, takes the font from a
MAM-basics checkout's `Taamey-D/font-m-TaD/Taamey_D.ttf` rather than from an installed copy.

## Unicode in source and at runtime

Consult the SBL Hebrew manual as if it were an addendum to the Unicode spec. MAM-private keeps a
copy in `sbl-hebrew-manual/`, with a README that maps its pages.

Never write an orphan combining mark as a raw code literal. Use a named escape such as
`"\N{HEBREW POINT METEG}"`; in languages without named escapes, use a numeric escape and an
adjacent Unicode-name comment. This restriction does not apply to a mark anchored on a base
character or to genuine text data.

Claude Code's Edit and Write tools turn a typed `\uXXXX` escape into the character itself;
`\N{...}` and `\U0000XXXX` escapes survive. Write the name, or the long form for a code point
without one, and read the written line back through Python's `ascii()`, where an escape shows a
doubled backslash.

Ben's repositories use NFC for Latin letters with diacritics. Write precomposed ḥ (U+1E25), not
`h` plus COMBINING DOT BELOW. In `#` comments about Hebrew sounds, use ASCII `x` or `X` rather
than either Unicode form.

Use `x` for ḥet in authored ASCII filenames and identifiers, as in `xolam`. Preserve
`HOLAM` when citing a literal Unicode code-point name.

A Windows Python entry point that may emit non-ASCII reconfigures stdout to UTF-8, and stderr to
UTF-8 with `errors="backslashreplace"`, at the start of `main()`. Prefer writing substantial or
non-ASCII output to a file opened with `encoding="utf-8"`.

By Ben's decision of 2026-12-09, which replaces his decision of 2026-10-01, a Windows account that
runs these agents does not set `PYTHONUTF8`, in its User environment or in
`~/.claude/settings.json`. Every Python script, scratch scripts included, names its encodings,
and an encoding failure is fixed in the script. Tracked code never relies on the setting and never
prescribes it. Because the `PYTHONIOENCODING` that the Claude desktop app's shells set hides a
missing encoding from an ordinary run, a check that tracked code names its encodings starts its
PowerShell 7 command with
`$env:PYTHONUTF8 = '0'; $env:PYTHONIOENCODING = $null;`. Use `'0'` rather than removing the
variable: UTF-8 mode is Python's default from Python 3.15.

## A transcription is evidence about the transcription

**A transcription is evidence about the transcription.** Attribute a finding from
WLC, UXLC, MAM, or another transcription to that transcription. A manuscript claim
requires an inspection of the manuscript itself or a clearly attributed earlier
inspection. Unless the image was consulted, report the manuscript as unverified rather
than saying the manuscript has what the transcription has. A transcription's silence
supplies little evidence about a fine mark. When a task needs a manuscript judgment and
the manuscript cannot be consulted, state that limitation.

## A transcription declares its character set

A transcription declares its character set. Each transcription of page images, of a printed book
or a manuscript, declares for each region of its pages, such as body text, apparatus and notes,
the fixed set of characters that region may hold, and a check fails on any character outside it.
A reading that seems to need a character outside its region's set is either a misreading, to be
fixed, or a character to add to the set, which Ben approves; it is never adopted silently. Ben,
2026-12-01, after a Greek lambda had replaced a gimel in the Cairo trial: “it should be pretty
clear that a greek lambda is not part of the character set of any part of any page of this
trial.”

## Hebrew accentuation prose uses the skill

The `hebrew-prose` skill is the canonical source for atom versus chanted word, the one-scale
maqaf rule, paseq versus legarmeh, silluq versus meteg, prose and poetic verses, strand names,
corpus choice, manuscript-versus-transcription claims, sources, rendered prose, and verification.
Load it before writing, editing, or reviewing any such prose instead of reconstructing those
rules from memory.

## Show local artifacts with file links

For a generated local page, image, or other artifact, give Ben a Markdown link whose target is an
absolute `file:///` URL with forward slashes. Do not launch a browser, open another tab, start a
development server, or create a launch configuration unless Ben asks. Verify the file's content
by reading it before claiming the artifact worked.

Use an in-app browser only when the task genuinely needs live DOM, console, network, or script
introspection. If a regenerated file must be viewed there, use a fresh filename and a fresh tab;
an existing tab can retain stale content.
