"""Hold the Yeivin adaptation's text to the character sets declared for its regions.

Ben's rule "A transcription declares its character set", a section of his common instruction
body (its canonical copy is `dot-Codex/user-wide-AGENTS.md`), asks each transcription of page
images to declare, for each region of its pages, the fixed set of characters that the region
may hold, and asks a check to fail on any character outside it. `Yeivin-ITM/character-sets.json`
declares the adaptation's two regions; `mb_cmn.character_sets` reads it.

The regions are the distinctions the renderer already makes. The TOC sections' structure is
walked by `my_yeivin_amisc_traverse.traverse_tocsec`, the traversal the renderer uses. ITM's
headings and the text of its numbered sections are "text", except that a string inside a
`bdi` whose lang is hbo, the element `helpers.hbo` makes and the stylesheet sets in Taamey D,
is a Hebrew form, as is the unhighlighted copy of a form that the list of biblical references
shows. The fake "footnote" element, which `renderer._deal_with_ftnts` turns into Ben's
footnotes, and the five huge-footnote pages are Ben's own notes and analyses, which no page of
ITM supplies, so they are in no region; so are attribute values other than that copy:
settings, identifiers, links and the adapter's tooltips. A key, element, lang or attribute
that the tables below do not name raises, so new content cannot escape the check unnoticed.
"""

from mb_cmn import character_sets
import py_html.legacy_html as aht_html
from yeivin_itm import paths, renderer
import yeivin_itm.content.my_yeivin_amisc_traverse as tra

TEXT = "text"
HEBREW_FORMS = "hebrew-forms"

# Every key of a TOC section's dict. traverse_tocsec walks its heading and its numbered and
# titled sections. The renderer reads its part name and its title, both ITM's text, for the
# landing page and the page's title; whether the landing page lists it is a setting.
_TOCSEC_KEYS = {
    "tocsec-heading",
    "tocsec-numsecs-before-titsecs",
    "tocsec-numsecs-after-titsecs",
    "tocsec-titsecs",
    "tocsec-part",
    "tocsec-title",
    "tocsec-include-in-top-page",
}
_TOCSEC_TEXT_KEYS = ("tocsec-part", "tocsec-title")
_TITSEC_KEYS = {"titsec-heading", "titsec-numsecs"}
_HUGE_FOOTNOTE_KEYS = {
    "huge-ftnt-rec-path-rel-web-publish-topdir",
    "huge-ftnt-rec-title",
    "huge-ftnt-rec-h1-contents",
    "huge-ftnt-rec-main",
}
# How each element's contents are walked: in the enclosing region ("inherit"), by the
# element's lang ("lang"), or in no region (None). An element listed as "empty" has none.
_ELEMENTS = {
    "a": "inherit",
    "abbr": "inherit",
    "blockquote": "inherit",
    "caption": "inherit",
    "em": "inherit",
    "li": "inherit",
    "ol": "inherit",
    "p": "inherit",
    "span": "inherit",
    "table": "inherit",
    "td": "inherit",
    "th": "inherit",
    "tr": "inherit",
    "ul": "inherit",
    "bdi": "lang",
    "br": "empty",
    "hr": "empty",
    "footnote": None,
}
_LANGS = {"hbo": HEBREW_FORMS}
# The region of each attribute's value, or None.
_ATTRIBUTES = {
    "data-contents-for-list-of-bibrefs": HEBREW_FORMS,
    "align": None,
    "class": None,
    "data-bk-ch-vr": None,
    "data-bk-ch-vr-2": None,
    "data-bk-ch-vr-is-aeloc": None,
    "data-num-of-sec": None,
    "dir": None,
    "href": None,
    "lang": None,
    "start": None,
    "style": None,
    "title": None,
    "type": None,
}


def region_strings():
    """Each string of the adaptation in a region, as (region, place, string).

    A place is a section number, such as "§404", or a TOC section's id with what it names.
    Raises KeyError on a key, element, lang or attribute that the tables do not name.
    """
    found = []
    for tsid, tocsec in renderer.tocsecs().items():
        _expect_keys(tocsec, _TOCSEC_KEYS, tsid)
        for titsec in tocsec["tocsec-titsecs"]:
            _expect_keys(titsec, _TITSEC_KEYS, f"{tsid} titled section")
        for key in _TOCSEC_TEXT_KEYS:
            _walk(tocsec[key], TEXT, f"{tsid} {key}", found)
        found.extend(tra.traverse_tocsec(_handlers(tsid), tocsec))
    for record in renderer.huge_footnote_records():
        _expect_keys(record, _HUGE_FOOTNOTE_KEYS, "huge-footnote record")
    return found


def _handlers(tsid):
    """traverse_tocsec's handlers, as the renderer's _HANDLERS_FOR_MAKE_HTML names them."""
    return {
        "trav-handler-for-tocsec-heading": lambda heading: _walked(
            heading, f"{tsid} heading"
        ),
        "trav-handler-for-titsec-heading": lambda heading: _walked(
            heading, f"{tsid} titled-section heading"
        ),
        "trav-handler-for-numsec-item": lambda item: _walked(item[1], f"§{item[0]}"),
    }


def check(sets_path=None):
    """Raise on any character of a region outside the set its declaration gives it."""
    sets_path = sets_path or paths.character_sets_path()
    sets = character_sets.load(sets_path)
    found = region_strings()
    used = {region for region, _, _ in found}
    if used != set(sets):
        raise ValueError(f"Yeivin regions used {sorted(used)}, declared {sorted(sets)}")
    failures = []
    for region, place, text in found:
        for ch, count in sorted(character_sets.outside(text, sets[region]).items()):
            failures.append(
                f"{place}, {region}: {character_sets.describe(ch)} x{count}"
            )
    if failures:
        raise ValueError(
            f"Characters outside their region's set in {sets_path}:\n"
            + "\n".join(failures)
        )


def _walked(contents, place):
    found = []
    _walk(contents, TEXT, place, found)
    return found


def _walk(obj, region, place, found):
    if isinstance(obj, str):
        if region is not None:
            found.append((region, place, obj))
        return
    if isinstance(obj, (list, tuple)):
        for item in obj:
            _walk(item, region, place, found)
        return
    if not aht_html.is_htel(obj):
        raise TypeError(f"{place}: unknown Yeivin content shape {type(obj).__name__}")
    tag = aht_html.htel_deref_tag(obj)
    if tag not in _ELEMENTS:
        raise KeyError(f"{place}: element <{tag}> has no character region")
    attr = obj.get("attr") or {}
    how = _ELEMENTS[tag]
    inner = None if how is None else region
    if how == "lang" and "lang" in attr:
        if attr["lang"] not in _LANGS:
            raise KeyError(f"{place}: lang {attr['lang']!r} has no character region")
        if region is not None:
            inner = _LANGS[attr["lang"]]
    if how == "empty" and obj.get("contents"):
        raise ValueError(f"{place}: <{tag}> has contents")
    for name, value in attr.items():
        if name not in _ATTRIBUTES:
            raise KeyError(f"{place}: attribute {name!r} has no character region")
        if inner is not None and _ATTRIBUTES[name] is not None:
            found.append((_ATTRIBUTES[name], place, value))
    if "contents" in obj:
        _walk(obj["contents"], inner, place, found)


def _expect_keys(obj, keys, where):
    unknown = set(obj) - keys
    if unknown:
        raise KeyError(f"{where}: keys {sorted(unknown)} have no character region")
