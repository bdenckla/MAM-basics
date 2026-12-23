"""A qualified, documentation-only example from Avi's note on Daniel 5:21."""

import json

from near_aleppo import build_paths
from near_aleppo import doc_figures
from near_aleppo import editorial_ketiv
from near_aleppo.doc_html import (
    HEBREW_CELL,
    he_display,
    he_name,
    he_pointed,
    link,
    table,
)
from mb_misc import doc_note_english
from mb_misc import mb_html

# The body of MAM's note at Daniel 5:7 on the ketiv/qere, which the page translates,
# copied from MAM-parsed plus by script.
_NOTE_5_7 = [
    '=ב1,ק-מ,ת451 ומסורת-ל (וְהַֽמְנִוכָ֤א כתיב, וי"ו אחרי נו"ן במקום היו"ד של הקרי); וכמו כן בתנ"ך ליסבון.',
    {"tmpl_name": "ש"},
    'ל-כתיב=וְהַֽמְונִכָ֤א (כתיב וי"ו אחרי מ"ם לפני נו"ן) וכן בקורן; וראו להלן בפסוק כ"ט.',
    {"tmpl_name": "ש"},
    "הערות ברויאר והמקליד",
]


def assets():
    name = "daniel-5-21-leningrad.png"
    path = build_paths.asset_dir() / name
    return {"img/" + name: path.read_bytes()}


def section():
    source = json.loads(
        (build_paths.mam_parsed_plus_dir() / "F1-Daniel.json").read_text(
            encoding="utf-8"
        )
    )
    note = source["book39s"][0]["chapters"]["5"]["21"][2][3]
    params = note["tmpl_params"]["1"]["tmpl_params"]
    body = note["tmpl_params"]["2"]
    if (
        note["tmpl_name"] != "נוסח"
        or params != {"1": "שוי", "2": "שַׁוִּ֗יו"}
        or body
        != [
            "=ש1,ק-מ,ב1 ובדפוסים וקורן",
            {"tmpl_name": "ש"},
            'ל-כתיב!=שַׁוִּ֗יְ (אות יו"ד שווּאה)',
            {"tmpl_name": "ש"},
            "הערת דותן",
        ]
        or doc_figures._CodexIndex().extant(("F1-Daniel", "5", "21"))
    ):
        raise ValueError("Recheck the Daniel 5:21 documentation against its sources")
    hebrew = params["1"] + "".join(part for part in body if isinstance(part, str))
    chosen = next(
        r["value"]
        for r in editorial_ketiv.load()["records"]
        if r["id"] == "F1-Daniel:5:21:0"
    )
    return [
        mb_html.heading_level_3(
            "A secondary example: Daniel 5:21", {"id": "daniel-final-sheva"}
        ),
        mb_html.para(
            "Near-Aleppo adopts the following pointed ketiv, without a final sheva:"
        ),
        he_display(chosen),
        mb_html.para(
            [
                "Ben judges the reported sheva a likely "
                "Leningrad peculiarity, unlikely to have been in Aleppo, on the "
                "evidence of its absence in the other manuscripts as represented "
                "by MAM's note. This is an inferred editorial decision following "
                "MAM's body-text choices, not a surviving Aleppo reading.",
            ]
        ),
        mb_html.para(
            "This case has limited relevance to near-Aleppo: the Aleppo Codex is "
            "not extant at Daniel 5:21. It illustrates a question about pointing "
            "the ketiv from MAM's pointed qere, rather than establishing an Aleppo reading."
        ),
        table(
            (
                "MAM ketiv",
                mb_html.abbr("MAM qere", {"title": "MAM's pointed qere"}),
                mb_html.abbr(
                    "Leningrad ketiv",
                    {"title": "Leningrad's pointed ketiv as reported in Avi's note"},
                ),
            ),
            [(he_name(params["1"]), he_pointed(params["2"]), he_pointed("שַׁוִּ֗יְ"))],
            (HEBREW_CELL, HEBREW_CELL, HEBREW_CELL),
        ),
        mb_html.para(
            mb_html.img(
                {
                    "src": "img/daniel-5-21-leningrad.png",
                    "alt": "Leningrad Daniel 5:21: pointed ketiv at right, with sheva beneath the final yod; marginal qere at left",
                    "width": "384",
                    "height": "242",
                    "style": "max-width:100%;height:auto",
                }
            ),
            {"class": "display-example"},
        ),
        mb_html.para(
            "Leningrad, page 442v: the pointed ketiv is at right and the marginal "
            "qere at left. The two dots of the sheva are visible beneath the final "
            "yod. The interpretation of that sheva is discussed below."
        ),
        mb_html.para(
            [
                "English translation of Avi's MAM note: ",
                *doc_note_english.translation(
                    f"The $ketiv of {{h:{params['1']}}} with the following pointed $qere is"
                    " consistent with {ש1}, {ק-מ}, {ב1}, the printed tradition, and Koren:",
                    hebrew,
                ),
            ]
        ),
        he_display(params["2"]),
        mb_html.para(
            doc_note_english.translation("The $ketiv of {ל} is, surprisingly:", hebrew)
        ),
        he_display("שַׁוִּ֗יְ"),
        mb_html.para(
            doc_note_english.translation(
                "The letter {h:י} has a $shewa. Dotan's note.", hebrew
            )
        ),
        mb_html.para(
            [
                link(
                    "MAM with doc — Daniel 5:21",
                    build_paths.site_href("MAM-with-doc/F1-Daniel.html#c5v21"),
                ),
                ". “Is consistent with” allows for the difference in presentation: "
                "manuscripts normally have pointed ketiv and unpointed qere, whereas "
                "MAM has pointed qere.",
            ]
        ),
        mb_html.para(
            [
                "Ben proposes that the final sheva reported under the ketiv's yod is "
                "an orphan resting sheva signaling a closed syllable whose final "
                "consonant in the qere is vav. On this hypothesis, the sheva need not "
                "be written under that qere vav. Nonetheless, the implied pointing "
                "can be shown with a sheva under the final vav:",
            ]
        ),
        he_display("שַׁוִּ֗יוְ"),
        mb_html.para(
            "This is a visualization of Ben's hypothesis, not MAM's printed qere. "
            "Producing the reported Leningrad pointed ketiv from "
            "MAM's pointed qere would therefore require a mark absent from that qere. "
            "This proposed explanation concerns the reported Leningrad pointing, "
            "not the pointing adopted by near-Aleppo."
        ),
        mb_html.para(
            [
                "This interpretation is Ben's hypothesis, not an explanation supplied "
                "by Avi's note. The note does not explain the sheva; whether Avi has "
                "an explanation is unknown. ",
                link(
                    "View Daniel 5:21 in Leningrad (page 442v)",
                    "https://www.masoretica.org/?book=Daniel&chapter=5&verse=21&manuscript=leningrad",
                ),
                ". The editorial decision adds no general algorithmic rule.",
            ]
        ),
    ] + _yod_vav(source["book39s"][0]["chapters"]["5"])


def _notes_on_ketiv_qere(verse):
    """The parameters of each note, at the verse's top level, whose lemma is a ketiv/qere."""
    return [
        node["tmpl_params"]
        for node in verse[2]
        if isinstance(node, dict)
        and node["tmpl_name"] == "נוסח"
        and isinstance(node["tmpl_params"]["1"], dict)
        and node["tmpl_params"]["1"]["tmpl_name"] == "כו״ק"
    ]


def _yod_vav(chapter):
    records = {r["id"]: r for r in editorial_ketiv.load()["records"]}
    rows = []
    for verse, index, accent in (
        (7, 1, "\N{HEBREW ACCENT MAHAPAKH}"),
        (29, 0, "\N{HEBREW ACCENT MERKHA}"),
    ):
        row = records[f"F1-Daniel:5:{verse}:{index}"]
        expected = "וְהַֽמְנִוכָ" + accent + "א"
        if row["value"] != expected:
            raise ValueError("Recheck the adopted Daniel yod/vav pointings")
        rows.append(
            (
                f"Daniel 5:{verse}",
                he_name("והמנוכא"),
                he_pointed("וְהַֽמְנִיכָ" + accent + "א"),
                he_pointed(expected),
            )
        )
    return [
        mb_html.heading_level_3(
            "Yod and vav in Daniel 5:7 and 5:29", {"id": "daniel-yod-vav"}
        ),
        mb_html.para(
            [
                "These two ketiv/qere pairs differ only in their accents: mahapakh at "
                "5:7 and merkha at 5:29. MAM's ketiv has vav after nun where its qere "
                "has yod. Near-Aleppo adopts the following pointings of MAM's ketiv, "
                "with the qere's marks on the corresponding letters. Aleppo is not "
                "extant at either verse; these are inferred editorial readings.",
            ]
        ),
        table(
            (
                "Verse",
                "MAM ketiv",
                mb_html.abbr("MAM qere", {"title": "MAM's pointed qere"}),
                mb_html.abbr(
                    "Near-Aleppo", {"title": "The pointed ketiv adopted by near-Aleppo"}
                ),
            ),
            rows,
            ({}, HEBREW_CELL, HEBREW_CELL, HEBREW_CELL),
        ),
        mb_html.para(
            [
                "MAM's notes distinguish this spelling from Leningrad's ketiv of ",
                he_name("והמונכא"),
                ", which has vav after mem, before nun. See the Hebrew notes at ",
                link(
                    "MAM with doc — Daniel 5:7",
                    build_paths.site_href("MAM-with-doc/F1-Daniel.html#c5v7"),
                ),
                " and ",
                link(
                    "MAM with doc — Daniel 5:29",
                    build_paths.site_href("MAM-with-doc/F1-Daniel.html#c5v29"),
                ),
                ".",
            ]
        ),
        *_note_translations(chapter),
    ]


def _note_translations(chapter):
    if [note["2"] for note in _notes_on_ketiv_qere(chapter["7"])] != [_NOTE_5_7]:
        raise ValueError("Recheck the Daniel 5:7 translation against its source")
    hebrew = "".join(part for part in _NOTE_5_7 if isinstance(part, str))
    return [
        mb_html.para(
            [
                "English translation of the MAM note at Daniel 5:7: ",
                *doc_note_english.translation(
                    "MAM is consistent with {ב1}, {ק-מ}, {ת451} and the masorah of {ל}."
                    " The $ketiv is:",
                    hebrew,
                ),
            ]
        ),
        he_display("וְהַֽמְנִוכָ֤א"),
        mb_html.para(
            doc_note_english.translation(
                "It has a {h:ו} after the {h:נ}, in place of the {h:י} of the $qere; and"
                " likewise in the Lisbon Bible. The $ketiv of {ל} is:",
                hebrew,
            )
        ),
        he_display("וְהַֽמְונִכָ֤א"),
        mb_html.para(
            [
                *doc_note_english.translation(
                    "It has a {h:ו} after the {h:מ}, before the {h:נ}, and so in Koren;"
                    " and see below, at verse 29. The notes of Breuer and the"
                    " transcriber.",
                    hebrew,
                ),
                " ",
                link(
                    "MAM with doc — Daniel 5:7",
                    build_paths.site_href("MAM-with-doc/F1-Daniel.html#c5v7"),
                ),
                ".",
            ]
        ),
        mb_html.para(
            [
                "In the comparison below, the sequence ",
                he_name("מנו"),
                " abbreviates the full ketiv of ",
                he_name("והמנוכא"),
                ", and the sequence ",
                he_name("מונ"),
                " abbreviates the full ketiv of ",
                he_name("והמונכא"),
                ". Leningrad's masorah is listed separately from its written ketiv.",
                " MAM adopts the spelling with ",
                he_name("מנו"),
                " at both verses.",
            ]
        ),
        *_spelling_tables(),
        mb_html.para(
            [
                "The accent is mahapakh at 5:7 and merkha at 5:29. Both notes cite "
                "Breuer; 5:7 also cites the tanach.us transcription "
                "(version unspecified in the MAM note), and 5:29 names Simanim "
                "and Mechon Mamre. These citations do not assign those sources "
                "a spelling in the notes, so they are not included in the spelling tables. ",
                link(
                    "MAM with doc — Daniel 5:7",
                    build_paths.site_href("MAM-with-doc/F1-Daniel.html#c5v7"),
                ),
                " and ",
                link(
                    "MAM with doc — Daniel 5:29",
                    build_paths.site_href("MAM-with-doc/F1-Daniel.html#c5v29"),
                ),
                ".",
            ]
        ),
    ]


def _spelling_tables():
    # One evidence matrix supplies both orientations; do not infer an uncited reading.
    sources = (
        ("Cambridge manuscript", "מנו", "מנו"),
        ("T451", "מנו", "מנו"),
        ("British Library Or. 2375", "מנו", "מונ"),
        ("Leningrad masorah", "מנו", "מנו"),
        ("Leningrad ketiv", "מונ", "מונ"),
        ("Sassoon 1053", "Not cited", "מונ"),
        ("Lisbon Bible", "מנו", "מנו"),
        ("Koren", "מונ", "מונ"),
    )
    spellings = ("מנו", "מונ")
    by_spelling = [
        (
            he_name(s),
            *(
                "; ".join(row[0] for row in sources if row[column] == s)
                for column in (1, 2)
            ),
        )
        for s in spellings
    ]
    return [
        mb_html.heading_level_3("Sources by spelling"),
        table(("Spelling", "5:7", "5:29"), by_spelling, (HEBREW_CELL, {}, {})),
        mb_html.heading_level_3("Spelling by source"),
        mb_html.para(
            "“Not cited” means that the note does not mention the source. "
            "Citation-only references, which assign no spelling, are discussed below."
        ),
        _comparison_table(sources),
    ]


def _comparison_table(sources):
    classes = {"מנו": "spelling-mnu", "מונ": "spelling-mun"}
    body = [mb_html.table_row_of_headers(("Source", "5:7", "5:29"))]
    for name, left, right in sources:
        cells = [mb_html.table_datum(name)]
        shared = left == right and left in classes
        for reading in ((left,) if shared else (left, right)):
            if reading in classes:
                attrs = {"dir": "rtl", "class": classes[reading]}
                if shared:
                    attrs["colspan"] = "2"
                cells.append(mb_html.table_datum(he_name(reading), attrs))
            else:
                cells.append(mb_html.table_datum(reading))
        body.append(mb_html.table_row(cells))
    return mb_html.div(mb_html.table(body), {"class": "table-wrap"})
