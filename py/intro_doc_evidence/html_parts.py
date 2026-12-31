"""The HTML that the pages of gh-pages/intro-doc-evidence/ are made of.

In a string, [[x]] is unpointed Hebrew, which keeps the font of the text around it, and @ITM@ and @CoS@ are
the two books that this site cites in short.  In the English of a transcription <<x>> is a pointed form as
well, and {^11} a raised number.
"""

import html
import re

from accgram import almost_errors_html_shared as cited
from accgram.rtms_report import expand_uxlc_change_ref
from intro_doc_evidence import data
from mam_intro import terms
from mb_cmn import site_links, verse_external_links
from mb_cmn.uni_denorm import give_std_mark_order
from py_html.wlc_utils_html import el_to_str_no_wbr

FOLDER = "intro-doc-evidence"  # below the deploy root
MAQAF = "\N{HEBREW PUNCTUATION MAQAF}"
WHOLE_LINES = 36  # rem; an image of a book that is wider keeps its width on a narrow screen, and scrolls
CLOSE_UP_LETTERS = 5  # rem; how tall the letters stand in a close-up of a manuscript
# titles of books, each before a shorter title that it starts with
TITLES = (
    "The Aleppo Codex of the Bible: A Study of Its Vocalization and Accentuation",
    "The Aleppo Codex of the Bible",
    "The Biblical Text in the Jerusalem Crown Edition and Its Sources in the Masora and Manuscripts",
    "The Biblical Text in the Jerusalem Crown Edition",
    "The Biblical Masorah",
    "New Evidence for the Pentateuch Text in the Aleppo Codex",
    "A Treatise on the Accentuation of the Twenty-One So-Called Prose Books of the Old Testament",
    "Biblia Hebraica Leningradensia",
    "The Leningrad Codex: A Facsimile Edition",
    "Biblia Hebraica Stuttgartensia",
    "Biblia Hebraica Quinta",
    "Biblia Hebraica",
    "Masora Thesaurus",
)
_MARKS = (
    "\N{HEBREW ACCENT ETNAHTA}-\N{HEBREW POINT METEG}\N{HEBREW POINT RAFE}\N{HEBREW POINT SHIN DOT}"
    "\N{HEBREW POINT SIN DOT}\N{HEBREW MARK UPPER DOT}\N{HEBREW MARK LOWER DOT}\N{HEBREW POINT QAMATS QATAN}"
    "\N{HEBREW POINT JUDEO-SPANISH VARIKA}"
)
POINTED = re.compile(f"[{_MARKS}]")
HEBREW = re.compile(
    f"[\N{HEBREW LETTER ALEF}-\N{HEBREW PUNCTUATION GERSHAYIM}{_MARKS}]"
)
# a run of letters and marks, with the no-break space that a mark without a letter stands on, and with the
# stroke of a legarmeh or a paseq that a space sets apart from it.  The dot above a letter of a Masoretic note is
# COMBINING DOT ABOVE, by Ben's policy of 2026-12-30: it is no point, so such a letter keeps the font around it.
_RUN = re.compile(
    f"(?:[\N{HEBREW LETTER ALEF}-\N{HEBREW PUNCTUATION GERSHAYIM}{_MARKS}{MAQAF}\N{COMBINING DOT ABOVE}"
    f"\N{ZERO WIDTH JOINER}\N{COMBINING GRAPHEME JOINER}]|\N{NO-BREAK SPACE}(?=[{_MARKS}]))+"
    "(?:[ \N{NO-BREAK SPACE}\N{THIN SPACE}]\N{HEBREW PUNCTUATION PASEQ})?"
)
_TERMS = {terms.HEBREW[key]: terms.hover(key) for key in terms.HEBREW} | {
    "שוא": "shewa",
    "תחתון": "taḥton",
    "עליון": "ʿelyon",
}


def isolated(text):
    """Hebrew text as HTML, with each pointed run in Taamey D."""

    def run(match):
        found = match[0]
        if POINTED.search(found):
            return f'<bdi lang="hbo">{give_std_mark_order(found)}</bdi>'
        return found

    return _RUN.sub(run, html.escape(text, quote=False))


def _cite(title):
    """A title in italics.  The lints of our prose leave alone one that spells "Masorah" without its last letter."""
    if title[0] == "Masora Thesaurus":
        return f'<cite data-hebrew-plural-ok="the title that the work gives itself">{title[0]}</cite>'
    return f"<cite>{title[0]}</cite>"


def rich(text):
    """A string of the page modules, or a caption, as HTML."""
    text = re.sub("|".join(map(re.escape, TITLES)), _cite, text)
    for short, book in (("@ITM@", cited.itm()), ("@CoS@", cited.cos())):
        text = text.replace(short, el_to_str_no_wbr(book))
    return re.sub(r"\[\[([^\]]+)\]\]", r"<bdi>\1</bdi>", text)


def relinked(markup):
    """The markup with each absolute address of this site made relative to the pages' folder."""
    return re.sub(
        r'href="([^"]+)"',
        lambda m: f'href="{html.escape(site_links.href_in_folder(FOLDER, html.unescape(m[1])))}"',
        markup,
    )


def link(address, words):
    return relinked(f'<a href="{html.escape(address)}">{words}</a>')


# ---------------------------------------------------------------- tables


def _cell(markup):
    """A table's cell; one that is Hebrew alone, verse numbers aside, runs from right to left."""
    words = re.sub(r"<[^>]+>", "", markup)
    alone = HEBREW.search(words) and not re.search("[A-Za-z]", words)
    return f'<td dir="rtl">{markup}</td>' if alone else f"<td>{markup}</td>"


def claims(*rows):
    """Passages in Hebrew and in English.  A row is a heading, a (Hebrew, English) pair, or the Hebrew alone."""
    out = ""
    for row in rows:
        if isinstance(row, str):
            out += f'<tr><th colspan="2" scope="colgroup">{row}</th></tr>\n'
        elif len(row) == 1:
            out += f'<tr><td dir="rtl" colspan="2">{relinked(row[0])}</td></tr>\n'
        else:
            out += f'<tr><td dir="rtl">{relinked(row[0])}</td>{_cell(relinked(row[1]))}</tr>\n'
    return f'<div class="wide"><table class="grid note">\n{out}</table></div>'


def place(passage):
    """The address of a passage: its doc-note's in MAM with doc, or its own in the Introduction.

    Ben decided on 2026-12-29 that a doc-note's link goes to MAM with doc.  Long doc-notes are on a second page
    there, so the address is found each time that the pages are written.
    """
    if "doc_note" in passage:
        return verse_external_links.mam_with_doc_notes_url(*passage["doc_note"])
    return passage["address"]


def passages(slug, name):
    """The passages that passages.json has for a page under a name, each under a heading that links to it."""
    rows = []
    for passage in data.quoted(slug)[name]:
        rows += [link(place(passage), passage["heading"]), *passage["texts"]]
    return claims(*rows)


def both(slug):
    """The passages that disagree."""
    return passages(slug, "both")


def changes(slug):
    """Every passage that would change, as it is and as proposed."""
    rows = []
    for change in data.quoted(slug)["changes"]:
        rows += [link(place(change), change["heading"]) + ", now", change["now"]]
        rows += (
            ["Proposed", change["proposed"]]
            if change["proposed"]
            else ["Proposed: this item is deleted"]
        )
    return claims(*rows)


def made(slug):
    """Every passage that was changed once the question was settled, as it was and as it has been since.

    The heading of a doc-note's passage has no link: MAM with doc shows its new words only after a refresh.
    """
    rows = []
    for change in data.quoted(slug)["made"]:
        heading = change["heading"]
        if "address" in change:
            heading = link(change["address"], heading)
        rows += [f"{heading}, before the change", change["before"]]
        rows += ["After the change", change["after"]]
    return claims(*rows)


def forms(*rows):
    """Pointed forms one above the other, each beside a label."""
    cells = "".join(
        f'<tr><th scope="row">{label}</th><td dir="rtl">{form}</td></tr>\n'
        for label, form in rows
    )
    return f'<div class="wide"><table class="forms">\n{cells}</table></div>'


def in_question(slug, rows):
    """The atoms that a page's question is about, each beside whose it is; MAM's own comes first."""
    named = data.quoted(slug)["forms"]
    assert [name for _, name in rows] and {name for _, name in rows} == set(named), (
        slug,
        set(named),
    )
    return forms(*((rich(label), named[name]) for label, name in rows))


def enlarged(slug, number, words):
    """The one atom that a passage's change is about, as it is and as proposed, enlarged, under some words."""
    change = data.quoted(slug)["changes"][number]
    rows = []
    for label, side in (("Now", change["now"][0]), ("Proposed", change["proposed"][0])):
        marked = re.findall(r"<mark>(.*?)</mark>", side)
        assert len(marked) == 1, (slug, len(marked))
        whole = re.search(
            r'<bdi lang="hbo">[^<]*(?:<span[^>]*>[^<]*</span>[^<]*)*</bdi>', marked[0]
        )
        rows.append(
            (label, whole[0] if whole else f'<bdi lang="hbo">{marked[0]}</bdi>')
        )
    assert rows[0][1] != rows[1][1], slug
    return f"<p>{rich(words)}</p>\n" + forms(*rows)


def table(head, *rows, kind="grid"):
    """A table of prose cells under a row of headings."""
    assert all(len(row) == len(head) for row in rows), [len(row) for row in rows]
    top = "".join(f'<th scope="col">{rich(cell)}</th>' for cell in head)
    body = "".join(
        "<tr>" + "".join(_cell(rich(cell)) for cell in row) + "</tr>\n" for row in rows
    )
    return f'<div class="wide"><table class="{kind}">\n<tr>{top}</tr>\n{body}</table></div>'


def cards(head, *rows, kind):
    """The same, for a table whose rows become cards on a narrow screen, each cell under its heading."""
    top = "".join(f'<th scope="col">{cell}</th>' for cell in head)
    body = ""
    for row in rows:
        assert len(row) == len(head), row
        cells = (
            f'<td data-heading="{name}">{rich(cell)}</td>'
            for name, cell in zip(head, row)
        )
        body += "<tr>" + "".join(cells) + "</tr>\n"
    return f'<table class="grid {kind}">\n<tr>{top}</tr>\n{body}</table>'


def numbered(*items):
    """A function that returns strings of the page modules as a numbered list."""
    return (
        lambda: "<ol>\n"
        + "".join(f"<li>{relinked(rich(item))}</li>\n" for item in items)
        + "</ol>"
    )


# ---------------------------------------------------------------- images


def _raised(markup):
    """Raised numbers and letters.  A Latin letter is isolated, or it would turn the Hebrew between two of them."""
    markup = re.sub(r"\{\^([a-z]+)\}", r"<sup><bdi>\1</bdi></sup>", markup)
    return re.sub(r"\{\^([^}]+)\}", r"<sup>\1</sup>", markup)


def _term(match):
    """An unpointed Hebrew word in a translation; a term has its hover of mam_intro/terms.py."""
    word = match[1]
    if word in _TERMS:
        return (
            f'<abbr class="explained" title="{_TERMS[word]}"><bdi>{word}</bdi></abbr>'
        )
    return f"<bdi>{word}</bdi>"


def _form(match):
    """A pointed form quoted in a translation; all of it has the font of pointed Hebrew."""
    assert POINTED.search(match[1]), ascii(match[1])
    direction = (
        ' dir="rtl"' if set(match[1]) & set(f" ()\N{NO-BREAK SPACE}{MAQAF}") else ""
    )
    return f'<bdi lang="hbo"{direction}>{give_std_mark_order(match[1])}</bdi>'


def _hebrew(text, quoted):
    """A transcription's Hebrew as HTML; a quoted form that has points in some of its atoms alone keeps one font."""
    kept = {}
    for form in sorted(set(quoted), key=lambda form: (-len(form), form)):
        atoms = [
            atom
            for atom in re.split(f"[ {MAQAF}\N{NO-BREAK SPACE}]+", form)
            if HEBREW.search(atom)
        ]
        if len({bool(POINTED.search(atom)) for atom in atoms}) > 1 and form in text:
            key = f"@{len(kept)}@"
            kept[key] = f'<bdi lang="hbo">{give_std_mark_order(form)}</bdi>'
            text = text.replace(form, key)
    markup = isolated(text)
    for key, form in kept.items():
        markup = markup.replace(key, form)
    return _raised(markup)


def transcribed(name):
    """The passage that an image shows, as a row of claims, or None.

    A passage that has only words of the Bible has no translation, so its row is the Hebrew alone.  One whose line
    runs from left to right in its book, as in the appendix of an English edition, does so here too.
    """
    entry = data.transcription(name)
    if entry is None:
        return None
    entries = entry.get("entries")
    quoted = re.findall("<<(.*?)>>", entry.get("en", ""))
    hebrew = _hebrew(("\n" if entries else " ").join(entry["he"]), quoted).replace(
        "\n", "<br>"
    ) + (" […]" if entry.get("goes_on") else "")
    if entry.get("left_to_right"):
        hebrew = f'<bdi dir="ltr">{hebrew}</bdi>'
    if "en" not in entry:
        return (hebrew,)
    english = html.escape(entry["en"], quote=False)
    english = re.sub(r"&lt;&lt;(.*?)&gt;&gt;", _form, english)
    english = _raised(re.sub(r"\[\[([^\]]+)\]\]", _term, english))
    if entries:
        assert " / " in english or len(entry["he"]) == 1, name
        english = english.replace(" / ", "<br>")
    return hebrew, english


def _width(image):
    """The width at which an image is shown, in rem.

    For a close-up of a manuscript images.json has the height of the letters in the image's own pixels, and the
    image is shown so wide that they stand CLOSE_UP_LETTERS tall.  Every other image has a width of its own there.
    """
    if "letters" in image:
        return round(CLOSE_UP_LETTERS * image["size"][0] / image["letters"], 1)
    return image["rem"]


def figure(name):
    """One image: its source, what to look at, the image, and below it its text and any translation.

    The name of a photographed page links to the photograph of the whole page, and the image to its own file.
    An arrow stands outside the image, above or below the place that it points at.
    """
    image = data.image(name)
    wide, high = image["size"]
    what = rich(image["what"])
    if photograph := image.get("photograph"):
        page = data.photograph(photograph)
        assert what.startswith(page["name"]), (name, what)
        what = link(page["address"], page["name"]) + what[len(page["name"]) :]
    alt = html.escape(image.get("alt", image["what"]), quote=True)
    pointers = image.get("pointers", [])
    sides = "".join(f" {side}" for side in sorted({side for side, _ in pointers}))
    arrows = "".join(
        f'<span class="arrow {side}" style="left:{at}%" aria-hidden="true"></span>'
        for side, at in pointers
    )
    width = _width(image)
    shown = (
        f'<div class="shown{sides}" style="width:min(100%,{width}rem)"><a href="img/{name}.jpg">'
        f'<img src="img/{name}.jpg" alt="{alt}" width="{wide}" height="{high}" loading="lazy"></a>{arrows}</div>'
    )
    passage = transcribed(name)
    if not photograph and width > WHOLE_LINES:
        # what has a transcription is Hebrew, so its lines start at the right
        shown = f'<div class="lines"{' dir="rtl"' if passage else ""}>{shown}</div>'
    return (
        f'<figure id="{name}">\n<figcaption><b>{what}.</b> {rich(image["look"])}</figcaption>\n{shown}\n'
        + (claims(passage) + "\n" if passage else "")
        + "</figure>"
    )


# ---------------------------------------------------------------- links


def uxlc_change(ref, remark=""):
    """A UXLC change record; ref is such as 2021.04.01/2020.12.29-1."""
    return link(expand_uxlc_change_ref(ref), f"change {ref.partition('/')[2]}") + (
        f" {remark}" if remark else ""
    )
