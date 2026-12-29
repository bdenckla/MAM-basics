"""The marks that our pages show for the shorthands in MAM's introduction and documentation notes.

MAM's Hebrew, and our English after it, type some marks as other characters, which are easier to type.
Our pages show the marks themselves, by Ben's decisions in doc/english-translation-decisions.md, and a
module for each mark tells by rule where it stands: gershayim.py, geresh.py and guillemets.py.  The
texts themselves, and our data, keep what is typed.

The gershayim come first and by themselves, since each string of a page is judged alone there.  This
module sees to the other two marks, for which a whole paragraph is judged as one.
"""

from mam_intro import geresh, guillemets

# What stands for an element that has no text to judge.
_NO_TEXT = "\n"


def true_in(text):
    """text with a true geresh and with guillemets, each where what is typed stands for it."""
    return guillemets.true_in(geresh.true_in(text))


def in_parts(parts):
    """parts, strings and mb_html's elements, with the same marks, in the text and in the elements'
    hovers.

    Bold, a link or a color can stand between the two marks of a quotation, or between a geresh and
    its letter.  So parts must be the whole text of a paragraph, a footnote or a doc-part, and it is
    judged as one.  Each mark takes the place of one character, so every element keeps its share.
    """
    text = _text(parts)
    shown = true_in(text)
    assert len(shown) == len(text)
    shown, rest = _put_back(parts, shown)
    assert not rest
    return shown


def _text(node):
    if isinstance(node, str):
        return node
    if isinstance(node, (list, tuple)):
        return "".join(map(_text, node))
    return _text(node["contents"]) if _has_text(node) else _NO_TEXT


def _has_text(element):
    """Whether an element has text to judge.  A line break has none, and what shows wikitext as it
    is typed (inline.py) keeps every mark."""
    is_literal = element.get("attr", {}).get("class") == "literal"
    return bool(element.get("contents")) and not is_literal


def _put_back(node, text):
    """The node with its share of the text, which begins it, and the rest of the text."""
    if isinstance(node, str):
        return text[: len(node)], text[len(node) :]
    if isinstance(node, (list, tuple)):
        shown = []
        for child in node:
            child, text = _put_back(child, text)
            shown.append(child)
        return type(node)(shown), text
    shown = dict(node)
    if _has_text(node):
        shown["contents"], text = _put_back(node["contents"], text)
    else:
        text = text.removeprefix(_NO_TEXT)
    if "title" in node.get("attr", {}):
        shown["attr"] = {**node["attr"], "title": true_in(node["attr"]["title"])}
    return shown, text
