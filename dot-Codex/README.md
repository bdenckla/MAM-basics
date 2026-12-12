# dot-Codex

Tracked copies of Ben's authored, user-level Codex configuration. This directory also contains
the single common instruction body that Claude Code imports through its wrapper. The live files
sit outside every project repository, so this directory is durable storage in `MAM-basics`,
alongside `dot-claude`.

| Tracked path | Live location |
| --- | --- |
| `user-wide-AGENTS.md` | `~/.codex/AGENTS.md` |
| `hooks.json` | `~/.codex/hooks.json` |
| `hooks/check_project_doc_budget.py` | `~/.codex/hooks/check_project_doc_budget.py` |
| `skills/<name>/` | `~/.agents/skills/<name>/` |

Deployment also creates
`~/.codex/hooks/expected-user-wide-AGENTS.sha256` from the `origin/main` copy of
`user-wide-AGENTS.md`; the generated fingerprint is not a separately authored tracked file.
`user-wide-AGENTS-evidence.md` is not deployed: it keeps evidence that the common body no longer
carries, such as Ben's words behind a rule or the history a rule replaced, under the body's
section headings.

**This directory is storage, and project instruction discovery loads none of it.** Repo
maintenance deliberately runs the tracked hook script as a check. These trees moved here from
`github-misc` on 2026-09-09; `dot-claude/README.md` gives the reason, which is about Claude's
cloud sessions rather than about Codex, and says why both trees moved together rather than
only the Claude one. The commits stay in `github-misc`'s history, so a `github-misc <sha>`
citation in any of these files is right as written.

`user-wide-AGENTS.md` is the single common cross-project instruction body. Codex loads its live
copy natively at session start, and Claude Code imports the same live copy through the minimal
wrapper tracked at `dot-claude/user-wide-CLAUDE.md`. The live Codex file name is plural:
`AGENTS.md`, not `AGENT.md`. The tracked copy carries the `user-wide-` prefix so that no second
`AGENTS.md` sits inside MAM-basics to be mistaken for the repository's own agent instructions.

`skills/` contains user-wide Codex skills. Codex initially sees each skill's name
and description and reads the full `SKILL.md` only when the skill is invoked or
the task matches its description. That makes a skill the right home for a
repeatable, specialized workflow whose details do not belong in every session's
prompt.

Tracked Codex-only skills:

| Skill | Purpose |
| --- | --- |
| `codex-worktree-tasks` | Create, fork, recover, hand off, and archive Codex tasks that use worktrees, including a managed worktree's branch name and Windows Git trust. It loads the shared `linked-worktrees` skill, which since 2026-10-08 holds the agent-neutral worktree rules. |
| `prune-Codex-state` (`skills/prune-claude-state/`) | Review this repository's Codex draft plans against live tracked state and complete relevant issues, with exact deletion approval. |

Ben retired `worktree-forest` on 2026-09-29 when adopting full clone forests. Existing review
manifests and historical review records remain evidence about their coordinated worktrees.
`retired-skills.txt` explicitly names Codex skills whose live destinations deployment removes.
The check reports a remaining retired skill as drift; the deployment validates the removal,
retains a transaction backup until verification passes, and rolls back a failed transaction.
It never removes an unlisted personal skill. Forest layout and synchronization are documented
in `doc/clone-forests.md` and `in/repo_maintenance_policy.json`, `clone_forests`.

The cross-agent `commander-session`, `github-issues`, `hebrew-prose`, `iterative-document-editing`,
`leningrad-tei-checks`, `linked-worktrees`, `mam-repository-topology`, `mam-wikisource-refresh`,
`text-with-images` and `verse-links` skills remain canonical
under `dot-claude/skills`; `dot-claude/shared-skills.txt` declares their live Codex destinations
under `~/.agents/skills`. The two state-pruning
skills are deliberately separate: Claude's `prune-claude-state` remains canonical
under `dot-claude/skills`, while Codex's `prune-Codex-state` is canonical here at
`dot-Codex/skills/prune-claude-state/` because it addresses Codex draft plans.

Invoke `$commander-session` in a Codex desktop chat to coordinate assigned work, or add
`resume` to restore saved coordination in the same chat or a fresh chat. The skill compares
chat ids to choose same-commander recovery or a safe handover. Its shared entrypoint routes to
the Codex procedure for GitRepos3/GitRepos4, subagent delegation and the available app chat tools.
It does not assume Claude's session APIs, context readings or clear/restart commands. The
canonical shared tree deploys to `~/.agents/skills/commander-session/`; no second Codex-specific
copy is needed.

## Machine-local runtime discovery

Discover the configured runtime when it is needed. In the desktop app, use
`load_workspace_dependencies` when available to locate its bundled Node.js, Python and artifact
libraries; otherwise inspect the actual installed runtime. Old fleet versions and claims that
Node.js is absent are dated observations, not current configuration or environment-pinning policy.

## Previewing local HTML in Windows Codex

On 2026-11-06, Codex's built-in browser rendered a standalone synthetic HTML page served
from `127.0.0.1`. Codex inspected the two-column layout in a screenshot and clicked a button
that updated the page through JavaScript. The browser timed out with the server launched inside
the command sandbox. After an approved retry outside the sandbox, a host request returned
HTTP 200 and the browser loaded the page in a fresh tab.

For a local preview, use `@Browser` with a temporary server bound only to loopback and scoped
to the files under review. Follow “Show local artifacts with file links” in the common
instruction body before starting a server or opening a tab. If the sandbox prevents the server
from being reached, use the normal approval flow for a scoped retry. Inspect the rendered state
and stop the server after the check. [OpenAI Browser documentation](https://learn.chatgpt.com/docs/browser#computer-use-in-the-browser)

Browser Use previously refused direct `file:` navigation. The documented origin rules accept
HTTP and HTTPS. Respect a refusal that prohibits reaching the denied material through another
route. [OpenAI configuration reference](https://learn.chatgpt.com/docs/config-file/config-reference#requirementstoml)

## Machine-local project-instruction budget

Each machine's `~/.codex/config.toml` must set:

```toml
project_doc_max_bytes = 32768
```

MAM-basics' common repository `AGENTS.md` now fits Codex's default 32 KiB project-instruction
budget. The explicit 32 KiB value matches Codex's current default, making the selected ceiling a
machine policy rather than relying on an implicit upstream default. Keeping the setting explicit
also preserves the mechanism for a deliberate future increase if a repository or nested
instruction chain needs one. The limit is shared by the project files selected from the project
root down to the session's working directory, not applied separately to each file. The user-wide
`~/.codex/AGENTS.md` is loaded outside that project budget and must not be added to the project
total. `config.toml` remains machine-local and untracked; the deployment procedure below does not
install or change it.

The user-level `SessionStart` hook reads the effective working directory from Codex's hook input
and reads `project_doc_max_bytes`, `project_doc_fallback_filenames` and `project_root_markers`
from the machine's `config.toml`. It reproduces the root-to-working-directory file selection and
warns when those selected project files exceed the configured threshold. The hook also compares
the live user-wide `AGENTS.md` with the origin-derived fingerprint installed by the last
successful deployment. It does not query a model, launch a nested Codex process, read the
session transcript or search for Codex's internal truncation-log wording. The normal clean path
only parses one small TOML file, reads the selected instruction files and hashes the user-wide
file, so it remains network-free and normally completes in a small fraction of a second.

This is an estimate of Codex's active project total because hook input supplies the working
directory but not Codex's already-computed byte count or every effective configuration layer.
In particular, a command-line `-c` override or an additional selected environment is not exposed
to the hook. Ordinary local sessions using `config.toml` have the same inputs as the check.

For the common instruction body, Claude wrapper, and every skill, edit the tracked canonical copy
in a MAM-basics development checkout. Integrate and push the commit before deploying it.
`dot-claude/README.md`'s “Main-sourced deployment and check” is the procedure of record for the
common body, wrapper, and all shared and agent-specific configuration together.

## Main-sourced deployment and check

Codex loads the live copies; Git protects the tracked canonical copies. Ben's decision,
2026-09-13: **do not edit a live copy.** After the canonical change is committed, integrated into
`main` and pushed, run this from any full MAM-basics clone, using its own environment:

```powershell
./.venv/Scripts/python.exe py/main_repo_util.py --sync-user-config
```

The command fetches `origin`, fails before any live write if the fetch or source validation fails,
and deploys the common instruction body, the Claude wrapper, the Codex hook configuration and
script, the generated user-wide-instruction fingerprint, and all tracked skills only from the
freshly updated `refs/remotes/origin/main`. It stages complete replacements and rolls earlier
replacements back if a later replacement fails. The former manual, live-first copy commands are
retired.

The check form, which fetches `origin` but changes no live configuration, reports `clean`,
`drift`, or `not installed` for every Claude and Codex destination:

```powershell
./.venv/Scripts/python.exe py/main_repo_util.py --sync-user-config --check
```

Ordinary `py/main_repo_maintenance.py` runs that installation check automatically and then runs
the tracked Codex hook script in maintenance mode. The second check reports the selected project
files and sizes against the threshold from live `config.toml`, and verifies the live user-wide
file against the installed fingerprint. The fetched comparison establishes whether the installed
hook and fingerprint still match current `origin/main`; the startup hook itself intentionally
does no fetch.

Codex treats this user hook as non-managed configuration. After its first installation, or after
its definition changes, use `/hooks` to review and trust the new exact definition; a file-content
check cannot establish Codex's separate trust state.

The Claude cloud-session hook is the declared exception: it sources the cloud session's
checked-out branch, which is `main` only when `main` is that branch. The hook prepositions
`dot-Codex/user-wide-AGENTS.md` as `~/.codex/AGENTS.md`, the import target used by the adopted
common-body architecture. It does not install this README, a Codex-only skill, `config.toml`, or
any other Codex state.

By Ben's 2026-09-29 decision, that Claude hook also installs every skill declared in
`dot-claude/shared-skills.txt` into the cloud `~/.claude/skills/`, including complete reference
trees. It preserves existing files and reports incomplete resources. Each skill states its
cloud runtime limits; copying instructions supplies no dependencies, credentials or
permissions. The hook remains network-free and excludes Codex-only skills.

Deliberately not tracked here: `auth.json`, `config.toml`, `settings*.json`,
plugin caches, session transcripts, databases, logs, machine permission state,
and other generated or secret-bearing Codex state. Add authored configuration
only after checking that it contains no credentials or machine-local authority.
