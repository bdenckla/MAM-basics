"""Mechanical MAM-mark-order lint over the pages of the MAM introduction's edition.

The Aleppo Codex's hand-edited pages on its missing sections were this lint's whole population
until 2026-12-22, when their text became sections of the edition.  The lint followed the text.  The
one page that is still hand-edited, gh-pages/aleppo/index.html, stays in it.
"""

import re
import subprocess

from mb_cmn import paths, uni_denorm

_HEBREW_RUN_RE = re.compile(r"[\u0590-\u05FF\u034F\uFB1E]+")
_HEBREW_LETTER_RE = re.compile(r"[\u05D0-\u05EA]")
_PAGES = ("gh-pages/mam-intro/*.html", "gh-pages/aleppo/*.html")
# Floors against a broken walk, not inventories.  On 2026-12-22 there were 11 pages, and about
# 139,000 runs.
_MIN_PAGES = 8
_MIN_RUNS = 100_000


def _tracked_pages() -> list[str]:
    result = subprocess.run(
        ["git", "ls-files", "-z", "--", *_PAGES],
        cwd=paths.repo_root(),
        capture_output=True,
        encoding="utf-8",
        check=True,
    )
    return [name for name in result.stdout.split("\0") if name]


def test_the_introduction_pages_use_mam_mark_order():
    pages = _tracked_pages()
    assert len(pages) >= _MIN_PAGES, f"page coverage disappeared: {pages}"

    run_count = 0
    offenders = []
    for rel in pages:
        text = (paths.repo_root() / rel).read_text(encoding="utf-8")
        for line_no, line in enumerate(text.splitlines(), 1):
            for match in _HEBREW_RUN_RE.finditer(line):
                run = match.group()
                if not _HEBREW_LETTER_RE.search(run):
                    continue
                run_count += 1
                if not uni_denorm.has_std_mark_order(run):
                    offenders.append(f"{rel}:{line_no}")

    assert run_count >= _MIN_RUNS, f"Only {run_count} Hebrew runs were checked"
    assert not offenders, f"pages contain non-MAM mark order: {offenders}"
