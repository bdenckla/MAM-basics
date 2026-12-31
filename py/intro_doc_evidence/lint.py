"""Check the pages of gh-pages/intro-doc-evidence/ as they were written."""

import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

from intro_doc_evidence.html_parts import HEBREW, POINTED
from mb_cmn.uni_denorm import has_std_mark_order

_VOID = {"br", "meta", "link", "img", "hr", "input"}
_BLOCKS = {
    "p",
    "li",
    "figcaption",
    "caption",
    "summary",
}  # none of them opens with Hebrew
# words of Hebrew prose that have one point, in the Introduction and in a book; they keep the font of the prose
_IN_PROSE = {"בהעלֹתך", "עֹבדיה", "קדֹשים", "שׂמאלית"}
# a Latin abbreviation such as p.m., unless a word follows it.  Where text runs from right to left its last period
# goes to its left, as Ben saw on 2026-12-30: "it reads .p.m (dot-p-dot-m) not p.m."
_ABBREVIATION = re.compile(r"\b(?:[A-Za-z]\.){2,}(?!\s*\w)")


class _Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []  # (tag, attributes, the pieces of its text)
        self.errors, self.ids, self.hrefs, self.sheets, self.images = [], [], [], [], []

    def handle_starttag(self, tag, attrs):
        found = dict(attrs)
        for key, value in attrs:
            if (
                value
                and HEBREW.search(value)
                and not (key == "title" and found.get("class") == "explained")
            ):
                self.errors.append(
                    f"Hebrew in the attribute {key} of <{tag}>: {ascii(value)}"
                )
        if "id" in found:
            self.ids.append(found["id"])
        if tag == "a":
            self.hrefs.append(found["href"])
        if tag == "link":
            self.sheets.append(found["href"])
        if tag == "img":
            self.images.append(found["src"])
            if not found.get("alt"):
                self.errors.append(f"an image without a text: {found['src']}")
        if tag not in _VOID:
            self.stack.append((tag, found, []))

    def handle_endtag(self, tag):
        if tag in _VOID:
            return
        opened, found, pieces = self.stack.pop()
        text = "".join(pieces)
        if opened != tag:
            self.errors.append(f"</{tag}> closes <{opened}>")
        if found.get("lang") == "hbo" and not has_std_mark_order(text):
            self.errors.append(f"marks out of MAM's order: {ascii(text)}")
        if (
            tag in _BLOCKS
            and (first := re.search(r"[^\W\d_]", text))
            and HEBREW.match(first[0])
        ):
            self.errors.append(f"<{tag}> opens with Hebrew: {ascii(text[:40])}")
        if (
            tag in ("td", "th")
            and HEBREW.search(text)
            and not re.search("[A-Za-z]", text)
            and found.get("dir") != "rtl"
        ):
            self.errors.append(
                f"a Hebrew cell that does not run from right to left: {ascii(text[:40])}"
            )
        if self.stack:
            self.stack[-1][2].append(text)

    def handle_data(self, data):
        if not self.stack:
            return
        self.stack[-1][2].append(data)
        in_hbo = any(found.get("lang") == "hbo" for _, found, _ in self.stack)
        isolated = in_hbo or any(
            tag == "bdi" or found.get("dir") == "rtl" for tag, found, _ in self.stack
        )
        if HEBREW.search(data) and not isolated:
            self.errors.append(f"Hebrew that is not isolated: {ascii(data[:60])}")
        nearest = next(
            (
                found.get("dir", "auto")
                for tag, found, _ in reversed(self.stack)
                if tag == "bdi" or "dir" in found
            ),
            "ltr",
        )
        if nearest == "rtl" and _ABBREVIATION.search(data):
            self.errors.append(
                f"an abbreviation whose last period goes astray: {ascii(data[:60])}"
            )
        pointed = {
            word
            for word in re.split(
                "[^\N{HEBREW POINT SHEVA}-\N{HEBREW PUNCTUATION GERSHAYIM}]+", data
            )
            if POINTED.search(word)
        }
        if pointed - _IN_PROSE and not in_hbo:
            self.errors.append(f"pointed Hebrew without its font: {ascii(data[:60])}")


def _read(path):
    page = _Page()
    page.feed(path.read_text(encoding="utf-8"))
    page.close()
    return page


def check(folder, sheets):
    """Raise if a page in the folder has an error, a link to nothing, or an image that no page shows."""
    pages = {path.name: _read(path) for path in sorted(Path(folder).glob("*.html"))}
    others = {}
    errors = []
    shown = set()
    for name, page in pages.items():
        errors += [f"{name}: {error}" for error in page.errors]
        errors += [
            f"{name}: the id {i} twice"
            for i in sorted({i for i in page.ids if page.ids.count(i) > 1})
        ]
        if page.stack:
            errors.append(f"{name}: not closed: {[tag for tag, _, _ in page.stack]}")
        if page.sheets != list(sheets):
            errors.append(f"{name}: its stylesheets are {page.sheets}")
        for href in (*page.sheets, *page.images, *page.hrefs):
            address = urlsplit(href)
            if address.scheme:
                continue
            target = (
                (Path(folder) / unquote(address.path)).resolve()
                if address.path
                else Path(folder) / name
            )
            if not target.is_file():
                errors.append(f"{name}: a link to no file: {href}")
            elif address.fragment:
                if target not in others:
                    others[target] = set(_ids(target))
                # what follows :~: are words for the browser to go to
                if unquote(address.fragment).split(":~:")[0] not in others[target]:
                    errors.append(f"{name}: a link to no place: {href}")
        shown |= {Path(src).name for src in page.images}
    there = {path.name for path in (Path(folder) / "img").iterdir()}
    errors += [f"an image that no page shows: {name}" for name in sorted(there - shown)]
    if errors:
        raise ValueError(f"{len(errors)} errors:\n" + "\n".join(errors))
    return len(pages), len(shown), sum(len(page.hrefs) for page in pages.values())


def _ids(path):
    return re.findall(r'\sid="([^"]+)"', path.read_text(encoding="utf-8"))
