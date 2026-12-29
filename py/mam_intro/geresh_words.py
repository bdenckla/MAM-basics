"""The words of our pages that have a geresh, and the quotations whose closing mark could pass for one.

geresh.py tells a typed geresh from a closing quotation mark by rule, and MAM's Hebrew changes with
each refresh.  out/geresh-words.json lists what came of the rule on the pages, so the diff of a
refresh shows each word and each quotation that is new there, for whoever reads it to judge.  The
lists have no counts and no places, so nothing else changes them.
"""

import html
import re

from mam_intro import geresh
from mb_cmn import file_io, paths

PATH = paths.repo_root() / "out" / "geresh-words.json"
_GENERATOR = "py/main_geresh_words.py"
_ABOUT = (
    "The words with a geresh, and the quotations whose closing single quotation mark stands after a"
    " Hebrew letter, on our pages of MAM's introduction and doc-notes.  py/mam_intro/geresh.py tells"
    " the two marks apart by rule, so judge each entry that is new here.  A word that is no"
    " abbreviation, name or number, or a quotation that ends too soon, means that the rule took one"
    " mark for the other."
)
# The folders of the pages, below gh-pages/, that show each text.  The near-Aleppo edition shows the
# doc-notes that MAM-with-doc shows.
_FOLDERS = {
    "the introduction, in Hebrew and in English": ["mam-intro"],
    "the doc-notes in Hebrew": ["MAM-with-doc", "near-aleppo/edition"],
    "the doc-notes in English": ["MAM-with-engdoc"],
}
# Tags that stand within a paragraph.  Any other ends the text before it.
_INLINE_TAGS = "a|abbr|b|bdi|big|br|code|em|i|small|span|strong|sub|sup|wbr"
_OTHER_TAG_RE = re.compile(rf"<(?!/?(?:{_INLINE_TAGS})\b)[^>]*>")
_INLINE_TAG_RE = re.compile("<[^>]*>")
_HOVER_RE = re.compile(' title="([^"]*)"')
_IN_WORD = f"[{geresh.LETTER}{geresh.POINTS}״{geresh.GERESH}]"
# Square brackets belong to a word when they set off some of its letters.
_WORD_RE = re.compile(
    rf"(?:{_IN_WORD}|\[{_IN_WORD}+\](?={_IN_WORD})|(?<={_IN_WORD})\[{_IN_WORD}+\])+"
)
# A bracket may stand between a letter and its geresh, so one may here too.
_CLOSES_AFTER_LETTER_RE = re.compile(f"[{geresh.LETTER}{geresh.POINTS}][][]?.$")


def write():
    """Write the list of all the pages' words and quotations."""
    texts = [
        {"text": text, "folders": folders, **_words_and_quotations(folders)}
        for text, folders in _FOLDERS.items()
    ]
    out = {"about": _ABOUT, "texts": texts}
    file_io.json_dump_to_file_path(out, str(PATH), _GENERATOR)


def _words_and_quotations(folders):
    words, quotations = set(), set()
    for folder in folders:
        pages = sorted((paths.gh_pages_dir() / folder).glob("*.html"))
        if not pages:
            raise FileNotFoundError(f"no pages in gh-pages/{folder}")
        for page in pages:
            for text in _texts(page.read_text(encoding="utf-8")):
                words.update(x for x in _WORD_RE.findall(text) if geresh.GERESH in x)
                quotations.update(
                    # A page's line breaks are no part of its text.
                    x.replace("\n", " ")
                    for x in geresh.quotations_in(text)
                    if _CLOSES_AFTER_LETTER_RE.search(x)
                )
    return {"words": sorted(words), "quotations": sorted(quotations)}


def _texts(page):
    """The text of each paragraph, cell or the like of a page, and of each hover."""
    for piece in _OTHER_TAG_RE.split(page):
        yield html.unescape(_INLINE_TAG_RE.sub("", piece.replace("<br>", "\n")))
    for hover in _HOVER_RE.findall(page):
        yield html.unescape(hover)
