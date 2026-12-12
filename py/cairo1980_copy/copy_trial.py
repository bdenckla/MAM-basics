"""Copy the Cairo 1980 trial's one-page reader and comparison from MAM-private into ``gh-pages/cairo1980/``.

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
copy may lag the trial; its entry in ``NOT_IN_MEGA``, in ``py/tests/test_mega_coverage.py``,
records that exemption from AGENTS.md's hand-run rule.

Ben, 2026-12-02, 05:23 New York time, in his commander session:

    start a session that will reduce the size of the MAM-basics/gh-pages copy of the Cairo
    Joshua trial to one page instead of all ten pages.

and at 05:50 New York time, answering the decisions that the reduction raised:

    Follow all 5 of your recommendations

Among those recommendations: the copy shows one printed page, ``_PAGE``, which is page 13,
Joshua 1:1 to partway through 1:3; its comparison with MAM has only page 13's cards; and the
photograph of the manuscript from which page 13's Manuscript wrap crops is copied whole.  The
trial's generators write those one-page pages to ``html/public/``, and this module copies
them, never the ten-page pages in ``html/``.

WHAT IT READS

* The pages, from ``html/public/`` at one commit of the MAM-private clone beside this
  checkout (``mb_cmn.paths.sibling_repo``), through ``git cat-file`` with no optional locks,
  so that only committed content is copied.  The commit must be an ancestor of the clone's
  ``origin/main``, so that only pushed work is published: fetch the clone first.
* The trial's own records, from the same commit: ``transcription.json``, for its records of
  the edition's images, ``provenance.source_images``, and for the Hebrew of every printed
  page; and ``manuscript-wrap.json``, for its records of the photographs, ``images``, and for
  its ``rows``, whose crops name the photographs and whose fragments have the Hebrew of the
  pages' text lines.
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
link.

And anything of a printed page other than page 13, by a closed check that skips the base64
data of the Hebrew font, which each page must embed exactly once: edition-page articles other
than exactly page 13's in the reader, or any in the comparison; a page anchor, such as
``p14-t1``, that names another printed page, save each of ``_KEPT_ANCHORS``, which must
stand exactly as kept; loaded images other than exactly page 13's edition image and the
photographs that the wrap's rows for page 13 crop; and a Hebrew token that the trial's
records have on another page and nowhere on page 13.  A page's Hebrew in the records is that
of its lines in ``transcription.json``, text lines and their fillers, Apparatus I and II lines
and footnote lines, and of its observations there, which name some of its words without
points; and that of the wrap's fragments of its text lines, which part some of its words at
the manuscript's line breaks.  Each of those tokens counts both as it stands and without the
punctuation around it that is not Hebrew, such as a bracket or a comma, which the pages set
apart in markup.  A copied page's tokens are those of its text and
attribute values, split both with the tags removed and at every tag, leaving out only the
expansions of abbreviations, which the reader adds rather than transcribes from a printed
page.

A refusal lists every problem found, page by page, and writes nothing.

WHAT IT WRITES

``gh-pages/cairo1980/``, whole: the pages and the images that they load, and no other
file; a file there that the copy does not write is removed.  ``check=True`` writes nothing
and fails when the directory differs from what a copy of the given commit would write.
"""

from __future__ import annotations

import hashlib
import html.parser
import json
import posixpath
import re
import subprocess
import unicodedata
from pathlib import Path

from mb_cmn import paths
from mb_cmn.git_process import git_command
from mb_cmn.hebrew_letters import ALEF, TAV

_TRIAL_DIR = "masorah-books/books/cairo1980-trial"
_CACHE_DIR = "masorah-books/.novc/cairo1980-trial"
_DEST_NAME = "cairo1980"

# The one printed page that the copy shows, by Ben's answer of 2026-12-02.
_PAGE = 13

# The trial's reader and its comparison with MAM, by Ben's answer of 2026-12-01: not the
# text-only reader, which was made for an e-mail attachment, nor the lemma check, "an
# internal tool for quality insurance", nor the review queue, which records his answers.
# Since his request of 2026-12-02, they are the one-page versions in html/public/.
_PAGES_DIR = f"{_TRIAL_DIR}/html/public"
_READER = "index.html"
_PAGES = (_READER, "comparison.html")

# How a trial page addresses its cache, from html/public/.  The copy puts each image at the
# same path below gh-pages/cairo1980/ that it has below the cache.
_IMAGE_PREFIX = "../../../../.novc/cairo1980-trial/"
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
        '<meta name="description" content="Private one-page trial transcription',
        '<meta name="description" content="One-page trial transcription',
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
    "../../README.md#local-source-preparation": (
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

# The Hebrew font that each trial page embeds as base64 data.  The check for other printed
# pages skips it, since its data is no text of the page, and requires it exactly once.
_FONT_DATA = re.compile(r"data:font/ttf;base64,[A-Za-z0-9+/]*={0,2}")
# A page anchor, such as p13-t1 or p14-call-e, names a printed page.  The hyphen before
# their p keeps out ms-p5-right-1 and csic-manuscript-p006, which name PDF pages of CSIC's
# photographs of the manuscript.
_PAGE_ANCHOR = re.compile(r"(?<![\w-])p(\d+)(?!\w)")
# Page anchors that may stand although they name another printed page: (page, the text
# around the anchor, the anchor, why it may stand).  The text must occur exactly once in
# the page, inside a script, and the anchor nowhere else in the page, so that a changed
# text makes the exception fail rather than linger.
_KEPT_ANCHORS = (
    (
        _READER,
        "// An atom anchor, such as p18-t1-c66, names a printed line",
        "p18-t1-c66",
        "an example in a comment of the reader's script, from the trial's reader.js, on"
        " what an atom anchor names: a code comment, not a link or data",
    ),
)
_SCRIPT = re.compile(r"<script\b[^>]*>(.*?)</script>", re.DOTALL | re.IGNORECASE)
# How manuscript-wrap.json names the text line of a printed page that a fragment is of.
_FRAGMENT_ID = re.compile(r"p(\d+)-t\d+")
_HEBREW_LETTER = re.compile(f"[{ALEF}-{TAV}]")
# HTML's void elements, which have no end tag.
_VOID_ELEMENTS = frozenset(
    "area base br col embed hr img input link meta source track wbr".split()
)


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
    transcription = _trial_json(clone, commit, "transcription.json")
    wrap = _trial_json(clone, commit, "manuscript-wrap.json")
    records = _image_records(transcription, wrap)
    pages = {
        name: _git_out(
            clone, "cat-file", "blob", f"{commit}:{_PAGES_DIR}/{name}"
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
    problems += _other_page_problems(pages, loaded, transcription, wrap)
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


def _other_page_problems(
    pages: dict[str, str], loaded: set[str], transcription: dict, wrap: dict
) -> list[str]:
    """A problem for each thing of a printed page other than _PAGE that the copy would hold.

    ``pages`` are the copy's pages and ``loaded`` the images they load, by path below the
    cache; ``transcription`` and ``wrap`` are the trial's records at the same commit.
    """
    problems: list[str] = []
    foreign = _foreign_tokens(transcription, wrap, problems)
    for name, text in pages.items():
        fonts = len(_FONT_DATA.findall(text))
        if fonts != 1:
            problems.append(f"{name}: embeds {fonts} base64 fonts rather than 1")
        text = _FONT_DATA.sub("", text)
        parsed = _PageText()
        parsed.feed(text)
        parsed.close()
        articles = [f"p{_PAGE}"] if name == _READER else []
        if parsed.edition_pages != articles:
            problems.append(
                f"{name}: its edition-page articles are {parsed.edition_pages}, not"
                f" exactly {articles}"
            )
        problems += _anchor_problems(name, text)
        # Split both with the tags removed and at every tag: removing them joins a word that
        # markup splits, and splitting at them parts a filler from the atom after it.
        tokens = set("".join(parsed.text).split())
        tokens.update(token for node in parsed.text for token in node.split())
        tokens.update(token for value in parsed.values for token in value.split())
        found = sorted(tokens & foreign.keys(), key=lambda t: (foreign[t], t))
        if found:
            examples = ", ".join(
                f"{token!r} (page{'s' * (len(foreign[token]) > 1)}"
                f" {', '.join(map(str, foreign[token]))})"
                for token in found[:5]
            )
            problems.append(
                f"{name}: has {len(found)} Hebrew tokens that the trial's records have on"
                f" other pages and not on page {_PAGE}, among them {examples}"
            )
    expected = {f"source-images/page-{_PAGE:03d}.jpg"} | _page_photographs(wrap)
    for ref in sorted(loaded - expected):
        problems.append(
            f"the pages load {ref}, which is not one of page {_PAGE}'s images"
        )
    for ref in sorted(expected - loaded):
        problems.append(f"the pages do not load {ref}, one of page {_PAGE}'s images")
    return problems


def _foreign_tokens(
    transcription: dict, wrap: dict, problems: list[str]
) -> dict[str, tuple]:
    """Each Hebrew token that the trial's records have on a printed page other than _PAGE
    and nowhere on _PAGE, with the pages that have it.

    A page's Hebrew is that of its lines in transcription.json, its text lines and their
    fillers, its Apparatus I and II lines and its footnote lines; that of its observations
    there, which the comparison shows as the page's source qualifications and which name
    some of its words without points; and that of the wrap's fragments of its text lines,
    which part some of its words at the manuscript's line breaks, as the reader's
    Manuscript wrap shows them.
    """
    by_page: dict[int, set[str]] = {}
    for page in transcription["pages"]:
        number = page["printed_page"]
        if number in by_page:
            problems.append(f"transcription.json has printed page {number} twice")
        lines = [line[key] for line in page["text_lines"] for key in ("text", "filler")]
        lines += page["apparatus1_lines"] + page["apparatus2_lines"]
        lines += page["footnote_lines"] + page["observations"]
        by_page.setdefault(number, set()).update(_hebrew_tokens(lines))
    if _PAGE not in by_page:
        problems.append(f"transcription.json has no printed page {_PAGE}")
    for row in wrap["rows"]:
        for fragment in row["fragments"]:
            number = _fragment_page(fragment)
            if number is None:
                problems.append(
                    f"manuscript-wrap.json has a fragment {fragment['id']!r}, an id"
                    " that names no text line of a printed page"
                )
            elif number not in by_page:
                problems.append(
                    f"manuscript-wrap.json has a fragment of page {number}, which"
                    " transcription.json lacks"
                )
            else:
                by_page[number].update(_hebrew_tokens([fragment["source"]]))
    own = by_page.get(_PAGE, set())
    foreign: dict[str, list[int]] = {}
    for number, tokens in sorted(by_page.items()):
        if number != _PAGE:
            for token in tokens - own:
                foreign.setdefault(token, []).append(number)
    return {token: tuple(numbers) for token, numbers in foreign.items()}


def _hebrew_tokens(lines: list[str]) -> set[str]:
    """The whitespace-separated runs of the lines that have a Hebrew letter, each both as
    it stands and without the punctuation around it that is not Hebrew, such as brackets,
    parentheses and commas, which the pages set apart in markup."""
    tokens = set()
    for line in lines:
        for token in line.split():
            if _HEBREW_LETTER.search(token):
                start, end = 0, len(token)
                while start < end and _non_hebrew_punctuation(token[start]):
                    start += 1
                while end > start and _non_hebrew_punctuation(token[end - 1]):
                    end -= 1
                tokens.update((token, token[start:end]))
    return tokens


def _non_hebrew_punctuation(char: str) -> bool:
    """Whether a character is punctuation and not Hebrew, as a maqaf or sof pasuq is."""
    return unicodedata.category(char).startswith("P") and not unicodedata.name(
        char, ""
    ).startswith("HEBREW")


def _fragment_page(fragment: dict) -> int | None:
    """The printed page of a fragment of the wrap, by its id, such as p13-t1, or None."""
    match = _FRAGMENT_ID.fullmatch(fragment["id"])
    return int(match.group(1)) if match else None


def _anchor_problems(name: str, text: str) -> list[str]:
    """A problem for each printed page other than _PAGE that the page's anchors name, save
    the anchors of _KEPT_ANCHORS, and for each of those that does not stand as kept."""
    problems = []
    scripts = [match.span(1) for match in _SCRIPT.finditer(text)]
    kept = set()
    for page, around, anchor, _reason in _KEPT_ANCHORS:
        if page != name:
            continue
        places = [match.start() for match in re.finditer(re.escape(around), text)]
        in_script = [
            place
            for place in places
            if any(
                start <= place and place + len(around) <= end for start, end in scripts
            )
        ]
        if len(places) == len(in_script) == text.count(anchor) == 1:
            kept.add(in_script[0] + around.index(anchor))
        else:
            problems.append(
                f"{name}: the kept anchor {anchor!r} must occur once, in a script's"
                f" {around!r}; that text occurs {len(places)} times, {len(in_script)} in a"
                f" script, and the anchor {text.count(anchor)} times"
            )
    others: dict[str, list[re.Match[str]]] = {}
    for match in _PAGE_ANCHOR.finditer(text):
        if match.group(1) != str(_PAGE) and match.start() not in kept:
            others.setdefault(match.group(1), []).append(match)
    for number, matches in sorted(others.items(), key=lambda item: int(item[0])):
        first = matches[0]
        context = text[max(0, first.start() - 40) : first.end() + 20]
        problems.append(
            f"{name}: {len(matches)} page anchors name page {number}, the first in"
            f" {context!r}"
        )
    return problems


def _page_photographs(wrap: dict) -> set[str]:
    """The photographs that the wrap's rows for _PAGE crop, by path below the cache."""
    pdf_pages = {
        crop["pdf_page"]
        for row in wrap["rows"]
        if any(_fragment_page(fragment) == _PAGE for fragment in row["fragments"])
        for crop in row["manuscript_crops"]
    }
    return {
        image["path"][len(_MANUSCRIPT_RECORD_PREFIX) :]
        for image in wrap["images"]
        if image["pdf_page"] in pdf_pages
    }


class _PageText(html.parser.HTMLParser):
    """A page's text, node by node, and its attribute values, with character references
    unescaped; and the ids of its edition-page articles.

    It leaves out only the expansions of abbreviations: the text of an element of class
    ``expanded`` whose parent is of class ``abbreviation``, and such a parent's ``title``
    beginning "Expansion: ".  The reader adds each expansion, from CSIC's Prefacio glossary, ordinary
    usage or a count, rather than transcribing it from a printed page, and an expansion's
    Hebrew, such as the second word of a two-word expansion, can be a word that another
    page has.
    """

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.text: list[str] = []
        self.values: list[str] = []
        self.edition_pages: list[str | None] = []
        self._open: list[tuple[str, bool]] = []  # (tag, whether an abbreviation)
        self._expansion_depth: int | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        named = dict(attrs)
        classes = (named.get("class") or "").split()
        abbreviation = "abbreviation" in classes
        for name, value in attrs:
            if value and not (
                abbreviation and name == "title" and value.startswith("Expansion: ")
            ):
                self.values.append(value)
        if tag == "article" and "edition-page" in classes:
            self.edition_pages.append(named.get("id"))
        if tag in _VOID_ELEMENTS:
            return
        parent_abbreviation = bool(self._open) and self._open[-1][1]
        if self._expansion_depth is None and parent_abbreviation:
            if "expanded" in classes:
                self._expansion_depth = len(self._open)
        self._open.append((tag, abbreviation))

    def handle_endtag(self, tag: str) -> None:
        if tag in _VOID_ELEMENTS or tag not in (open_tag for open_tag, _ in self._open):
            return
        while self._open.pop()[0] != tag:
            pass
        if (
            self._expansion_depth is not None
            and len(self._open) <= self._expansion_depth
        ):
            self._expansion_depth = None

    def handle_data(self, data: str) -> None:
        if self._expansion_depth is None:
            self.text.append(data)

    def handle_comment(self, data: str) -> None:
        if self._expansion_depth is None:
            self.text.append(data)


def _trial_json(clone: Path, commit: str, name: str) -> dict:
    """One of the trial's JSON records, at the commit."""
    return json.loads(
        _git_out(clone, "cat-file", "blob", f"{commit}:{_TRIAL_DIR}/{name}")
    )


def _image_records(transcription: dict, wrap: dict) -> dict[str, tuple[int, str]]:
    """Each recorded image's byte count and SHA-256, by its path below the cache."""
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
