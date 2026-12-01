"""Copy the Cairo 1980 trial's reader and comparison from MAM-private into ``gh-pages/cairo1980/``.

WHY THIS EXISTS

Ben, 2026-12-01, in his commander session:

    Please start a session that will make a copy of (and only of) the HTML-relevant parts of
    the Joshua trial over in MAM-basics/gh-pages. I.e. work will continue here in
    MAM-private, i.e. we will only occasionally deply to MAM-basics.

The trial is MAM-private's ``masorah-books/books/cairo1980-trial/``, a reset of ten printed
pages of CSIC's Cairo edition, vol. I, whose own generators write its pages to ``html/``
there.  Those pages load the edition's page images and CSIC's photographs of the manuscript
from a gitignored cache, ``masorah-books/.novc/cairo1980-trial/``, which the trial's
``cairo1980-prepare`` fills.  This module copies the pages that ``_PAGES`` names, and the
images they load, into ``gh-pages/cairo1980/``, a folder named without "-trial" by Ben's
answer of 2026-12-01: "remove -trial on the long shot that maybe we'll move beyond the trial
stage and get permission to do more".  It runs by hand, when Ben chooses to deploy, so the
copy may lag the trial; AGENTS.md records that among the hand-run rule's exceptions.

WHAT IT READS

* The pages, from one commit of the MAM-private clone beside this checkout
  (``mb_cmn.paths.sibling_repo``), through ``git cat-file`` with no optional locks, so that
  only committed content is copied.  The commit must be an ancestor of the clone's
  ``origin/main``, so that only pushed work is published: fetch the clone first.
* The trial's own records of its images, from the same commit: ``transcription.json``'s
  ``provenance.source_images`` and ``manuscript-wrap.json``'s ``images``.
* The images, from the clone's cache.  Each is copied only if its byte count and SHA-256
  match its record.

WHAT IT CHANGES

The image addresses, so that each image resolves beside the pages, and the texts that
``_REWRITES`` lists, which make the pages' statements true of a public copy.  Each is
closed: the image prefix must introduce only recorded images, and a rewrite's text must
occur exactly once in each page that the rewrite names and in no other page.  Everything
else is copied byte for byte.

WHAT IT REFUSES

A relative reference that names neither a copied file nor an entry of
``_KEPT_OUTSIDE_REFERENCES``; a URL whose host ``_EXTERNAL_HOSTS`` does not list; the word
"private" or the phrase "no publication" outside a rewrite's own replacement; and each
pattern of ``_PRIVATE_DETAILS``, among them an e-mail address, a machine path and a claude.ai
link.  A refusal lists every problem found, page by page, and writes nothing.

WHAT IT WRITES

``gh-pages/cairo1980/``, whole: the pages and the images that they load, and no other
file; a file there that the copy does not write is removed.  ``check=True`` writes nothing
and fails when the directory differs from what a copy of the given commit would write.
"""

from __future__ import annotations

import hashlib
import json
import posixpath
import re
import subprocess
from pathlib import Path

from mb_cmn import paths
from mb_cmn.git_process import git_command

_TRIAL_DIR = "masorah-books/books/cairo1980-trial"
_CACHE_DIR = "masorah-books/.novc/cairo1980-trial"
_DEST_NAME = "cairo1980"

# The trial's full reader and its comparison with MAM, by Ben's answer of 2026-12-01: not
# the text-only reader, which was made for an e-mail attachment, nor the lemma check, "an
# internal tool for quality insurance", nor the review queue, which records his answers.
_PAGES = ("index.html", "comparison.html")

# How a trial page addresses its cache, from its html/ directory.  The copy puts each image
# at the same path below gh-pages/cairo1980/ that it has below the cache.
_IMAGE_PREFIX = "../../../.novc/cairo1980-trial/"
_IMAGE_REF = re.compile(
    re.escape(_IMAGE_PREFIX)
    + r"((?:source-images|manuscript-images)/[A-Za-z0-9._-]+\.(?:jpg|jpeg))"
)
# How manuscript-wrap.json names a photograph, from masorah-books/.
_MANUSCRIPT_RECORD_PREFIX = ".novc/cairo1980-trial/"

_RSQM = "\N{RIGHT SINGLE QUOTATION MARK}"
_MIDDLE_DOT = "\N{MIDDLE DOT}"

# (pages, text, replacement): each text occurs exactly once in each page named and in no
# other page.  By Ben's answer 6A of 2026-12-01, the comparison's footer carries the
# reader's credit, so the license line's rewrite applies to both pages.
_REWRITES = (
    (
        ("index.html",),
        '<meta name="description" content="Private ten-page trial transcription',
        '<meta name="description" content="Ten-page trial transcription',
    ),
    (
        ("index.html", "comparison.html"),
        f"This private trial{_RSQM}s transcription and presentation are adaptations"
        " under the same license.",
        f"This trial{_RSQM}s transcription and presentation are adaptations under the"
        " same license.",
    ),
    (
        ("comparison.html",),
        f"<footer><p>Private comparison {_MIDDLE_DOT} no publication.</p>",
        "<footer><p>Published copy of a private comparison.</p>",
    ),
)

# Relative references left pointing outside the copy, each with its reason.
_KEPT_OUTSIDE_REFERENCES = {
    "../README.md#local-source-preparation": (
        "the data-readme attribute of the missing-image notice, which a page shows only"
        " when its images fail to load; the copy's images are beside its pages"
    ),
}

# Every host that a copied page may name in a URL.
_EXTERNAL_HOSTS = frozenset({"simurg.csic.es", "creativecommons.org"})

_PRIVATE_DETAILS = (
    (
        "an e-mail address",
        re.compile(
            r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}"
        ),
    ),
    (
        "a machine path",
        re.compile(
            r"\b[A-Za-z]:[\\/]+(?:Users|GitRepos)"
            r"|/home/[a-z][a-z0-9_-]*/|/Users/[A-Za-z][A-Za-z0-9_-]*/"
        ),
    ),
    ("a clone forest's name", re.compile(r"GitRepos")),
    ("a OneDrive or AppData path", re.compile(r"OneDrive|AppData")),
    ("a claude.ai link", re.compile(r"claude\.ai", re.IGNORECASE)),
    ("a local file URL", re.compile(r"\bfile:/", re.IGNORECASE)),
    ("a local server", re.compile(r"localhost|127\.0\.0\.1", re.IGNORECASE)),
)
_PRIVATE_WORDING = re.compile(r"\bprivate\b|\bno publication\b", re.IGNORECASE)

_URL_ATTR = re.compile(
    r"""\b(?:href|src|srcset|poster|action|data-source|data-readme|data-text-only)"""
    r"""\s*=\s*(?:"([^"]*)"|'([^']*)')"""
)
_CSS_URL = re.compile(r"""url\(\s*(?:&quot;|"|')?([^"')]*?)(?:&quot;|"|')?\s*\)""")
_PATH_LITERAL = re.compile(
    r"""(["'`])((?:\.\.?/)*[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)*"""
    r"""\.(?:html?|json|md|jpe?g|png|gif|webp|svg|css|js|ttf|otf|woff2?|pdf|txt)"""
    r"""(?:[?#][^"'`\s<>]*)?)\1"""
)
_HTTP_HOST = re.compile(r"""https?://([^/\s"'<>)\\]+)""")
_SCHEME = re.compile(r"([A-Za-z][A-Za-z0-9+.-]*):")


def run(rev: str, check: bool) -> int:
    """Copy the trial's pages at ``rev`` into gh-pages, or with ``check`` compare them."""
    clone = paths.require_sibling("MAM-private", paths.sibling_repo("MAM-private"))
    commit = _pushed_commit(clone, rev)
    outputs = _build(clone, commit)
    dest = paths.gh_pages_dir() / _DEST_NAME
    if check:
        return _check(dest, outputs, commit)
    _write(dest, outputs)
    date = _git_out(clone, "log", "-1", "--format=%cI", commit).decode("ascii").strip()
    print(f"Copied from MAM-private {commit}, committed {date}.")
    return 0


def _build(clone: Path, commit: str) -> dict[str, bytes]:
    """Every file of the copy, by its path below gh-pages/cairo1980/."""
    problems: list[str] = []
    records = _image_records(clone, commit)
    pages = {
        name: _git_out(
            clone, "cat-file", "blob", f"{commit}:{_TRIAL_DIR}/html/{name}"
        ).decode("utf-8")
        for name in _PAGES
    }
    loaded: set[str] = set()
    for name, text in pages.items():
        refs = _IMAGE_REF.findall(text)
        if text.count(_IMAGE_PREFIX) != len(refs):
            problems.append(
                f"{name}: {_IMAGE_PREFIX} introduces something other than an image"
                f" {text.count(_IMAGE_PREFIX) - len(refs)} times"
            )
        for ref in sorted(set(refs) - set(records)):
            problems.append(f"{name}: loads {ref}, which the trial records nothing of")
        loaded.update(refs)
        pages[name] = text.replace(_IMAGE_PREFIX, "")
    _apply_rewrites(pages, problems)
    copied = set(_PAGES) | loaded
    for name, text in pages.items():
        _check_page(name, text, copied, problems)
    images = {}
    for ref in sorted(loaded & set(records)):
        data = _image_bytes(clone, ref, records[ref], problems)
        if data is not None:
            images[ref] = data
    if problems:
        raise SystemExit(
            f"The copy of MAM-private {commit} was refused; nothing was written:\n"
            + "\n".join(f"  {problem}" for problem in problems)
        )
    outputs = {name: text.encode("utf-8") for name, text in pages.items()}
    outputs.update(images)
    return outputs


def _apply_rewrites(pages: dict[str, str], problems: list[str]) -> None:
    """Make each rewrite of _REWRITES in the pages it names, checking every count."""
    for names, text, replacement in _REWRITES:
        for name in pages:
            count = pages[name].count(text)
            expected = 1 if name in names else 0
            if count != expected:
                problems.append(
                    f"{name}: {text!r} occurs {count} times rather than {expected}"
                )
            elif count:
                pages[name] = pages[name].replace(text, replacement)


def _check_page(name: str, text: str, copied: set[str], problems: list[str]) -> None:
    """Add a problem for each reference, host or private detail that the page may not have."""
    if ".novc" in text:
        problems.append(f"{name}: still names the trial's .novc cache")
    values = [
        m.group(1) if m.group(1) is not None else m.group(2)
        for m in _URL_ATTR.finditer(text)
    ]
    values += [m.group(1) for m in _CSS_URL.finditer(text)]
    values += [m.group(2) for m in _PATH_LITERAL.finditer(text)]
    for value in sorted(set(values)):
        problem = _reference_problem(value, copied)
        if problem:
            problems.append(f"{name}: {problem}")
    for host in sorted({m.group(1) for m in _HTTP_HOST.finditer(text)}):
        if host not in _EXTERNAL_HOSTS:
            problems.append(
                f"{name}: names the host {host}, which _EXTERNAL_HOSTS lacks"
            )
    for label, pattern in _PRIVATE_DETAILS:
        for match in pattern.finditer(text):
            start = max(0, match.start() - 60)
            problems.append(f"{name}: has {label}: {text[start : match.end() + 60]!r}")
    remainder = text
    for names, _text, replacement in _REWRITES:
        if name in names:
            remainder = remainder.replace(replacement, "")
    for match in _PRIVATE_WORDING.finditer(remainder):
        start = max(0, match.start() - 60)
        problems.append(
            f"{name}: says {match.group(0)!r}: {remainder[start : match.end() + 60]!r}"
        )


def _reference_problem(value: str, copied: set[str]) -> str | None:
    """Why a reference may not stand in the copy, or None if it may."""
    value = value.strip()
    if not value or value.startswith("#") or value.startswith("data:") or "${" in value:
        return None
    scheme = _SCHEME.match(value)
    if scheme:
        if scheme.group(1).lower() in ("http", "https"):
            return None  # _check_page checks every URL's host
        return f"has a {scheme.group(1)}: reference, {value!r}"
    if value in _KEPT_OUTSIDE_REFERENCES:
        return None
    target = posixpath.normpath(re.split(r"[?#]", value, maxsplit=1)[0])
    if target in copied:
        return None
    return f"refers to {value!r}, which names no file of the copy"


def _image_records(clone: Path, commit: str) -> dict[str, tuple[int, str]]:
    """Each recorded image's byte count and SHA-256, by its path below the cache."""
    transcription = json.loads(
        _git_out(clone, "cat-file", "blob", f"{commit}:{_TRIAL_DIR}/transcription.json")
    )
    wrap = json.loads(
        _git_out(
            clone, "cat-file", "blob", f"{commit}:{_TRIAL_DIR}/manuscript-wrap.json"
        )
    )
    entries = [
        (entry["image"], entry)
        for entry in transcription["provenance"]["source_images"]
    ]
    for entry in wrap["images"]:
        if not entry["path"].startswith(_MANUSCRIPT_RECORD_PREFIX):
            raise SystemExit(
                f"manuscript-wrap.json names an image outside the cache: {entry}"
            )
        entries.append((entry["path"][len(_MANUSCRIPT_RECORD_PREFIX) :], entry))
    records = {}
    for name, entry in entries:
        if name in records:
            raise SystemExit(f"the trial records {name} twice")
        records[name] = (entry["bytes"], entry["sha256"])
    return records


def _image_bytes(
    clone: Path, ref: str, record: tuple[int, str], problems: list[str]
) -> bytes | None:
    """The cached image's bytes if they match its record, else None and a problem."""
    path = clone / _CACHE_DIR / ref
    if not path.is_file():
        problems.append(
            f"{ref}: not in MAM-private/{_CACHE_DIR}/; run the trial's cairo1980-prepare"
            " in that clone"
        )
        return None
    data = path.read_bytes()
    size, sha256 = record
    if len(data) != size or hashlib.sha256(data).hexdigest() != sha256:
        problems.append(f"{ref}: its bytes differ from the trial's record of them")
        return None
    return data


def _pushed_commit(clone: Path, rev: str) -> str:
    """``rev``'s commit, which must be on the clone's origin/main."""
    commit = _git_out(clone, "rev-parse", "--verify", f"{rev}^{{commit}}")
    commit = commit.decode("ascii").strip()
    done = _git(clone, "merge-base", "--is-ancestor", commit, "origin/main")
    if done.returncode == 1:
        raise SystemExit(
            f"MAM-private {commit} is not on the clone's origin/main: only pushed work is"
            " copied, so push it, fetch, and copy again"
        )
    if done.returncode != 0:
        raise SystemExit(_failure("merge-base", done))
    return commit


def _check(dest: Path, outputs: dict[str, bytes], commit: str) -> int:
    """0 if dest holds exactly the outputs, else 1, saying how they differ."""
    existing = _existing_files(dest)
    missing = sorted(set(outputs) - set(existing))
    extra = sorted(set(existing) - set(outputs))
    differing = sorted(
        rel
        for rel in set(outputs) & set(existing)
        if existing[rel].read_bytes() != outputs[rel]
    )
    if not (missing or extra or differing):
        print(f"gh-pages/{_DEST_NAME}/ matches a copy of MAM-private {commit}.")
        return 0
    print(f"gh-pages/{_DEST_NAME}/ differs from a copy of MAM-private {commit}:")
    for label, rels in (("missing", missing), ("extra", extra), ("differs", differing)):
        for rel in rels:
            print(f"  {label}: {rel}")
    return 1


def _write(dest: Path, outputs: dict[str, bytes]) -> None:
    """Make dest hold exactly the outputs, and say what changed."""
    existing = _existing_files(dest)
    written = []
    for rel, data in sorted(outputs.items()):
        path = dest / rel
        if rel in existing and path.read_bytes() == data:
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        written.append(rel)
    removed = sorted(set(existing) - set(outputs))
    for rel in removed:
        (dest / rel).unlink()
    directories = sorted(
        (p for p in dest.rglob("*") if p.is_dir()),
        key=lambda p: len(p.parts),
        reverse=True,
    )
    for directory in directories:
        if not any(directory.iterdir()):
            directory.rmdir()
    print(
        f"gh-pages/{_DEST_NAME}/: {len(outputs)} files, {len(written)} written,"
        f" {len(removed)} removed."
    )
    for rel in written:
        print(f"  written: {rel}")
    for rel in removed:
        print(f"  removed: {rel}")


def _existing_files(dest: Path) -> dict[str, Path]:
    """Every file below dest, by its path relative to dest."""
    if not dest.is_dir():
        return {}
    return {p.relative_to(dest).as_posix(): p for p in dest.rglob("*") if p.is_file()}


def _git(clone: Path, *args: str) -> subprocess.CompletedProcess:
    """Run git in the clone, trusting exactly it and taking no optional lock."""
    command = git_command(clone, *args)
    command.insert(1, "--no-optional-locks")
    return subprocess.run(command, capture_output=True)


def _git_out(clone: Path, *args: str) -> bytes:
    """Git's standard output, or exit saying why git failed."""
    done = _git(clone, *args)
    if done.returncode != 0:
        raise SystemExit(_failure(args[0], done))
    return done.stdout


def _failure(what: str, done: subprocess.CompletedProcess) -> str:
    stderr = done.stderr.decode("utf-8", errors="backslashreplace").strip()
    return (
        f"git {what} failed in the MAM-private clone (exit {done.returncode}): {stderr}"
    )
