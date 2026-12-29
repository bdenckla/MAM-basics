"""Write the abstract of MAM's introduction, in Avi Kadish's own Hebrew and English.

The page is gh-pages/mam-intro/abstract.html, by Ben's word of 2026-12-22 in
doc/PLAN-english-intro.md, "The abstract is a page of the edition".  Avi Kadish wrote the
abstract in both languages, so nothing here is this site's translation: each side is its own
mirror's current text, in/mam-ws-intro/ and in/mam-ws-intro-en/, with nothing corrected.  As on
the edition's other pages, an abbreviation has true gershayim or a true geresh, and a quotation has
guillemets for typed signs (gershayim.py and typed_marks.py).

THE TWO SIDES ARE PARALLEL VERSIONS, not a text and its translation.  Which English section
goes with which Hebrew one is in in/mam-ws-intro-en-section-map.json, whose lint holds it to
both mirrors.  A row of a section's table is a paragraph or an item of a list, so that the two
sides stay level, where both sides have the same kinds of them in the same order.  Where they
do not, the section is one row.

DISPATCH IS CLOSED.  Markup that this module does not name raises, as inline.py's does.  It
does not use inline.py's renderer, which holds an English text to the edition's own rules, such
as a name for every Hebrew term.
"""

import calendar
import dataclasses
import datetime
import itertools
import json
import re

import mwparserfromhell
from mwparserfromhell import nodes

from mam_intro import contents_page, gershayim, inline, markup, typed_marks
from mb_author import author
from mb_cmn import he_wikisource_url, paths, shrink, site_links, uni_denorm
from mb_cmn.url_percent import pct_fragment, pct_path_component
from mb_misc import mam_attribution, mb_html
from ws import ws_intro_en_section_map as section_map

_SLUG = "summary"
_SIDES = ("he", "en")
_MIRRORS = {"he": "in/mam-ws-intro", "en": "in/mam-ws-intro-en"}

# The lines above each side's first heading: the wikis' own headers, which the page leaves out.
_LEADS = {
    "he": (
        "{{מקרא על פי המסורה}}",
        "{{מבוא למקרא על פי המסורה|תקציר}}",
    ),
    "en": (
        "{{#lst:User:Dovi/Miqra according to the Masorah|miqra template}}",
        "-----",
        "{{c|{{xl|'''[[User:Dovi/Miqra according to the Masorah/Introduction|"
        "Introduction to Miqra according to the Masorah]]'''}}}}",
        "{{c|{{xl|'''Abstract'''}}}}",
        "-----",
    ),
}
# The passages of other pages that the abstract shows, by the line that shows each: the page of
# the same mirror, and the passage's name there.  The English root page has moved since.
_PASSAGES = {
    "he": {
        "{{#קטע:ויקיטקסט:מבוא למקרא על פי המסורה|פרקי המבוא}}": ("root", "פרקי המבוא"),
        "{{#קטע:ויקיטקסט:מבוא למקרא על פי המסורה/נספחים|רשימת המשתתפים}}": (
            "appendices",
            "רשימת המשתתפים",
        ),
        "{{#קטע:ויקיטקסט:מבוא למקרא על פי המסורה/נספחים|יישומים חיצוניים}}": (
            "appendices",
            "יישומים חיצוניים",
        ),
    },
    "en": {
        "{{#lst:User:Dovi/Miqra according to the Masorah/Information about this Edition"
        "|contents}}": ("root", "contents"),
    },
}
_PASSAGE_MARKERS = {
    "he": ("<קטע התחלה=%s/>", "<קטע סוף=%s/>"),
    "en": ("<section begin=%s/>", "<section end=%s/>"),
}
# The marks around what other pages of English Wikisource show of the abstract.
_OWN_MARKERS = {
    "he": (),
    "en": ("<section begin=Abstract/>", "<section end=Abstract/>"),
}
# The line that names the page in the other language, which a wiki shows in its margin.
_INTERLANGUAGE_RE = {"he": r"\[\[en:[^\[\]|]+\]\]", "en": r"\[\[he:[^\[\]|]+\]\]"}
_REFERENCES = "<references/>"

# The wiki that a link's prefix names, on each side.  A link with none stays on its own wiki.
_HOSTS = {
    "he": {
        ":en:": "en.wikisource.org",
        ":commons:": "commons.wikimedia.org",
    },
    "en": {
        ":s:he:": "he.wikisource.org",
        ":he:": "he.wikisource.org",
        ":commons:": "commons.wikimedia.org",
        ":w:": "en.wikipedia.org",
    },
}
_OWN_HOSTS = {"he": "he.wikisource.org", "en": "en.wikisource.org"}
_OWN_PAGE_RE = {"he": "(?:(?:ויקיטקסט|משתמש):.+|[א-ת][^:]*)", "en": "User:.+"}
# A word of prose whose one mark is a possessive's mappiq.  It is no quotation.
_MAPPIQ_ONLY_RE = re.compile("[א-ת]+ה\N{HEBREW POINT DAGESH OR MAPIQ}")
# The English is its author's own wording, so the lint on plurals of Hebrew words leaves it
# alone (doc/hebrew-name-plurals.md).
_SIDE_ATTR = {
    "he": {"lang": "he"},
    "en": {"data-hebrew-plural-ok": "Avi Kadish's own words"},
}
_HEADING_MAKERS = {
    2: mb_html.heading_level_2,
    3: mb_html.heading_level_3,
    4: mb_html.heading_level_4,
}


class AbstractError(Exception):
    """The abstract's wikitext has something that this module does not recognize."""


@dataclasses.dataclass(frozen=True)
class _Unit:
    """A paragraph, a list's item ("item", with its number, or "bullet") or the footnotes.

    page is the title of the wiki page that the text is from.
    """

    kind: str
    page: str
    text: str = ""
    number: int | None = None


@dataclasses.dataclass(frozen=True)
class _Section:
    """A section of one side: its heading's name and its wikitext, its level and its units."""

    name: str
    heading: str
    level: int
    units: tuple[_Unit, ...]


def gen_html_file():
    """Write the page and return its path."""
    out_dir = paths.gh_pages_dir() / "mam-intro"
    css_hrefs = tuple(
        site_links.site_href_from_folder("mam-intro", target)
        for target in (
            "document.css",
            "MAM-with-doc/misc/style.css",
            "mam-intro/style.css",
        )
    )
    fname, _title = author.he_en_gen_html_file(
        __file__,
        (out_dir, css_hrefs),
        "abstract.html",
        f"{contents_page.TITLE}: abstract",
        _body(),
        "wide",
        finish=lambda text: contents_page.with_arrow_links(text, "abstract.html"),
    )
    return out_dir / fname


def _body():
    manifests = {side: _read_manifest(side) for side in _SIDES}
    sections = {side: _sections(side, manifests[side]) for side in _SIDES}
    pairs = _pairs(sections)
    hrefs = {side: {} for side in _SIDES}
    ids = [_section_id(english.name) for _hebrew, english in pairs]
    if len(set(ids)) != len(ids):
        raise AbstractError(f"two sections have one id: {ids}")
    for pair, section_id in zip(pairs, ids):
        for side, section in zip(_SIDES, pair):
            if section is not None:
                hrefs[side][section.name] = f"#{section_id}"
    renderers = {
        side: _Renderer(side, manifests[side][_SLUG]["title"], hrefs[side])
        for side in _SIDES
    }
    blocks = []
    for pair, section_id in zip(pairs, ids):
        blocks.extend(_section(renderers, pair, section_id))
    return [
        contents_page.link_back(),
        _heading(mb_html.heading_level_1, ["תקציר"], ["Abstract"]),
        mb_html.para(
            "Avi Kadish wrote this abstract of the Introduction to MAM in both languages."
            " Each side has the author’s own words, unchanged. They are two versions of one"
            " text, so a sentence on one side may have no match on the other."
        ),
        _about(manifests),
        *blocks,
    ]


def _about(manifests):
    hebrew, english = (manifests[side][_SLUG] for side in _SIDES)
    he_title = hebrew["title"].replace(" ", "_")
    sources = (
        (
            "Hebrew Wikisource",
            he_wikisource_url.he_page_url(he_title),
            he_wikisource_url.he_diff_url(hebrew["title"], "prev", hebrew["revid"]),
            hebrew,
        ),
        (
            "English Wikisource",
            _page_url(_OWN_HOSTS["en"], english["title"], ""),
            f"https://{_OWN_HOSTS['en']}/w/index.php?diff=prev&oldid={english['revid']}",
            english,
        ),
    )
    he_source, en_source = (
        [
            mb_html.anchor_h(wiki, url),
            " (",
            mb_html.anchor_h(f"revision {page['revid']}", revision_url),
            f", {_date(page['timestamp'])})",
        ]
        for wiki, url, revision_url, page in sources
    )
    return mb_html.htel_mk(
        "details",
        flex_contents=[
            mb_html.htel_mk("summary", None, "About this page"),
            mb_html.para(
                [
                    "The Hebrew is from ",
                    *he_source,
                    ", and the English is from ",
                    *en_source,
                    ". Links to the introduction’s chapters lead to Wikisource, as they"
                    " do there.",
                ]
            ),
            mb_html.para(
                "The English list of the full introduction’s contents describes a partial"
                " translation on English Wikisource, which is separate from this site’s."
            ),
            mb_html.para(
                [
                    "Both texts are under ",
                    mb_html.anchor_h("CC BY-SA 4.0", mam_attribution.LICENSE_URL),
                    ". Source credit goes to ",
                    mb_html.anchor_h(
                        "Hebrew Wikisource", mam_attribution.ENGLISH_ATTRIBUTION_URL
                    ),
                    ".",
                ]
            ),
        ],
    )


def _pairs(sections):
    """Each section as (Hebrew, English), in order, by the section map.  The Hebrew is None
    where the map says that the English has no Hebrew."""
    entries = [
        entry for entry in section_map.load().pages[_SLUG] if entry.english is not None
    ]
    if [entry.english for entry in entries] != [x.name for x in sections["en"]]:
        raise AbstractError("the section map does not have the English's sections")
    hebrew = iter(sections["he"])
    pairs = []
    for entry, english in zip(entries, sections["en"]):
        if entry.coverage == "none":
            pairs.append((None, english))
            continue
        section = next(hebrew, None)
        names = [counterpart.heading for counterpart in entry.hebrew]
        if section is None or names != [section.name] or section.level != english.level:
            raise AbstractError(f"{english.name!r} goes with {names}, not {section}")
        pairs.append((section, english))
    if left := [section.name for section in hebrew]:
        raise AbstractError(f"Hebrew sections that no English goes with: {left}")
    return pairs


def _section(renderers, pair, section_id):
    """A section's heading and its table."""
    hebrew, english = pair
    texts = (
        renderers[side].text(section.heading, section.units[0].page) if section else ""
        for side, section in zip(_SIDES, pair)
    )
    heading = _heading(_HEADING_MAKERS[english.level], *texts, section_id)
    if [unit.kind for unit in english.units] == ["footnotes"]:
        rows = _side_by_side(*(renderers[side].notes.blocks() for side in _SIDES))
    elif hebrew is None:
        rows = [("", _blocks(renderers["en"], english.units))]
    elif [x.kind for x in hebrew.units] == [x.kind for x in english.units]:
        rows = [
            (_blocks(renderers["he"], [h]), _blocks(renderers["en"], [e]))
            for h, e in zip(hebrew.units, english.units)
        ]
    else:
        rows = [tuple(_blocks(renderers[s], x.units) for s, x in zip(_SIDES, pair))]
    blocks = [heading, author.he_en_table_wct([(None, *row) for row in rows])]
    return [author.he_en_english_only(blocks)] if hebrew is None else blocks


def _side_by_side(hebrew, english):
    if len(hebrew) == len(english):
        return list(zip(hebrew, english))
    return [(hebrew, english)]


def _blocks(renderer, units):
    """Units as paragraphs and lists, each run of a list's items as one list."""
    side_attr = _SIDE_ATTR[renderer.side]
    make = {"item": mb_html.ordered_list, "bullet": mb_html.unordered_list}
    blocks = []
    for kind, group in itertools.groupby(units, key=lambda unit: unit.kind):
        group = list(group)
        texts = [renderer.text(unit.text, unit.page) for unit in group]
        if kind == "paragraph":
            blocks.extend(inline.paragraph(text, side_attr) for text in texts)
            continue
        start = group[0].number
        start_attr = {"start": str(start)} if start not in (None, 1) else {}
        attr = {**side_attr, **start_attr}
        blocks.append(make[kind]([inline.item(text) for text in texts], attr))
    return blocks


def _sections(side, manifest):
    """The sections of one side's abstract."""
    title = manifest[_SLUG]["title"]
    text = _read_page(side, _SLUG)
    for marker in _OWN_MARKERS[side]:
        if text.count(marker) != 1:
            raise AbstractError(f"{marker} is there {text.count(marker)} times")
        text = text.replace(marker, "")
    lead, *rest = section_map.sections(text)
    lead_lines = tuple(x for x in section_map.section_lines(text, lead) if x)
    if lead_lines != _LEADS[side]:
        raise AbstractError(f"the wiki's header has changed: {lead_lines}")
    sections = []
    for section in rest:
        first, *lines = section_map.section_lines(text, section)
        if section is rest[-1]:
            lines = _without_interlanguage_link(side, lines)
        sections.append(
            _Section(
                section.heading,
                first[section.level : -section.level].strip(),
                section.level,
                tuple(_units(side, manifest, lines, title)),
            )
        )
    return sections


def _without_interlanguage_link(side, lines):
    lines = [line for line in lines if line]
    if not lines or not re.fullmatch(_INTERLANGUAGE_RE[side], lines[-1]):
        raise AbstractError(f"no link to the other language at the page's end: {lines}")
    return lines[:-1]


def _units(side, manifest, lines, page):
    """The units of some lines of a wiki page, with the passages of other pages in them."""
    units = []
    before = ""
    for line in lines:
        if line in _PASSAGES[side]:
            slug, name = _PASSAGES[side][line]
            passage = _passage(side, slug, name).split("\n")
            units.extend(_units(side, manifest, passage, manifest[slug]["title"]))
        elif line == _REFERENCES:
            units.append(_Unit("footnotes", page))
        elif line.startswith("#"):
            number = units[-1].number + 1 if before.startswith("#") else 1
            units.append(_Unit("item", page, _item_text(line), number))
        elif line.startswith("*"):
            units.append(_Unit("bullet", page, _item_text(line)))
        elif line:
            if line[0] in ":; =-|!" or line.startswith(("{{#", "{|")):
                raise AbstractError(f"unexpected markup at a line's start: {line}")
            if before and before[0] not in "#*":
                raise AbstractError(f"a paragraph on more than one line: {line}")
            units.append(_Unit("paragraph", page, line))
        before = line
    return units


def _item_text(line):
    if line[1] in "#*:;":
        raise AbstractError(f"a list within a list: {line}")
    return line[1:].strip()


def _passage(side, slug, name):
    """The passage of another page of the mirror that has a name there."""
    begin, end = (re.escape(marker % name) for marker in _PASSAGE_MARKERS[side])
    found = re.findall(f"{begin}(.*?){end}", _read_page(side, slug), re.DOTALL)
    if len(found) != 1:
        raise AbstractError(f"{slug} has {len(found)} passages named {name!r}")
    return found[0]


class _Renderer:
    """Renders one side's wikitext as strings and elements, and collects its footnotes.

    title is the abstract's title on its wiki, and hrefs has the href of each of the side's
    sections, by its heading's name.
    """

    def __init__(self, side, title, hrefs):
        self.side = side
        self.notes = inline.Notes(side)
        self._title = title
        self._hrefs = hrefs

    def text(self, wikitext, page):
        """wikitext, from the wiki page of that title, as a list of strings and elements."""
        return typed_marks.in_parts(self._code(mwparserfromhell.parse(wikitext), page))

    def _code(self, code, page, in_note=False):
        parts = []
        for node in code.nodes:
            contents = _note_contents(node)
            if contents is None:
                parts.extend(self._node(node, page, in_note))
                continue
            if in_note:
                raise AbstractError(f"a note within a note: {node}")
            note = typed_marks.in_parts(self._code(contents, page, in_note=True))
            # The one space that keeps a callout on its text's line, as in the chapters.
            parts.extend(["\N{NO-BREAK SPACE}", self.notes.refer(None, note)])
        return shrink.shrink(parts)

    def _node(self, node, page, in_note):
        if isinstance(node, nodes.Text):
            text = uni_denorm.give_std_mark_order(node.value)
            return self._plain(gershayim.true_in(text))
        if isinstance(node, nodes.Tag) and not node.attributes:
            wrap = {"b": mb_html.bold, "i": mb_html.italic}.get(str(node.tag))
            if wrap is not None:
                return [wrap(self._code(node.contents, page, in_note))]
        if isinstance(node, nodes.Wikilink):
            label = node.title if node.text is None else node.text
            href = self._href(str(node.title), page)
            return [mb_html.anchor_h(self._code(label, page, in_note), href)]
        if isinstance(node, nodes.ExternalLink) and node.brackets and node.title:
            label = self._code(node.title, page, in_note)
            if self.side == "he" and not re.search("[א-ת]", str(node.title)):
                # An English title keeps its quotation marks at its own two ends.
                label = mb_html.bdi(label, {"dir": "ltr"})
            return [mb_html.anchor_h(label, str(node.url))]
        raise AbstractError(f"unexpected markup: {node}")

    def _plain(self, text):
        """Text with each Hebrew phrase in it isolated in an English sentence, and in the
        font for pointed Hebrew if it is pointed."""
        parts = []
        end = 0
        for match in markup.PHRASE_RE.finditer(text):
            parts.extend([text[end : match.start()], self._phrase(match[0])])
            end = match.end()
        return [part for part in [*parts, text[end:]] if part]

    def _phrase(self, phrase):
        are_pointed = {
            markup.is_pointed(word) and not _MAPPIQ_ONLY_RE.fullmatch(word)
            for word in markup.WORD_RE.findall(phrase)
        }
        if len(are_pointed) != 1:
            raise AbstractError(f"a phrase that is pointed only in part: {phrase}")
        if are_pointed == {True}:
            return author.hbo(phrase)
        return phrase if self.side == "he" else author.unpointed(phrase)

    def _href(self, target, page):
        title, _hash_mark, fragment = target.partition("#")
        if not title:
            name = uni_denorm.give_std_mark_order(fragment)
            if name in self._hrefs:
                return self._hrefs[name]
            if page == self._title:
                raise AbstractError(f"a link to no section of the abstract: {target}")
            # In a passage of another page, a link to a section of that page.
            return _page_url(_OWN_HOSTS[self.side], page, fragment)
        for prefix, host in _HOSTS[self.side].items():
            if title.lower().startswith(prefix):
                return _page_url(host, title[len(prefix) :], fragment)
        if not re.fullmatch(_OWN_PAGE_RE[self.side], title):
            raise AbstractError(f"a link to {target!r}")
        return _page_url(_OWN_HOSTS[self.side], title, fragment)


def _note_contents(node):
    """A footnote's wikitext, or None if node is not a footnote."""
    if isinstance(node, nodes.Tag) and str(node.tag) == "ref":
        if node.attributes or node.self_closing:
            raise AbstractError(f"a note with a name: {node}")
        return node.contents
    if isinstance(node, nodes.Template) and str(node.name) == "הערה":
        if [str(param.name) for param in node.params] != ["1"]:
            raise AbstractError(f"unexpected parameters: {node}")
        return node.params[0].value
    return None


def _heading(make, hebrew, english, section_id=None):
    """One heading in both languages, over the two columns, as a chapter's are."""
    attr = {"class": "he-en-heading", **({"id": section_id} if section_id else {})}
    he_attr = {"class": "he-side", "lang": "he", "dir": "rtl"}
    return make(
        [mb_html.span(hebrew, he_attr), mb_html.span(english, {"class": "en-side"})],
        attr,
    )


def _section_id(name):
    return re.sub("[^a-z0-9]+", "-", name.lower()).strip("-")


def _page_url(host, title, fragment):
    title, fragment = (x.replace(" ", "_") for x in (title, fragment))
    if host == _OWN_HOSTS["he"]:
        return he_wikisource_url.he_page_url(title, fragment or None)
    url = f"https://{host}/wiki/{pct_path_component(title, safe='/:')}"
    return f"{url}#{pct_fragment(fragment)}" if fragment else url


def _date(timestamp):
    date = datetime.date.fromisoformat(timestamp[:10])
    return f"{date.day} {calendar.month_name[date.month]} {date.year}"


def _read_page(side, slug):
    path = paths.repo_root() / _MIRRORS[side] / f"{slug}.mediawiki"
    return path.read_text(encoding="utf-8")


def _read_manifest(side):
    path = paths.repo_root() / _MIRRORS[side] / "manifest.json"
    return json.loads(path.read_text(encoding="utf-8"))["pages"]
