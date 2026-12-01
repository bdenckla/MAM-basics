"""Extract the BHLA reader's Psalms entries into a public teaser under gh-pages/bhla/.

The BHLA reader compares Appendix A of the Biblia Hebraica Leningradensia (BHLA) with the
corresponding words of BHL's body (BHLB), with MAM and with the UXLC. It is generated, and
its work continues, in MAM-private's ``masorah-books/bhla-publication/``, whose
``gh-pages/bhl/`` holds the checked pages. This module reads those pages and nothing else of
MAM-private, every time it runs, and copies into this repository only:

1. the entries for the book of Psalms from the three readers, with the selection menus and
   embedded data of each reader recomputed for those entries;
2. the image crops those entries show;
3. the short pages those entries link to that ``SUPPORT`` names, whole; and
4. the reader's index, with its counts recomputed and its other discussions left out.

The index and the three readers each begin with a sentence saying what Appendix A is,
worked into the page's own first paragraph, and then a notice saying that the page is an
extract. Their introductions are made to describe the extract: the MAM reader's summary of
results is recounted, a count of all the appendix's entries is left out, and an example
from outside Psalms is marked as such. The MAM reader's note on when its sources were last
checked is left out. A link to an entry left out becomes plain text, and a link to a page
left out is removed. A link to this site by its address becomes relative, and Appendix A's
own wording is marked where the readers quote it. The pages link the site font's
``SOURCE.txt``, so the font's support files are part of the output too, as
``py_html.taamey_d_assets`` requires.

Every page the reader generates is named below by its role, and an unknown page, an unknown
book, an unexpected heading, or a link this module does not know how to treat raises, so a
change to the reader is noticed here rather than copied blindly.

Before changing anything, each source page is parsed and serialized again unchanged; the
bytes must equal the source's, so that the only differences between the reader and the
teaser are the edits this module makes.
"""

import collections
import json
import re
from html import escape
from html.parser import HTMLParser
from pathlib import Path

from lxml import html

from mb_cmn import paths
from mb_cmn import site_links
from py_html.taamey_d_assets import site_font_assets

BOOK = "Psalms"
SOURCE_PARTS = ("masorah-books", "bhla-publication", "gh-pages", "bhl")
# Ben chose this directory on 2026-12-01, so that the full reader can replace the teaser at
# the same addresses when it is released here.
TEASER_NAME = "bhla"

INDEX = "index.html"
BODY = "body-review.html"
UXLC = "uxlc-review.html"
MAM = "mam-clause-review.html"
READERS = (BODY, UXLC, MAM)
SUPPORT = (
    "null-notation.html",
    "bhl-foreword-xiv-excerpt.html",
    "breuer-cos-9-27-excerpt.html",
    "mam-introduction-ps150-1.html",
)
LEFT_OUT = (
    "accent-grammar.html",
    "color-images.html",
    "daniel-qere.html",
    "immediately-pretonic-meteg.html",
    "metigah-zaqef.html",
    "xolam-before-vav.html",
)
PAGES = (INDEX, *READERS, *SUPPORT)

# Where each reader keeps its entry articles.
ENTRY_XPATH = {
    BODY: "/html/body/article",
    UXLC: "/html/body/main/article",
    MAM: "/html/body/main/article",
}
# The books of the Hebrew Bible, as the readers' entry headings name them.
BOOKS = frozenset(
    (
        "Genesis",
        "Exodus",
        "Leviticus",
        "Numbers",
        "Deuteronomy",
        "Joshua",
        "Judges",
        "1 Samuel",
        "2 Samuel",
        "1 Kings",
        "2 Kings",
        "Isaiah",
        "Jeremiah",
        "Ezekiel",
        "Hosea",
        "Joel",
        "Amos",
        "Obadiah",
        "Jonah",
        "Micah",
        "Nahum",
        "Habakkuk",
        "Zephaniah",
        "Haggai",
        "Zechariah",
        "Malachi",
        "Psalms",
        "Proverbs",
        "Job",
        "Song of Songs",
        "Ruth",
        "Lamentations",
        "Qoheleth",
        "Esther",
        "Daniel",
        "Ezra",
        "Nehemiah",
        "1 Chronicles",
        "2 Chronicles",
    )
)
HEADING = re.compile(r"^\s*(\d+)\s*[·.]\s+(.+?)\s+(\d+):(\d+)")
ENTRY_ID = re.compile(r"^p\d{4}-c\d-\d\d$")
IMAGE = re.compile(r"^assets/images/[0-9a-f]{64}\.(?:webp|png|jpg)$")
COUNT_SUFFIX = re.compile(r"^(.*) \((\d+)\)$")
# Text that must not reach a public page: machine paths, private repositories and scratch
# trees, local servers, privately shared files and e-mail addresses.
PRIVATE = re.compile(
    r"\bfile:|\b[a-z]:[/\\]users|onedrive|gitrepos|mam-private|\.novc\b|claude\.ai"
    r"|localhost|127\.0\.0\.1|drive\.google\.com"
    r"|[a-z0-9._%+-]+@[a-z0-9-]+(?:\.[a-z0-9-]+)*\.[a-z]{2,}",
    re.IGNORECASE,
)

# Wording the readers quote from BHL Appendix A itself. MAM-basics' prose lints leave a
# source's spelling alone inside an element marked as its literal wording
# (py/tests/test_transliterations.py), and the readers do not mark it, so this does.
SOURCE_WORDING = (
    re.compile(r"An open parasha before the word \S+ \(and not after it\)"),
)
SOURCE_WORDING_MARK = "the literal wording of BHL Appendix A"

# Ben asked on 2026-12-01 that the index and each page it links begin with a sentence
# explaining BHL's Appendix A, worked into the page's own introduction. The appendix's title
# and the words quoted from it are from its first page, BHL p. 1229; its editor, publisher
# and year are from the edition's copyright page, p. iv.
APPENDIX_A = (
    "Aron Dotan's <cite>Biblia Hebraica Leningradensia</cite> (BHL; Hendrickson, 2001)"
    " has an important appendix, &ldquo;Appendix A: Manuscript Variants&rdquo;, which"
    " lists &ldquo;readings or apparent readings found in the Leningrad Codex&rdquo; that"
    " BHL does not adopt."
)
BHLB_MEANS = (
    "BHLB means \N{LEFT DOUBLE QUOTATION MARK}BHL body\N{RIGHT DOUBLE QUOTATION MARK}, by"
    " which we mean the part of the book before Appendix A. BHLB includes the elyon"
    " Decalogue cantillations on pages 1227\N{EN DASH}1228, just before Appendix A."
)
# The paragraph that follows each page's h1 in the reader, and the text that follows the
# sentence on Appendix A in its place. A named group may fill the replacement, or be checked
# by ``open_page`` against a count.
OPENING = {
    INDEX: (
        re.escape("BHLA is BHL Appendix A; CBW are the corresponding BHL body words."),
        "Here BHLA is Appendix A, and CBW are the corresponding words of BHL's body, the"
        " part of the book before Appendix A.",
    ),
    BODY: (
        re.escape(f"BHLA is BHL's Appendix A. {BHLB_MEANS}"),
        "We call the appendix BHLA, and this page compares its entries with the"
        f" corresponding words of BHL's body. {BHLB_MEANS}",
    ),
    UXLC: (
        r"These comparisons use (?P<version>UXLC [^()]+ \([^()]+\)) and cover all"
        r" (?P<total>\d+) Appendix A entries\. Each entry compares the corresponding UXLC"
        r" word or phrase with Appendix A; the BHLA/BHLB comparison supplies the printed"
        r" evidence\.",
        "This page compares each entry with the corresponding word or phrase of {version},"
        " a transcription of the Leningrad Codex. The comparison of Appendix A (BHLA) with"
        " BHL's body (BHLB) supplies the printed evidence.",
    ),
    MAM: (
        re.escape(
            f"BHLA means BHL Appendix A. {BHLB_MEANS} IDL-MAM is the implied diplomatic"
            " edition of Leningrad contained in MAM's notes. The primary comparison is"
            " IDL-MAM versus Appendix A."
        ),
        "MAM's notes, too, often say what the Leningrad Codex has, and so contain an"
        " implied diplomatic edition of Leningrad, IDL-MAM. This page's primary comparison"
        f" is IDL-MAM versus Appendix A. BHLA means BHL Appendix A. {BHLB_MEANS}",
    ),
}
# The notice that follows each page's opening paragraph.
NOTICE = {
    INDEX: "These pages show only the {kept} entries for Psalms, numbered {first} to"
    " {last} of Appendix A's {total}.",
    BODY: "This page shows only the {kept} entries for Psalms, numbered {first} to {last}"
    " of Appendix A's {total}.",
    UXLC: "This page shows only the {kept} entries for Psalms, numbered {first} to {last}"
    " of Appendix A's {total}.",
    MAM: "This page shows only the entries for Psalms: {kept} of the {total} with a"
    " primary comparison.",
}
# The body reader's introduction illustrates a kind of comparison with an entry in Genesis.
BODY_EXAMPLE = "For example, at Genesis 43:28, only"
BODY_EXAMPLE_OUTSIDE = (
    "For example, at Genesis 43:28, which this Psalms extract leaves out, only"
)
# The MAM reader's summary of its results. Besides its primary results, an entry's
# ``data-verdict`` can name a difference between BHL's body and MAM's own text, and the
# additional context that the summary's last paragraph counts.
MAM_PRIMARY_ENTRIES = re.compile(r"(\d+) entries with primary comparison results\.")
MAM_UNCOUNTED = frozenset(("bhlb-mam-main", "context"))
MAM_CONTEXT = re.compile(
    r"Additional context: \d+ related statements; \d+ qere source contexts;"
    r" \d+ unattributed or collective contexts\."
)
MAM_CONTEXT_CLASSES = ("source-context", "unattributed-context")


def source_dir() -> Path:
    """The reader's checked pages in MAM-private, which this module requires."""
    path = paths.sibling_repo("MAM-private").joinpath(*SOURCE_PARTS)
    return paths.require_sibling("MAM-private", path)


def teaser_dir() -> Path:
    return paths.gh_pages_dir() / TEASER_NAME


def run(check: bool) -> list[str]:
    """Write the teaser, or with ``check`` compare it with what is written; return a report."""
    source = source_dir()
    found = {p.name for p in source.glob("*.html")}
    expected = {*PAGES, *LEFT_OUT}
    if found != expected:
        raise ValueError(
            "unknown or missing reader pages: "
            f"unexpected {sorted(found - expected)}, missing {sorted(expected - found)}"
        )
    raw = {name: (source / name).read_bytes() for name in PAGES}
    for name, payload in raw.items():
        if serialize(parse(payload)) != payload:
            raise ValueError(
                f"{name}: serializing the unchanged page changes its bytes"
            )
    docs = {name: parse(payload) for name, payload in raw.items()}
    check_hebrew_data(docs[BODY])
    kept, totals, ordinals = select_entries(docs)
    recount_mam_summary(docs[MAM], kept)
    for name in READERS:
        drop_entries(docs[name], ENTRY_XPATH[name], kept)
    counts = {name: len(docs[name].xpath(ENTRY_XPATH[name])) for name in READERS}
    recount_body(docs[BODY])
    recount_uxlc(docs[UXLC])
    edit_index(docs[INDEX], counts, totals)
    report = []
    ids = {name: set(doc.xpath("//@id")) for name, doc in docs.items()}
    for name, doc in docs.items():
        report.extend(edit_links(name, doc, ids, kept))
    relative = sum(relative_site_links(doc) for doc in docs.values())
    report.append(f"{relative} links to this site made relative")
    marked = sum(mark_source_wording(docs[name]) for name in READERS)
    report.append(f"{marked} quotations of Appendix A's wording marked as such")
    values = {"first": min(ordinals), "last": max(ordinals)}
    openings = {
        INDEX: open_page(INDEX, docs[INDEX]),
        BODY: open_page(BODY, docs[BODY]),
        UXLC: open_page(UXLC, docs[UXLC], total=totals[UXLC]),
        MAM: open_page(MAM, docs[MAM]),
    }
    add_notice(INDEX, openings[INDEX], kept=counts[BODY], total=totals[BODY], **values)
    for name in READERS:
        add_notice(
            name, openings[name], kept=counts[name], total=totals[name], **values
        )
    replace_once(BODY, docs[BODY].find("body"), BODY_EXAMPLE, BODY_EXAMPLE_OUTSIDE)
    edit_mam_introduction(docs[MAM], totals[BODY])
    rebuild_hebrew_data(docs[BODY])
    check_hebrew_data(docs[BODY])
    files = {name: serialize(doc) for name, doc in docs.items()}
    images = image_references(docs)
    for image in sorted(images):
        files[image] = (source / image).read_bytes()
    for name in PAGES:
        hit = PRIVATE.search(files[name].decode("utf-8"))
        if hit:
            raise ValueError(f"{name}: private text {hit[0]!r}")
    for name in READERS:
        report.append(f"{name}: {counts[name]} of {totals[name]} entries")
    image_bytes = sum(len(files[image]) for image in images)
    report.append(f"{len(images)} image crops, {image_bytes:,} bytes")
    report.extend(write_or_check(files, site_font_assets(), check))
    return report


def parse(payload: bytes):
    return html.document_fromstring(payload)


def serialize(doc) -> bytes:
    """Serialize as the reader does: lxml's HTML, then its spelling of control codes."""
    text = html.tostring(
        doc, encoding="utf-8", method="html", doctype="<!doctype html>"
    )
    return spell_controls(text + b"\n")


class _ControlSpeller(HTMLParser):
    """Spell CR, LF and TAB as character references where the reader quotes Hebrew.

    The reader quotes its sources' control code points literally. Its serializer writes
    them as references inside start tags and inside elements with a Hebrew-quotation class,
    ``lang="he"`` or ``dir="rtl"``, and their descendants, so that a significant LF or CR
    survives an HTML parser. Script and style contents stay as they are.
    """

    QUOTING_CLASSES = frozenset(
        ("hebrew", "hebrew-note", "unpointed", "source-quotation", "source-clause")
    )
    VOID = frozenset(
        (
            "area",
            "base",
            "br",
            "col",
            "embed",
            "hr",
            "img",
            "input",
            "link",
            "meta",
            "param",
            "source",
            "track",
            "wbr",
        )
    )

    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.out = []
        self.open = []

    @staticmethod
    def spell(text):
        return text.replace("\r", "&#13;").replace("\n", "&#10;").replace("\t", "&#9;")

    def handle_starttag(self, tag, attrs):
        self.out.append(self.spell(self.get_starttag_text()))
        if tag in self.VOID:
            return
        values = dict(attrs)
        quoting = (
            (self.open[-1][1] if self.open else False)
            or bool(set((values.get("class") or "").split()) & self.QUOTING_CLASSES)
            or values.get("lang") == "he"
            or values.get("dir") == "rtl"
        )
        self.open.append((tag, quoting))

    def handle_startendtag(self, tag, attrs):
        self.out.append(self.spell(self.get_starttag_text()))

    def handle_endtag(self, tag):
        self.out.append(f"</{tag}>")
        for depth in range(len(self.open) - 1, -1, -1):
            if self.open[depth][0] == tag:
                del self.open[depth:]
                break

    def handle_data(self, data):
        quoting = bool(self.open) and self.open[-1][1]
        self.out.append(self.spell(data) if quoting else data)

    def handle_entityref(self, name):
        self.out.append(f"&{name};")

    def handle_charref(self, name):
        self.out.append(f"&#{name};")

    def handle_comment(self, data):
        self.out.append(f"<!--{data}-->")

    def handle_decl(self, decl):
        self.out.append(f"<!{decl}>")

    def handle_pi(self, data):
        self.out.append(f"<?{data}>")


def spell_controls(payload: bytes) -> bytes:
    speller = _ControlSpeller()
    speller.feed(payload.decode("utf-8"))
    speller.close()
    return "".join(speller.out).encode("utf-8")


def heading(article):
    """``(ordinal, book)`` from an entry article's heading, which must name a known book."""
    h2 = article.find(".//h2")
    match = HEADING.match(h2.text_content() if h2 is not None else "")
    if not match or match[2] not in BOOKS:
        raise ValueError(f"entry {article.get('id')}: unexpected heading")
    return int(match[1]), match[2]


def select_entries(docs):
    """The ids of the Psalms entries, each reader's entry count, and the entries' ordinals."""
    totals = {}
    by_reader = {}
    ordinals = []
    for name in READERS:
        doc = docs[name]
        articles = doc.xpath(ENTRY_XPATH[name])
        if len(articles) != len(doc.xpath("//article")):
            raise ValueError(f"{name}: an entry article is outside its expected place")
        totals[name] = len(articles)
        chosen = set()
        for article in articles:
            if not ENTRY_ID.match(article.get("id") or ""):
                raise ValueError(f"{name}: unexpected entry id {article.get('id')!r}")
            ordinal, book = heading(article)
            if book == BOOK:
                chosen.add(article.get("id"))
                if name == BODY:
                    ordinals.append(ordinal)
        by_reader[name] = chosen
    kept = by_reader[BODY]
    if not kept or by_reader[UXLC] != kept or not by_reader[MAM] <= kept:
        raise ValueError("the readers disagree about which entries are in Psalms")
    return kept, totals, ordinals


def drop_entries(doc, xpath, kept):
    for article in doc.xpath(xpath):
        if article.get("id") not in kept:
            article.getparent().remove(article)


def hebrew_texts(doc):
    """The text of every ``.hebrew`` element in document order, as the reader's script reads it."""
    return [node.text_content() for node in doc.find_class("hebrew")]


def check_hebrew_data(doc):
    """The body reader embeds its Hebrew texts and entry ids, and its script checks them."""
    script = doc.get_element_by_id("source-data")
    data = json.loads(script.text)
    if set(data) != {"hebrew", "entry_ids"}:
        raise ValueError(f"{BODY}: unexpected embedded data {sorted(data)}")
    if data["hebrew"] != hebrew_texts(doc):
        raise ValueError(f"{BODY}: embedded Hebrew differs from the page's")
    ids = [article.get("id") for article in doc.xpath(ENTRY_XPATH[BODY])]
    if data["entry_ids"] != ids:
        raise ValueError(f"{BODY}: embedded entry ids differ from the page's")
    if script.text != json_text(data):
        raise ValueError(f"{BODY}: embedded data is not spelled as expected")


def json_text(data):
    return json.dumps(data, ensure_ascii=False, indent=2)


def rebuild_hebrew_data(doc):
    data = {
        "hebrew": hebrew_texts(doc),
        "entry_ids": [article.get("id") for article in doc.xpath(ENTRY_XPATH[BODY])],
    }
    doc.get_element_by_id("source-data").text = json_text(data)


def recount(select, articles, count_keys):
    """Recount a reader's static selection menu for the entries kept.

    ``count_keys(article)`` names the options an article counts toward besides ``all``.
    Options and option groups left with no entries are removed.
    """
    counts = collections.Counter()
    for article in articles:
        counts.update(count_keys(article))
    values = {option.get("value") for option in select.iter("option")}
    if not set(counts) <= values:
        raise ValueError(f"menu {select.get('id')}: entries in no option")
    for option in list(select.iter("option")):
        match = COUNT_SUFFIX.match(option.text or "")
        if not match or option.get("data-count") != match[2]:
            raise ValueError(
                f"menu {select.get('id')}: unexpected option {option.text!r}"
            )
        value = option.get("value")
        n = len(articles) if value == "all" else counts[value]
        if n == 0:
            option.getparent().remove(option)
            continue
        option.text = f"{match[1]} ({n})"
        option.set("data-count", str(n))
    for group in list(select.iter("optgroup")):
        if not len(group):
            group.getparent().remove(group)


def recount_body(doc):
    def count_keys(article):
        keys = [article.get("data-difference-category")]
        flag = article.get("data-non-trivial")
        if flag not in ("true", "false"):
            raise ValueError(f"{BODY}: {article.get('id')} lacks data-non-trivial")
        return keys + ["non-trivial"] if flag == "true" else keys

    select = doc.get_element_by_id("difference-category")
    recount(select, doc.xpath(ENTRY_XPATH[BODY]), count_keys)


def recount_uxlc(doc):
    def count_keys(article):
        keys = [article.get("data-category")]
        flag = article.get("data-has-prose")
        if flag not in ("true", "false"):
            raise ValueError(f"{UXLC}: {article.get('id')} lacks data-has-prose")
        return keys + ["non-trivial"] if flag == "true" else keys

    select = doc.get_element_by_id("uxlc-filter")
    recount(select, doc.xpath(ENTRY_XPATH[UXLC]), count_keys)


def only(name, found, what):
    """The one element of ``found``, which must hold exactly one."""
    if len(found) != 1:
        raise ValueError(f"{name}: expected one {what}, found {len(found)}")
    return found[0]


def recount_mam_summary(doc, kept):
    """Recount the MAM reader's summary of results for the entries ``kept``.

    The summary's table counts each entry once under each primary result that the entry's
    ``data-verdict`` names. That rule is checked against all the reader's entries before it
    is applied to those kept. The kept entries must have none of the additional context
    that the summary's last paragraph counts, and that paragraph is left out.
    """
    articles = doc.xpath(ENTRY_XPATH[MAM])
    chosen = [article for article in articles if article.get("id") in kept]

    def results(article):
        return set((article.get("data-verdict") or "").split())

    table = only(MAM, doc.xpath("//table[@class='totals']"), "summary table")
    rows = table.xpath("./tbody/tr[@data-category]")
    categories = {row.get("data-category") for row in rows}
    unknown = set().union(*map(results, articles)) - categories - MAM_UNCOUNTED
    if unknown:
        raise ValueError(
            f"{MAM}: results the summary does not count: {sorted(unknown)}"
        )
    whole = 0
    part = 0
    for row in rows:
        category = row.get("data-category")
        cell = only(MAM, row.xpath("./td[@class='count']"), f"count of {category}")
        n = sum(category in results(article) for article in articles)
        if cell.text != str(n):
            raise ValueError(f"{MAM}: the summary's count of {category} is not {n}")
        whole += n
        n = sum(category in results(article) for article in chosen)
        if n == 0 and category == "acknowledgment-unclear":
            row.drop_tree()  # as the reader leaves this row out when it is empty
            continue
        cell.text = str(n)
        part += n
    total = only(MAM, table.xpath("./tbody/tr[not(@data-category)]"), "total row")
    cells = total.xpath("./td")
    if (
        total.xpath("string(./th)") != "Total"
        or not cells
        or cells[0].text != str(whole)
        or table.get("data-primary-total") != str(whole)
    ):
        raise ValueError(f"{MAM}: the summary's total is not {whole}")
    cells[0].text = str(part)
    table.set("data-primary-total", str(part))
    header = only(MAM, doc.xpath("/html/body/header"), "header")
    entries = only(
        MAM,
        [
            p
            for p in header.iter("p")
            if MAM_PRIMARY_ENTRIES.fullmatch(" ".join(p.text_content().split()))
        ],
        "count of entries",
    )
    replace_once(MAM, entries, f"{len(articles)} entries", f"{len(chosen)} entries")
    context = only(
        MAM,
        [
            p
            for p in header.iter("p")
            if MAM_CONTEXT.fullmatch(" ".join(p.text_content().split()))
        ],
        "count of additional context",
    )
    for article in chosen:
        marked = any(
            set((element.get("class") or "").split()) & set(MAM_CONTEXT_CLASSES)
            for element in article.iter()
            if isinstance(element.tag, str)
        )
        if "context" in results(article) or marked:
            raise ValueError(f"{MAM}: {article.get('id')} has additional context")
    context.drop_tree()


def replace_once(name, element, old, new):
    """Replace ``old`` with ``new`` in the one text inside ``element`` that holds it."""
    hits = []
    for node in element.iter():
        for slot in ("text",) if node is element else ("text", "tail"):
            value = getattr(node, slot)
            if value and old in value:
                hits.append((node, slot, value))
    if len(hits) != 1 or hits[0][2].count(old) != 1:
        raise ValueError(f"{name}: expected {old!r} exactly once")
    node, slot, value = hits[0]
    setattr(node, slot, value.replace(old, new))


def edit_index(doc, counts, totals):
    """Recount the index's descriptions of the three readers; drop its other discussions.

    The descriptions also lose the project's own words for its records, "accepted" and
    "pinned", which say nothing to a reader of the extract.
    """
    body = doc.find("body")
    links = {}
    for anchor in body.iter("a"):
        links.setdefault(anchor.get("href"), anchor)
    for page in READERS:
        if page not in links:
            raise ValueError(f"{INDEX}: no link to {page}")
    replace_once(
        INDEX,
        links[BODY].getparent().getparent(),
        f"{totals[BODY]} accepted comparison records",
        f"{counts[BODY]} entries",
    )
    replace_once(
        INDEX,
        links[MAM].getparent(),
        f"{totals[MAM]} entries",
        f"{counts[MAM]} entries",
    )
    replace_once(
        INDEX,
        links[UXLC].getparent(),
        f"the pinned UXLC transcription with all {totals[UXLC]} Appendix entries",
        f"the UXLC transcription with the {counts[UXLC]} Psalms entries",
    )
    headings = [h for h in body.iter("h2") if h.text_content() == "Related discussions"]
    if len(headings) != 1:
        raise ValueError(f"{INDEX}: expected one heading for related discussions")
    doomed = [headings[0]]
    for sibling in headings[0].itersiblings():
        if sibling.tag == "h2":
            break
        doomed.append(sibling)
    for element in doomed[1:]:
        targets = {page_of(anchor.get("href")) for anchor in element.iter("a")}
        if not targets or not targets <= set(LEFT_OUT):
            raise ValueError(f"{INDEX}: a related discussion links to a page kept")
    for element in doomed:
        element.getparent().remove(element)


def page_of(url):
    return url.split("#", 1)[0]


def local_target(url):
    """``(page, fragment)`` for a link between the reader's pages, else ``None``."""
    if re.match(r"^[a-z][a-z0-9+.-]*:", url, re.IGNORECASE):
        return None
    if IMAGE.match(url) or url.startswith("../woff2/"):
        return None
    page, _, fragment = url.partition("#")
    if "/" in page:
        raise ValueError(f"unexpected local link {url!r}")
    return page, fragment


def edit_links(name, doc, ids, kept):
    """Unwrap links to entries left out, and remove links to pages left out.

    Return a line for each, for the report.
    """
    report = []
    for anchor in list(doc.iter("a")):
        url = anchor.get("href")
        target = None if url is None else local_target(url)
        if target is None:
            continue
        page, fragment = target
        page = page or name
        label = re.sub(r"\s+", " ", anchor.text_content()).strip()
        if page in PAGES:
            if not fragment or fragment in ids[page]:
                continue
            if not (ENTRY_ID.match(fragment) and fragment not in kept):
                raise ValueError(f"{name}: link {url!r} has no target")
            anchor.drop_tag()
            report.append(f"{name}: unlinked {label!r}, an entry left out")
            continue
        if page not in LEFT_OUT:
            raise ValueError(f"{name}: link {url!r} to an unknown page")
        remove_link(name, anchor)
        report.append(f"{name}: removed the link {label!r} to {page}, a page left out")
    return report


def is_blank(text):
    return not (text or "").strip()


def remove_link(name, anchor):
    """Remove a link to a page left out, where it stands alone or ends its paragraph."""
    parent = anchor.getparent()
    classes = (parent.get("class") or "").split()
    if parent.tag == "p" and "topic-navigation" in classes:
        if any(page_of(a.get("href")) not in LEFT_OUT for a in parent.iter("a")):
            raise ValueError(f"{name}: a topic navigation also links to a page kept")
        parent.drop_tree()
        return
    if parent.tag != "p" or anchor.getnext() is not None or not is_blank(anchor.tail):
        raise ValueError(f"{name}: no rule removes the link to {anchor.get('href')!r}")
    if len(parent) == 1 and is_blank(parent.text):
        parent.drop_tree()
        return
    previous = anchor.getprevious()
    if previous is not None:
        previous.tail = (previous.tail or "").rstrip()
    else:
        parent.text = (parent.text or "").rstrip()
    parent.remove(anchor)


def relative_site_links(doc):
    """Make relative every href and src that names this site by its address; count them.

    The reader, published elsewhere, links MAM-basics' pages by their address. Within
    this site such a link is relative, as ``mb_cmn.site_links`` explains.
    """
    count = 0
    for element in doc.iter():
        if not isinstance(element.tag, str):
            continue
        for attr in ("href", "src"):
            url = element.get(attr) or ""
            if url.startswith(site_links.SITE_URL):
                element.set(attr, site_links.href_in_folder(TEASER_NAME, url))
                count += 1
    return count


def mark_source_wording(doc):
    """Wrap each quotation of ``SOURCE_WORDING`` in a span that marks it; count them."""
    found = []
    for element in doc.iter():
        if not isinstance(element.tag, str) or element.tag in ("script", "style"):
            continue
        for slot in ("text", "tail"):
            value = getattr(element, slot) or ""
            matches = [m for pattern in SOURCE_WORDING for m in pattern.finditer(value)]
            if len(matches) > 1:
                raise ValueError("two quotations of Appendix A's wording in one text")
            if matches:
                found.append((element, slot, matches[0]))
    for element, slot, match in found:
        value = getattr(element, slot)
        span = html.Element("span", {"data-hebrew-plural-ok": SOURCE_WORDING_MARK})
        span.text = match[0]
        span.tail = value[match.end() :]
        setattr(element, slot, value[: match.start()])
        if slot == "text":
            element.insert(0, span)
        else:
            element.addnext(span)
    return len(found)


def open_page(name, doc, **expected):
    """Begin the page with the sentence on Appendix A, in place of its first paragraph.

    The paragraph right after the page's ``h1`` must be the one ``OPENING`` names. Its
    named groups fill the replacement, and those in ``expected`` must have the values
    given there. Return the new paragraph.
    """
    heading = only(name, doc.xpath("//h1"), "h1")
    first = heading.getnext()
    pattern, rest = OPENING[name]
    text = ""
    if first is not None and first.tag == "p":
        text = " ".join(first.text_content().split())
    match = re.fullmatch(pattern, text)
    if not match:
        raise ValueError(f"{name}: unexpected first paragraph {text[:60]!r}")
    for key, value in expected.items():
        if match[key] != str(value):
            raise ValueError(f"{name}: the first paragraph has {key} {match[key]!r}")
    rest = escape(rest.format(**match.groupdict()), quote=False)
    opening = html.fragment_fromstring(f"<p>{APPENDIX_A} {rest}</p>")
    opening.tail = first.tail
    first.getparent().replace(first, opening)
    return opening


def add_notice(name, opening, **values):
    """Put the extract notice right after the page's ``opening`` paragraph."""
    notice = html.fragment_fromstring(
        '<p class="extract-notice"><strong>Psalms extract.</strong></p>'
    )
    notice[0].tail = " " + NOTICE[name].format(**values)
    notice.tail = "\n"
    opening.addnext(notice)


def edit_mam_introduction(doc, entries):
    """Leave out the MAM reader's count of all ``entries`` and its note on its sources.

    The note says when the sources of MAM's notes were last compared with Hebrew
    Wikisource. Ben, 2026-12-01, quoting it: "Get rid of self-talk junk like this".
    """
    header = only(MAM, doc.xpath("/html/body/header"), "header")
    replace_once(
        MAM, header, f"anchored to {entries} BHLA entries", "anchored to BHLA's entries"
    )
    audit = only(MAM, doc.xpath("//p[@id='mam-source-currentness']"), "note on sources")
    if not audit.text_content().startswith("Source audit: "):
        raise ValueError(f"{MAM}: unexpected note on sources")
    audit.drop_tree()


def image_references(docs):
    """Every image crop the teaser's pages refer to."""
    found = set()
    for doc in docs.values():
        for element in doc.iter():
            if not isinstance(element.tag, str):
                continue
            for attr in ("src", "href", "data-source"):
                url = element.get(attr) or ""
                if url.startswith("assets/"):
                    if not IMAGE.match(url):
                        raise ValueError(f"unexpected asset {url!r}")
                    found.add(url)
    return found


def write_or_check(files, font_assets, check):
    """Write the teaser's ``files``, removing any other file in its directory.

    The pages link the site font's ``SOURCE.txt``, so the publication also carries the
    complete set of the font's support files, ``font_assets``, as
    ``py_html.taamey_d_assets`` requires; other publishers write the same bytes.
    """
    gh_pages = paths.gh_pages_dir()
    root = teaser_dir()
    wanted = {f"{TEASER_NAME}/{name}": payload for name, payload in files.items()}
    if set(wanted) & set(font_assets):
        raise ValueError("a teaser file has the path of a font support file")
    wanted.update(font_assets)
    present = set()
    if root.is_dir():
        present = {
            p.relative_to(gh_pages).as_posix() for p in root.rglob("*") if p.is_file()
        }
    stale = sorted(present - set(wanted))
    changed = sorted(
        name
        for name, payload in wanted.items()
        if not (gh_pages / name).is_file() or (gh_pages / name).read_bytes() != payload
    )
    if check:
        if stale or changed:
            raise ValueError(
                f"gh-pages/{TEASER_NAME}/ differs from the reader: {len(changed)} files"
                f" to write, {len(stale)} to remove, first {(changed + stale)[:5]}"
            )
        return [f"gh-pages/{TEASER_NAME}/ matches the reader: {len(files)} files"]
    for name in changed:
        target = gh_pages / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(wanted[name])
    for name in stale:
        (gh_pages / name).unlink()
    return [
        f"gh-pages/{TEASER_NAME}/: {len(files)} files; {len(changed)} files written,"
        f" {len(stale)} removed"
    ]
