---
name: mam-repository-topology
description: Ben's repository-topology rules for setting up or synchronizing GitRepos, repository maintenance, evacuated repositories, redirect hosts and frozen redirect manifests, sibling-repository locations, clone retirement, and the historical names wlc-utils, UXLC-utils, holman-ketiv-qere, MAM-OSIS, codex-index-aleppo, codex-index-cam1753, codex-index-leningrad, diffable-pointed-hebrew, al-hatorah, masorah-books, and wlc-koren-12th.
---

# MAM repository topology

Use this skill before deciding that a repository should be cloned, restored, moved, removed,
or treated as a sibling dependency. A directory's presence or absence on one machine is not a
topology decision.

## Sources of truth

1. `MAM-basics/in/repo_maintenance_policy.json` defines `gitrepos_setup_rule`,
   `repos_to_keep_absent`, `frozen_repos`, and repository visibility policy.
2. `MAM-basics/all-repos.code-workspace` is the roster that maintenance sweeps can reach.
3. Frozen old-URL sets live in the named JSON manifests under `MAM-basics/in/` and are checked
   by `py/tests/test_redirect_manifest.py` without a source clone.
4. Read `references/evacuated-repositories.md` for the current disposition, exact explicit
   stub-publication procedure, and historical traps for every evacuated repository.
5. Read `references/repository-maintenance.md` for a maintenance sweep, Black coverage, manual
   document retirement, or retirement of a linked worktree nobody can account for, completed
   Codex task folders and disposable cache data. A session retires a worktree it knows
   directly, as the `linked-worktrees` skill's `references/integration.md` says.

Apply every clause of `gitrepos_setup_rule`: clone only the folders in
`all-repos.code-workspace`; do not consult exclusion lists, enumerate GitHub repositories, or
clone the listed gists.
Never reconstruct the roster from `gh repo list` or from a disk set difference. If the request
uses a recency criterion, apply that criterion rather than widening it to every missing clone.

## Current operating rules

- `in/repo_maintenance_policy.json`, `clone_forests`, defines primary and optional numbered
  secondary forests on each machine. A roster clone in any declared forest is expected.
  Each full clone owns its environments; a worktree uses its home clone's environments.
  Repository sweeps cover the invoking clone's forest, never a different forest by default.
  Each forest has one owning agent, as `clone_forests`' `ownership` entry declares: set up,
  synchronize or sweep only a forest your agent owns. Either agent may run the fetch-only
  checks over any forest. The policy's `single_clones` lists the full clones outside every
  forest, with the owner of each; they are expected too.

- An evacuated repository, public or, like hbofonts, private, can remain live as a Pages
  redirect or download host or issue tracker while its clone belongs on no machine. Do not restore such a clone for ordinary development,
  tests, issue work, or local previews.
- Explicit redirect-stub publication may require a temporary shallow clone of the named host.
  Follow the repository-specific procedure in `references/evacuated-repositories.md`, publish
  and verify the stubs, then safety-check the clone before retiring it.
- `MAM-private/al-hatorah/` and `MAM-private/masorah-books/` are subtrees of MAM-private, not
  sibling clones. Read the full reference before interpreting old `../al-hatorah` or
  `../masorah-books` paths.
- A directory directly under any clone forest can be a linked worktree rather than a repository.
  Inspect `git rev-parse --git-common-dir` or the suspected repository's worktree list before
  treating it as an independent clone. `wlc-koren-12th` was a wlc-utils worktree, never a repo.
- Before retiring any clone or worktree, establish that the working tree is clean and that no
  branch, commit, or object is the only copy of recoverable work. Use the Recycle Bin for
  verified task-folder retirement where the maintenance instructions require it.

## Claude cloud applicability

A shallow cloud checkout is a checkout kind, rather than a full clone forest to hydrate from
the workspace roster. Apply the tracked topology and evacuated-repository decisions there;
do not recreate missing siblings merely to bypass a declared cloud limitation. Operations
requiring private sources or other owned checkouts need those prerequisites before starting.

Forest sweeps require the invoking forest's clones and environments. Desktop retirement also
requires the runtime ownership records and recovery facilities in the maintenance reference.
Missing desktop records in a cloud container do not establish that a desktop task ended.
The Windows Recycle Bin procedures describe Windows operations; they do not provide a cloud
retirement implementation. Installing this skill supplies none of those missing capabilities.

## Canonical copy

This skill is canonical at `MAM-basics/dot-claude/skills/mam-repository-topology/` and is
shared with Codex through `dot-claude/shared-skills.txt`. Change the canonical copy first, then
use the deployment procedure in `dot-claude/README.md`.
