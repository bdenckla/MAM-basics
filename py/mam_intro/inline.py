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
from mb_cmn import he_wikisource_url, shrink
from mb_misc import mb_html

_HEBREW_LETTER_RE = re.compile("[א-ת]")
_TERM_RE = re.compile(r"(\$[a-z]\w*)")
_WIKIPEDIA_PREFIX = ":w:en:"
_WIKI_NAMESPACES = "ויקיטקסט", "משתמש"
_HW_CLASSES = {
    "bold": "marked-letter",
    "big": "large-letter",
    "small": "small-letter",
    "parenthesized": "",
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

    def __init__(self, side, chapter_title, section_hrefs):
        self._side = side
        self._chapter_title = chapter_title
        self._section_hrefs = section_hrefs
        self.notes = Notes(side)
        self.terms = set()
        self.sigla = set()
        self.has_corrections = False

    def text(self, prepared):
        """A prepared text as a list of strings and elements."""
        return self._code(mwparserfromhell.parse(prepared), in_note=False)

    def _code(self, code, in_note):
        parts = []
        for node in code.nodes:
            rendered = self._node(node, in_note)
            if _is_note(node):
                _set_off_callout(parts)
            parts.extend(rendered)
        return shrink.shrink(parts)

    def _node(self, node, in_note):
        if isinstance(node, nodes.Text):
            return self._plain(node.value)
        if isinstance(node, nodes.Wikilink):
            if node.text is None:
                raise InlineError(f"a link with no label: {node}")
            title = str(node.title)
            is_reference = _is_verse(title) and verse_refs.he_form(str(node.text))
            wrap = (_verse_link if is_reference else _link)(self._href(title))
            return _around(wrap, self._code(node.text, in_note))
        if isinstance(node, nodes.ExternalLink):
            if not node.brackets or node.title is None:
                raise InlineError(f"an address with no label: {node}")
            return _around(_link(str(node.url)), self._code(node.title, in_note))
        if isinstance(node, nodes.Tag):
            return self._tag(node, in_note)
        if isinstance(node, nodes.Template):
            return self._template(node, in_note)
        raise InlineError(f"unexpected markup: {node}")

    def _tag(self, node, in_note):
        tag = str(node.tag)
        attributes = {str(a.name): str(a.value) for a in node.attributes}
        if tag == "ref" and self._side == "en" and set(attributes) <= {"name"}:
            has_text = not node.self_closing
            return self._note(
                attributes.get("name"), node.contents if has_text else None, in_note
            )
        if tag == "span" and attributes == {"style": "background-color: orange"}:
            return _around(_span("doubt"), self._code(node.contents, in_note))
        if attributes or tag not in ("b", "i", "br"):
            raise InlineError(f"unexpected tag: {node}")
        if tag == "br":
            return [mb_html.line_break()]
        wrap = {"b": mb_html.bold, "i": mb_html.italic}[tag]
        return _around(wrap, self._code(node.contents, in_note))

    def _template(self, node, in_note):
        name = str(node.name)
        given = {str(p.name): p.value for p in node.params}
        if name == "hw" and set(given) == {"1", "2", "3", "4"}:
            return [_word_with_letters_apart(*(str(given[k]) for k in "1234"))]
        if self._side == "he":
            return self._hebrew_template(node, name, given, in_note)
        return self._english_template(node, name, given, in_note)

    def _hebrew_template(self, node, name, given, in_note):
        if name == "הערה" and given and set(given) <= {"שם", "1"}:
            note_name = str(given["שם"]) if "שם" in given else None
            return self._note(note_name, given.get("1"), in_note)
        if name == "קו תחתי" and set(given) == {"1"}:
            return self._underlined(given["1"], in_note)
        if name == "ג" and set(given) == {"1"}:
            return _around(_span("large"), self._code(given["1"], in_note))
        if name == "עוגן" and set(given) == {"1"}:
            # A target for links.  The edition's links go to its sections, and none of them
            # to this.
            return []
        if name == "נוסח" and set(given) == {"1", "2"}:
            return [_emended(given)]
        raise InlineError(f"unexpected template: {node}")

    def _english_template(self, node, name, given, in_note):
        if name == "v" and set(given) in ({"1"}, {"1", "2"}):
            reference = str(given["1"])
            label = verse_refs.label(reference, str(given.get("2", reference)))
            return [_verse_link(verse_refs.href(reference))(label)]
        if set(given) == {"1"}:
            if name == "u":
                return self._underlined(given["1"], in_note)
            if name == "large":
                return _around(_span("large"), self._code(given["1"], in_note))
            if name == "h":
                return [author.unpointed(gershayim.true_in(str(given["1"])))]
        if name == "emended" and set(given) == {"1", "2"}:
            return [_emended(given)]
        if name == "corrected" and set(given) == {"1", "2", "3"}:
            self.has_corrections = True
            explanation = str(given["3"])
            return _around(
                lambda contents: _explained(contents, explanation),
                self._code(given["1"], in_note),
            )
        raise InlineError(f"unexpected template: {node}")

    def _note(self, name, contents, in_note):
        if in_note:
            raise InlineError(f"a note within a note: {contents}")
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

    def _href(self, target):
        page, hash_mark, fragment = target.partition("#")
        fragment = fragment.replace("_", " ")
        if page in ("", self._chapter_title) and hash_mark:
            if fragment not in self._section_hrefs:
                raise InlineError(f"a link to no section of the page: {target!r}")
            return self._section_hrefs[fragment]
        if page.startswith(_WIKIPEDIA_PREFIX) and not hash_mark:
            title = page[len(_WIKIPEDIA_PREFIX) :]
            if not re.fullmatch(r"\w+", title, re.ASCII):
                raise InlineError(f"an article to spell out in an address: {title!r}")
            return f"https://en.wikipedia.org/wiki/{title}"
        namespace, colon, _rest = page.partition(":")
        if not page or (colon and namespace not in _WIKI_NAMESPACES):
            raise InlineError(f"a link to {target!r}")
        # A page's name and its headings' anchors have the wiki's order of marks, which is
        # Unicode's.  markup.prepared has put the text around them in MAM's.
        page, fragment = (
            unicodedata.normalize("NFC", x).replace(" ", "_") for x in (page, fragment)
        )
        return he_wikisource_url.he_page_url(page, fragment or None)

    def _plain(self, text):
        text = gershayim.true_in(text.replace(markup.EQUALS, "="))
        if self._side == "he":
            return [_angled(p) for p in self._hebrew_plain(text)]
        parts = []
        for part in _TERM_RE.split(text):
            if part.startswith("$"):
                parts.append(self._term(part))
            else:
                parts.extend(self._english_plain(part))
        return [_angled(part) for part in parts]

    def _hebrew_plain(self, text):
        parts = []
        for is_siglum, part in sigla.split(text):
            if is_siglum:
                self.sigla.add(part)
                parts.append(explained_siglum(part, "he"))
            else:
                parts.extend(_with_pointed_phrases(part))
        return parts

    def _english_plain(self, text):
        parts = []
        for is_siglum, part in sigla.split(text):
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
    return title.partition("#")[0].endswith("/טעמים")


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


def _emended(given):
    text, explanation = (gershayim.true_in(str(given[k])) for k in "12")
    return _explained(text, explanation)


def explained_siglum(siglum, side):
    """A siglum with its explanation in one side's language."""
    hebrew, english = sigla.EXPANSIONS[siglum]
    if side == "he":
        return _explained(siglum, hebrew)
    return _explained(author.unpointed(siglum), english)


def _word_with_letters_apart(how, before, letters, after):
    if how == "parenthesized":
        inner = f"{before}({letters}){after}"
    else:
        inner = [before, mb_html.span_c(letters, _HW_CLASSES[how]), after]
    return author.hbo(mb_html.flatten(inner))


def _angled(part):
    """part with the angle brackets that markup.py hid from the parser."""
    if not isinstance(part, str):
        return part
    return part.replace(markup.OPEN_ANGLE, "<").replace(markup.CLOSE_ANGLE, ">")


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
    return re.fullmatch(f"[ \N{NO-BREAK SPACE}{markup.PASEQ}]+", between) is not None


def _split_off_paseq(between):
    match = re.match(f"[ \N{NO-BREAK SPACE}]*{markup.PASEQ}", between)
    return (match[0], between[match.end() :]) if match else ("", between)


def _split_off_bearing_space(between, word):
    """The space that bears a point which stands before a word's first letter, apart."""
    if _HEBREW_LETTER_RE.match(word) or word[0] == markup.MAQAF:
        return between, ""
    if not between.endswith(" "):
        raise InlineError(f"a point with nothing to bear it: {word!r}")
    return between[:-1], " "


def _pointed(phrase):
    # A space that bears a point is part of the form.
    attr = {"lt-space-okay": "true"} if phrase.startswith(" ") else None
    return author.hbo(phrase, attr)


def _isolated(phrase):
    """A Hebrew phrase in an English sentence."""
    if markup.is_pointed(phrase):
        return author.hbo(phrase)
    if len(_HEBREW_LETTER_RE.findall(phrase)) == 1 == len(phrase):
        return author.unpointed(phrase)
    raise InlineError(
        f"Hebrew that the English must put in a construct of its own: {phrase!r}"
    )


def _check_no_bare_term(text):
    match = _bare_term_re().search(text)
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
