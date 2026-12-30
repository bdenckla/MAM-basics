"""Mechanical lint for the published stylesheet and font dependency graph."""

from html.parser import HTMLParser
import re
from urllib.parse import unquote, urlsplit

from mb_cmn import paths
from py_html import taamey_d_assets
from taamey_d.doc import webfont

_PROSE_SHEETS = (
    "style.css",
    "MAM-parsed/style.css",
    "MAM-for-Sefaria/styles.css",
    "MAM-with-doc/misc/style.css",
    "MAM-with-doc/misc/aliyot-styles.css",
    "book-of-job/style.css",
    "intro-doc-evidence/style.css",
    "israel-bible-review/style.css",
    "mam-intro/style.css",
    "near-aleppo/style.css",
    "phonetic-mam/style.css",
    "yeivin-itm/style.css",
    "wlc/style.css",
    "uxlc/style.css",
    "MAM-simple/versification-and-cantillation.css",
)
_REPORT_SHEETS = (
    "holman/table_data_findings.css",
    "holman/uxlc_corrections.css",
    "MAM-with-doc/change-log/style.css",
)
_CSS_URL = re.compile(r"""url\(\s*(?:"([^"]*)"|'([^']*)'|([^\s)'";]+))\s*\)""")


class _Stylesheets(HTMLParser):
    """A page's linked stylesheets, in order, and the text of its style elements."""

    def __init__(self):
        super().__init__()
        self.hrefs = []
        self.inline = []
        self._in_style = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "link" and "stylesheet" in attrs.get("rel", "").lower().split():
            self.hrefs.append(attrs["href"])
        elif tag == "style":
            self._in_style = True
            self.inline.append("")

    def handle_endtag(self, tag):
        if tag == "style":
            self._in_style = False

    def handle_data(self, data):
        if self._in_style:
            self.inline[-1] += data


def _local_target(source, reference, root):
    url = urlsplit(reference)
    if url.scheme or url.netloc:
        return None
    assert url.path, f"Empty asset path in {source}: {reference!r}"
    target = (source.parent / unquote(url.path)).resolve()
    assert target.is_relative_to(root), f"Asset leaves the publish tree: {target}"
    assert target.is_file(), f"Missing asset from {source}: {reference}"
    return target


def _css_references(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    for match in _CSS_URL.finditer(css):
        yield next(value for value in match.groups() if value is not None)


def _check_css_asset(source, reference, root, font):
    """Require the shared font, except for the docs stylesheet's explicit pin."""
    target = _local_target(source, reference, root)
    if target is not None and target.suffix == ".woff2":
        expected = (
            root / webfont.FONT
            if source == root / "taamey-d/Taamey-doc-styles.css"
            else font
        )
        assert (
            target == expected
        ), f"{source} loads a font other than {expected}: {reference}"


def test_published_stylesheet_and_font_dependencies():
    root = paths.gh_pages_dir().resolve()
    font = taamey_d_assets.font_path().resolve()
    pages = sorted(root.rglob("*.html"))
    assert pages, "The published HTML tree is missing or empty"
    common = root / "document.css"
    assert common.is_file()
    report_base = root / "report.css"
    assert report_base.is_file()
    families = (
        (common, {root / name for name in _PROSE_SHEETS}),
        (report_base, {root / name for name in _REPORT_SHEETS}),
    )
    sheets = set()
    for page in pages:
        parser = _Stylesheets()
        parser.feed(page.read_text(encoding="utf-8"))
        targets = [
            target
            for href in parser.hrefs
            if (target := _local_target(page, href, root)) is not None
        ]
        sheets.update(targets)
        for base, family_sheets in families:
            if extensions := family_sheets.intersection(targets):
                assert base in targets, f"Missing shared base {base.name}: {page}"
                assert all(
                    targets.index(base) < targets.index(extension)
                    for extension in extensions
                ), f"Family styles load before the shared base: {page}"
        for css in parser.inline:
            for reference in _css_references(css):
                _check_css_asset(page, reference, root, font)
    assert sheets, "Published HTML declares no local stylesheets"
    for sheet in sheets:
        for reference in _css_references(sheet.read_text(encoding="utf-8")):
            _check_css_asset(sheet, reference, root, font)


def test_published_tree_holds_only_declared_font_files():
    """Allow the shared font and the current and retained documentation webfonts."""
    root = paths.gh_pages_dir().resolve()
    assert sorted(root.rglob("*.woff2")) == sorted(
        [
            taamey_d_assets.font_path().resolve(),
            webfont.font_path().resolve(),
            root / "taamey-d/webfont/1.23/Taamey_D.woff2",
        ]
    )


def test_docs_font_exception_is_confined_to_its_stylesheet(tmp_path):
    """A second font elsewhere, or the old shared font in docs, still fails."""
    shared = tmp_path / taamey_d_assets.FONT
    docs = tmp_path / webfont.FONT
    for target in (shared, docs):
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(b"synthetic font")
    stylesheet = tmp_path / "taamey-d/Taamey-doc-styles.css"
    _check_css_asset(
        stylesheet, f"webfont/{webfont.VERSION}/Taamey_D.woff2", tmp_path, shared
    )
    import pytest

    with pytest.raises(AssertionError, match="loads a font other than"):
        _check_css_asset(stylesheet, "../woff2/Taamey_D.woff2", tmp_path, shared)
    with pytest.raises(AssertionError, match="loads a font other than"):
        _check_css_asset(tmp_path / "another.css", webfont.FONT, tmp_path, shared)
    _check_css_asset(tmp_path / "another.css", taamey_d_assets.FONT, tmp_path, shared)
