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

from mam_intro import verse_refs
from mb_cmn import hebrew_accents, uni_denorm

SIDES = "he", "en"
OPEN_ANGLE, CLOSE_ANGLE = "\U0000e000", "\U0000e001"
# An equals sign written {{=}}, so that a template around it does not take what stands before
# it for the name of a parameter.
EQUALS = "\U0000e002"
# A maqaf that the source shows in gray, {{gray maqaf}} in the English.
GRAY_MAQAF = "\U0000e003"
# What <nowiki> shows as text, each character of markup as a private one, in LITERAL_CHARS'
# order from the first of them.
LITERAL_CHARS = "{}[]|<>='#*"
_LITERAL_FIRST = 0xE020
# A letter or letters that a word sets apart, while prepared() finds the whole word: how they
# are set apart stands between the first two characters, and they between the last two.
_PIECE, _LETTERS, _PIECE_END = "\U0000e010", "\U0000e011", "\U0000e012"
PASEQ = "\N{HEBREW PUNCTUATION PASEQ}"
_NBSP = "\N{NO-BREAK SPACE}"
_THIN_SPACE = "\N{THIN SPACE}"
_MARKS = (
    "\N{HEBREW ACCENT ETNAHTA}-\N{HEBREW POINT METEG}\N{HEBREW POINT RAFE}"
    "\N{HEBREW POINT SHIN DOT}\N{HEBREW POINT SIN DOT}"
    "\N{HEBREW MARK UPPER DOT}\N{HEBREW MARK LOWER DOT}"
    "\N{HEBREW POINT JUDEO-SPANISH VARIKA}"
    "\N{HEBREW POINT QAMATS QATAN}-\U000005c9\N{COMBINING GRAPHEME JOINER}"
)
_MARK_RE = re.compile(f"[{_MARKS}]")
_CLUSTERS = f"[א-ת{_MARKS}]"
# A chanted word: atoms joined by maqaf.  Where a form opens with a point that belongs before
# its first letter, as a qere's does in a ketiv, the point is part of it.
MAQAF = "\N{HEBREW PUNCTUATION MAQAF}"
_SOF_PASUQ = "\N{HEBREW PUNCTUATION SOF PASUQ}"
_ANY_MAQAF = f"[{MAQAF}{GRAY_MAQAF}]"
_WORD = f"(?:{_ANY_MAQAF}?{_CLUSTERS}+(?:{_ANY_MAQAF}{_CLUSTERS}+)*{_ANY_MAQAF}?{_SOF_PASUQ}?)"
WORD_RE = re.compile(_WORD)
# The spaces that may stand by a paseq.
PASEQ_SPACES = f" {_NBSP}{_THIN_SPACE}"
# Words with nothing between them but spaces, paseq and an ellipsis: one Hebrew phrase, which
# an English sentence must isolate whole for its words to run right to left.
PHRASE_RE = re.compile(
    rf"(?:\.\.\.)?{_WORD}(?:[{PASEQ_SPACES}{PASEQ}]+{_WORD})*(?:[{PASEQ_SPACES}]*{PASEQ})?(?:\.\.\.)?"
)

# Words of the introduction's own Hebrew prose that have a point to tell them from another
# word, or a vav that is a shuruq.  They are prose, not quotations of the Bible's text.
_POINTED_PROSE = frozenset(
    [
        "אִזכור",
        "אִמות",
        "אִפשר",
        "אִתן",
        "אֵם",
        "אָזְלָא",
        "אׇכְלָה",
        "אחֵר",
        "אמֹר",
        "בֶער",
        "בֹא",
        "בֵּר",
        "בֶּר",
        "בַּפָּסוּק",
        "באֵם",
        "בגְעִייה",
        "בהּ",
        "בהעלֹתך",
        "בזיהויהּ",
        "בחֻקֹתי",
        "בחביבוּת",
        "בטבעיוּת",
        "בטעמהּ",
        "ביסודיוּת",
        "בנוסחהּ",
        "בעקביוּת",
        "בצדהּ",
        "בקֹהלת",
        "בשׂי",
        "בתָו",
        "דֶליטש",
        "הִשווה",
        "הַפָּסֵק",
        "הַתֵּמַהּ",
        "הׇפעל",
        "הבנתהּ",
        "הווֹקלית",
        "העִתים",
        "העדוּת",
        "הפְנים",
        "הפָסק",
        "הפָּסֵק",
        "הצֵרי",
        "השווּאה",
        "השלֵמה",
        "התָו",
        "התלוּת",
        "התפתחותהּ",
        "וְאׇכְלָה",
        "ובהירוּת",
        "ובקֹהלת",
        "ובתיעודהּ",
        "ובתלמודהּ",
        "ודאוּת",
        "והעדוּת",
        "ווֹקָלִית",
        "ומשמעותהּ",
        "וקֹהלת",
        "וקבעוֹ",
        "ותָו",
        "חֻקת",
        "טיבהּ",
        "יגיעוֹ",
        "יסודהּ",
        "כמשמעהּ",
        "לְגַרְמֵיהּ",
        "לְמה",
        "לְשֵׁם",
        "לֶטֶריס",
        "לַפָּסֵק",
        "להּ",
        "להבינהּ",
        "להשׂיג",
        "לטעוֹת",
        "ליסֶר",
        "לכנותהּ",
        "ללימודהּ",
        "לנקדהּ",
        "לציווּי",
        "לקמֵיע",
        "לתָו",
        "לתארהּ",
        "לתלוּת",
        "מִלא",
        "מִפָּסֵק",
        "מֵעֵבֶר",
        "מַהְפָּךְ",
        "מֻנָּח",
        "מבנֶה",
        "מבנהּ",
        "מהווֹת",
        "מצֹרע",
        "מצוָה",
        "מקצועיוּת",
        "נִצבים",
        "נֶהגֶה",
        "נֶהגה",
        "נֹח",
        "נשֹא",
        "סדירוּת",
        "סימנוֹ",
        "עֹבדיה",
        "פְּסִיק",
        "פָּסֵק",
        "פחוּת",
        "פרעֹש",
        "פשוטהּ",
        "ציוּן",
        "קְדֹשִׁים",
        "קֹהלת",
        "קֹרח",
        "קאשׂטרו",
        "קדֹשים",
        "ראָם",
        "רייכאַרט",
        "שֹפטים",
        "שֵׁם",
        "שֶׁמֻּנָּח",
        "שׁי",
        "שאֵם",
        "שווּאה",
        "שמִלא",
        "שמהּ",
        "תִּעֲתוּק",
        "תולדֹת",
        "תועליוֹת",
        "תקפידהּ",
    ]
)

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
_ROW_COLORS = "lime", "yellow", "red", "orange"
# The name that a table's caption has where a row has its color.
CAPTION = "caption"
# A target for links within a line, which the text does not show.
_ANCHOR_RE = re.compile(r"\{\{(?:עוגן|עוגן בשורה)\|([^{}|]+)\}\}")
# {{image|the file|its page, or nothing|the caption}}, alone on its line
_IMAGE_RE = re.compile(r"\{\{image\|([^{}|]+)\|([0-9]*)\|(.+)\}\}")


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
    """One row's matter.  number is a numbered item's, and children its subitems' text, which
    children_kind lists as items or bullets.  image is an image's file and page.  anchors, in
    the Hebrew alone, are the names by which links lead to the row; they are no part of what
    a unit and its translation must have alike."""

    kind: str
    text: str = ""
    number: int | None = None
    children: tuple[str, ...] = ()
    rows: tuple = ()
    children_kind: str = ""
    image: tuple[str, ...] = ()
    anchors: tuple[str, ...] = ()


@dataclasses.dataclass(frozen=True)
class Cell:
    """A table's cell."""

    is_header: bool
    colspan: int
    text: str
    rowspan: int = 1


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
    text = re.sub(r"\[\[:?([^\[\]|]+)\]\]", r"\1", text)
    return re.sub(r"\[https?://[^ \[\]]+ ([^\[\]]+)\]", r"\1", text)


def section_name(heading):
    """The name by which a link leads to a Hebrew heading's section, in MAM's order of
    marks, which is that of the links' targets once prepared() has read them."""
    return uni_denorm.give_std_mark_order(without_links(heading).replace("'''", ""))


def chapter_slug(page):
    """The slug of the chapter that a page of the Hebrew wiki is, or None."""
    return _SLUGS.get(page)


def follows_line(section_id, revision, date):
    """The line under an English heading that names the section and the Hebrew it follows."""
    line = "{{follows|id=%s|revision=%d|date=%s}}" % (section_id, revision, date)
    assert _FOLLOWS_RE.fullmatch(line), line
    return line


def transclusions(text, side):
    """Each (chapter's slug, label) that text shows by transclusion, in order.  A verse of
    MAM is not among them."""
    text = _VERSE_RE[side].sub("", text)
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

    text = _VERSE_RE[side].sub(_verse_of_mam, text)
    return _MARKER_RE[side].sub("", _TRANSCLUSION_RE[side].sub(passage, text))


# A whole verse of MAM, which the wiki shows from its chapter's page and the edition from
# MAM-simple.
_VERSE_RE = {
    "he": re.compile(r"\{\{#קטע:([^{}|]+)/טעמים\|([א-ת]+)\}\}"),
    "en": re.compile(r"\{\{MAM\|([^{}|]+)\}\}"),
}


def _verse_of_mam(match):
    if match.lastindex == 1:
        return verse_refs.text_in_mam(match[1])
    book, _space, chapter = match[1].rpartition(" ")
    return verse_refs.text_in_mam(verse_refs.en_reference(book, chapter, match[2]))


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
        self._anchors = []
        self._line_anchors = []

    def read(self, line):
        without_anchors = _ANCHOR_RE.sub("", line).strip(" ")
        names = _ANCHOR_RE.findall(line)
        if names and self._side == "en":
            raise MarkupError(f"an anchor in the English: {line!r}")
        self._line_anchors = names
        if without_anchors or not names:
            self._read_line(without_anchors)
        self._take_anchors()

    def _take_anchors(self):
        """Give the line's anchors to the next unit to end, which is the line's own."""
        self._anchors.extend(self._line_anchors)
        self._line_anchors = []

    def _add(self, unit):
        self._units.append(dataclasses.replace(unit, anchors=tuple(self._anchors)))
        self._anchors = []

    def _read_line(self, line):
        if self._table is not None:
            self._read_table_line(line)
        elif line.startswith("{|"):
            self._end_list()
            self._table = [("", [])]
        elif line[:2] in _SUBITEMS:
            kind, child_kind = _SUBITEMS[line[:2]]
            if self._item is None or self._item[0] != kind or line[2:3] in ("#", "*"):
                raise MarkupError(f"a subitem out of place: {line!r}")
            if self._item[3] not in (None, child_kind):
                raise MarkupError(f"subitems of two kinds: {line!r}")
            self._item[2].append(line[2:].strip())
            self._item[3] = child_kind
        elif line.startswith("#"):
            self._end_item()
            self._end_paragraph()
            self._number += 1
            self._item = ["item", line[1:].strip(), [], None]
        elif line.startswith("*"):
            self._end_list()
            self._item = ["bullet", line[1:].strip(), [], None]
        else:
            self._end_list(keep_paragraph=True)
            self._read_other(line)

    def _read_other(self, line):
        if line in ("", _UNDER_CONSTRUCTION[self._side]) or line.startswith(":"):
            self._end_paragraph()
            if line.startswith(":"):
                self._take_anchors()
                self._add(Unit("quotation", line[1:].strip()))
            elif line:
                self._add(Unit("under construction"))
        elif line.startswith("{{image|"):
            self._end_paragraph()
            image = _IMAGE_RE.fullmatch(line)
            if image is None:
                raise MarkupError(f"an image: {line!r}")
            self._add(Unit("image", image[3], image=(image[1], image[2])))
        elif line[0] in ";|!= ":
            raise MarkupError(f"a line that no unit opens with: {line!r}")
        else:
            self._paragraph.append(line)

    def finished(self):
        if self._table is not None:
            raise MarkupError("a table with no end")
        self._end_list()
        if self._anchors:
            raise MarkupError(f"anchors with nothing after them: {self._anchors}")
        return tuple(self._units)

    def _end_paragraph(self):
        if self._paragraph:
            self._add(Unit("paragraph", " ".join(self._paragraph)))
            self._paragraph = []

    def _end_item(self):
        if self._item is not None:
            kind, text, children, children_kind = self._item
            number = self._number if kind == "item" else None
            self._add(
                Unit(
                    kind,
                    text,
                    number,
                    tuple(children),
                    children_kind=children_kind or "",
                )
            )
            self._item = None

    def _end_list(self, keep_paragraph=False):
        self._end_item()
        self._number = 0
        if not keep_paragraph:
            self._end_paragraph()

    def _read_table_line(self, line):
        if line == "|}":
            rows = tuple((color, tuple(cells)) for color, cells in self._table if cells)
            self._add(Unit("table", rows=rows))
            self._table = None
        elif line.startswith("|+"):
            if len(self._table) > 1 or self._table[0][1]:
                raise MarkupError(f"a caption within a table: {line!r}")
            self._table[0] = CAPTION, [Cell(True, 1, line[2:].strip())]
            self._table.append(("", []))
        elif line.startswith("|-"):
            attributes = _attributes(line[2:])
            attributes.pop("align", None)
            color = attributes.pop("bgcolor", "")
            if attributes or color not in ("", *_ROW_COLORS):
                raise MarkupError(f"a table row: {line!r}")
            self._table.append((color, []))
        elif line[:1] in ("|", "!") and not _TWO_CELLS_RE.search(
            _INNER_TEMPLATE_RE.sub("x", line)
        ):
            self._table[-1][1].append(_cell(line))
        else:
            raise MarkupError(f"a line of a table: {line!r}")


_SUBITEMS = {
    "##": ("item", "item"),
    "#*": ("item", "bullet"),
    "**": ("bullet", "bullet"),
    "*#": ("bullet", "item"),
}
_INNER_TEMPLATE_RE = re.compile(r"\{\{[^{}]*\}\}")
_TWO_CELLS_RE = re.compile(r"\|\||!!")


def _cell(line):
    attributes, text = {}, line[1:]
    match = re.match(r"((?:(?:colspan|rowspan|align|width)=\w+%? ?)+)\|", text)
    if match is not None:
        attributes, text = _attributes(match[1]), text[match.end() :]
    colspan, rowspan = (int(attributes.get(x, "1")) for x in ("colspan", "rowspan"))
    return Cell(line[0] == "!", colspan, text.strip(), rowspan)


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
    footnote becomes a space, and bold that a line or a footnote leaves open is closed at its
    end, as the wiki closes it.  What <nowiki> shows as text becomes one {{literal|...}}.  Most of
    the Hebrew's own templates become the English's, so that one reader serves both.
    """
    text = re.sub(
        "[\N{LEFT-TO-RIGHT MARK}\N{RIGHT-TO-LEFT MARK}\N{ZERO WIDTH JOINER}]", "", text
    )
    text = _NOWIKI_RE.sub(_literal, text)
    if side == "he":
        text = _with_english_names(text)
    text = text.replace("{{gray maqaf}}", GRAY_MAQAF)
    text = _BOLD_ENDS_WITHIN_RE.sub(r"\1\2'''", text)
    text = _SUPERSCRIPT_SIGLUM_RE.sub(r"{{siglum|\1|\2}}", text)
    text = uni_denorm.give_std_mark_order(text)
    text = re.sub(
        "<([^<>/A-Za-z=]*[א-ת][^<>/A-Za-z=]*)>", rf"{OPEN_ANGLE}\1{CLOSE_ANGLE}", text
    )
    text = text.replace("{{=}}", EQUALS)
    # The wiki's ר0 marks where a line of a poetic verse might have been divided once more, and
    # shows only a space.
    text = text.replace("{{ר0}}", " ")
    if side == "en":
        text = text.replace(f" {PASEQ}", f"{_NBSP}{PASEQ}")
    text = _BOLD_IN_WORD_RE.sub(_bold_in_word, text)
    text = _PARENTHESIZED_IN_WORD_RE.sub(
        rf"\1{_PIECE}parenthesized{_LETTERS}\2{_PIECE_END}\3", text
    )
    text = _APART_RE.sub(rf"{_PIECE}\1{_LETTERS}\2{_PIECE_END}", text)
    text = _WORD_WITH_PIECES_RE.sub(_word_with_pieces, text)
    text = _without_breaks_in_templates(text)
    lines = [_with_closed_bold(re.sub(" {2,}", " ", x)) for x in text.split("\n")]
    return "\n".join(lines)


_NOWIKI_RE = re.compile(r"<nowiki>(.*?)</nowiki>")
# A siglum whose superscript makes it another manuscript's, such as the Lehmann manuscript's.
_SUPERSCRIPT_SIGLUM_RE = re.compile(
    '((?:כתי["״]|(?<![א-ת"״]))(?:ל(?=<sup>[אמ1]<)|ק(?=<sup>מ<)|ש(?=<sup>2<)))'
    "<sup>(.)</sup>"
)
# Bold that begins before a link or a superscript and ends at the end of what is in it.
_BOLD_ENDS_WITHIN_RE = re.compile(
    r"((?<=''')\[https?://(?:(?!''')[^\[\]\n])*|<sup>(?:(?!''')[^<>\n])*)'''(\]|</sup>)"
)
_NOTE_START_RE = re.compile(r"\{\{הערה\||<ref\b[^<>/]*>")


def _literal(match):
    hidden = {ord(x): _LITERAL_FIRST + n for n, x in enumerate(LITERAL_CHARS)}
    return "{{literal|%s}}" % match[1].translate(hidden)


def literal_text(hidden):
    """What a {{literal|...}} shows, from its contents."""
    shown = {_LITERAL_FIRST + n: x for n, x in enumerate(LITERAL_CHARS)}
    return hidden.translate(shown)


def _with_english_names(text):
    """The Hebrew with the templates of its own that a parser need not see turned into the
    marks that they show, or into the names that the English has for them."""
    for template, shown in _HE_MARK_TEMPLATES.items():
        text = text.replace(template, shown)
    for pattern, shown in _HE_PATTERNS:
        text = pattern.sub(shown, text)
    for line in re.findall(_HE_IMAGE_LINE, text, re.MULTILINE):
        text = text.replace(line, _image(line))
    return text


_HE_IMAGE_LINE = r"^\[\[(?:קובץ|File):[^\[\]|]+\|thumb\|.*\]\] *$"


def _image(line):
    """A line that shows an image, as {{image|file|page|caption}}."""
    name, *options = _split_at_bars(line.strip(" ")[2:-2])
    page, captions = "", []
    for option in options:
        if option.startswith("page="):
            page = option.removeprefix("page=")
        elif option not in ("", "thumb", "left") and not re.fullmatch(
            "[0-9]+px", option
        ):
            captions.append(option)
    if len(captions) != 1:
        raise MarkupError(f"an image with {len(captions)} captions: {line!r}")
    return "{{image|%s|%s|%s}}" % (name.partition(":")[2], page, captions[0])


def _split_at_bars(text):
    """text split at each bar that is in no link or template within it."""
    parts, depth = [""], 0
    for token in re.split(r"(\[\[|\]\]|\{\{|\}\}|\|)", text):
        depth += {"[[": 1, "{{": 1, "]]": -1, "}}": -1}.get(token, 0)
        if token == "|" and not depth:
            parts.append("")
        else:
            parts[-1] += token
    return parts


_HE_MARK_TEMPLATES = {
    "{{ש}}": "<br>",
    "{{מ:טעמי המקרא}}": "",
    "{{מ:טעמי המקרא-סוף}}": "",
    "{{מ:מקף אפור}}": GRAY_MAQAF,
    "{{מ:גרשיים ותלישא גדולה}}": hebrew_accents.G2_TG,
    "{{אתנח הפוך}}": hebrew_accents.ATN_H,
    "{{גלגל}}": hebrew_accents.YBY,
    "{{מ:לגרמיה-2}}": f"{_NBSP}{PASEQ}",
    "{{מ:לגרמיה}}": f"{_NBSP}{PASEQ} ",
    "{{מ:לגרמיה|רווח=לא}}": f"{_NBSP}{PASEQ}",
    "{{מ:פסק}}": f"{_NBSP}{PASEQ} ",
    "{{מ:גרש ותלישא גדולה}}": hebrew_accents.G1_TG,
}
# A link that a wiki template builds from the National Library's catalogue number.  What
# address the template gives is not in the mirror, so the link keeps its label alone.
_NLI_LINK_RE = re.compile(r"\[\{\{NNL\|[0-9]+\}\} ([^\[\]]+)\]")
_COLORS = {
    "אפור": "gray",
    "אדום": "red",
    "כתום": "orange",
    "צהוב": "yellow",
    "ירוק": "green",
}
_JERUSALEM_HIRIQ = "\N{COMBINING GRAPHEME JOINER}\N{HEBREW POINT HIRIQ}"
_HE_PATTERNS = [
    (_NLI_LINK_RE, r"\1"),
    # The font of the Bible's text, at a size.  Pointed Hebrew has its font without it.
    (re.compile(r"\{\{מ:טעמי המקרא\|[0-9]+\}\}"), ""),
    # Two marks on one letter.  One of these has its template's name misspelled.
    (re.compile(r"\{\{שני?ן? טעמים באות אחת\|([^{}|]+)\|([^{}|]+)\}\}"), r"\1\2"),
    (re.compile(r"\{\{מ:ירושלם\|([^{}|]+)\|([^{}|]+)\}\}"), rf"\1\2{_JERUSALEM_HIRIQ}"),
    # A stress helper's two forms: this edition takes the second, with the mark on both the
    # stressed syllable and the last, as the introduction says that our edition does.
    (re.compile(r"\{\{מ:צינור\|[^{}|]+\|([^{}|]+)\}\}"), r"\1"),
    # One superscript has the end of the bold around it within it.
    (re.compile(r"\{\{כתב עילי\|([^{}|']+)('*)\}\}"), r"<sup>\1</sup>\2"),
    (
        re.compile(r"\{\{(?:מ:)?אות תלויה(?: במקרא)?\|([^{}|]+)(?:\|[^{}|]*)?\}\}"),
        r"{{suspended|\1}}",
    ),
    (re.compile(r"\{\{(?:מ:אות-ג|אות-ג)\|"), "{{big|"),
    (re.compile(r"\{\{(?:מ:אות-ק|אות-ק|ק)\|"), "{{small|"),
    *(
        (re.compile(r"\{\{צבע גופן\|%s\|" % he), "{{%s|" % en)
        for he, en in _COLORS.items()
    ),
    *(
        (re.compile(r"\{\{%s\|" % he), "{{%s|" % en)
        for he, en in {
            "קק": "smaller",
            "ב": "glossed",
            'כו"ק': "kq",
            'קו"כ': "qk",
        }.items()
    ),
    # A source in parentheses.  One in the Bible becomes a link to a verse like any other.
    (
        re.compile(r"\{\{מקור\|([^{}|]+/טעמים#[^{}|]+)\|([^{}|]+)\}\}"),
        r"([[\1|\2]])",
    ),
    (
        re.compile(
            rf"\{{\{{מקור\|({verse_refs.HE_VERSE_PAGE})(?:\|([^{{}}|]+))?\}}\}}"
        ),
        lambda m: f"([[{m[1]}|{m[2] or m[1]}]])",
    ),
    (re.compile(r"\{\{מקור\|"), "{{source|"),
    # An image of the Leningrad Codex.
    (
        re.compile(r"\{\{תצוגת כתי\"ל\|([^{}|]+)\|File:([^{}|]+)\|([0-9]+)\}\}"),
        r"{{image|\2|\3|\1}}",
    ),
]
_BOLD_IN_WORD_RE = re.compile(f"({_CLUSTERS}*)'''({_CLUSTERS}+)'''({_CLUSTERS}*)")
_PARENTHESIZED_IN_WORD_RE = re.compile(
    rf"({_CLUSTERS}+)\(({_CLUSTERS}+)\)({_CLUSTERS}+)"
)
_APART_RE = re.compile(rf"\{{\{{(big|small|suspended|gray)\|({_CLUSTERS}+)\|?\}}\}}")
_PIECE_RE = re.compile(f"{_PIECE}([a-z]+){_LETTERS}([^{_PIECE_END}]+){_PIECE_END}")
_WORD_WITH_PIECES_RE = re.compile(
    f"{_CLUSTERS}*(?:{_PIECE}[^{_PIECE_END}]+{_PIECE_END}{_CLUSTERS}*)+"
)


def _word_with_pieces(match):
    """A word some of whose letters are set apart, as {{hw|how:letters|...}}."""
    parts = _PIECE_RE.split(match[0])
    pieces = [(how, letters) for how, letters in zip(parts[1::3], parts[2::3])]
    if len(pieces) == 1 and pieces[0][0] == "gray" and not (parts[0] or parts[3]):
        return "{{gray|%s}}" % pieces[0][1]
    result = [f"plain:{parts[0]}"] if parts[0] else []
    for (how, letters), after in zip(pieces, parts[3::3]):
        result.append(f"{how}:{letters}")
        if after:
            result.append(f"plain:{after}")
    return "{{hw|%s}}" % "|".join(result)


def _bold_in_word(match):
    before, letters, after = match.groups()
    if not (before or after) or not _MARK_RE.search(before + letters + after):
        return match[0]
    return f"{before}{_PIECE}bold{_LETTERS}{letters}{_PIECE_END}{after}"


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
    """line, with the bold that it leaves open closed at its end, and the bold that a footnote
    leaves open closed at the footnote's end."""
    parts = []
    outside = ""
    end = 0
    for match in _NOTE_START_RE.finditer(line):
        if match.start() >= end:
            stop = _end_of_note(line, match)
            outside += line[end : match.start()]
            parts.extend([line[end : match.start()], match[0]])
            parts.append(_with_even_bold(line[match.end() : stop]))
            end = stop
    outside += line[end:]
    parts.append(line[end:])
    whole = "".join(parts)
    return _with_last_bold_ended(whole) if outside.count("'''") % 2 else whole


def _with_even_bold(text):
    return _with_last_bold_ended(text) if text.count("'''") % 2 else text


def _with_last_bold_ended(text):
    """text, which leaves its last bold open, with that bold closed at its end.  Bold that opens
    at the end has nothing in it, and the wiki shows nothing for it, so it is left out.
    """
    bare = text.rstrip(" ")
    return bare.removesuffix("'''") if bare.endswith("'''") else f"{text}'''"


def _end_of_note(line, start):
    """Where the text of the note that the match start begins ends in line."""
    if start[0].startswith("<"):
        return line.index("</ref>", start.end())
    return _end_of_template(line, start)


def _end_of_template(text, start):
    """Where the closing braces stand of the template that the match start opens."""
    depth = 1
    for brace in re.finditer(r"\{\{|\}\}", text[start.end() :]):
        depth += 1 if brace[0] == "{{" else -1
        if not depth:
            return start.end() + brace.start()
    raise MarkupError(f"a template with no end: {text[start.start():][:80]}")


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


# What only the English has: {{added|words}}, {{added remark|text}} or
# {{added image|the file|alt text|the caption}}
_ADDITION_RE = re.compile(r"\{\{added(?: remark| image)?\|")


def without_additions(text):
    """The English with each thing that only the translation has left out."""
    parts = []
    end = 0
    for match in _ADDITION_RE.finditer(text):
        if match.start() < end:
            raise MarkupError(f"an addition within another: {text!r}")
        parts.append(text[end : match.start()])
        end = _end_of_template(text, match) + len("}}")
    return "".join([*parts, text[end:]])


def unit_without_additions(unit):
    """A unit of the English without what only the translation has."""
    rows = tuple(
        (
            color,
            tuple(
                dataclasses.replace(x, text=without_additions(x.text)) for x in cells
            ),
        )
        for color, cells in unit.rows
    )
    children = tuple(map(without_additions, unit.children))
    text = without_additions(unit.text)
    return dataclasses.replace(unit, text=text, children=children, rows=rows)


def pointed_forms(unit):
    """Every pointed word that a unit quotes, in order, whichever side the unit is of.

    Where the English corrects the Hebrew, these are the words of the Hebrew's mistake.
    """
    joined = re.sub(
        r"\{\{hw\|([^{}]*)\}\}",
        lambda m: "".join(x.partition(":")[2] for x in m[1].split("|")),
        _CORRECTED_RE.sub(r"\2", all_text(unit)),
    )
    return [word for word in WORD_RE.findall(joined) if is_pointed_quotation(word)]
