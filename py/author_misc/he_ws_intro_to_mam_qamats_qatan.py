"""Render the qamats qatan section of MAM's introduction in Hebrew and English.

The Hebrew comes from the chapter 2 mirror. The English follows revision 3101872
(2026-11-06). The Hebrew and English text are under CC BY-SA 4.0.
"""

import json
import re

import mwparserfromhell
from mwparserfromhell import nodes

from mb_author import author
from mb_cmn import he_wikisource_url, paths, uni_denorm
from mb_misc import mam_attribution, mb_html
from ws import ws_intro_en_section_map

_TITLE = "Qamats qatan"
_FNAME = "he_ws_intro_to_mam_qamats_qatan.html"
_HEADING = "קמץ קטן"
_SOURCE_REVISION = 3101872
_TEMPLATE = "תבנית:מ:קמץ"
_HATAF_SECTION = "חטפים באותיות לא גרוניות"
_MERKHA_SECTION = "טעם משני בתיבה הראויה להיות מוקפת"
_WEINBERG = "https://www.jstor.org/stable/3263345"
_ARIEL = "https://www.korenpub.com/media/productattachments/files/f/i/file_11.pdf"
_HEBREW_RUN = re.compile(
    "([א-ת][\N{HEBREW ACCENT ETNAHTA}-\N{HEBREW PUNCTUATION GERSHAYIM}"
    "\N{COMBINING GRAPHEME JOINER}\N{ZERO WIDTH NON-JOINER}\N{ZERO WIDTH JOINER}]*)"
)


def gen_html_file(tdm_ch, body_class=None):
    """Write the bilingual excerpt."""
    mirror = paths.repo_root() / "in" / "mam-ws-intro"
    manifest = json.loads((mirror / "manifest.json").read_text(encoding="utf-8"))
    chapter = manifest["pages"]["ch2"]
    wikitext = (mirror / "ch2.mediawiki").read_text(encoding="utf-8")
    (section,) = ws_intro_en_section_map.matching_sections(wikitext, _HEADING)
    source = ws_intro_en_section_map.section_lines(wikitext, section)[1:]
    hebrew_rows, hebrew_notes = _hebrew_rows(chapter["title"], source)
    body = [
        mb_html.heading_level_1(_TITLE),
        _provenance(chapter["title"], chapter["revid"]),
        author.para(
            [
                author.emphasis("AI-generated English translation."),
                " The translation awaits human review.",
            ],
            {"class": "ai-caveat en-side"},
        ),
        author.he_en_table_wct(
            [
                (None, he, en)
                for he, en in zip(
                    hebrew_rows, _english_rows(chapter["title"]), strict=True
                )
            ]
        ),
        author.heading_level_2("Footnotes"),
        author.he_en_table_wct(
            [
                _note_row(n, he, en)
                for n, (he, en) in enumerate(
                    zip(hebrew_notes, _english_notes(chapter["title"]), strict=True), 1
                )
            ]
        ),
    ]
    return author.he_en_gen_html_file(
        __file__, tdm_ch, _FNAME, _TITLE, body, body_class
    )


def _provenance(title, mirror_revision):
    section = _wiki_link(_TITLE, title, _HEADING)
    translation_revision = he_wikisource_url.he_permanent_section_url(
        title, _SOURCE_REVISION, _HEADING
    )
    credit = [
        "From Avi Kadish’s Introduction to $MAM, chapter 2, on Hebrew Wikisource. ",
        section,
        ". The English translates ",
        author.anchor_h(f"revision {_SOURCE_REVISION}", translation_revision),
        " (2026-11-06).",
    ]
    if mirror_revision != _SOURCE_REVISION:
        hebrew_revision = he_wikisource_url.he_permanent_section_url(
            title, mirror_revision, _HEADING
        )
        credit.extend(
            [
                " The facing Hebrew comes from ",
                author.anchor_h(f"revision {mirror_revision}", hebrew_revision),
                ".",
            ]
        )
    return [
        author.para(credit),
        author.para(
            [
                "The Hebrew excerpt and English translation are under ",
                author.anchor_h("CC BY-SA 4.0", mam_attribution.LICENSE_URL),
                ". Source credit goes to ",
                author.anchor_h(
                    "Hebrew Wikisource", mam_attribution.ENGLISH_ATTRIBUTION_URL
                ),
                ".",
            ]
        ),
    ]


def _wiki_link(label, page, fragment=""):
    anchor = fragment.replace(" ", "_") or None
    return mb_html.anchor_h(
        label, he_wikisource_url.he_page_url(page.replace(" ", "_"), anchor)
    )


def _hebrew_runs(text, *, rtl=False):
    """Give pointed forms Taamey D and isolate Hebrew inside English prose."""
    normalized = uni_denorm.give_std_mark_order(re.sub(r" {2,}", " ", text))
    parts = _HEBREW_RUN.split(normalized)
    for index in range(1, len(parts), 2):
        raw = parts[index]
        if not author.is_unpointed_hebrew(raw):
            parts[index] = author.hbo(raw)
        elif not rtl:
            parts[index] = author.unpointed(raw)
    return parts


def _ref(n, side):
    return mb_html.sup(author.he_en_footnote_ref(n, f"[{n}]", side))


def _note_row(n, he, en):
    he_mark = author.he_en_footnote_mark(n, f"[{n}]", "he")
    en_mark = author.he_en_footnote_mark(n, f"[{n}]", "en")
    return None, author.para_modhe([he_mark, " ", he]), mb_html.para([en_mark, " ", en])


def _hebrew_rows(title, lines):
    """Render the source's paragraphs, quotations, list items and notes."""
    notes = []
    rows = []
    items = []
    for line in filter(None, lines):
        if line.startswith("#"):
            items.append(_hebrew_inline(mwparserfromhell.parse(line[1:]), title, notes))
            continue
        if items:
            rows.append(mb_html.ordered_list(items, {"lang": "he"}))
            items = []
        quotation = line.startswith(":")
        content = mwparserfromhell.parse(line[1:] if quotation else line)
        para = author.para_modhe(_hebrew_inline(content, title, notes))
        rows.append(mb_html.blockquote(para) if quotation else para)
    if items:
        rows.append(mb_html.ordered_list(items, {"lang": "he"}))
    return rows, notes


def _hebrew_inline(code, title, notes):
    parts = []
    for node in code.nodes:
        if isinstance(node, nodes.Text):
            parts.extend(_hebrew_runs(node.value, rtl=True))
        elif isinstance(node, nodes.Wikilink):
            page, _, fragment = str(node.title).partition("#")
            label = node.text if node.text is not None else node.title
            parts.append(
                _wiki_link(_hebrew_inline(label, title, None), page or title, fragment)
            )
        elif isinstance(node, nodes.ExternalLink):
            label = _hebrew_inline(node.title, title, None)
            attrs = {"href": str(node.url)}
            text = str(node.title)
            if _HEBREW_RUN.search(text) and not author.is_unpointed_hebrew(text):
                attrs["style"] = "text-decoration: none"
            parts.append(mb_html.anchor(label, attrs))
        elif isinstance(node, nodes.Tag):
            tag = str(node.tag)
            if tag == "nowiki":
                parts.append(
                    mb_html.code(_hebrew_runs(str(node.contents)), {"dir": "rtl"})
                )
            else:
                wrap = {"b": mb_html.bold, "i": mb_html.italic}[tag]
                parts.append(wrap(_hebrew_inline(node.contents, title, notes)))
        elif isinstance(node, nodes.Template):
            if (
                str(node.name) != "הערה"
                or len(node.params) != 1
                or node.params[0].showkey
                or notes is None
            ):
                raise ValueError(f"Unexpected qamats qatan template: {node}")
            notes.append(_hebrew_inline(node.params[0].value, title, None))
            parts.append(_ref(len(notes), "he"))
        else:
            raise ValueError(f"Unexpected qamats qatan markup: {node}")
    return parts


def _english(*parts):
    return [_hebrew_runs(part) if isinstance(part, str) else part for part in parts]


def _comparison(grammatical, sephardic):
    return author.std_table(
        [
            [["Grammatical (", author.unpointed("ד"), ")"], author.hbo(grammatical)],
            [["Sephardic (", author.unpointed("ס"), ")"], author.hbo(sephardic)],
        ],
        coldirs=["ltr", "rtl"],
    )


def _english_rows(title):
    def para(*parts):
        return mb_html.para(_english(*parts))

    def quote(*parts):
        return mb_html.blockquote(para(*parts))

    def note(n):
        return _ref(n, "en")

    return (
        para(
            "Already in the age of medieval manuscripts, a distinction was made between the "
            "vowels qamats gadol and qamats ḥatuf."
        ),
        quote(
            "“The Aleppo Codex and the closely related manuscripts use the qamats sign much "
            "as it is used today, both for qamats gadol, the vowel ā̊, and for qamats ḥatuf, "
            "the vowel å. The Aleppo Codex has four examples in which a ḥataf qamats marks the "
            "vowel qamats ḥatuf. These are chiefly forms that can be mistaken for something "
            "else, for example a past-tense form for an imperative or an infinitive, "
            "or the reverse. … In other examples with ordinary qamats, an erasure is visible "
            "to its right. A ḥataf qamats may have been corrected to a qamats. … "
            "The closely related manuscripts also occasionally have a ḥataf qamats for "
            "qamats ḥatuf. … Manuscripts with ‘expanded’ Tiberian pointing and many Ashkenazi "
            "manuscripts consistently use ḥataf qamats for qamats ḥatuf (å). Apparently they "
            "represent the fully developed form of a system whose beginnings can be seen in "
            "the Aleppo Codex and the closely related manuscripts.” (Yeivin, §ב.5, pp. 19–20.)",
            note(1),
        ),
        para(
            "Medieval manuscripts could use a ḥataf qamats to show the distinction. In the "
            "last generation another method has spread. The editors of some tiqqun qorim "
            "editions and some prayer books devised a distinct qamats qatan glyph in place of "
            "adding ḥataf vowels of their own. Its top is a little narrower than that of the "
            "ordinary qamats, and its stem extends farther down to make the difference clear. "
            "Unicode now has a character for this sign. Since our edition is intended to serve "
            "as a tiqqun qorim, we use that Unicode character wherever a qamats qatan is called for."
        ),
        para(
            "There are different views about which forms call for a qamats qatan. The rules of "
            "grammar call for a qamats qatan in certain forms",
            note(2),
            " that the Sephardic tradition pronounces with a qamats gadol. Rabbi Mordechai Breuer "
            "writes in the “Instructions for the Reader” in the Horev Pentateuch as follows.",
        ),
        quote(
            "When a qamats precedes a ḥataf qamats",
            note(3),
            " apart from the qamats of the definite article, or when it stands for a ḥataf qamats "
            "under a nonguttural letter, as in קָדָשִׁים for קֳדָשִׁים,",
            note(4),
            " or שָׁרָשִׁים for שֳׁרָשִׁים, opinions differ. The Sephardic tradition has a qamats "
            "gadol. Some hold that it is a qamats qatan, as in בַּצָּהֳרַיִם, נָעֳמִי, יָעֳמַד, "
            "וָחֳלָיִים, כָּאֳנִיּוֹת סוֹחֵר, and בָּאֳנִיּוֹת (",
            _wiki_link("Deuteronomy 28:68", "דברים כח/טעמים", "כח סח"),
            ") for בְּאֳנִיּוֹת.",
            note(5),
        ),
        para(
            "In a note on the view attributed to “some,” Rabbi Breuer writes, “This is the "
            "scholarly view, and it agrees with the rules of grammar and the language. Someone "
            "who chants from the Torah before worshippers who use Sephardic pronunciation and "
            "have no inherited Sephardic tradition may perhaps rely on this view.” "
            "Rabbi Breuer has primarily in mind Israelis of Ashkenazi descent who chant the "
            "Torah with Israeli pronunciation. Israeli pronunciation draws its system of "
            "vowels from Sephardic pronunciation and distinguishes qamats gadol from qamats "
            "qatan differently from the Sephardic tradition in these cases. For example, in "
            "בַּצָּהֳרַיִם, Israeli pronunciation has the qamats qatan sound under both tsadi "
            "and he. The Sephardic tradition has it under he alone. Many who chant the Torah "
            "in synagogues in Israel and abroad follow the Israeli practice.",
            note(6),
        ),
        para(
            "Many Torah chanters in Israel and the Diaspora have used Israeli pronunciation "
            "and followed this convention for several generations. Even so, no edition of "
            "the Pentateuch or the Hebrew Bible has yet marked qamats qatan according to "
            "their practice.",
            note(7),
            " Many Pentateuch editions printed in recent years distinguish qamats qatan "
            "typographically. They all follow Sephardic practice, including the Horev tiqqun "
            "qorim based on Rabbi Breuer’s method.",
            note(8),
        ),
        para(mb_html.emphasis("Our edition records both conventions in full.")),
        mb_html.ordered_list(
            [
                _english(
                    mb_html.emphasis(
                        "We mark qamats qatan in full according to modern grammarians "
                        "and current rules of grammar."
                    ),
                    " This includes qamats qatan before ḥataf qamats, apart from the vowel "
                    "of the definite article, and in place of ḥataf qamats under a "
                    "nonguttural letter. We followed all the patterns Werner Weinberg "
                    "describes in ",
                    author.anchor_h("“The Qamāṣ Qāṭān Structures”", _WEINBERG),
                    ", an article in English.",
                    note(9),
                    " This fills a need for the many readers who have had no other edition "
                    "that marks qamats qatan according to the convention they follow.",
                ),
                _english(
                    mb_html.emphasis(
                        "We also mark qamats qatan in full according to the Sephardic "
                        "grammarians and the Sephardic tradition of pronunciation."
                    ),
                    " This includes qamats gadol before ḥataf qamats, apart from the vowel "
                    "of the definite article, in place of ḥataf qamats under a "
                    "nonguttural letter, and wherever the manuscript has a meteg.",
                    note(10),
                ),
            ]
        ),
        [
            para(
                mb_html.emphasis("How we encode the two conventions."),
                " The ",
                _wiki_link(["template ", author.unpointed("מ:קמץ")], _TEMPLATE),
                " records both in full. Its two main parameters are ד for the rules of "
                "grammar (דקדוק) and ס for the Sephardic method (ספרדית).",
            ),
            _comparison("קׇדָשִׁים", "קָדָשִׁים"),
            _comparison("וְאׇהֳלִיאָ֜ב", "וְאָהֳלִיאָ֜ב"),
            para(
                "We hope that tagging all the forms this way will eventually let each "
                "reader select the preferred convention automatically.",
                note(11),
            ),
        ],
        para(
            mb_html.emphasis("Ḥataf qamats."),
            " A ḥataf qamats always represents qamats qatan, so we keep its sign as it is. "
            "We hope that freely usable fonts will eventually draw the ḥataf qamats as "
            "long as the qamats qatan.",
        ),
    )


def _english_notes(title):
    return (
        _english(
            "Compare Weinberg’s ",
            author.anchor_h("“The Qamāṣ Qāṭān Structures”", _WEINBERG),
            " (§1.1, p. 151), written before Yeivin’s book appeared. Weinberg says that if "
            "we ask why the Tiberian Masoretes devised a single sign for qamats gadol and "
            "qamats qatan, the answer must be that they knew no such distinction. Their "
            "qamats sign denoted a single vowel. Yeivin, by contrast, describes a narrow "
            "range of vowel sounds within which the Masoretes sometimes used extra signs "
            "to distinguish how they pronounced the vowel. In Masoretic notes a form with "
            "ḥataf qamats is called חטף, while a form with a meteg is called געי or גרש. "
            "The term געי means that the reader dwells on the vowel, whereas חטף means "
            "that the reader proceeds without that lingering. The terms come very close to "
            "expressing length and shortness. Yeivin infers that חטף, marked with ḥataf "
            "qamats, means a short vowel, just as ḥataf pataḥ is shorter than pataḥ and "
            "ḥataf segol shorter than segol. The term געי means that the reader dwells on the "
            "vowel and may refer to more than its length alone. The term גרש can refer to a "
            "meteg or to an accent (§יא.1) and here means the same as געי. Compare also "
            "Weinberg’s comments below on the many functions of meteg on a qamats "
            "before a shewa.",
        ),
        _english(
            "A vowel that matches the following ḥataf vowel is generally a short vowel, "
            "as in נַעֲרוֹ or נֶאֱמָן. The prepositions ב, כ, and ל provide a clear example. "
            "If the form begins with a guttural letter that has a ḥataf vowel, the "
            "preposition has the corresponding short vowel. Thus חֲלוֹם gives "
            "בַּחֲלוֹם, לַחֲלוֹם, and כַּחֲלוֹם, and אֱמֶת gives בֶּאֱמֶת, לֶאֱמֶת, and כֶּאֱמֶת. "
            "So too אֳנִיָּה gives בָּאֳנִיָּה, with qamats qatan as the corresponding short "
            "vowel. When the preposition takes the place of the definite article ה, "
            "the vowel of the definite article is pronounced as it stands.",
        ),
        _english(
            "Rabbi Breuer’s note includes cases in which the following shewa is the "
            "reason for qamats in place of ḥataf qamats. For example, פָּעׇלְךָ and "
            "תָעׇבְדֵם stand for פָּעֳלְךָ and תָעֳבְדֵם."
        ),
        _english(
            "The Aleppo Codex often has ḥataf qamats in this form, especially in variants "
            "such as קֳדָשָׁיו and הַקֳּדָשִׁים, apparently to help readers pronounce the vowel "
            "as qamats ḥatuf. The Leningrad Codex has the same feature. This suggests "
            "that the pronunciation of the Tiberian Masoretes is closer to the view "
            "of modern grammarians than to that of the Sephardic grammarians. For קדשים "
            "and similar forms with ordinary qamats (sometimes with meteg) and with "
            "ḥataf qamats, see יוסף בר״ח הכהן, ",
            author.anchor_h(
                "“Notes on Grammatical and Masoretic Matters”",
                "https://www.jstor.org/stable/24370977",
            ),
            ", Leshonenu 12 (Elul 5703), p. 129. Our edition retains the ḥataf qamats "
            "under these nonguttural letters. See ",
            _wiki_link("Ḥataf vowels under nonguttural letters", title, _HATAF_SECTION),
            ".",
        ),
        _english(
            "For an introduction to the two conventions, see ",
            author.anchor_h(
                "the Academy of the Hebrew Language’s discussion",
                "http://www.srugim.co.il/32446-%D7%91%D7%95%D7%A2%D7%96-%D7%95%D7%A0%D7%A2%D7%9E%D7%99-%D7%9B%D7%99%D7%A6%D7%93-%D7%90%D7%95%D7%9E%D7%A8%D7%99%D7%9D-%D7%90%D7%AA-%D7%96%D7%94-%D7%A0%D7%9B%D7%95%D7%9F",
            ),
            ". Quite a few biblical forms have a vav as a mater lectionis after a "
            "qamats qatan. Many manuscripts mark a qere without the vav in these "
            "forms, and the Aleppo Codex generally leaves the qere unmarked. In ",
            _wiki_link("Ezekiel 23:42", "יחזקאל כג/טעמים", "כג מב"),
            ", the ketiv is סָובָאִ֖ים and the qere is סָבָאִ֖ים even in the Aleppo Codex. "
            "Thus the mater lectionis in the ketiv indicates the pronunciation "
            "of the qamats that stands for a ḥataf qamats under a nonguttural letter.",
        ),
        _english(
            "The disagreement also affects forms in the hofal stem, such as יָֽעֳמַד־ (",
            _wiki_link("Leviticus 16:10", "ויקרא טז/טעמים", "טז י"),
            "), מָעֳמָ֛ד (",
            _wiki_link("1 Kings 22:35", "מלכים א כב/טעמים", "כב לה"),
            "), and מָעֳמָ֑ד (",
            _wiki_link("Psalms 69:3", "תהלים סט/טעמים", "סט ג"),
            "). For the two instances in poetic verses with כָּל set off by a space "
            "and bearing merkha, ",
            _wiki_link("Psalms 35:10", "תהלים לה/טעמים", "לה י"),
            " and ",
            _wiki_link("Proverbs 19:7", "משלי יט/טעמים", "יט ז"),
            ", see ",
            _wiki_link(
                "A secondary accent on an atom that would ordinarily have maqaf",
                title,
                _MERKHA_SECTION,
            ),
            ".",
        ),
        _english(
            "An exception is the new Koren Siddur (Ashkenaz and Sefarad), which, "
            "for example, marks צָהֳרַיִם with qamats qatan under the tsadi. The older Koren "
            "Tanakh has no distinct sign for qamats qatan. For a full account of the "
            "special pointing system of the Koren Siddur, which also matters greatly "
            "for our Bible edition, see Hanan Ariel’s ",
            mb_html.anchor_h(
                "“On Marking Qamats, Shewa, and Stress in the Koren Siddur”", _ARIEL
            ),
            " on Koren’s website.",
        ),
        _english(
            "The Horev tiqqun qorim marks qamats qatan according to the Sephardic "
            "tradition. In a similar dispute over שְׁתֵּי and שְׁתַּיִם, it marks a silent "
            "shewa, in keeping with the rules of grammar and with the yetiv that these "
            "forms can have. The Sephardic tradition pronounces a vocal shewa in these "
            "forms. For more on their pronunciation, see ",
            author.anchor_h("Hanan Ariel’s article", _ARIEL),
            ", p. 6, especially footnote 48. Our edition currently uses the same "
            "Unicode character for vocal and silent shewa. In principle this too "
            "calls for documenting both systems, that of modern grammarians and spoken "
            "Hebrew and that of the Sephardic tradition, so readers can choose.",
        ),
        _english(
            "We also considered Davidson’s dictionary, for example for ",
            author.anchor_h(
                "his analysis",
                "https://archive.org/details/analyticalhebrew00davi/page/n875/mode/1up",
            ),
            " of תׇעׇבְדֵם (",
            _wiki_link("Exodus 20:4", "שמות כ/טעמים", "כ ד"),
            ", ",
            _wiki_link("23:24", "שמות כג/טעמים", "כג כד"),
            ", ",
            _wiki_link("Deuteronomy 5:8", "דברים ה/טעמים", "ה ח"),
            ") and וְנׇֽעׇבְדֵם (",
            _wiki_link("Deuteronomy 13:3", "דברים יג/טעמים", "יג ג"),
            "). Weinberg also inclines to regard these verbs as hofal (§3.5.5b, p. 162 "
            "and footnote 42 there, and footnote 35 on p. 160). Where Weinberg "
            "remained wholly uncertain, the Sephardic tradition determined whether "
            "we marked a given qamats as qatan. Examples include אָֽרָה־לִּ֜י and "
            "קָֽבָה־לִּי֙ (",
            _wiki_link("Numbers 22:6", "במדבר כב/טעמים", "כב ו"),
            " and ",
            _wiki_link("22:11", "במדבר כב/טעמים", "כב יא"),
            "), קׇֽבׇל־עָ֖ם (",
            _wiki_link("2 Kings 15:10", "מלכים ב טו/טעמים", "טו י"),
            "), and יׇפְיָפִ֡יתָ (",
            _wiki_link("Psalms 45:3", "תהלים מה/טעמים", "מה ג"),
            "). In some cases we also noted the pronunciation of ",
            author.anchor_h(
                "Rabbi Jeremy Wieder", "http://www.yutorah.org/Rabbi_Jeremy_Wieder"
            ),
            " of Yeshiva University in New York. A distinguished scholar and expert "
            "Torah chanter versed in the Bible and Biblical Hebrew, he chants in "
            "accordance with the rules of grammar. His recordings are available from ",
            author.anchor_h("YUTorah", "http://www.yutorah.org/Laining"),
            " and ",
            author.anchor_h(
                "Judaica Press",
                "http://www.judaicapress.com/Leining-Master-Holiday-and-Megillah-Downloads-Sephardic.html",
            ),
            ".",
        ),
        _english(
            "For example, the Aleppo Codex has a meteg in the maqaf-joined כׇּֽל־ "
            "and in קָֽדָשִׁים. As mentioned above, it also often has קֳדָשִׁים with "
            "ḥataf qamats to guide the reader. The result is bound to be inconsistent, "
            "because meteg marks in the Aleppo Codex and the early manuscripts serve "
            "several functions besides indicating a vocal shewa. Weinberg writes that "
            "the function of meteg is varied, complex, and often unclear (§2.1.2.1d, "
            "p. 154). We cannot take it for granted that meteg mechanically opens the "
            "syllable by identifying the following shewa as vocal, which would make "
            "the qamats gadol. Compare ",
            author.anchor_h("Hanan Ariel’s article", _ARIEL),
            ", pp. 3–4. Weinberg adds (§2.1.2.1e) that different editions of the Bible "
            "mark meteg in different ways, apparently with manuscripts in mind as well. "
            "The Simanim Tanakh (Feldheim) encountered the same problem. It marks "
            "qamats qatan consistently by the Sephardic convention and also draws on "
            "Tiberian manuscripts for the placement of meteg. Some instances therefore "
            "have כׇּֽל with both qamats qatan and a meteg, a combination that seems at odds "
            "with the Sephardic system. A similar inconsistency is inevitable when "
            "the Sephardic convention gives קָדָשִׁים, שָׁרָשִׁים, and their relevant derivatives "
            "a qamats gadol, since the Aleppo Codex often has קֳדָשִׁים and שֳׁרָשִׁים with "
            "qamats ḥatuf. Leaving qamats qatan unmarked in the forms without ḥataf and "
            "pronouncing the ḥataf as qamats qatan in the forms with it misleadingly "
            "suggests that the same lexical form has two pronunciations. The Simanim "
            "Tanakh shows this inconsistency too. It makes ḥataf qamats resemble qamats "
            "qatan typographically and marks the same lexical form with qamats gadol "
            "where the ḥataf is absent.",
        ),
        _english(
            "This edition has about 350 biblical forms for which the two conventions "
            "disagree about qamats gadol and qamats qatan, counting occurrences of ",
            _wiki_link(["the template ", author.unpointed("מ:קמץ")], _TEMPLATE),
            ". We intend to let readers choose their preferred pronunciation for all "
            "the grammatical patterns in the future.",
        ),
    )
