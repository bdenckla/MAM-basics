"""Render the text of a unit of MAM's introduction, Hebrew or English, as HTML elements.

The text is a unit's or a heading's, after markup.py's preparation of it, which turns the
constructs that a parser of wikitext cannot see into ones that it can.  One renderer serves
one side, "he" or "en", of one page, and collects that side's footnotes and the terms and
sigla that it met, for the page's tables of them.

DISPATCH IS CLOSED.  A template, a tag, an attribute or a link's target that is not named here
raises, and so does Hebrew that the English has with no construct around it to say what it is.
in/mam-intro-edition/README.md lists the constructs for whoever writes the English.
"""

import re
import unicodedata

import mwparserfromhell
from mwparserfromhell import nodes

from mam_intro import gershayim, markup, sigla, terms, verse_refs
from mb_author import author
from mb_cmn import he_wikisource_url, paths, shrink, site_links, url_percent
from mb_misc import mb_html

# The folder of the edition's pages on the site.
SITE_FOLDER = "mam-intro"
_HEBREW_LETTER_RE = re.compile("[א-ת]")
# Not "[[", which a form in brackets within brackets begins with.
_LEFTOVER_RE = re.compile(r"''|\{\{|\}\}|\[https?://")
_TERM_RE = re.compile(r"(\$[a-z]\w*)")
# Other wikis, by the start of a link's target, in small letters and longest first.
_OTHER_WIKIS = {
    ":w:en:": "en.wikipedia.org",
    "w:en:": "en.wikipedia.org",
    ":wikt:en:": "en.wiktionary.org",
    ":commons:": "commons.wikimedia.org",
    ":wikt:": "he.wiktionary.org",
    ":w:": "he.wikipedia.org",
}
_WIKI_NAMESPACES = frozenset(
    "ויקיטקסט משתמש תבנית עמוד מפתח קובץ קטגוריה ביאור File".split() + ["שיחת משתמש"]
)
# Links of the Hebrew that lead nowhere on the wiki, since the heading has changed or never
# had that name, and the headings that they mean, or "" for the top of the chapter.
_MEANT_HEADINGS = {
    'פרטים בטעמי אמ"ת': 'עיצוב טעמי אמ"ת במהדורתנו',
    "ב. טעם כפול בהברה המוטעמת": "טעם כפול בהברה המוטעמת",
    "צורת השיר המובהקת": 'צורת השיר בכ"א הספרים',
    "מעין צורת השיר": "מעין צורת השיר (לא מובהק)",
    'עיצוב פסוקי אמ"ת במהדורתנו': 'עיצוב פסוקי אמ"ת במהדורתנו: היישום בפועל',
    "סימון הגעיה (המתג)": "מסורת הקוראים בתורה: סימון הגעיה (המתג)",
    "סימון הגעיות במהדורתנו": "נוסח הגעיות במהדורתנו",
    'מסורת הקוראים בנ"ך: חטפים באותיות לא גרוניות': (
        "מסורת הקוראים בנביאים וכתובים: חטפים באותיות לא גרוניות"
    ),
    'מסורת הקוראים בנ"ך: עיצוב כללי לטעמי אמ"ת': (
        'מסורת הקוראים בנביאים וכתובים: עיצוב טעמי אמ"ת'
    ),
    'מסורת הסופרים בנ"ך: נוסח האותיות והתיבות': (
        "מסורת הסופרים בנביאים וכתובים: נוסח האותיות והתיבות בכתר ארם צובה"
    ),
    "איוב": "ספר איוב",
    "חלוקת הפרשות בתורה": "מסורת הסופרים בתורה: חלוקת הפרשות",
    "שחזור חלוקת הפרשות בנביאים וכתובים": (
        "מסורת הסופרים בנביאים וכתובים: חלוקת הפרשות"
    ),
    "נוסח האותיות והתיבות בכתר ארם צובה": (
        "מסורת הסופרים בנביאים וכתובים: נוסח האותיות והתיבות בכתר ארם צובה"
    ),
    'מסורת הקוראים בנ"ך: נוסח הניקוד והטעמים בכתי"ל': (
        'מסורת הקוראים בנביאים וכתובים: מקומות חריגים בנוסח הניקוד והטעמים בכתי"ל'
    ),
    'מסורת הקוראים בנ"ך: נוסח הניקוד והטעמים בכתר ארם צובה': (
        "מסורת הקוראים בנביאים וכתובים: מקומות חריגים בנוסח הניקוד והטעמים בכתר ארם צובה"
    ),
    "ספרות המסורה וחומר נוסף": "ספרות המסורה וכלי עזר",
    'מהו "מִקְרָא"?': 'תורה שבכתב או שבעל־פה: מהו "מִקְרָא"?',
    "מגבלה טכנית": "יישור משני הצדדים",
    "שני ערכים מנוגדים בתוך מהדורת ברויאר": "שני ערכים מנוגדים בתוך מהדורות ברויאר",
    # The list for Kohelet, of which Chapter 5's note speaks.
    "תביר ומרכא": "מגילת קֹהלת",
    # The appendices have no section on the metegs of the Torah.
    "געיות (מתגים) בתורה": "",
    "ניווט וסימני ניווט": (
        "ויקיטקסט:מבוא למקרא על פי המסורה/פרק ב"
        "#ניווט בתוך ספרי המקרא לפי פרקים ופסוקים ונושאים"
    ),
}
_SPAN_CLASSES = {x: f"color-{x}" for x in ("gray", "red", "orange", "yellow", "green")}
_SPAN_CLASSES["smaller"] = "smaller"
_ENTITIES = "amp", "thinsp", "nbsp"
_HW_CLASSES = {
    "bold": "marked-letter",
    "big": "large-letter",
    "small": "small-letter",
    "suspended": "suspended-letter",
    "gray": "color-gray",
}


class InlineError(Exception):
    """A unit's text has something that this module does not recognize."""


class Notes:
    """One side's footnotes, numbered in the order in which the text first refers to them."""

    def __init__(self, side):
        self._side = side
        self._contents = []
        self._times = []
        self._named = {}

    def refer(self, name, contents):
        """The callout of a note.  It stands on the text's own baseline and at its size, by
        Ben's decision of 2026-12-22 (doc/PLAN-english-intro.md).

        name is the note's, or None.  contents is None where the text only names a note that
        it gives elsewhere.
        """
        number = self._named.get(name) if name is not None else None
        if number is None:
            self._contents.append(None)
            self._times.append(0)
            number = len(self._contents)
            if name is not None:
                self._named[name] = number
        if contents is not None:
            if self._contents[number - 1] is not None:
                raise InlineError(f"the note {name!r} is given twice")
            self._contents[number - 1] = contents
        self._times[number - 1] += 1
        return self._mark(number, self._times[number - 1])

    def _mark(self, number, time):
        if time == 1:
            return author.he_en_footnote_ref(number, f"[{number}]", self._side)
        attr = {
            "id": f"fnref-{self._side}-{number}-{time}",
            "href": f"#fn-{self._side}-{number}",
        }
        return mb_html.anchor(f"[{number}]", attr)

    def blocks(self):
        """Each note as a paragraph that opens with its mark."""
        missing = [n for n, x in enumerate(self._contents, 1) if x is None]
        if missing:
            raise InlineError(f"notes that the text names and never gives: {missing}")
        return [
            paragraph(
                [
                    author.he_en_footnote_mark(number, f"[{number}]", self._side),
                    " ",
                    *contents,
                ]
            )
            for number, contents in enumerate(self._contents, 1)
        ]


class Renderer:
    """Renders one side of one page.

    section_hrefs maps a Hebrew heading of the page's own chapter to its section's href on
    the page, and chapter_title is that chapter's title on Hebrew Wikisource.
    """

    def __init__(self, side, chapter_title, section_hrefs, chapter_href=None):
        """chapter_href(slug, name) is the address of a named place in another chapter, or None
        where the edition does not have the chapter, which leaves the link to the wiki.
        """
        self._side = side
        self._chapter_title = chapter_title
        self._section_hrefs = section_hrefs
        self._chapter_href = chapter_href or (lambda _slug, _name: None)
        self.notes = Notes(side)
        self.terms = set()
        self.sigla = set()
        self.has_corrections = False
        self.has_additions = False

    def text(self, prepared):
        """A prepared text as a list of strings and elements."""
        return self._code(mwparserfromhell.parse(prepared), in_note=False)

    def _code(self, code, in_note, is_rtl=False, beside=("", "")):
        """code's strings and elements.  beside is what stands before and after its element."""
        parts = []
        nodes_beside = zip(["", *code.nodes], [*code.nodes[1:], ""])
        for node, (before, after) in zip(code.nodes, nodes_beside):
            if isinstance(node, nodes.Text):
                is_whole = len(code.nodes) == 1 and not _is_part_of_word(*beside)
                rendered = self._plain(node.value, is_whole)
            else:
                rendered = self._node(node, in_note, (str(before), str(after)))
            if _is_note(node):
                _set_off_callout(parts)
            parts.extend(rendered)
        parts = shrink.shrink(parts)
        if self._side == "he" or is_rtl:
            return parts
        return _with_whole_quotations(parts)

    def _node(self, node, in_note, beside):
        if isinstance(node, nodes.Wikilink):
            title = str(node.title)
            label = title if node.text is None else str(node.text)
            is_reference = _is_verse(title) and verse_refs.he_form(label)
            wrap = (_verse_link if is_reference else _link)(self._href(title))
            if node.text is None:
                return [wrap(self._target_as_label(title))]
            return _around(wrap, self._code(node.text, in_note))
        if isinstance(node, nodes.ExternalLink):
            # An address of this site is relative, as on every page of it.
            link = _link(site_links.href_in_folder(SITE_FOLDER, str(node.url)))
            if not node.brackets:
                return [link(str(node.url))]
            if node.title is None:
                raise InlineError(f"an address with no label: {node}")
            return _around(link, self._code(node.title, in_note))
        if isinstance(node, nodes.Tag):
            return self._tag(node, in_note, beside)
        if isinstance(node, nodes.Template):
            return self._template(node, in_note)
        if isinstance(node, nodes.HTMLEntity) and str(node.value) in _ENTITIES:
            return [node.normalize()]
        raise InlineError(f"unexpected markup: {node}")

    def _tag(self, node, in_note, beside):
        tag = str(node.tag)
        attributes = {str(a.name): str(a.value) for a in node.attributes}
        if tag == "ref" and set(attributes) <= {"name"}:
            has_text = not node.self_closing
            return self._note(
                attributes.get("name"), node.contents if has_text else None, in_note
            )
        if tag == "span" and attributes == {"style": "background-color: orange"}:
            return _around(_span("doubt"), self._code(node.contents, in_note))
        if tag == "div" and attributes == {"dir": "LTR"} and self._side == "he":
            # A quotation in English within the Hebrew.
            attr = {"class": "ltr-quotation", "dir": "ltr", "lang": "en"}
            contents = self._code(node.contents, in_note)
            return _around(lambda inner: mb_html.span(inner, attr), contents)
        if attributes or tag not in ("b", "i", "br", "sup", "code"):
            raise InlineError(f"unexpected tag: {node}")
        if tag == "br":
            return [mb_html.line_break()]
        wrap = {
            "b": mb_html.bold,
            "i": mb_html.italic,
            "sup": mb_html.sup,
            "code": mb_html.code,
        }[tag]
        return _around(wrap, self._code(node.contents, in_note, beside=beside))

    def _template(self, node, in_note):
        name = str(node.name)
        given = {str(p.name): p.value for p in node.params}
        if name == "hw":
            pieces = [str(x).partition(":")[::2] for x in given.values()]
            return [_word_with_letters_apart(pieces)]
        if name == "siglum" and set(given) == {"1", "2"}:
            base, raised = gershayim.true_in(str(given["1"])), str(given["2"])
            siglum = sigla.with_superscript(base, raised)
            self.sigla.add(siglum)
            return [explained_siglum(siglum, self._side, [base, mb_html.sup(raised)])]
        if name == "literal" and set(given) == {"1"}:
            hidden = str(given["1"])
            has_hebrew = _HEBREW_LETTER_RE.search(markup.literal_text(hidden))
            attr = {"class": "literal", "dir": "rtl" if has_hebrew else "ltr"}
            return [mb_html.bdi(_literal(hidden), attr)]
        if name in _SPAN_CLASSES and set(given) == {"1"}:
            contents = self._code(given["1"], in_note)
            if name == "smaller" and all(map(_is_note, given["1"].nodes)):
                return contents
            return _around(_span(_SPAN_CLASSES[name]), contents)
        if name in ("big", "small") and set(given) == {"1"}:
            # More than letters of one word, such as a word with its paseq.
            return _around(_span(_HW_CLASSES[name]), self._code(given["1"], in_note))
        if name == "source" and set(given) in ({"1"}, {"1", "2"}):
            label = self._code(given["2" if "2" in given else "1"], in_note)
            if "2" in given:
                label = _around(_link(self._href(str(given["1"]))), label)
            return ["(", *label, ")"]
        if name in ("kq", "qk") and set(given) == {"1", "2"}:
            ketiv = _span("color-gray")([author.unpointed(str(given["1"]))])
            qere = self._code(given["2"], in_note)
            pair = [ketiv, " ", *qere] if name == "kq" else [*qere, " ", ketiv]
            return [mb_html.bdi(pair, {"dir": "rtl"})]
        if name == "glossed" and set(given) == {"1", "2"}:
            return [_emended(given)]
        if re.fullmatch("ר[1-4]", name) and not given:
            indent = mb_html.span("", {"class": f"indent-{name[1]}"})
            return [mb_html.line_break(), indent]
        if self._side == "he":
            return self._hebrew_template(node, name, given, in_note)
        return self._english_template(node, name, given, in_note)

    def _hebrew_template(self, node, name, given, in_note):
        if name == "הערה" and given and set(given) <= {"שם", "1"}:
            note_name = str(given["שם"]) if "שם" in given else None
            return self._note(note_name, given.get("1"), in_note)
        if name == "הערה" and len(node.params) == 1:
            # An equals sign in the note makes the wiki take what stands before it for a
            # parameter's name.  The edition shows the note whole.
            whole = mwparserfromhell.parse(str(node.params[0]))
            return self._note(None, whole, in_note)
        if name == "קו תחתי" and set(given) == {"1"}:
            return self._underlined(given["1"], in_note)
        if name == "ג" and set(given) == {"1"}:
            return _around(_span("large"), self._code(given["1"], in_note))
        if name == "נוסח" and set(given) == {"1", "2"}:
            return [_emended(given)]
        if name == "עם-ניקוד" and set(given) == {"1"}:
            return self._code(given["1"], in_note)
        raise InlineError(f"unexpected template: {node}")

    def _english_template(self, node, name, given, in_note):
        if name == "v" and set(given) in ({"1"}, {"1", "2"}):
            reference = str(given["1"])
            label = given.get("2", mwparserfromhell.parse(reference))
            verse_refs.label(reference, str(label))
            wrap = _verse_link(verse_refs.href(reference))
            return _around(wrap, self._code(label, in_note))
        if set(given) == {"1"}:
            if name == "u":
                return self._underlined(given["1"], in_note)
            if name == "large":
                return _around(_span("large"), self._code(given["1"], in_note))
            if name == "h":
                return [_whole_hebrew(given["1"])]
            if name == "rtl":
                contents = self._code(given["1"], in_note, is_rtl=True)
                return _around(lambda x: mb_html.bdi(x, {"dir": "rtl"}), contents)
        if name == "emended" and set(given) == {"1", "2"}:
            return [_emended(given)]
        if name == "corrected" and set(given) == {"1", "2", "3"}:
            self.has_corrections = True
            note = str(given["3"])
            return _around(
                lambda contents: _corrected(contents, note),
                self._code(given["1"], in_note),
            )
        if name == "added" and len(node.params) == 1:
            # The whole parameter, since an address in it may have an equals sign.
            contents = self._addition(str(node.params[0]))
            return [_added([f"[{_ADDED}: ", *contents, "]"])]
        if name == "added image" and set(given) == {"1", "2", "3"}:
            src = _image_on_site(_only_text(given["1"]))
            image = mb_html.img({"src": src, "alt": _only_text(given["2"])})
            caption = _added([f"{_ADDED}: ", *self._addition(str(given["3"]))])
            return [mb_html.span([image, caption], {"class": "added-image"})]
        raise InlineError(f"unexpected template: {node}")

    def _addition(self, wikitext):
        """The text of something that only the English has."""
        self.has_additions = True
        # A footnote in it would have none beside it in the Hebrew, so it raises.
        contents = _stripped(self._code(mwparserfromhell.parse(wikitext), in_note=True))
        if not contents:
            raise InlineError("an addition with nothing in it")
        return contents

    def _note(self, name, contents, in_note):
        if in_note:
            raise InlineError(f"a note within a note or an addition: {contents}")
        if contents is None:
            if name is None:
                raise InlineError("a reference to a note with neither name nor text")
            return [self.notes.refer(name, None)]
        rendered = _stripped(self._code(contents, in_note=True))
        return [self.notes.refer(name, rendered)]

    def _underlined(self, contents, in_note):
        if markup.is_pointed(str(contents)):
            raise InlineError(f"pointed Hebrew underlined: {contents}")
        return _around(_span("underlined"), self._code(contents, in_note))

    def _target_as_label(self, target):
        """What a link with no label shows: the name of its target."""
        text = gershayim.true_in(target.removeprefix(":"))
        if self._side == "he" or not _HEBREW_LETTER_RE.search(text):
            return text
        return author.unpointed(text)

    def _href(self, target):
        if target.startswith("#ויקיטקסט:"):
            target = target.removeprefix("#")
        page, hash_mark, fragment = target.partition("#")
        fragment = fragment.replace("_", " ")
        if page in ("", self._chapter_title) and hash_mark:
            # A heading that the wiki has renamed is still a heading of the followed Hebrew, and
            # so of the English side, until the English is brought up to date.
            if fragment not in self._section_hrefs:
                fragment = _MEANT_HEADINGS.get(fragment, fragment)
            if "#" in fragment:
                return self._href(fragment)
            if fragment not in self._section_hrefs:
                raise InlineError(f"a link to no section of the page: {target!r}")
            return self._section_hrefs[fragment]
        for prefix, host in _OTHER_WIKIS.items():
            if page.lower().startswith(prefix):
                return _other_wiki_url(host, page[len(prefix) :], fragment)
        if page.startswith("../"):
            page = self._chapter_title.rpartition("/")[0] + page.removeprefix("..")
        page = page.removeprefix(":")
        if slug := markup.chapter_slug(page):
            fragment = _MEANT_HEADINGS.get(fragment, fragment)
            if "#" in fragment:
                return self._href(fragment)
            if href := self._chapter_href(slug, fragment):
                return href
        namespace, colon, _rest = page.partition(":")
        if not page or (colon and namespace not in _WIKI_NAMESPACES):
            raise InlineError(f"a link to {target!r}")
        # A page's name and its headings' anchors have the wiki's order of marks, which is
        # Unicode's.  markup.prepared has put the text around them in MAM's.
        page, fragment = (
            unicodedata.normalize("NFC", x).replace(" ", "_") for x in (page, fragment)
        )
        return he_wikisource_url.he_page_url(page, fragment or None)

    def _plain(self, text, is_whole_element):
        if leftover := _LEFTOVER_RE.search(text):
            raise InlineError(f"wiki markup left as text, {leftover[0]!r}: {text!r}")
        text = gershayim.true_in(text.replace(markup.EQUALS, "="))
        if self._side == "he":
            parts = self._hebrew_plain(text, is_whole_element)
            return [x for part in parts for x in _unhidden(part)]
        parts = []
        for part in _TERM_RE.split(text):
            if part.startswith("$"):
                parts.append(self._term(part))
            else:
                parts.extend(self._english_plain(part, is_whole_element))
        return [x for part in parts for x in _unhidden(part)]

    def _hebrew_plain(self, text, is_whole_element):
        parts = []
        for is_siglum, part in sigla.split(text, is_whole_element):
            if is_siglum:
                self.sigla.add(part)
                parts.append(explained_siglum(part, "he"))
            else:
                parts.extend(_with_pointed_phrases(part))
        return parts

    def _english_plain(self, text, is_whole_element):
        parts = []
        for is_siglum, part in sigla.split(text, is_whole_element):
            if is_siglum:
                self.sigla.add(part)
                parts.append(explained_siglum(part, "en"))
                continue
            _check_no_bare_term(part)
            end = 0
            for match in markup.PHRASE_RE.finditer(part):
                parts.append(part[end : match.start()])
                parts.append(_isolated(match[0]))
                end = match.end()
            parts.append(part[end:])
        return parts

    def _term(self, key):
        if key not in terms.HEBREW:
            raise InlineError(f"no term {key!r}")
        self.terms.add(key)
        return _explained(author.unpointed(terms.HEBREW[key]), terms.romanized(key))


def paragraph(parts, attr=None):
    """A paragraph, without the spaces at the ends of its text."""
    return mb_html.para(_stripped(parts), attr)


def item(parts, *blocks):
    """The contents of a list's item: its text, and any blocks after it."""
    return [*_stripped(parts), *blocks]


def _stripped(parts):
    parts = shrink.shrink(list(parts))
    if parts and isinstance(parts[0], str):
        parts[0] = parts[0].lstrip(" ")
    if parts and isinstance(parts[-1], str):
        parts[-1] = parts[-1].rstrip(" ")
    return [part for part in parts if part != ""]


def _around(wrap, parts):
    """parts in the element that wrap makes, with the spaces at their ends outside it."""
    parts = list(parts)
    inner = _stripped(parts)
    if not inner:
        raise InlineError("an element with nothing in it")
    lead = isinstance(parts[0], str) and parts[0].startswith(" ")
    trail = isinstance(parts[-1], str) and parts[-1].endswith(" ")
    return [" " if lead else "", wrap(inner), " " if trail else ""]


def _span(class_name):
    return lambda contents: mb_html.span_c(contents, class_name)


def _link(href):
    return lambda contents: mb_html.anchor_h(contents, href)


def _verse_link(href):
    attr = {"class": "verse", "href": href}
    return lambda contents: mb_html.anchor(contents, attr)


def _is_verse(title):
    """Whether a link of the Hebrew leads to a verse, on its chapter's page of MAM."""
    page = title.partition("#")[0]
    return page.endswith("/טעמים") or bool(re.fullmatch(verse_refs.HE_VERSE_PAGE, page))


def _other_wiki_url(host, title, fragment):
    if title.startswith("https://"):
        # One link has a whole address after the wiki's prefix.
        return title
    title, fragment = (
        unicodedata.normalize("NFC", x).replace(" ", "_") for x in (title, fragment)
    )
    url = f"https://{host}/wiki/{url_percent.pct_path_component(title, safe='/:')}"
    return f"{url}#{url_percent.pct_fragment(fragment)}" if fragment else url


def _is_part_of_word(before, after):
    """Whether an element that holds one letter has a part of a word in it, or of a verse's
    number, such as the bold א of Numbers 26:1 in the Hebrew, by what stands before and after
    it.  A prefix before it, as in “by ל”, does not make it one."""
    is_verse_number = re.search("(?<![א-ת])[א-ת]{1,2},$", before)
    return bool(re.match("[א-ת]", after) or is_verse_number)


def _is_note(node):
    """Whether a node is a footnote or a reference to one, on either side."""
    if isinstance(node, nodes.Tag):
        return str(node.tag) == "ref"
    return isinstance(node, nodes.Template) and str(node.name) == "הערה"


def _set_off_callout(parts):
    """Put before a note's callout the one space that parts it from its text, and that keeps
    the two on one line."""
    if parts and isinstance(parts[-1], str):
        parts[-1] = parts[-1].rstrip(" ")
    parts.append("\N{NO-BREAK SPACE}")


def _explained(contents, explanation):
    """contents with an explanation that a pointer over them shows."""
    return mb_html.abbr(contents, {"class": "explained", "title": explanation})


def _corrected(contents, note):
    """contents with a correction's note.  A term or a siglum in them has an explanation of its
    own, which a pointer over it would show in place of the note, so the note takes it in.
    """
    contents, inner = _without_explanations(contents)
    shown = "; ".join(dict.fromkeys(inner))
    return _explained(contents, f"{shown}. {note}" if shown else note)


def _without_explanations(parts):
    """parts with no explained element round any of them, and the explanations taken off."""
    out, explanations = [], []
    for part in parts:
        if isinstance(part, str):
            out.append(part)
            continue
        attr = part.get("attr") or {}
        contents, inner = _without_explanations(part.get("contents") or ())
        if part["_htel_tag"] == "abbr" and attr.get("class") == "explained":
            out.extend(contents)
            explanations.append(attr["title"])
        else:
            out.append({**part, "contents": contents} if contents else part)
        explanations.extend(inner)
    return out, explanations


_ADDED = "Added in translation"


def _added(contents):
    """Words that only the English has, which run left to right even within Hebrew."""
    return mb_html.span(contents, {"class": "added", "dir": "ltr"})


def _only_text(code):
    """The text of a part that can have no markup, such as an image's alt text."""
    text = gershayim.true_in(str(code).replace(markup.EQUALS, "=")).strip()
    has_markup = not all(isinstance(x, nodes.Text) for x in code.nodes)
    if not text or has_markup or _LEFTOVER_RE.search(text) or _TERM_RE.search(text):
        raise InlineError(f"nothing, or markup, where plain text must stand: {text!r}")
    return text


def _image_on_site(target):
    """The address, from the edition's folder, of an image by its path below gh-pages/."""
    root = paths.gh_pages_dir().resolve()
    href = site_links.site_href_from_folder(SITE_FOLDER, target)
    # A path resolves to the letters' true case, which the published site needs.
    path = (root / target).resolve()
    if not path.is_file() or path.relative_to(root).as_posix() != target:
        raise InlineError(f"no such image below gh-pages/: {target!r}")
    return url_percent.pct_path_component(href, safe="/")


def _emended(given):
    text, explanation = (
        gershayim.true_in(str(given[k]).replace(markup.EQUALS, "=")) for k in "12"
    )
    contents = author.hbo(text) if markup.is_pointed(text) else text
    return _explained(contents, explanation.replace("<br>", "; "))


def _whole_hebrew(code):
    """A Hebrew phrase in one element, which may have bold in it.  A phrase with both pointed
    and unpointed words is in the font of the pointed ones."""
    parts = []
    for node in code.nodes:
        is_bold = isinstance(node, nodes.Tag) and str(node.tag) == "b"
        if not is_bold and not isinstance(node, nodes.Text):
            raise InlineError(f"markup in a Hebrew phrase: {node}")
        text = str(node.contents if is_bold else node).replace(markup.EQUALS, "=")
        text = gershayim.true_in(text)
        parts.append(mb_html.bold(text) if is_bold else text)
    contents = _one_or_list(parts)
    words = markup.WORD_RE.findall(str(code))
    if not any(map(markup.is_pointed, words)):
        return author.unpointed(contents)
    if all(map(markup.is_pointed_quotation, words)):
        raise InlineError(f"pointed Hebrew, which needs no {{{{h|...}}}}: {code}")
    return author.hbo(contents)


def explained_siglum(siglum, side, shown=None):
    """A siglum with its explanation in one side's language.  shown is how it stands in the
    text, where that is not as the table has it."""
    shown = shown or siglum
    if "-" in siglum:
        # A line that began with the second part would seem to name another manuscript.
        shown = mb_html.span_c(shown, "unbroken")
    hebrew, english = sigla.EXPANSIONS[siglum]
    if side == "he":
        return _explained(shown, hebrew)
    return _explained(author.unpointed(shown), english)


# What may stand between two pieces of one quotation: spaces, maqaf, paseq, an ellipsis, and
# the brackets that mark a doubtful space.
_WITHIN_QUOTATION_RE = re.compile(
    rf"(?:\s|{markup.MAQAF}|{markup.PASEQ}|\.\.\.|…|\[ \])*"
)


def _with_whole_quotations(parts):
    """parts, with the pieces of each pointed quotation in one right-to-left element.

    A quotation has more than one piece where the source sets a word or a letter in it apart,
    as in bold.  Each piece is isolated for its direction, so an English sentence would show
    the pieces from left to right.
    """
    out = []
    run = []  # The pieces of a quotation so far, with what stands between them.
    after = []  # What stands after the last piece, which may be within the quotation.

    def end_run():
        is_one = len(run) == 1
        out.extend(run if is_one or not run else [mb_html.bdi([*run], {"dir": "rtl"})])
        out.extend(after)
        run.clear()
        after.clear()

    for before, part, following in zip(["", *parts], parts, [*parts[1:], ""]):
        if part in tuple("[]«»") and _is_split_word(before, following):
            raise InlineError(
                "a word with a bracket in it, which needs {{rtl|...}} round it whole:"
                f" {_all_text(before)}{part}{_all_text(following)}"
            )
        if _is_quotation(part):
            run.extend([*after, part])
            after.clear()
        elif run and _WITHIN_QUOTATION_RE.fullmatch(_all_text(part)):
            after.append(part)
        else:
            end_run()
            out.append(part)
    end_run()
    return out


def _is_split_word(before, following):
    """Whether two pieces with a bracket between them are one word, pointed at least in part."""
    pointed = [_is_quotation(x) for x in (before, following)]
    is_hebrew = [x and x["_htel_tag"] == "bdi" for x in (before, following)]
    return any(pointed) and all(map(any, zip(pointed, is_hebrew)))


def _is_quotation(part, in_gray=False):
    """Whether part is a piece of a quotation: pointed Hebrew, or the gray letters beside it."""
    if isinstance(part, str):
        return False
    tag, attr = part["_htel_tag"], part.get("attr") or {}
    if tag == "bdi":
        return attr.get("lang") == "hbo" or attr == {"dir": "rtl"} or in_gray
    if tag not in ("b", "i", "span", "abbr"):
        return False
    in_gray = in_gray or attr.get("class") == "color-gray"
    inner = [x for x in part.get("contents") or () if not _is_between(x)]
    return bool(inner) and all(_is_quotation(x, in_gray) for x in inner)


def _is_between(part):
    return bool(_WITHIN_QUOTATION_RE.fullmatch(_all_text(part)))


def _all_text(part):
    if isinstance(part, str):
        return part
    if part.get("_htel_tag") in ("br", "sup", None):
        return "\N{OBJECT REPLACEMENT CHARACTER}"
    return "".join(map(_all_text, part.get("contents") or ()))


def _word_with_letters_apart(pieces):
    inner = []
    for how, letters in pieces:
        if how == "plain":
            inner.append(letters)
        elif how == "parenthesized":
            inner.append(f"({letters})")
        else:
            inner.append(mb_html.span_c(letters, _HW_CLASSES[how]))
    is_pointed = markup.is_pointed("".join(letters for _how, letters in pieces))
    make = author.hbo if is_pointed else author.unpointed
    return make(mb_html.flatten(shrink.shrink(inner)))


def _literal(hidden):
    """The wikitext that a <nowiki> shows, its pointed words in their own font."""
    parts = _with_pointed_phrases(markup.literal_text(hidden))
    return shrink.shrink([x for x in parts if x])


def _unhidden(part):
    """part with what markup.py hid from the parser, as a list."""
    if not isinstance(part, str):
        return [part]
    part = part.replace(markup.OPEN_ANGLE, "<").replace(markup.CLOSE_ANGLE, ">")
    return _with_gray_maqafs(part)


def _with_gray_maqafs(text):
    parts = []
    for part in text.split(markup.GRAY_MAQAF):
        parts.extend([mb_html.span_c(markup.MAQAF, "color-gray"), part])
    return parts[1:]


def _with_pointed_phrases(text):
    """Hebrew prose, with each run of pointed words in it in the font for pointed Hebrew."""
    parts = []
    phrase = None
    end = 0
    for match in markup.WORD_RE.finditer(text):
        between = text[end : match.start()]
        pointed = markup.is_pointed_quotation(match[0])
        if phrase is not None and pointed and _joins_words(between):
            phrase += between + match[0]
        else:
            if phrase is not None:
                paseq, between = _split_off_paseq(between)
                parts.append(_pointed(phrase + paseq))
                phrase = None
            if pointed:
                between, space = _split_off_bearing_space(between, match[0])
                phrase = space + match[0]
                parts.append(between)
            else:
                parts.extend([between, match[0]])
        end = match.end()
    rest = text[end:]
    if phrase is not None:
        paseq, rest = _split_off_paseq(rest)
        parts.append(_pointed(phrase + paseq))
    parts.append(rest)
    return parts


def _joins_words(between):
    return re.fullmatch(f"[{markup.PASEQ_SPACES}{markup.PASEQ}]+", between) is not None


def _split_off_paseq(between):
    match = re.match(f"[{markup.PASEQ_SPACES}]*{markup.PASEQ}", between)
    return (match[0], between[match.end() :]) if match else ("", between)


def _split_off_bearing_space(between, word):
    """The space that bears a point which stands before a word's first letter, apart."""
    if _HEBREW_LETTER_RE.match(word) or word[0] in (markup.MAQAF, markup.GRAY_MAQAF):
        return between, ""
    if between[-1:] not in (" ", "\N{NO-BREAK SPACE}"):
        # As at the start of a ketiv that has the points of its qere.
        return between, "\N{NO-BREAK SPACE}"
    return between[:-1], between[-1]


def _pointed(phrase):
    # A space that bears a point is part of the form.
    attr = (
        {"lt-space-okay": "true"} if phrase[0] in (" ", "\N{NO-BREAK SPACE}") else None
    )
    return author.hbo(_one_or_list(_with_gray_maqafs(phrase)), attr)


def _one_or_list(parts):
    parts = [x for x in parts if x]
    return parts[0] if len(parts) == 1 else parts


def _isolated(phrase):
    """A Hebrew phrase in an English sentence."""
    if markup.is_pointed(phrase):
        return author.hbo(_one_or_list(_with_gray_maqafs(phrase)))
    if len(_HEBREW_LETTER_RE.findall(phrase)) == 1 == len(phrase):
        return author.unpointed(phrase)
    raise InlineError(
        f"Hebrew that the English must put in a construct of its own: {phrase!r}"
    )


# Names that have a term's word in them: the title of Maimonides' code has "mishneh", and
# Unicode's name for the stress helper of a zarqa has "zarqa".
_NAMES_WITH_TERMS_RE = re.compile("Mishneh Torah|Unicode ZARQA")


def _check_no_bare_term(text):
    match = _bare_term_re().search(_NAMES_WITH_TERMS_RE.sub("", text))
    if match is not None:
        raise InlineError(f"{match[0]!r} stands bare; write it with a $: {text!r}")


def _bare_term_re():
    global _BARE_TERM_RE
    if _BARE_TERM_RE is None:
        spellings = {terms.romanized(key) for key in terms.HEBREW}
        spellings |= {key[1:].replace("_", " ") for key in terms.HEBREW}
        longest_first = sorted(spellings, key=len, reverse=True)
        alternatives = "|".join(re.escape(s) for s in longest_first)
        _BARE_TERM_RE = re.compile(rf"\b(?:{alternatives})s?\b", re.IGNORECASE)
    return _BARE_TERM_RE


_BARE_TERM_RE = None
