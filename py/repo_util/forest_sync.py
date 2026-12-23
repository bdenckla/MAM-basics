"""Synchronize full clone forests using the workspace roster and each source origin.

Checks fetch remote refs, but never change checkout files or environments. A write
creates missing full clones, fast-forwards eligible main branches, and creates
missing environments. A write refuses a dirty, off-main, mid-operation, locked or
occupied clone before fetching it, and an ahead or diverged clone after a fetch that
adds any missing objects, rewrites FETCH_HEAD, and creates or fast-forwards
refs/remotes/origin/main; either way the clone's local branches, checkout and
environments stay untouched. A clone that only the calling Claude session occupies is
not refused, even when it is dirty, off main, mid-operation or locked: a write skips it
unfetched and does not count it as a failure, since that session updates its own
checkout. Every repository failure is reported while the remaining roster runs.

``forest_roots`` finds a machine's forests for ``--forest-status``: the primary forest,
``GitRepos`` in the account home, and each numbered ``GitRepos<N>`` directly in the home
or directly at the root of a local fixed drive.  ``run_single_clone_status`` adds the
full clones outside every forest, which the maintenance policy's ``single_clones``
lists.
"""

from __future__ import annotations

import ctypes
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from typing import Sequence

from mb_cmn import paths, provenance
from repo_util.forest_environments import (
    GIT_TIMEOUT_SECONDS,
    ForestError,
    require_unlinked,
    synchronize_environments,
)
from repo_util.maintenance_policy import single_clones
from repo_util.user_config_sync import _run_git, _command_error
from repo_util.worktree_owners import inside, runtime_facts
from repo_util.worktree_retirement_git import RetirementError, _list_worktrees
from repo_util.worktree_retirement_inspection import _operation_markers, _status_entries

# A numbered forest's name, GitRepos<N> for an integer N at least 2, capturing N.
_NUMBERED_FOREST = re.compile(r"GitRepos([2-9]|[1-9][0-9]+)")
# The folder at a fixed drive's root that holds the single clones.
_SINGLE_CLONES = "single-clones"
# What GetDriveTypeW returns for a local fixed drive: DRIVE_FIXED.
_DRIVE_FIXED = 3


def _git(repo: Path, *arguments: str) -> str:
    result = _run_git(repo, *arguments, timeout_seconds=GIT_TIMEOUT_SECONDS)
    if result.returncode:
        raise ForestError(_command_error(result))
    return result.stdout.strip()


def _roster(source: Path) -> tuple[Path, list[str]]:
    home = provenance.home_clone_dir(source)
    if home is None or home.name != "MAM-basics":
        raise ForestError(f"cannot identify the MAM-basics home clone: {source}")
    names = []
    workspace = json.loads(
        (source / "all-repos.code-workspace").read_text(encoding="utf-8")
    )
    for folder in workspace["folders"]:
        relative = folder["path"]
        if relative == ".":
            name = "MAM-basics"
        elif relative.startswith("../") and re.fullmatch(
            r"[A-Za-z0-9_.-]+", relative[3:]
        ):
            name = relative[3:]
            if name in {".", ".."}:
                raise ForestError(f"noncanonical workspace folder: {relative}")
        else:
            raise ForestError(f"noncanonical workspace folder: {relative}")
        if name.casefold() in {value.casefold() for value in names}:
            raise ForestError(f"duplicate workspace repository: {name}")
        names.append(name)
    if "MAM-basics" not in names:
        raise ForestError("the workspace roster must include MAM-basics")
    return home.resolve().parent, names


def _full_clone(repo: Path) -> None:
    require_unlinked(repo)
    require_unlinked(repo / ".git")
    if not (repo / ".git").is_dir():
        raise ForestError(f"not a full independent clone: {repo}")
    if Path(_git(repo, "rev-parse", "--show-toplevel")).resolve() != repo.resolve():
        raise ForestError(f"not the exact repository root: {repo}")
    if (
        Path(
            _git(repo, "rev-parse", "--path-format=absolute", "--git-common-dir")
        ).resolve()
        != (repo / ".git").resolve()
    ):
        raise ForestError(f"shared Git directory: {repo}")
    if _git(repo, "rev-parse", "--is-shallow-repository") != "false":
        raise ForestError(f"shallow clone: {repo}")
    if (repo / ".git/objects/info/alternates").exists():
        raise ForestError(f"shared object storage: {repo}")
    objects = repo / ".git/objects"
    require_unlinked(objects)
    for entry in objects.rglob("*"):
        if entry.is_symlink() or entry.is_junction():
            raise ForestError(f"linked object storage: {entry}")
    if _git(repo, "config", "--get", "core.bare") != "false":
        raise ForestError(f"bare repository: {repo}")


def _snapshot(repo: Path) -> tuple[str, str, tuple[str, ...], tuple[str, ...]]:
    branch = _run_git(
        repo,
        "symbolic-ref",
        "--quiet",
        "--short",
        "HEAD",
        timeout_seconds=GIT_TIMEOUT_SECONDS,
    )
    if branch.returncode not in (0, 1):
        raise ForestError(_command_error(branch))
    locks = []
    for name in (
        "index.lock",
        "HEAD.lock",
        "config.lock",
        "refs/heads/main.lock",
        "refs/remotes/origin/main.lock",
    ):
        lock = Path(
            _git(repo, "rev-parse", "--path-format=absolute", "--git-path", name)
        )
        if lock.exists():
            locks.append(name)
    return (
        _git(repo, "rev-parse", "HEAD"),
        branch.stdout.strip() if branch.returncode == 0 else "detached",
        tuple(
            _status_entries(
                repo, timeout_seconds=GIT_TIMEOUT_SECONDS, noninteractive=True
            )
        ),
        tuple(
            _operation_markers(
                repo, timeout_seconds=GIT_TIMEOUT_SECONDS, noninteractive=True
            )
            + locks
        ),
    )


def _runtime(repo: Path) -> list[str]:
    facts = runtime_facts(repo)
    blockers = list(facts["blockers"])
    for worktree in _list_worktrees(
        repo, timeout_seconds=GIT_TIMEOUT_SECONDS, noninteractive=True
    ):
        if worktree.path.resolve() != repo.resolve():
            external = runtime_facts(worktree.path)
            if external["blockers"]:
                print(
                    f"FOREST_WORKTREE_OCCUPIED: {worktree.path}: {'; '.join(external['blockers'])}"
                )
                blockers.extend(
                    f"{worktree.path}: {entry}" for entry in external["blockers"]
                )
    print(
        f"FOREST_RUNTIME: {repo}: {'; '.join(blockers) if blockers else 'no active session record'}"
    )
    return blockers


def _calling_session_blocker(repo: Path) -> str | None:
    """The blocker ``runtime_facts`` gives for the calling Claude session's own record.

    Claude Code gives its tool processes ``CLAUDE_CODE_SESSION_ID`` and ``CLAUDE_PID``,
    which equal the ``sessionId`` and ``pid`` of that session's record.  The blocker is
    returned only when both are set and exactly one record matches both with its ``cwd``
    in the clone; otherwise, or on any read error, the result is None.
    """
    session = os.environ.get("CLAUDE_CODE_SESSION_ID")
    pid = os.environ.get("CLAUDE_PID")
    if not session or not pid:
        return None
    sessions = Path.home() / ".claude" / "sessions"
    try:
        records = [
            json.loads(record.read_text(encoding="utf-8"))
            for record in sorted(sessions.iterdir())
            if record.suffix == ".json"
        ]
        matches = [
            data
            for data in records
            if str(data.get("sessionId")) == session and str(data.get("pid")) == pid
        ]
        if len(matches) != 1 or not inside(matches[0]["cwd"], repo):
            return None
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return None
    return f"running Claude session {session}"


def _fetch_main(repo: Path) -> str:
    """Advance the tracking ref only after proving remote ancestry."""
    reference = "refs/remotes/origin/main"
    symbolic = _run_git(
        repo,
        "symbolic-ref",
        "--quiet",
        reference,
        timeout_seconds=GIT_TIMEOUT_SECONDS,
    )
    if symbolic.returncode == 0:
        raise ForestError("origin/main must be a direct tracking ref")
    if symbolic.returncode != 1:
        raise ForestError(_command_error(symbolic))
    previous = _run_git(
        repo,
        "rev-parse",
        "--verify",
        "--quiet",
        reference,
        timeout_seconds=GIT_TIMEOUT_SECONDS,
    )
    if previous.returncode not in (0, 1):
        raise ForestError(_command_error(previous))
    old = previous.stdout.strip() if previous.returncode == 0 else None
    # An empty refmap prevents configured tracking updates during this fetch.
    _git(
        repo,
        "fetch",
        "--no-tags",
        "--no-recurse-submodules",
        "--no-auto-maintenance",
        "--refmap=",
        "origin",
        "refs/heads/main",
    )
    fetched = _git(repo, "rev-parse", "--verify", "FETCH_HEAD^{commit}")
    if old is not None:
        ancestry = _run_git(
            repo,
            "merge-base",
            "--is-ancestor",
            old,
            fetched,
            timeout_seconds=GIT_TIMEOUT_SECONDS,
        )
        if ancestry.returncode == 1:
            raise ForestError(
                "origin/main history was rewritten; tracking ref retained"
            )
        if ancestry.returncode:
            raise ForestError(_command_error(ancestry))
    _git(
        repo, "update-ref", "--no-deref", reference, fetched, old or "0" * len(fetched)
    )
    return fetched


def _sync_repo(repo: Path, origin: str, *, check: bool) -> bool:
    require_unlinked(repo)
    if not repo.exists():
        if check:
            raise ForestError(f"missing clone: {repo}")
        repo.parent.mkdir(parents=True, exist_ok=True)
        print(f"FOREST_CLONE: {repo}", flush=True)
        result = _run_git(
            repo.parent,
            "clone",
            "--no-local",
            "--origin",
            "origin",
            "--",
            origin,
            str(repo),
            timeout_seconds=600,
        )
        if result.returncode:
            raise ForestError(_command_error(result))
    _full_clone(repo)
    if _git(repo, "remote", "get-url", "origin") != origin:
        raise ForestError(f"origin differs from the source clone: {repo}")
    before = _snapshot(repo)
    blockers = _runtime(repo)
    head, branch, status, markers = before
    reasons = []
    if branch != "main":
        reasons.append(f"branch is {branch}")
    if status:
        reasons.append("checkout is dirty")
    if markers:
        reasons.append("Git operation in progress")
    if not check:
        # A write judges the clone's own state before any fetch, so a clone it
        # refuses for that state is not fetched at all.
        unfetched = f"FOREST_REPO: {repo}: branch={branch} changes={len(status)} operations={','.join(markers) or 'none'}"
        if len(blockers) == 1 and blockers[0] == _calling_session_blocker(repo):
            print(unfetched)
            print(
                f"FOREST_REPO_SKIPPED: {repo}: the calling Claude session's own clone;"
                " not fetched; checkout and environments left untouched"
            )
            return True
        reasons.extend(blockers)
        if reasons:
            print(unfetched)
            raise ForestError(
                "; ".join(reasons)
                + "; not fetched; checkout and environments left untouched"
            )
    fetched = _fetch_main(repo)
    ahead, behind = (
        int(value)
        for value in _git(
            repo,
            "rev-list",
            "--left-right",
            "--count",
            f"HEAD...{fetched}",
        ).split()
    )
    print(
        f"FOREST_REPO: {repo}: branch={branch} ahead={ahead} behind={behind} changes={len(status)} operations={','.join(markers) or 'none'}"
    )
    if ahead:
        reasons.append("unpushed or divergent commits")
    if check:
        environments = synchronize_environments(repo, check=True)
        if reasons:
            print(f"FOREST_REPO_INELIGIBLE: {repo}: {'; '.join(reasons)}")
        return environments and behind == 0 and not reasons
    if reasons:
        raise ForestError(
            "; ".join(reasons)
            + "; fetched origin/main (any missing objects, FETCH_HEAD, and"
            " refs/remotes/origin/main created or fast-forwarded); local branches,"
            " checkout and environments left untouched"
        )
    if _snapshot(repo) != before or _runtime(repo):
        raise ForestError("checkout or writer state changed during inspection")
    _git(repo, "merge", "--ff-only", fetched)
    return synchronize_environments(repo, check=False)


def _run_repo(repo: Path, source_repo: Path, *, check: bool) -> bool:
    """Check or synchronize one clone against its source sibling, reporting a failure."""
    try:
        _full_clone(source_repo)
        origin = _git(source_repo, "remote", "get-url", "origin")
        if _sync_repo(repo, origin, check=check):
            return True
        # A write that returns False has failed only on an environment.
        causes = (
            "behind origin/main or environment drift" if check else "environment drift"
        )
        print(f"FOREST_REPO_FAILED: {repo}: {causes}")
    except (
        OSError,
        ValueError,
        subprocess.SubprocessError,
        ForestError,
        RetirementError,
    ) as exc:
        print(f"FOREST_REPO_FAILED: {repo}: {exc}")
    return False


def run_forest_sync(root: Path, *, check: bool, source: Path | None = None) -> bool:
    """Use the complete roster; never enumerate repositories or delete loose paths."""
    current = (source or paths.repo_root()).resolve()
    try:
        source_forest, names = _roster(current)
        require_unlinked(root)
        root = root.resolve(strict=False)
        if any(root.is_relative_to(source_forest / name) for name in names):
            raise ForestError(
                "a clone forest cannot be nested inside a source repository"
            )
    except (OSError, ValueError, ForestError) as exc:
        print(f"FOREST_FAILED: {root}: {exc}")
        return False
    print(f"FOREST_ROOT: {root}; mode={'fetch and check' if check else 'synchronize'}")
    problems = 0
    for name in names:
        if not _run_repo(root / name, source_forest / name, check=check):
            problems += 1
    print(f"FOREST_PROBLEM_COUNT: {problems}")
    return problems == 0


def _fixed_drive_roots() -> list[Path]:
    """The root of each local fixed drive that Windows reports; on other systems, none."""
    if sys.platform != "win32":
        return []
    try:
        drives = os.listdrives()
    except OSError as exc:
        raise ForestError(f"cannot list this machine's drives: {exc}") from exc
    return [
        Path(drive)
        for drive in drives
        if ctypes.windll.kernel32.GetDriveTypeW(drive) == _DRIVE_FIXED
    ]


def _numbered_forests(directory: Path) -> list[tuple[int, Path]]:
    """Each numbered forest directly in ``directory``, with its number."""
    try:
        return [
            (int(numbered.group(1)), child)
            for child in directory.iterdir()
            if (numbered := _NUMBERED_FOREST.fullmatch(child.name)) and child.is_dir()
        ]
    except OSError as exc:
        raise ForestError(f"cannot list {directory}: {exc}") from exc


def forest_roots(
    account: Path, drive_roots: Sequence[Path] | None = None
) -> list[Path]:
    """This machine's forests: the primary first, then each numbered forest by number.

    The primary forest is ``account / "GitRepos"``, listed whether or not it exists.  A
    numbered forest, ``GitRepos<N>`` for an integer N at least 2, is a directory directly
    in ``account`` or directly at one of ``drive_roots``, which default to the roots of
    this machine's local fixed drives; an unnumbered ``GitRepos`` at a drive root is no
    forest.  A forest on a drive that is not attached is simply not found.  Raises
    ForestError, naming the paths, when one number names a forest in more than one
    place, or when ``account``, a drive root or the list of drives cannot be read.
    """
    if drive_roots is None:
        drive_roots = _fixed_drive_roots()
    places: dict[int, list[Path]] = {}
    for directory in (account, *drive_roots):
        for number, forest in _numbered_forests(directory):
            found = places.setdefault(number, [])
            # One directory reached twice, as a home that is a drive root would be, is
            # one place.
            if forest not in found:
                found.append(forest)
    duplicated = [
        f"GitRepos{number} names a forest in more than one place: "
        + " and ".join(map(str, where))
        for number, where in sorted(places.items())
        if len(where) > 1
    ]
    if duplicated:
        raise ForestError("; ".join(duplicated))
    return [account / "GitRepos", *(places[number][0] for number in sorted(places))]


def run_single_clone_status(
    *, source: Path | None = None, drive_roots: Sequence[Path] | None = None
) -> bool:
    """Fetch and check every single clone, and compare the policy's list with the disk.

    A machine with no ``single-clones`` folder at the root of an attached fixed drive
    has none, and nothing is reported.  Otherwise the folder must hold exactly the
    clones that the policy lists.  Each clone's origin must be that of the invoking
    clone's sibling of the same repository, as for a forest.
    """
    try:
        places = [
            drive / _SINGLE_CLONES
            for drive in (_fixed_drive_roots() if drive_roots is None else drive_roots)
            if (drive / _SINGLE_CLONES).is_dir()
        ]
        if not places:
            return True
        if len(places) > 1:
            raise ForestError(
                "single clones in more than one place: "
                + " and ".join(map(str, places))
            )
        source_forest, names = _roster((source or paths.repo_root()).resolve())
        declared = {
            f"{name}/{entry['repository']}": entry
            for name, entry in single_clones().items()
        }
        found = {
            f"{folder.name}/{child.name}"
            for folder in places[0].iterdir()
            for child in folder.iterdir()
        }
    except (OSError, ValueError, KeyError, ForestError) as exc:
        print(f"SINGLE_CLONE_DISCOVERY_FAILED: {exc}")
        return False
    print(f"SINGLE_CLONES: {places[0]}; mode=fetch and check")
    problems = 0
    for undeclared in sorted(found - set(declared)):
        print(f"SINGLE_CLONE_UNDECLARED: {places[0] / undeclared}")
        problems += 1
    for relative, entry in declared.items():
        repo = places[0] / relative
        print(f"SINGLE_CLONE: {repo}: owner={entry['owner']}")
        if entry["repository"] not in names:
            print(f"FOREST_REPO_FAILED: {repo}: not a repository of the roster")
            problems += 1
        elif not _run_repo(repo, source_forest / entry["repository"], check=True):
            problems += 1
    print(f"SINGLE_CLONE_PROBLEM_COUNT: {problems}")
    return problems == 0


def run_forest_status(*, home: Path | None = None) -> bool:
    """Fetch and check every forest that ``forest_roots`` finds, then the single clones.

    A discovery failure fails the run before any forest is checked.
    """
    try:
        roots = forest_roots(home or Path.home())
    except (OSError, ForestError) as exc:
        print(f"FOREST_DISCOVERY_FAILED: {exc}")
        return False
    success = True
    for root in roots:
        success = run_forest_sync(root, check=True) and success
    return run_single_clone_status() and success
