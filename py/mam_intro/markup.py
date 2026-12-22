"""Read a chapter of MAM's introduction, in Hebrew or in English, as sections of units.

Both languages are wikitext with the same constructs under their own names, so one reader
serves both, and a side, "he" or "en", chooses the names.  in/mam-intro-edition/README.md
lists the constructs for whoever writes the English.

A SECTION is a heading's own text: the lines after the heading up to the next heading of any
level.  A UNIT is what one row of a page shows: a paragraph, a quotation, a numbered or
bulleted item with its subitems, a table, or the mark of a section under construction.

EVERYTHING HERE IS CLOSED.  A line, a table's attribute or a labelled passage that this module
does not recognize raises.
"""

import dataclasses
import re

from mb_cmn import hebrew_accents, uni_denorm

SIDES = "he", "en"
OPEN_ANGLE, CLOSE_ANGLE = "\U0000e000", "\U0000e001"
# An equals sign written {{=}}, so that a template around it does not take what stands before
# it for the name of a parameter.
EQUALS = "\U0000e002"
PASEQ = "\N{HEBREW PUNCTUATION PASEQ}"
_NBSP = "\N{NO-BREAK SPACE}"
_MARKS = (
    "\N{HEBREW ACCENT ETNAHTA}-\N{HEBREW POINT METEG}\N{HEBREW POINT RAFE}"
    "\N{HEBREW POINT SHIN DOT}\N{HEBREW POINT SIN DOT}"
    "\N{HEBREW MARK UPPER DOT}\N{HEBREW MARK LOWER DOT}"
    "\N{HEBREW POINT QAMATS QATAN}-\U000005c9\N{COMBINING GRAPHEME JOINER}"
)
_MARK_RE = re.compile(f"[{_MARKS}]")
_CLUSTERS = f"[א-ת{_MARKS}]"
# A chanted word: atoms joined by maqaf.  Where a form opens with a point that belongs before
# its first letter, as a qere's does in a ketiv, the point is part of it.
MAQAF = "\N{HEBREW PUNCTUATION MAQAF}"
_SOF_PASUQ = "\N{HEBREW PUNCTUATION SOF PASUQ}"
_WORD = f"(?:{MAQAF}?{_CLUSTERS}+(?:{MAQAF}{_CLUSTERS}+)*{MAQAF}?{_SOF_PASUQ}?)"
WORD_RE = re.compile(_WORD)
# Words with nothing between them but spaces, paseq and an ellipsis: one Hebrew phrase, which
# an English sentence must isolate whole for its words to run right to left.
PHRASE_RE = re.compile(
    rf"(?:\.\.\.)?{_WORD}(?:[ {_NBSP}{PASEQ}]+{_WORD})*(?:[ {_NBSP}]*{PASEQ})?(?:\.\.\.)?"
)

# Words of the introduction's own Hebrew prose that have a point to tell them from another
# word, or a vav that is a shuruq.  They are prose, not quotations of the Bible's text.
_POINTED_PROSE = frozenset(["קֹהלת", "עֹבדיה", "בֵּר", "שווּאה", "אֵם"])

_TITLE_PREFIX = "ויקיטקסט:מבוא למקרא על פי המסורה/"
CHAPTER_TITLES = {
    "ch1": f"{_TITLE_PREFIX}פרק א",
    "ch2": f"{_TITLE_PREFIX}פרק ב",
    "ch3": f"{_TITLE_PREFIX}פרק ג",
    "ch4": f"{_TITLE_PREFIX}פרק ד",
    "ch5": f"{_TITLE_PREFIX}פרק ה",
    "appendices": f"{_TITLE_PREFIX}נספחים",
}
_SLUGS = {title: slug for slug, title in CHAPTER_TITLES.items()}

_TRANSCLUSION_RE = {
    "he": re.compile(r"\{\{#קטע:([^{}|]+)\|([^{}|]+)\}\}"),
    "en": re.compile(r"\{\{#lst:([^{}|]+)\|([^{}|]+)\}\}"),
}
_MARKER_RE = {
    "he": re.compile("<קטע (?P<end>התחלה|סוף)=(?P<label>[^<>/]+)/>"),
    "en": re.compile('<section (?P<end>begin|end)="(?P<label>[^"<>/]+)"/>'),
}
_BEGIN = {"he": "התחלה", "en": "begin"}
_UNDER_CONSTRUCTION = {"he": "{{בעבודה}}", "en": "{{under construction}}"}
_FOLLOWS_RE = re.compile(
    r"\{\{follows\|id=(?P<id>[a-z0-9-]+)\|revision=(?P<revision>[0-9]+)"
    r"\|date=(?P<date>[0-9]{4}-[0-9]{2}-[0-9]{2})\}\}"
)
_LEAD_RE = {
    "he": re.compile(r"\{\{מבוא למקרא על פי המסורה\|(?P<title>[^{}|]+)\}\}"),
    "en": re.compile(r"\{\{chapter\|(?P<title>[^{}|]+)\}\}"),
}
# The site-wide navigation bar that the wiki draws above each chapter.
_HE_NAVIGATION = "{{תבנית:טעמי המקרא באינטרנט (עליון)}}"
_HEADING_RE = re.compile(r"(={2,4})\s*([^=].*?)\s*\1\s*")
_FOOTNOTES = "<references/>"
# The Hebrew's link to its counterpart on English Wikisource, which the wiki draws in the
# margin and not in the text.
_INTERLANGUAGE_RE = re.compile(r"\[\[en:User:Dovi/[^\[\]|]+\]\]")
_ROW_COLORS = "lime", "yellow", "red"


class MarkupError(Exception):
    """A chapter's text has something that this module does not recognize."""


@dataclasses.dataclass(frozen=True)
class Section:
    """A heading and its own text, unexpanded; the last three fields are the English's."""

    heading: str
    level: int
    body: str
    id: str | None = None
    revision: int | None = None
    date: str | None = None


@dataclasses.dataclass(frozen=True)
class Unit:
    """One row's matter.  number is a numbered item's, and children its subitems' text."""

    kind: str
    text: str = ""
    number: int | None = None
    children: tuple[str, ...] = ()
    rows: tuple = ()


@dataclasses.dataclass(frozen=True)
class Cell:
    """A table's cell."""

    is_header: bool
    colspan: int
    text: str


def is_chapter(english):
    """Whether an English file is a chapter, and not only passages that a chapter shows."""
    return english.lstrip("\n").startswith("{{chapter|")


def title_and_sections(text, side):
    """A chapter's title and its sections, without the closing section of its footnotes,
    whose only text is the tag that lists them, and in the Hebrew the link to the page in
    another language."""
    lines = text.split("\n")
    starts = [i for i, line in enumerate(lines) if line.startswith("=")]
    lead = [line for line in lines[: starts[0]] if line and line != _HE_NAVIGATION]
    match = _LEAD_RE[side].fullmatch(lead[0]) if len(lead) == 1 else None
    if match is None:
        raise MarkupError(f"a chapter's lead: {lead}")
    result = []
    for start, end in zip(starts, [*starts[1:], len(lines)]):
        section = _section(lines[start], lines[start + 1 : end], side)
        if _is_footnotes(section.body, side):
            if end != len(lines):
                raise MarkupError("the footnotes are not the last section")
            continue
        result.append(section)
    return match["title"], tuple(result)


def _is_footnotes(body, side):
    if side == "he":
        body = _INTERLANGUAGE_RE.sub("", body)
    return body.strip() == _FOOTNOTES


def _section(heading_line, body_lines, side):
    heading = _HEADING_RE.fullmatch(heading_line)
    if heading is None:
        raise MarkupError(f"a heading: {heading_line!r}")
    level, text = len(heading[1]), heading[2]
    body = "\n".join(body_lines)
    if side == "he" or _is_footnotes(body, side):
        return Section(text, level, body)
    follows = _FOLLOWS_RE.fullmatch(body_lines[0])
    if follows is None:
        raise MarkupError(f"no follows line under {heading_line!r}")
    return Section(
        text,
        level,
        "\n".join(body_lines[1:]),
        follows["id"],
        int(follows["revision"]),
        follows["date"],
    )


def without_links(text):
    """text with each link replaced by its label.  Of a Hebrew heading, this is the name by
    which a link leads to it, and of any heading, what the contents list shows."""
    text = re.sub(r"\[\[[^\[\]|]+\|([^\[\]]+)\]\]", r"\1", text)
    return re.sub(r"\[https?://[^ \[\]]+ ([^\[\]]+)\]", r"\1", text)


def follows_line(section_id, revision, date):
    """The line under an English heading that names the section and the Hebrew it follows."""
    line = "{{follows|id=%s|revision=%d|date=%s}}" % (section_id, revision, date)
    assert _FOLLOWS_RE.fullmatch(line), line
    return line


def transclusions(text, side):
    """Each (chapter's slug, label) that text shows by transclusion, in order."""
    return [_transcluded(m, side) for m in _TRANSCLUSION_RE[side].finditer(text)]


def _transcluded(match, side):
    page, label = match.groups()
    if side == "en":
        if page not in CHAPTER_TITLES:
            raise MarkupError(f"a transclusion from {page!r}")
        return page, label
    if page not in _SLUGS:
        raise MarkupError(f"a transclusion from {page!r}")
    return _SLUGS[page], label


def passage_span(text, label, side):
    """Where a labelled passage stands in a chapter's text, its two markers excluded."""
    found = {True: [], False: []}
    for match in _MARKER_RE[side].finditer(text):
        if match["label"] == label:
            found[match["end"] == _BEGIN[side]].append(match)
    if len(found[True]) != 1 or len(found[False]) != 1:
        raise MarkupError(f"the passage {label!r} is not marked exactly once")
    start, end = found[True][0].end(), found[False][0].start()
    if start > end:
        raise MarkupError(f"the passage {label!r} ends before it begins")
    return start, end


def expand(text, chapters, side):
    """text with each transclusion replaced by its passage, and with no passage markers.

    chapters maps a slug to its chapter's whole text on the same side.
    """

    def passage(match):
        slug, label = _transcluded(match, side)
        start, end = passage_span(chapters[slug], label, side)
        inner = chapters[slug][start:end]
        if _TRANSCLUSION_RE[side].search(inner):
            raise MarkupError(f"the passage {label!r} transcludes another")
        return inner

    return _MARKER_RE[side].sub("", _TRANSCLUSION_RE[side].sub(passage, text))


def units(expanded, side):
    """A section's units, from its expanded text."""
    reader = _UnitReader(side)
    for line in prepared(expanded, side).split("\n"):
        reader.read(line.strip(" "))
    return reader.finished()


class _UnitReader:
    """Collects a section's lines into units."""

    def __init__(self, side):
        self._side = side
        self._units = []
        self._paragraph = []
        self._item = None
        self._number = 0
        self._table = None

    def read(self, line):
        if self._table is not None:
            self._read_table_line(line)
        elif line.startswith("{|"):
            self._end_list()
            self._table = [("", [])]
        elif line.startswith("##") or line.startswith("**"):
            kind = "item" if line.startswith("##") else "bullet"
            if self._item is None or self._item[0] != kind or line[2:3] in "#*":
                raise MarkupError(f"a subitem out of place: {line!r}")
            self._item[2].append(line[2:].strip())
        elif line.startswith("#"):
            self._end_item()
            self._end_paragraph()
            self._number += 1
            self._item = "item", line[1:].strip(), []
        elif line.startswith("*"):
            self._end_list()
            self._item = "bullet", line[1:].strip(), []
        else:
            self._end_list(keep_paragraph=True)
            self._read_other(line)

    def _read_other(self, line):
        if line in ("", _UNDER_CONSTRUCTION[self._side]) or line.startswith(":"):
            self._end_paragraph()
            if line.startswith(":"):
                self._units.append(Unit("quotation", line[1:].strip()))
            elif line:
                self._units.append(Unit("under construction"))
        elif line[0] in ";|!= ":
            raise MarkupError(f"a line that no unit opens with: {line!r}")
        else:
            self._paragraph.append(line)

    def finished(self):
        if self._table is not None:
            raise MarkupError("a table with no end")
        self._end_list()
        return tuple(self._units)

    def _end_paragraph(self):
        if self._paragraph:
            self._units.append(Unit("paragraph", " ".join(self._paragraph)))
            self._paragraph = []

    def _end_item(self):
        if self._item is not None:
            kind, text, children = self._item
            number = self._number if kind == "item" else None
            self._units.append(Unit(kind, text, number, tuple(children)))
            self._item = None

    def _end_list(self, keep_paragraph=False):
        self._end_item()
        self._number = 0
        if not keep_paragraph:
            self._end_paragraph()

    def _read_table_line(self, line):
        if line == "|}":
            rows = tuple((color, tuple(cells)) for color, cells in self._table if cells)
            self._units.append(Unit("table", rows=rows))
            self._table = None
        elif line.startswith("|-"):
            attributes = _attributes(line[2:])
            attributes.pop("align", None)
            color = attributes.pop("bgcolor", "")
            if attributes or color not in ("", *_ROW_COLORS):
                raise MarkupError(f"a table row: {line!r}")
            self._table.append((color, []))
        elif line[:1] in ("|", "!") and not _TWO_CELLS_RE.search(
            _INNER_TEMPLATE_RE.sub("", line)
        ):
            self._table[-1][1].append(_cell(line))
        else:
            raise MarkupError(f"a line of a table: {line!r}")


_INNER_TEMPLATE_RE = re.compile(r"\{\{[^{}]*\}\}")
_TWO_CELLS_RE = re.compile(r"\|\||!!")


def _cell(line):
    attributes, text = {}, line[1:]
    match = re.match(r"((?:(?:colspan|align)=\w+ ?)+)\|", text)
    if match is not None:
        attributes, text = _attributes(match[1]), text[match.end() :]
    return Cell(line[0] == "!", int(attributes.get("colspan", "1")), text.strip())


def _attributes(text):
    return {
        name: value.strip('"')
        for name, value in (part.split("=") for part in text.split())
    }


def prepared(text, side):
    """text with the constructs that a parser of wikitext cannot see made visible to it.

    The angle brackets that stand around some of the forms as text become private
    characters.  The templates that stand for an accent or a paseq become that mark.  A form
    with one letter set apart, in bold, in parentheses or as a large or small letter, becomes one
    {{hw|...}} template, so that its letters stay in one element.  A line break inside a
    footnote becomes a space, and bold that a line leaves open is closed at the line's end,
    as the wiki closes it.
    """
    text = uni_denorm.give_std_mark_order(text)
    text = re.sub("[\N{LEFT-TO-RIGHT MARK}\N{RIGHT-TO-LEFT MARK}]", "", text)
    text = re.sub(
        "<([^<>/A-Za-z=]*[א-ת][^<>/A-Za-z=]*)>", rf"{OPEN_ANGLE}\1{CLOSE_ANGLE}", text
    )
    text = text.replace("{{=}}", EQUALS)
    if side == "he":
        for template, mark in _HE_MARK_TEMPLATES.items():
            text = text.replace(template, mark)
        text = _NLI_LINK_RE.sub(r"\1", text)
    else:
        text = text.replace(f" {PASEQ}", f"{_NBSP}{PASEQ}")
    text = _BOLD_IN_WORD_RE.sub(_bold_in_word, text)
    text = _PARENTHESIZED_IN_WORD_RE.sub(r"{{hw|parenthesized|\1|\2|\3}}", text)
    for size, pattern in _SIZED_IN_WORD_RES[side].items():
        text = pattern.sub(rf"{{{{hw|{size}|\1|\2|\3}}}}", text)
    text = _without_breaks_in_templates(text)
    lines = [_with_closed_bold(re.sub(" {2,}", " ", x)) for x in text.split("\n")]
    return "\n".join(lines)


_HE_MARK_TEMPLATES = {
    "{{מ:לגרמיה}}": f"{_NBSP}{PASEQ} ",
    "{{מ:לגרמיה|רווח=לא}}": f"{_NBSP}{PASEQ}",
    "{{מ:פסק}}": f"{_NBSP}{PASEQ} ",
    "{{מ:גרש ותלישא גדולה}}": hebrew_accents.G1_TG,
}
# A link that a wiki template builds from the National Library's catalogue number.  What
# address the template gives is not in the mirror, so the link keeps its label alone.
_NLI_LINK_RE = re.compile(r"\[\{\{NNL\|[0-9]+\}\} ([^\[\]]+)\]")
_BOLD_IN_WORD_RE = re.compile(f"({_CLUSTERS}*)'''({_CLUSTERS}+)'''({_CLUSTERS}*)")
_PARENTHESIZED_IN_WORD_RE = re.compile(
    rf"({_CLUSTERS}+)\(({_CLUSTERS}+)\)({_CLUSTERS}+)"
)


def _sized_in_word_re(names):
    return re.compile(
        rf"({_CLUSTERS}*)\{{\{{(?:{names})\|({_CLUSTERS}+)\|?\}}\}}({_CLUSTERS}*)"
    )


_SIZED_IN_WORD_RES = {
    "he": {
        "big": _sized_in_word_re("מ:אות-ג|אות-ג"),
        "small": _sized_in_word_re("מ:אות-ק|אות-ק|ק"),
    },
    "en": {"big": _sized_in_word_re("big"), "small": _sized_in_word_re("small")},
}


def _bold_in_word(match):
    before, letters, after = match.groups()
    if not (before or after) or not _MARK_RE.search(before + letters + after):
        return match[0]
    return "{{hw|bold|%s|%s|%s}}" % (before, letters, after)


def _without_breaks_in_templates(text):
    result = []
    depth = 0
    for part in re.split(r"(\{\{|\}\}|\n)", text):
        depth += {"{{": 1, "}}": -1}.get(part, 0)
        result.append(" " if part == "\n" and depth else part)
    if depth:
        raise MarkupError("unbalanced templates")
    return "".join(result)


def _with_closed_bold(line):
    return line + "'''" if line.count("'''") % 2 else line


def is_pointed(text):
    """Whether text has a point or an accent."""
    return bool(_MARK_RE.search(text))


def is_pointed_quotation(word):
    """Whether a word is pointed and is not one of the introduction's own prose."""
    return is_pointed(word) and word not in _POINTED_PROSE


def all_text(unit):
    """A unit's text with that of its subitems or its cells, each on a line of its own."""
    cells = (cell.text for _color, cells in unit.rows for cell in cells)
    return "\n".join([unit.text, *unit.children, *cells])


# {{corrected|the English|the words of the Hebrew that it corrects|the note on it}}
_CORRECTED = "{{corrected|"
_CORRECTED_RE = re.compile(
    re.escape(_CORRECTED) + r"((?:[^{}|]|\{\{[^{}]*\}\})+)\|([^{}|]+)\|([^{}|]+)\}\}"
)


def corrected_hebrew(unit):
    """The words of the Hebrew that each correction in a unit of the English replaces."""
    return [hebrew for _english, hebrew in corrections(all_text(unit))]


def corrections(text):
    """Each correction in the English, as its text and the Hebrew words that it replaces."""
    found = [(match[1], match[2]) for match in _CORRECTED_RE.finditer(text)]
    if len(found) != text.count(_CORRECTED):
        raise MarkupError(f"a correction: {text!r}")
    return found


def without_corrections(text):
    """The English with each correction left out."""
    return _CORRECTED_RE.sub("", text)


def pointed_forms(unit):
    """Every pointed word that a unit quotes, in order, whichever side the unit is of.

    Where the English corrects the Hebrew, these are the words of the Hebrew's mistake.
    """
    joined = re.sub(
        r"\{\{hw\|\w+\|([^{}|]*)\|([^{}|]*)\|([^{}|]*)\}\}",
        r"\1\2\3",
        _CORRECTED_RE.sub(r"\2", all_text(unit)),
    )
    return [word for word in WORD_RE.findall(joined) if is_pointed_quotation(word)]
