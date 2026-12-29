# Full clone forests and dependency constraints

State: runbook. Ben approved the forest and pinning policy on 2026-09-29 and forest ownership on
2026-10-20; on 2026-11-20 he gave Claude two more forests and approved where a numbered forest
may live; on 2026-12-22 he approved the single clones; on 2026-12-29 he let Claude make another
forest.

`in/repo_maintenance_policy.json`, `clone_forests`, declares the layout. Each machine's
`$HOME/GitRepos` is its primary forest; optional `GitRepos<N>` forests have integer N at least 2
and live directly in the account home, as `$HOME/GitRepos<N>`, or directly at the root of a
local fixed drive, and each number names at most one forest on a machine. On Ben's Windows
machine, GitRepos5 and GitRepos6 are `D:/GitRepos5` and `D:/GitRepos6`, on an external drive.
Every forest holds the canonical repository names in `all-repos.code-workspace` with matching
origins. No machine or forest is globally primary. Forest creation is separate from worktree
retirement; an existing forest is not a disposable task directory.

## Forest ownership

Ben decided on 2026-10-20 that each forest has one owning agent, so that Claude and Codex need
not coordinate checkouts: Claude owns `$HOME/GitRepos` and `$HOME/GitRepos2`, and Codex owns
`$HOME/GitRepos3` and, when it needs another place, `$HOME/GitRepos4`, which Codex may create.
`clone_forests`' `ownership` entry declares this, and the common instruction body's “Clone
forests and portable work” gives the rule every session follows. The same day Ben made a full
clone the default checkout: "I'm not forbidding worktrees, just trying to shift the default mode
of work to be in these forests of clones rather than worktrees of a clone in one of those forests
of clones."

On 2026-11-20 Ben gave Claude two more forests: “create a GitRepos5 and a GitRepos6 on the 'D'
(D:) drive, and assign/allocate them to Claude. So Claude will now have 4 "clone forests"
(GitRepos instances) to choose from”. Claude therefore owns `$HOME/GitRepos`, `$HOME/GitRepos2`,
`D:/GitRepos5` and `D:/GitRepos6`. Claude created the two forests that day from
`$HOME/GitRepos2/MAM-basics`: it cloned each roster repository with the synchronizer's own clone
command, then ran the write form of `--sync-forest` on each root, which verified the clones and
created their environments. The same day Ben approved Claude's recommended rule for where a
numbered forest may live, the rule stated above, which was D1 on a decision page outside this
repository: "I concur with your recommendations for D1 and D2". D2 was the order in which the
Claude commander gives out Claude's forests, which the `commander-session` skill's
`references/claude-desktop.md` records.

Since 2026-12-09 the D: drive has been a WD Elements external hard disk of 5 TB, attached by USB,
which Windows reports as a fixed drive; the two forests were set up anew on it that day. It
replaced the 1 TB SSD on which they were first created.

The D: drive is not expected to be mounted on Ben's laptop, so a session there treats GitRepos5 and
GitRepos6 as absent, as `--forest-status` already does for a drive that is not attached, and says
nothing about the drive. Ben, 2026-12-15: “D: (the d-drive) is not expected to be mounted on this
machine” and “I don't want to see messages about the d-drive not being mounted, because it isn't
supposed to be mounted!”

On 2026-12-29 Ben asked the Claude commander whether its work was limited by the clones it could
give out: “If so, feel free to make another "clone forest", e.g. GitReposN, and allocate it to
yourself (Claude) (as opposed to ChatGPT/Codex).” The commander judged that it was, so Claude made
`$HOME/GitRepos7` that day and owns it as well. It is on Ben's laptop only, and any other machine
treats it like any absent numbered forest. It holds MAM-basics and MAM-private, and no df-tiqqun,
as `clone_forests`' `roster` entry says.

Only a forest's owner runs the write form of `--sync-forest` on it. The check forms below,
`--sync-forest <root> --check` and `--forest-status`, fetch but change no checkout, local branch
or environment, so either agent may run them over any forest. Codex creates `$HOME/GitRepos4` by
running the write form from its `$HOME/GitRepos3/MAM-basics` clone, then verifies the new forest
as “Work and verification” describes.

## Single clones

A single clone is a full clone outside every forest: `single-clones/S<N>/<repository>` at the root
of a local fixed drive, with its own environments and no other repository beside it. Five clones of
MAM-basics, `D:/single-clones/S1/MAM-basics` to `D:/single-clones/S5/MAM-basics`, are the only ones.
`in/repo_maintenance_policy.json`, `single_clones`, lists each with its owner, quotes Ben's decision
of 2026-12-22 to keep them, and is the one place to change when he reassigns one. Like GitRepos5 and
GitRepos6, they are absent on Ben's laptop.

A single clone serves a task that writes only in its own repository. The mega and the test suite
need no MAM-private, as `SIBLINGS_REACHED` in `py/tests/test_sibling_reach.py` declares; the few
commands that do need it fail there with the message of `mb_cmn.paths.require_sibling`. The owner
keeps a single clone up to date with ordinary Git, since `--sync-forest` takes only a forest.

### Renaming a clone

Rename the folder that holds the clone, never the clone itself: the tools recognize a home clone by
its repository's name. A renamed `.venv` keeps a working `python.exe`, `python -m pip` included, but
`pyvenv.cfg`, the `activate` scripts and every launcher in `Scripts/`, such as `pip.exe` and
`black.exe`, still hold the old path, and the launchers fail. Replacing the old path with the new
one in those files, byte for byte, mends them, and nothing is installed again: a launcher's `#!`
line may change length. Session 345 did this for the five on 2026-12-22, 27 files in each `.venv`.
Git stores no path of its own clone, unless the clone has linked worktrees.

## Synchronization

Run these commands from a full MAM-basics clone with its own environment. The complete roster
always comes from `all-repos.code-workspace`; sweep selection flags do not narrow a forest.

```powershell
./.venv/Scripts/python.exe py/main_repo_util.py --sync-forest $HOME/GitRepos2 --check
```

This fetches remote refs and reports clone, branch, local-change, Git-operation and environment
state. It does not clone, merge or install packages. A missing clone or environment, a dirty
checkout, a branch other than `main`, a Git operation in progress or one of five named Git lock
files (`index.lock`, `HEAD.lock`, `config.lock`, `refs/heads/main.lock` and
`refs/remotes/origin/main.lock`), history behind, ahead of or diverged from `origin/main`, or
dependency drift returns failure. Runtime occupancy is reported separately; checking an
occupied clone is permitted.

```powershell
./.venv/Scripts/python.exe py/main_repo_util.py --sync-forest $HOME/GitRepos2
```

The write form clones missing repositories from each verified source sibling's origin. Source
siblings are beside the invoking checkout's home clone, including for linked worktrees. A
missing source sibling or origin fails loudly rather than guessing a URL. Initial machine
bootstrap therefore creates the roster clones using `gitrepos_setup_rule` before this operation
can use their origins; the synchronizer can then hydrate that primary forest or build another.

Existing targets must be independent full clones with matching origins, clean `main`, no Git
operation or lock, no unpushed/diverged commits and no active writer evidence. Eligible clones
are fetched and fast-forwarded. A clone that is dirty, off `main`, mid-operation, locked or
occupied is refused before any fetch. A clone refused only because its history is ahead of or
diverged from `origin/main` is fetched first: the fetch adds any missing objects, rewrites
`FETCH_HEAD`, and creates or fast-forwards `refs/remotes/origin/main`. A clone whose
`origin/main` history was rewritten is fetched and refused with that ref retained. Every refused
clone keeps its local branches, checkout and environments; other roster entries continue. The
command never resets, stashes, switches branches, forces refs, deletes paths or replaces an
existing environment. It does not commit or push a repository.

One occupied clone is skipped rather than refused, even when it is dirty, off `main`,
mid-operation or locked: the clone that only the calling Claude session occupies. The write form
recognizes that session when the `CLAUDE_CODE_SESSION_ID` and `CLAUDE_PID` variables that Claude
Code gives its tool processes match the `sessionId` and `pid` of a session record whose working
directory is in the clone. The write form reports that clone
as `FOREST_REPO_SKIPPED`, leaves it unfetched and untouched, and does not count it as a problem,
so the command exits 0 when every other clone succeeds. The session updates its own clone with
ordinary Git. A calling session that works in a linked worktree under the clone, such as one
under `.claude/worktrees/`, also counts as that worktree's occupancy, so the write form refuses
the clone. Any other session, lease or worktree occupancy in the same clone keeps the refusal.

```powershell
./.venv/Scripts/python.exe py/main_repo_util.py --forest-status
```

This discovers the primary forest, `$HOME/GitRepos`, and every numbered forest directly in the
account home or directly at the root of a local fixed drive, checks each, and attributes registered
external worktree sessions to their home forest. It fails before checking any forest when one number
names forests in two places or the root of a fixed drive cannot be listed. A forest on a drive that
is not attached is not reported, like any absent numbered forest. It then checks each single clone
the same way, and also fails if `single-clones/` holds a clone that the policy does not list, or
lacks one that it does. Run it from a forest's clone: a single clone has no MAM-private beside it to
compare the forests' with. Runtime formats can change; unreadable installed records block writes
rather than proving inactivity.

## Environments

Each tracked development `requirements.txt` has a tracked sibling `constraints.txt` and an
independent `.venv` beside it. MAM-basics' distributed product directories, declared in
`py/product_scopes.py`, contain consumer inputs rather than extra development environments.
For example, `MAM-simple/requirements.txt` is excluded from hydration. Requirements name
direct dependencies; constraints pin direct and indirect
versions selected from a validated environment. Matching checkouts use the same tracked pins;
versions do not vary by forest policy. A constraints entry does not require installation of an
otherwise unnecessary package. Verification requires the direct requirements, installed
version agreement, no unpinned installed application packages, no system-site dependencies,
and `pip check` success. Requirements use named packages with optional version ranges and
environment markers; extras and direct URLs are unsupported and fail before hydration.

Missing environments are freshly created and installed with `-r requirements.txt -c constraints.txt`.
Existing environments are inspected; incomplete or drifting environments are reported for
deliberate repair. A failed install leaves its partial directory visible and is never reported
as complete. Git and Python subprocesses have bounded execution time and noninteractive settings.

From a full MAM-basics clone, the Windows setup is:

```powershell
pwsh -File ./misc/requirements-venv-setup-windows.ps1
```

Linked worktrees normally have no environment. They run their own scripts from their own roots
with their home clone's interpreter named by absolute path. Never copy or junction an environment.

To deliberately regenerate pins after validating a dependency change, capture the owning
environment's `-m pip freeze` output in a uniquely named scratch script and write
`constraints.txt` explicitly as UTF-8 with LF line endings. Review and commit the new
constraints; reinstall corresponding environments deliberately.
`pip freeze` records installed packages and is not a cross-platform lockfile. Check each intended
Python/platform combination rather than claiming Windows verification also proves cloud setup.
MAM-private documents its own environment setup. Forest synchronization never
reinstalls an existing environment or silently regenerates its constraints.

## Work and verification

Ordinary work in any full clone commits on `main`. Fetch and merge moved `origin/main`, run the
checks owed by the merged changes, and push normally; repeat if the push is refused. A worktree
integrates into its own home clone through the repository's verified fast-forward procedure.
Only pushed tracked state moves through `origin`. A task needing checkout-local untracked inputs
stays in its checkout; external inputs are user level: the scan archive at its default location,
which `BOOK_SCANS_ROOT` overrides, and explicit account configuration such as pywikibot's.

After building a secondary forest, use that forest's MAM-basics environment to run the suite
and mega. Require no unexplained tracked output change, then check `--forest-status` and
`--sync-user-config --check`. A current suite or mega result belongs to its exact checkout and
commit; it does not establish that a different forest has been verified.
