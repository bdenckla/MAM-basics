"""Write a chapter of the English edition of MAM's introduction as a page facing its Hebrew.

The page is gh-pages/mam-intro/<chapter>.html, by Ben's decision 328-4 of 2026-12-22.  Its
Hebrew is the current mirror's and its English the edition's, and edition.py says which goes
with which.  A row of the page's tables is a unit of the text (markup.py): a paragraph, a
quotation or a top-level item of a list, so that the two sides stay level.  A table of the
text's own is too wide for a column, so each side's stands across the page.

Two sections of a page are not the introduction's: the caveat and "About this page" at its
head, and the lists of terms, sigla and signs at its foot, which a reader on paper needs
because the hovers are not there.
"""

import functools
import hashlib
import itertools
import re
from pathlib import Path

from mam_intro import edition as edition_files
from mam_intro import contents_page, inline, markup, sigla, terms, typed_marks
from mb_author import author
from mb_cmn import he_wikisource_url, paths, provenance, site_links
from mb_misc import mam_attribution, mb_html, styles_authored
from near_aleppo import link_presentation

_OUT_DIR = paths.gh_pages_dir() / "mam-intro"
_CSS_FNAME = "style.css"
_CSS_SOURCE = Path(__file__).with_suffix(".css")
_SITE_FOLDER = inline.SITE_FOLDER
_UNDER_CONSTRUCTION = {"he": "בעבודה", "en": "Under construction"}
_MONTHS = (
    "January February March April May June July August September October November December"
).split()


def write_shared_files():
    """Write what every chapter's page loads from beside it, making the folder if need be."""
    _OUT_DIR.mkdir(exist_ok=True)
    banner = f"/* {provenance.generated_html_comment(__file__)} */\n"
    with open(_OUT_DIR / _CSS_FNAME, "w", encoding="utf-8", newline="\n") as out_fp:
        out_fp.write(banner + _CSS_SOURCE.read_text(encoding="utf-8"))
    styles_authored.make_js_file_for_he_en_view(
        _OUT_DIR / styles_authored.HE_EN_VIEW_JS
    )


def write(py_file, slug):
    """Write a chapter's page for the module that is named for it, and return its path."""
    if found := _edition().disagreements():
        raise ValueError(
            "the English edition does not go with the Hebrew that it follows:\n"
            + "\n".join(found)
        )
    page = _Page(_edition(), slug)
    css_hrefs = tuple(
        site_links.site_href_from_folder(_SITE_FOLDER, target)
        for target in (
            "document.css",
            "MAM-with-doc/misc/style.css",
            f"{_SITE_FOLDER}/{_CSS_FNAME}",
        )
    )
    fname, _title = author.he_en_gen_html_file(
        py_file,
        (_OUT_DIR, css_hrefs),
        f"{slug}.html",
        page.plain_title(),
        page.body(),
        "wide",
        finish=lambda text: _with_arrow_links(text, f"{slug}.html"),
    )
    return _OUT_DIR / fname


def _with_arrow_links(page, fname):
    """page with the site's arrow links (doc/html-styles.md, "Arrow links"), except that a
    footnote's callout, and the mark that leads back to it, keep an underline."""
    return link_presentation.apply(
        page,
        fname,
        css_href=site_links.site_href_from_folder(
            _SITE_FOLDER, f"near-aleppo/{link_presentation.STYLESHEET}"
        ),
        site_directory=_SITE_FOLDER,
        is_unmarked=lambda href: re.match("#(fn|fnref)-", href) is not None,
    )


@functools.lru_cache(maxsize=1)
def _edition():
    return edition_files.Edition()


@functools.lru_cache(maxsize=None)
def _linked_page(slug):
    """A chapter's page for its addresses alone, since rendering a page numbers its notes."""
    return _Page(_edition(), slug)


def _chapter_href(side, slug, name):
    """The address, on one side, of a named place in another chapter of the edition, or of the
    chapter itself with no name, or None where the edition does not have the chapter."""
    return (
        _linked_page(slug).href(side, name) if slug in edition_files.CHAPTERS else None
    )


class _Page:
    """A chapter's page."""

    def __init__(self, edition, slug):
        self._edition = edition
        self._slug = slug
        self._pairs = [p for p in edition.pairs(slug) if p.status != "removed"]
        self._ids = [
            p.english.id if p.english else f"new-{number}"
            for number, p in enumerate(self._pairs, 1)
        ]
        self._titles = edition.titles(slug)
        chapter_title = markup.CHAPTER_TITLES[slug]
        by_side = {
            "he": [p.hebrew.heading for p in self._pairs],
            "en": [(p.followed or p.hebrew).heading for p in self._pairs],
        }
        anchors, self._row_ids = self._anchors()
        self._hrefs = {
            side: {
                **anchors,
                **{
                    markup.section_name(h): f"#{i}" for h, i in zip(headings, self._ids)
                },
            }
            for side, headings in by_side.items()
        }
        self._render = {
            side: inline.Renderer(
                side, chapter_title, hrefs, functools.partial(_chapter_href, side)
            )
            for side, hrefs in self._hrefs.items()
        }

    def href(self, side, name):
        """The address of this page, or of a named place on it, from the edition's folder."""
        if name and name not in self._hrefs[side]:
            raise inline.InlineError(f"{self._slug} has no place named {name!r}")
        return f"{self._slug}.html{self._hrefs[side][name] if name else ''}"

    def _anchors(self):
        """Where each named place within a section stands, and the ids of the rows that have
        one, by section id and the unit's number in the section.  A named place is its row, or,
        where the English is behind the Hebrew or missing, its section.  The first place of a
        name has it, as on the wiki, so a unit whose names all stand earlier has no id: Chapter
        5's Hebrew gives its lists of Psalms and of Proverbs one name (MAM-basics#414).
        """
        hrefs, row_ids = {}, {}
        for pair, section_id in zip(self._pairs, self._ids):
            texts = {"he": pair.hebrew, "followed": pair.followed}
            for text, section in texts.items():
                units = self._edition.units(section, text) if section else ()
                for number, unit in enumerate(units):
                    names = [name for name in unit.anchors if name not in hrefs]
                    if not names:
                        continue
                    row_id = _row_id(pair, section_id, unit, names[0])
                    if row_id:
                        row_ids[section_id, number] = row_id
                    for name in names:
                        hrefs[name] = f"#{row_id or section_id}"
        return hrefs, row_ids

    def plain_title(self):
        """The page's title, for the browser's tab."""
        title = self._titles[0]
        if not re.fullmatch(r"[A-Za-z0-9 .,:;’“”—-]+", title):
            raise ValueError(f"a title with markup in it: {title!r}")
        return title

    def body(self):
        """The contents of the page's <body>, after the view control."""
        title_en, title_followed, title_he = self._titles
        title = _heading(
            mb_html.heading_level_1,
            self._text("he", title_he),
            self._text("en", title_en),
        )
        headings = [
            (pair.hebrew.heading, pair.english.heading if pair.english else _NEW)
            for pair in self._pairs
        ]
        contents = self._contents(headings)
        signs = self._sign_list()
        sections = []
        for pair, section_id, (hebrew, english) in zip(
            self._pairs, self._ids, headings
        ):
            sections.append(
                _heading(
                    _HEADING_MAKERS[pair.hebrew.level],
                    self._text("he", hebrew),
                    self._text("en", english),
                    section_id,
                )
            )
            sections.extend(self._section(pair, section_id))
        footnotes = self._footnotes()
        lists = {
            "terms": self._term_list(),
            "sigla": self._siglum_list(),
            "signs": signs,
        }
        return [
            contents_page.link_back(),
            title,
            *([_behind_note(None)] if title_followed != title_he else []),
            _caveat(),
            _details("About this page", self._about([x for x in lists if lists[x]])),
            _details("Contents", [contents]),
            *sections,
            *footnotes,
            *(block for blocks in lists.values() for block in blocks),
        ]

    def _text(self, side, text):
        return self._render[side].text(markup.prepared(text, side))

    def _section(self, pair, section_id):
        """A section's rows and tables."""
        hebrew = self._edition.units(pair.hebrew, "he")
        if pair.status == "untranslated":
            note = mb_html.para(_NEW, {"class": "behind-note"})
            return [author.he_en_table_wct([(None, self._blocks("he", hebrew), note)])]
        english = self._edition.units(pair.english, "en")
        if pair.status == "behind":
            en_blocks = [_behind_note(pair.english), *self._blocks("en", english)]
            row = (None, self._blocks("he", hebrew), en_blocks)
            return [author.he_en_table_wct([row])]
        blocks = []
        rows, row_ids = [], []
        he_blocks, en_blocks = self._blocks("he", hebrew), self._blocks("en", english)
        for number, (he_unit, he_block, en_block) in enumerate(
            zip(hebrew, he_blocks, en_blocks, strict=True)
        ):
            if he_unit.kind != "table":
                rows.append((None, he_block, en_block))
                row_ids.append(self._row_ids.get((section_id, number)))
                continue
            if rows:
                blocks.append(author.he_en_table_wct(rows, row_ids))
                rows, row_ids = [], []
            # Its direction makes a table that is too wide open at its first column.
            he_attr = {"class": "wide-table he-side", "dir": "rtl"}
            blocks.append(mb_html.div(he_block, he_attr))
            blocks.append(mb_html.div(en_block, {"class": "wide-table en-side"}))
        if rows:
            blocks.append(author.he_en_table_wct(rows, row_ids))
        return blocks

    def _blocks(self, side, units):
        """The units of a section, each as an element.  The items of a list run one way."""
        blocks = []
        for kind, run in itertools.groupby(units, lambda unit: unit.kind):
            run = list(run)
            of_unit = [_is_all_hebrew(" ".join([x.text, *x.children])) for x in run]
            if kind in ("item", "bullet"):
                of_unit = [all(of_unit)] * len(run)
            blocks.extend(map(functools.partial(self._block, side), run, of_unit))
        return blocks

    def _block(self, side, unit, is_all_hebrew):
        render = self._render[side]
        lang = {"lang": "he"} if side == "he" else None
        if side == "en" and is_all_hebrew:
            lang = {"dir": "rtl"}
        if unit.kind == "under construction":
            attr = {**(lang or {}), "class": "under-construction"}
            return mb_html.para(_UNDER_CONSTRUCTION[side], attr)
        if unit.kind == "paragraph":
            return inline.paragraph(render.text(unit.text), lang)
        if unit.kind == "quotation":
            return mb_html.blockquote(inline.paragraph(render.text(unit.text), lang))
        if unit.kind == "table":
            return self._table(side, unit)
        if unit.kind == "image":
            return _image(side, unit, render.text(unit.text))
        make = {"item": mb_html.ordered_list, "bullet": mb_html.unordered_list}
        text = render.text(unit.text)
        children = [inline.item(render.text(child)) for child in unit.children]
        nested = [make[unit.children_kind](children)] if children else []
        attr = {**(lang or {})}
        if unit.number not in (None, 1):
            attr["start"] = str(unit.number)
        return make[unit.kind]([inline.item(text, *nested)], attr or None)

    def _table(self, side, unit):
        rows = []
        for color, cells in unit.rows:
            if color == markup.CAPTION:
                caption = self._render[side].text(cells[0].text)
                rows.append(mb_html.htel_mk("caption", None, inline.item(caption)))
                continue
            attr = {"class": f"tint-{color}"} if color else None
            rows.append(mb_html.table_row([self._cell(side, x) for x in cells], attr))
        attr = {"class": "wiki-table", "dir": "rtl" if side == "he" else "ltr"}
        if side == "he":
            attr["lang"] = "he"
        return mb_html.table(rows, attr)

    def _cell(self, side, cell):
        attr = {"colspan": str(cell.colspan)} if cell.colspan > 1 else {}
        if cell.rowspan > 1:
            attr["rowspan"] = str(cell.rowspan)
        if side == "en" and _is_all_hebrew(cell.text):
            attr["dir"] = "rtl"
        make = mb_html.table_header if cell.is_header else mb_html.table_datum
        contents = inline.item(self._render[side].text(cell.text))
        return make(contents or None, attr or None)

    def _contents(self, headings):
        """The contents list, with the sections of each section under it, each a row with the
        headings' two columns.  A heading's own links are left out, since each entry is a link.
        """
        entries = []
        for pair, section_id, (hebrew, english) in zip(
            self._pairs, self._ids, headings
        ):
            to_he, to_en = (
                [
                    mb_html.anchor_h(
                        self._text(side, markup.without_links(heading)),
                        f"#{section_id}",
                    )
                ]
                for side, heading in (("he", hebrew), ("en", english))
            )
            entries.append((pair.hebrew.level, _heading(mb_html.div, to_he, to_en)))
        return mb_html.unordered_list(_nested(entries), {"class": "contents"})

    def _about(self, lists):
        """The paragraphs about the page.  lists has the ids of the lists at its end."""
        manifest = self._edition.manifest
        chapters = [self._slug]
        for pair in self._pairs:
            for slug, _label in markup.transclusions(pair.hebrew.body, "he"):
                if slug not in chapters:
                    chapters.append(slug)
        sources = []
        for slug in chapters:
            page = manifest[slug]
            number = _CHAPTER_NAMES[slug]
            url = he_wikisource_url.he_page_url(page["title"].replace(" ", "_"))
            revision_url = he_wikisource_url.he_diff_url(
                page["title"], "prev", page["revid"]
            )
            sources.append(
                [
                    mb_html.anchor_h(number, url),
                    " (",
                    mb_html.anchor_h(f"revision {page['revid']}", revision_url),
                    f", {_date(page['timestamp'])})",
                ]
            )
        shown_from_elsewhere = [
            x
            for source in sources[1:]
            for x in (" It shows passages from ", *source, ".")
        ]
        followed = sorted({p.english.date for p in self._pairs if p.english})
        behind = [p for p in self._pairs if p.status != "current"]
        *earlier, last = map(_date, followed)
        dates = f"{', '.join(earlier)} and {last}" if earlier else last
        translation = f"The English follows the Hebrew of {dates}."
        if behind:
            translation += (
                " Where a section’s Hebrew has changed since its English was made, or"
                " has no English yet, a note says so."
            )
        return [
            mb_html.para(
                [
                    "This is a chapter of the Introduction to MAM (Miqra according to the"
                    " Masorah), in Hebrew and in English. The Hebrew is Hebrew"
                    " Wikisource’s ",
                    *sources[0],
                    ".",
                    *shown_from_elsewhere,
                    f" {translation}",
                ]
            ),
            mb_html.para(
                [
                    "The Hebrew text and the English translation are under ",
                    mb_html.anchor_h("CC BY-SA 4.0", mam_attribution.LICENSE_URL),
                    ". Source credit goes to ",
                    mb_html.anchor_h(
                        "Hebrew Wikisource", mam_attribution.ENGLISH_ATTRIBUTION_URL
                    ),
                    ".",
                ]
            ),
            mb_html.para(
                [
                    "In the English, the names of accents, points and other marks, and"
                    " other terms of the Masorah, stay in Hebrew. Point at one to see its"
                    " transliteration. A siglum, such as ",
                    inline.explained_siglum("ל", "en"),
                    ", is the same on both sides. Point at one to see what it stands for,"
                    " in Hebrew on the Hebrew side and in English on the English side.",
                    *_about_lists(lists),
                ]
            ),
            *([_CORRECTIONS_NOTE] if self._render["en"].has_corrections else []),
            *([_ADDED_WORDS_NOTE] if self._render["en"].has_added_words else []),
            *([_ADDED_REMARKS_NOTE] if self._render["en"].has_added_remarks else []),
            mb_html.para(
                "Links to verses lead to Hebrew Wikisource, and links to other chapters"
                " to their pages in this edition."
            ),
        ]

    def _footnotes(self):
        hebrew, english = (self._render[s].notes.blocks() for s in ("he", "en"))
        if all(pair.status == "current" for pair in self._pairs):
            rows = [(None, h, e) for h, e in zip(hebrew, english, strict=True)]
        else:
            # The numbers of the two sides' notes need not agree.
            rows = [(None, hebrew, english)]
        heading = _heading(
            mb_html.heading_level_2, ["הערות"], ["Footnotes"], "footnotes"
        )
        return [heading, author.he_en_table_wct(rows)] if hebrew or english else []

    def _sign_list(self):
        """The signs of the chapter's lists, for the reader of the English, if it has any."""
        items = [self._text("en", _SIGN_TEXTS[name]) for name in _SIGNS[self._slug]]
        contents = [
            mb_html.heading_level_2("Signs", {"id": "signs"}),
            mb_html.unordered_list(items),
        ]
        return [mb_html.div(contents, {"class": "en-side"})] if items else []

    def _term_list(self):
        keys = sorted(self._render["en"].terms, key=terms.romanized)
        if not keys:
            return []
        is_explained = any(key in terms.EXPLANATIONS for key in keys)
        second = "Transliteration or meaning" if is_explained else "Transliteration"
        rows = [
            mb_html.table_row_of_headers(["Term", second]),
            *(
                mb_html.table_row_of_data(
                    [author.unpointed(terms.HEBREW[key]), terms.hover(key)],
                    [{"dir": "rtl"}, None],
                )
                for key in keys
            ),
        ]
        return [
            mb_html.div(
                [
                    mb_html.heading_level_2("Terms", {"id": "terms"}),
                    mb_html.para(
                        "The English of this chapter leaves these terms in Hebrew."
                    ),
                    mb_html.table(rows, {"class": "wiki-table back-matter"}),
                ],
                {"class": "en-side"},
            )
        ]

    def _siglum_list(self):
        used = self._render["he"].sigla | self._render["en"].sigla
        if not used:
            return []
        he_attr = {"class": "he-side", "dir": "rtl", "lang": "he"}
        en_attr = {"class": "en-side"}
        rows = [
            mb_html.table_row(
                [
                    mb_html.table_header(
                        [
                            _side_span("he", ["סימן"]),
                            " ",
                            _side_span("en", ["Siglum"]),
                        ]
                    ),
                    mb_html.table_header("פירוש", he_attr),
                    mb_html.table_header("Meaning", en_attr),
                ]
            ),
            *(
                mb_html.table_row(
                    [
                        mb_html.table_datum(author.unpointed(siglum), {"dir": "rtl"}),
                        mb_html.table_datum(typed_marks.true_in(hebrew), he_attr),
                        mb_html.table_datum(english, en_attr),
                    ]
                )
                for siglum, (hebrew, english) in sigla.EXPANSIONS.items()
                if siglum in used
            ),
        ]
        return [
            _heading(mb_html.heading_level_2, ["סימנים וקיצורים"], ["Sigla"], "sigla"),
            mb_html.table(rows, {"class": "wiki-table back-matter"}),
        ]


_NEW = "Not yet translated"
_CORRECTIONS_NOTE = mb_html.para(
    "In a few places the English corrects a mistake in the Hebrew. Point at the correction"
    " to see what the Hebrew has."
)
_ADDED_WORDS_NOTE = mb_html.para(
    "In a few places the English adds words that the Hebrew does not have. They are in gray,"
    " in square brackets."
)
_ADDED_REMARKS_NOTE = mb_html.para(
    "In a few places the English adds an explanation, a link or an image that the Hebrew"
    " does not have. Each is marked “Added in translation”."
)
_CHAPTER_NAMES = {
    "ch1": "Chapter 1",
    "ch2": "Chapter 2",
    "ch3": "Chapter 3",
    "ch4": "Chapter 4",
    "ch5": "Chapter 5",
    "appendices": "the appendices",
}


_HEADING_MAKERS = {
    2: mb_html.heading_level_2,
    3: mb_html.heading_level_3,
    4: mb_html.heading_level_4,
}


def _about_lists(ids):
    """A sentence on the lists at the end of the page, with a link to each."""
    links = [mb_html.anchor_h(x, f"#{x}") for x in ids]
    if len(links) < 2:
        return (
            [
                " The list of ",
                *links,
                " at the end of the page gives the same explanations.",
            ]
            if links
            else []
        )
    joined = [y for x in links[:-2] for y in (x, ", ")]
    return [
        " The lists of ",
        *joined,
        links[-2],
        " and ",
        links[-1],
        " at the end of the page give the same explanations.",
    ]


def _is_all_hebrew(text):
    """Whether a unit or a cell of the English has only Hebrew to show, such as a verse in
    lines.  What only a hover or a footnote shows does not count, nor do the names in markup
    or what the translation adds.
    """
    text = markup.without_additions(text)
    shown = _NOT_SHOWN_RE.sub("", _HOVER_RE.sub(r"\1", text))
    return bool(re.search("[א-ת]", shown)) and not re.search("[A-Za-z]", shown)


# A text with a hover, whose explanation is its second part.
_HOVER_RE = re.compile(r"\{\{(?:emended|glossed)\|([^{}|]*)\|[^{}]*\}\}")
# A footnote, a tag, an entity, a construct's name, and how a letter is set apart in a word.
_NOT_SHOWN_RE = re.compile(
    r"<ref[^<>]*/>|<ref.*?</ref>|<[^<>]*>|&[a-z]+;|\{\{[a-z ]+(?=[|}])|(?<=\|)[a-z]+:",
    re.DOTALL,
)


def _row_id(pair, section_id, unit, name):
    """The id of the row of a unit that links lead to by a name in the Hebrew, or None where
    the unit has no row of its own."""
    if unit.kind == "table" or pair.status != "current":
        return None
    digest = hashlib.sha256(name.encode()).hexdigest()[:6]
    return f"{section_id}-{digest}"


def _image(side, unit, caption):
    """An image's caption in a frame, and a link to the image."""
    fname, page = unit.image
    url = he_wikisource_url.he_page_url(f"File:{fname}".replace(" ", "_"))
    href = f"{url}?page={page}" if page else url
    link = mb_html.anchor_h(_IMAGE_LINKS[side], href)
    lang = {"lang": "he"} if side == "he" else {}
    return inline.paragraph(
        [*caption, " (", link, ")"], {**lang, "class": "image-caption"}
    )


_IMAGE_LINKS = {"he": "התמונה", "en": "the image"}


def _nested(entries):
    """The items of a list, from (level, element) pairs: each element, and under it a list of
    the deeper ones that follow it."""
    items = []
    while entries:
        level, element = entries[0]
        end = 1
        while end < len(entries) and entries[end][0] > level:
            end += 1
        under = _nested(entries[1:end])
        items.append([element, *([mb_html.unordered_list(under)] if under else [])])
        entries = entries[end:]
    return items


def _date(iso):
    year, month, day = iso[:10].split("-")
    return f"{int(day)} {_MONTHS[int(month) - 1]} {year}"


def _side_span(side, parts):
    return mb_html.span(parts, _side_attr(side))


def _side_attr(side):
    attr = {"class": f"{side}-side"}
    if side == "he":
        attr.update({"lang": "he", "dir": "rtl"})
    return attr


def _heading(make, hebrew, english, section_id=None):
    """One heading in both languages, over the two columns."""
    attr = {"class": "he-en-heading"}
    if section_id is not None:
        attr["id"] = section_id
    return make([_side_span("he", hebrew), _side_span("en", english)], attr)


def _details(summary, contents):
    return mb_html.htel_mk(
        "details", flex_contents=[mb_html.htel_mk("summary", None, summary), *contents]
    )


def _caveat():
    return mb_html.para(
        [
            mb_html.emphasis("AI-generated English translation."),
            " The translation awaits human review.",
        ],
        {"class": "ai-caveat en-side"},
    )


def _behind_note(english):
    """The note on a section, or, where english is None, on the title."""
    text = (
        "The Hebrew has changed since this title was translated."
        if english is None
        else "The Hebrew of this section has changed since it was translated. The English"
        f" follows the Hebrew of {_date(english.date)}."
    )
    return mb_html.para(text, {"class": "behind-note en-side"})


# The signs of a chapter's lists, for the reader of the English: each sign's explanation, in the
# wikitext of the edition's English files, by the name that _SIGNS has for it.
_SIGN_TEXTS = {
    "asterisk": (
        "An asterisk (*) marks the form that our edition has. In a list of points and"
        " accents, where an item gives only the manuscript’s form, it means that our"
        " edition has that form too."
    ),
    "asterisk on a form": "An asterisk (*) marks the form that our edition has.",
    "asterisk on a seder": (
        "In the list of the numbers of the sedarim, an asterisk marks an additional"
        " seder, according to the ancient sources."
    ),
    "exclamation mark": (
        "An exclamation mark (!) marks a form of the manuscript that is an error or"
        " unusual."
    ),
    "exclamation mark on letters too": (
        "An exclamation mark (!) marks a form of the manuscript that is an error or"
        " unusual. In the list of letters, it marks a spelling that goes against the"
        " manuscript’s own Masoretic notes."
    ),
    "question mark": "A question mark (?) marks a form that is in doubt.",
    "number": (
        "A number in square brackets, such as [2], says which of the verse’s"
        " occurrences of the word is meant. An underlined one leads to a footnote."
    ),
    "doubtful background": (
        '<span style="background-color: orange">This background</span> marks a spelling'
        " that the chapter also lists among the doubts and hard decisions."
    ),
    "letter in brackets": (
        "A letter in square brackets directly after א, as in א[ס], is part of the siglum."
    ),
    "colors of the special notes": (
        "In the table of special notes, a red row marks a clear difference in the text of"
        " the letters, an orange one joined words, a yellow one a difference in the"
        " division into parashot, and a green one a special letter."
    ),
    "gray $ketiv": "A word in gray next to a pointed one is the $ketiv, and the other the $qere.",
    "gray $maqaf": (
        "A gray $maqaf is one that our edition adds and the manuscript does not have."
    ),
    "gray for ל": (
        "In a list of the forms of the Aleppo Codex, gray text is that of the Leningrad"
        " Codex, given where the Aleppo Codex is not extant."
    ),
}
# Which signs each chapter has, in the order of its list.
_SIGNS = {
    "ch1": (),
    "ch2": (
        "asterisk on a form",
        "exclamation mark",
        "question mark",
        "gray $ketiv",
        "gray $maqaf",
    ),
    "ch3": (
        "asterisk",
        "asterisk on a seder",
        "exclamation mark on letters too",
        "question mark",
        "number",
        "letter in brackets",
        "colors of the special notes",
    ),
    "ch4": (
        "asterisk",
        "exclamation mark on letters too",
        "question mark",
        "number",
        "doubtful background",
    ),
    "ch5": (
        "asterisk",
        "asterisk on a seder",
        "exclamation mark",
        "question mark",
        "number",
        "gray $ketiv",
        "gray $maqaf",
        "gray for ל",
    ),
    "appendices": (),
}
