"""Render the torn leaf's six columns from near-Aleppo text and photo alignment."""

import json
from dataclasses import dataclass
from pathlib import Path

from mb_cmn import bib_locales as tbn
from mb_cmn import hebrew_letters as hlet
from mb_cmn import provenance
from mb_cmn import verse_external_links as vel
from mb_diff_mpu import mpplus_breaks
from mb_misc import mb_html, mb_html_get_lines
from near_aleppo import aleppo_availability as aa
from near_aleppo import build_paths, jeremiah_leaf_fit
from near_aleppo.doc_page import TORN_LEAF_OBSERVATIONS

PAGE = "jeremiah-torn-leaf.html"
TITLE = "The torn leaf in Jeremiah"
_BOOK = "C2-Jeremiah"
_PHOTOS = ("148r", "148v")
_COLUMNS = ("1", "2", "3")
_LINE_COUNT = 28
_MAQAF = "\N{HEBREW PUNCTUATION MAQAF}"
_BREAK_LABELS = {
    ("סס",): (hlet.SAMEKH, "Setumah"),
    ("ססס",): (hlet.SAMEKH, "Setumah"),
    ("פפ",): (hlet.PE, "Petuḥah"),
    ("פפפ",): (hlet.PE, "Petuḥah"),
}
_ASSET_PATH = "img/jeremiah-torn-leaf/"
_WIDTH_SCRIPT = "jeremiah-leaf-width.js"
# The link names a commit, since a refresh of the mirror can move the passage to other lines.
_INTRO = (
    "https://github.com/bdenckla/MAM-basics/blob/6d38f2ac87dd89e0eee1fdf54ebcd574fb113a80"
    "/in/mam-ws-intro/ch4.mediawiki#L350-L355"
)
_STATUS_LABEL = {aa.EXTANT: "Extant", aa.BEAM: "Partly extant", aa.MISSING: "Missing"}
_QERE_ONLY = (31, 37, 3)
_MARK_ONLY = (32, 25, 4)
_PROVISIONAL = frozenset(
    {(32, 5, 6), (32, 5, 12), (32, 12, 17), (32, 24, 4), (32, 24, 11), (32, 24, 14)}
)
# These ends are inferred in the alignment notes. The anchors also check the
# selected text if an atom ordinal moves in a later dataset build.
_RECTO_MIDDLE_ENDS = (
    (32, 4, 6, "מיד"),
    (32, 4, 10, "ינתן"),
    (32, 4, 15, "פיו"),
    (32, 4, 20, "עינו"),
    (32, 5, 3, "את"),
    (32, 5, 7, "עד"),
    (32, 5, 12, "כי"),
)
_INDENTS = {("148r", "1", 8), ("148r", "1", 14), ("148v", "2", 20)}
_PHOTOGRAPHED_SHORT_LINES = {("148r", "1", 13), ("148r", "2", 19), ("148v", "2", 19)}
_CROPS = (
    ("section-31-36.jpg", "Setumah before Jeremiah 31:36", "148r", "An indented line"),
    ("section-32-1.jpg", "Petuḥah before Jeremiah 32:1", "148r", "A blank line"),
    ("section-32-6.jpg", "Petuḥah before Jeremiah 32:6", "148r", "A short line"),
)


@dataclass(frozen=True)
class Atom:
    ref: tuple[int, int, int]
    text: str
    suffix: str
    consonants: str
    status: str
    breaks_before: tuple[tuple[str, str], ...]


def _verse_statuses(run, count):
    if run["status"] != aa.BEAM:
        return (run["status"],) * count
    statuses = {}
    for span in run["atom_spans"]:
        for index in range(span["first_atom"], span["last_atom"] + 1):
            if index in statuses:
                raise ValueError(f"Overlapping Jeremiah availability span: {run}")
            statuses[index] = span["status"]
    if set(statuses) != set(range(1, count + 1)):
        raise ValueError(f"Incomplete Jeremiah availability spans: {run}")
    return tuple(statuses[index] for index in range(1, count + 1))


def _read_atoms():
    path = build_paths.dataset_dir() / f"{_BOOK}.json"
    ((book, entry),) = aa.book_entries(json.loads(path.read_text(encoding="utf-8")))
    for verse, template in (("15", "סס"), ("16", "פפ")):
        if book["chapters"]["32"][verse][0] != [{"tmpl_name": template}]:
            raise ValueError(f"Jeremiah 32:{verse} section opening has changed")
    for run, verses in aa.verse_runs(book, entry):
        for chapter, verse in verses:
            if not (31, 34) <= (int(chapter), int(verse)) <= (32, 35):
                continue
            ref = (_BOOK, chapter, verse)
            separator, _, cell = book["chapters"][chapter][verse]
            breaks = tuple(
                _BREAK_LABELS[marker]
                for marker in mpplus_breaks.verse_break(separator, ref)
                if marker in _BREAK_LABELS
            )
            text = aa.selected_text(cell, ref)
            bounds = aa.atom_bounds(text)
            statuses = _verse_statuses(run, len(bounds))
            stops = (*[start for start, _ in bounds[1:]], len(text))
            for number, ((start, stop), next_start, status) in enumerate(
                zip(bounds, stops, statuses, strict=True), 1
            ):
                word = text[start:stop]
                yield Atom(
                    (int(chapter), int(verse), number),
                    word,
                    text[stop:next_start].strip(),
                    "".join(char for char in word if "א" <= char <= "ת"),
                    status,
                    breaks if number == 1 else (),
                )


def _line_ranges(atoms, pages):
    """Place each atom once within the aligned columns and ruled lines."""
    pos = {atom.ref: i for i, atom in enumerate(atoms)}

    def anchor(values):
        *ref, consonants = values
        index = pos[tuple(ref)]
        if atoms[index].consonants != consonants:
            raise ValueError(f"Jeremiah line anchor differs from the dataset: {values}")
        return index

    fitter = jeremiah_leaf_fit.LineFit(atoms)
    sources = {
        (page, col): pages[page]["columns"][col] for page in _PHOTOS for col in _COLUMNS
    }
    limits = {
        key: {
            int(number): (
                None
                if line is None
                else (anchor(line["first"]), anchor(line["last"]) + 1)
            )
            for number, line in column.items()
        }
        for key, column in sources.items()
    }
    first = limits["148r", "1"][1][0]
    starts = {}
    next_start = first
    for key, rows in limits.items():
        starts[key] = next_start
        next_start = rows[_LINE_COUNT][1]

    verso = ("148v", "1")
    target, fits = fitter.section_fits(
        starts[verso],
        pos[32, 15, 1],
        pos[32, 16, 1],
        limits[verso][19][0],
        18,
        tuple(limits[verso].values()),
    )
    chosen = fits[True, False]

    # Only these estimates override the photographed last atom on a line.
    # Each verso middle-column survivor ends its line at the left edge.
    middle = ("148r", "2")
    verso_middle = ("148v", "2")
    guesses = {
        ("148r", "1"): {1: anchor((31, 34, 9, "ירח")) + 1},
        middle: {
            **dict(enumerate(fitter.run(starts[middle], limits[middle][9][0], 8), 1)),
            9: limits[middle][10][0],
            10: limits[middle][11][0],
            **{
                number: anchor(values) + 1
                for number, values in enumerate(_RECTO_MIDDLE_ENDS, 11)
            },
        },
        ("148r", "3"): dict(
            enumerate(
                fitter.run(starts["148r", "3"], limits["148r", "3"][19][0], 18), 1
            )
        ),
        verso: dict(enumerate(chosen.ends, 1)),
        verso_middle: dict(
            enumerate(
                fitter.run(starts[verso_middle], limits[verso_middle][11][1], 11), 1
            )
        ),
        ("148v", "3"): {},
    }
    columns = {}
    for key, rows in limits.items():
        start = starts[key]
        if set(range(1, _LINE_COUNT + 1)) != rows.keys() | guesses[key].keys():
            raise ValueError(f"Unexpected Jeremiah line positions: {key}")
        lines = []
        for number, last in sorted((rows | guesses[key]).items()):
            observed = rows.get(number)
            if last is None:
                lines.append(None)
                continue
            stop = last[1] if isinstance(last, tuple) else last
            if not start < stop or (
                observed and not start <= observed[0] < observed[1] <= stop
            ):
                raise ValueError(f"Jeremiah line {key}, {number} misses its anchors")
            source = sources[key].get(str(number)) or {}
            partial = {anchor(values) for values in source.get("partial", ())}
            for index in range(start, stop):
                expected = aa.MISSING
                if observed and observed[0] <= index < observed[1]:
                    expected = aa.BEAM if index in partial else aa.EXTANT
                if atoms[index].status != expected:
                    raise ValueError(
                        f"Jeremiah line {key}, {number}: {atoms[index].ref} disagrees with the dataset"
                    )
            lines.append(atoms[start:stop])
            start = stop
        if start != rows[_LINE_COUNT][1]:
            raise ValueError(f"Jeremiah column {key} does not end at line 28's anchor")
        columns[key] = lines
    if columns["148v", "2"][16][0].ref != _MARK_ONLY:
        raise ValueError(
            "The surviving mark of Jeremiah 32:25 atom 4 belongs to line 17"
        )
    return columns, target, fits


def _location(ref):
    chapter, verse, number = ref
    return f"{chapter}:{verse} atom {number}"


def _atom(atom):
    label = f"Jeremiah {_location(atom.ref)}. {_STATUS_LABEL[atom.status]}."
    position = "conjectural" if atom.status == aa.MISSING else "aligned"
    if atom.ref == _MARK_ONLY:
        position = "mark-only"
        label += " Only the munaḥ is identifiable."
    if atom.ref in _PROVISIONAL:
        label += " Provisional assignment."
    css = f"leaf-atom leaf-{atom.status}"
    contents = atom.text + atom.suffix
    if atom.ref == _QERE_ONLY:
        css += " leaf-qere-only"
        label += f" Qere without a ketiv ({atom.text})."
        contents = mb_html.span_c(contents, "leaf-visually-hidden")
    return mb_html.span(
        contents,
        {
            "class": css,
            "data-atom": ":".join(map(str, atom.ref)),
            "data-placement": position,
            "title": label,
        },
    )


def _line_gutter(number, atoms, heading=None):
    attrs = {"class": "leaf-number"}
    if heading:
        attrs["title"] = heading
    contents = [mb_html.span(str(number), attrs)]
    for chapter, verse, index in (atom.ref for atom in atoms):
        if index == 1:
            verse_attrs = {"title": f"Jeremiah {chapter}:{verse} starts here"}
            label = (
                mb_html.bold(f"{chapter}:", verse_attrs)
                if verse == 1
                else mb_html.span(str(verse), verse_attrs)
            )
            contents.extend((" ", label))
    # A separator ends at the atom it precedes, even after a blank line.
    for atom in atoms:
        for letter, kind in atom.breaks_before:
            contents.extend((" ", mb_html.bdi(letter, {"title": kind})))
    return mb_html.span(contents, {"class": "leaf-gutter", "dir": "ltr"})


def _line(page, col, number, atoms, notes, *, indent, short):
    attrs = {
        "class": "leaf-line",
        "id": f"{page}-c{col}-l{number}",
        "data-line": str(number),
    }
    if atoms is None:
        attrs["class"] += " leaf-blank"
        return mb_html.div(
            [
                _line_gutter(number, ()),
                mb_html.span_c("Blank", "leaf-blank-label"),
            ],
            attrs,
        )
    pieces = []
    for index, atom in enumerate(atoms):
        if index and not atoms[index - 1].suffix.endswith(_MAQAF):
            pieces.append(" ")
        pieces.append(_atom(atom))
    heading = (
        f"Line {number}, Jeremiah {_location(atoms[0].ref)}–{_location(atoms[-1].ref)}"
    )
    if note := notes.get(f"{col}:{number}"):
        heading += f". {note}"
    if all(atom.status == aa.MISSING for atom in atoms):
        attrs["class"] += " leaf-unavailable"
    if short:
        attrs["class"] += " leaf-short"
    text_attrs = {"class": "leaf-text", "dir": "rtl", "lang": "hbo"}
    if indent:
        text_attrs["class"] += " leaf-indent"
    return mb_html.div(
        [
            _line_gutter(number, atoms, heading),
            mb_html.span(pieces, text_attrs),
        ],
        attrs,
    )


def _photograph(filename, caption, alt, source):
    return mb_html.htel_mk(
        "figure",
        {"class": "leaf-photo"},
        [
            mb_html.img({"src": _ASSET_PATH + filename, "alt": alt, "loading": "lazy"}),
            mb_html.htel_mk(
                "figcaption", flex_contents=mb_html.anchor_h(caption, source)
            ),
        ],
    )


def _page(page, source, columns, chosen):
    photograph = _photograph(
        f"{page}.jpg",
        f"Page {page}, color photograph at Wikimedia Commons",
        f"The three body-text columns and the torn edge on page {page}",
        source["sources"][0],
    )
    columns_html = []
    for col in _COLUMNS:
        reconstructed_sections = (page, col) == ("148v", "1")
        rows = []
        for number, atoms in enumerate(columns[page, col], 1):
            position = (page, col, number)
            indent = position in _INDENTS or (
                reconstructed_sections and number == chosen.setumah_line
            )
            short = position in _PHOTOGRAPHED_SHORT_LINES or (
                reconstructed_sections
                and number in (chosen.setumah_line - 1, chosen.petuhah_line - 1)
            )
            rows.append(
                _line(
                    page,
                    col,
                    number,
                    atoms,
                    source["notes"],
                    indent=indent,
                    short=short,
                )
            )
        columns_html.append(
            mb_html.div(
                [mb_html.heading_level_3(f"Column {col}"), *rows],
                {"class": "leaf-column", "dir": "ltr", "data-column": col},
            )
        )
    return mb_html.htel_mk(
        "section",
        {"id": page, "aria-labelledby": f"heading-{page}"},
        [
            mb_html.heading_level_2(f"Page {page}", {"id": f"heading-{page}"}),
            mb_html.htel_mk(
                "details",
                flex_contents=[
                    mb_html.htel_mk("summary", flex_contents="Show color photograph"),
                    photograph,
                ],
            ),
            mb_html.div(
                mb_html.div(columns_html, {"class": "leaf-columns"}),
                {
                    "class": "leaf-scroll",
                    "dir": "rtl",
                    "tabindex": "0",
                    "role": "region",
                    "aria-label": f"Page {page}, three columns",
                },
            ),
        ],
    )


def _section_evidence(pages, target, fits, missing_count):
    chosen = fits[True, False]
    rows = [
        mb_html.table_row_of_headers(
            (
                "Setumah",
                "Petuḥah",
                "32:15 starts",
                "Blank line",
                "32:16 starts",
                "Fit error",
            )
        )
    ]
    for fit in fits.values():
        rows.append(
            mb_html.table_row_of_data(
                (
                    "Next-line indent" if fit.indented else "Inline gap",
                    "Blank line" if fit.blank else "End-of-line space",
                    str(fit.setumah_line),
                    str(fit.petuhah_line - 1) if fit.blank else "—",
                    str(fit.petuhah_line),
                    f"{fit.error:.1f}",
                )
            )
        )
    return [
        mb_html.heading_level_2(
            "Section breaks in the lost text", {"id": "section-breaks"}
        ),
        mb_html.para(
            [
                "MAM records a setumah before Jeremiah 32:15 and a petuḥah before 32:16. "
                "The introduction to MAM attributes section divisions in missing parts of Prophets and Writings "
                "to Yehoshua Kimḥi’s record. ",
                mb_html.anchor_h("Introduction to MAM, chapter 4", _INTRO),
            ]
        ),
        mb_html.para(
            "The crops from the color photograph of page 148r show one of the two forms "
            "of a setumah, the next-line indent, and both forms of a petuḥah. "
            "The inline setumah (a gap within a line) appears only in the layout comparison."
        ),
        *[
            _photograph(filename, caption, alt, pages[page]["sources"][0])
            for filename, caption, page, alt in _CROPS
        ],
        mb_html.para(
            "We tested four layouts for the lost text at the start of page 148v, column 1. "
            "Each pairs one setumah form (next-line indent or inline gap) with one petuḥah form "
            "(blank line or end-of-line space). "
            f"All four fit the {missing_count} atoms into the first 18 ruled positions. "
            "The reconstruction above shows the first layout in the table."
        ),
        mb_html.div(mb_html.table(rows, {"class": "center"}), {"class": "table-wrap"}),
        mb_html.para(
            [
                "We chose a next-line indent for Jeremiah 32:15 on ",
                mb_html.anchor_h(
                    f"line {chosen.setumah_line}", f"#148v-c1-l{chosen.setumah_line}"
                ),
                " because that setumah form survives on page 148r. "
                "Of the two layouts with an indent, the one that leaves end-of-line space before "
                "Jeremiah 32:16 on ",
                mb_html.anchor_h(
                    f"line {chosen.petuhah_line}", f"#148v-c1-l{chosen.petuhah_line}"
                ),
                " has the lower fit error. "
                "The inline gap paired with a blank line has the lowest fit error overall. "
                "The scores depend on estimated widths, so the original line divisions remain uncertain.",
            ]
        ),
        mb_html.para(
            f"The fit uses the median width of the ten surviving lines in column 1 ({target:g} units). "
            "The model assigns every consonant the same width (one unit) and counts a space between atoms as half a unit. "
            "An indent or inline gap adds four units. The fit error sums the squared deviations "
            "from the median, allowing short lines before a next-line indent or an end-of-line petuḥah. "
            "A blank line uses one of the 18 ruled positions."
        ),
    ]


def render():
    pages = json.loads(build_paths.aleppo_torn_leaf().read_text(encoding="utf-8"))[
        "pages"
    ]
    columns, target, fits = _line_ranges(tuple(_read_atoms()), pages)
    body = [
        mb_html.heading_level_1(TITLE),
        mb_html.para(
            [
                mb_html.anchor_h(
                    "Where the codex survives",
                    "coverage-and-status.html#where-the-codex-survives",
                ),
                " · ",
                mb_html.anchor_h(
                    "Jeremiah in the example edition",
                    vel.near_aleppo_href(tbn.BK_JEREM, 31, 34),
                ),
                " · ",
                mb_html.anchor_h("Page 148r", "#148r"),
                " · ",
                mb_html.anchor_h("Page 148v", "#148v"),
                " · ",
                mb_html.anchor_h("Section breaks", "#section-breaks"),
            ]
        ),
        mb_html.para(
            [
                "Near-Aleppo text follows the body lines of the Aleppo Codex on pages 148r and 148v. "
                "Read each page from the right-hand column. Line numbers count all 28 ruled positions "
                "including the blank line. The margin gives the line number followed by the "
                "numbers of any verses that start there. A bold chapter number with a colon marks verse 1. ",
                mb_html.bdi(hlet.SAMEKH),
                " marks a setumah and ",
                mb_html.bdi(hlet.PE),
                " marks a petuḥah. Each section letter appears on the line where the break ends.",
            ]
        ),
        mb_html.para(
            "The surviving text fixes every column ending. The line records locate the aligned text "
            "and give some inferred ends at the torn edge. Between those anchors, proposed line divisions "
            "distribute the missing text across the available lines using consonant counts and spaces."
        ),
        mb_html.para(
            [
                mb_html.span_c("Extant", "leaf-extant"),
                " · ",
                mb_html.span_c("Partly extant (BEAM)", "leaf-beam"),
                " · ",
                mb_html.span_c("Missing", "leaf-missing"),
                " · ",
                mb_html.span_c(
                    "Conjectural placement", "leaf-missing leaf-conjectural"
                ),
            ],
            {"class": "leaf-key"},
        ),
        mb_html.para(
            [
                "The colors apply to an entire atom, a written form between spaces or maqaf marks. "
                "BEAM requires identifiable consonantal ink. The fold and seam below the tear count as extant. "
                "Unassigned traces leave the surrounding missing labels provisional. The circle on page 148r marks "
                "a qere without a ketiv. ",
                mb_html.anchor_h(
                    "Line records and photographs", TORN_LEAF_OBSERVATIONS
                ),
            ]
        ),
        *[_page(page, pages[page], columns, fits[True, False]) for page in _PHOTOS],
        *_section_evidence(
            pages,
            target,
            fits,
            sum(len(line) for line in columns["148v", "1"][:18] if line),
        ),
        mb_html.para(
            [
                "Photograph crops from the high-resolution scans at Wikimedia Commons, which marks the file as public domain. ",
                mb_html.anchor_h(
                    "Source and rights information",
                    pages["148r"]["sources"][0].split("?")[0] + "#Licensing",
                ),
            ]
        ),
        mb_html.script((), {"src": _WIDTH_SCRIPT, "defer": "defer"}),
    ]
    document = mb_html.html_el2(
        TITLE,
        body,
        ("../document.css", "../MAM-parsed/style.css", "style.css"),
        other={
            "body_class": "jeremiah-leaf",
            "viewport": True,
            "head_style": Path(__file__)
            .with_suffix(".css")
            .read_text(encoding="utf-8"),
        },
    )
    blocks = dict.fromkeys(
        ("figure", "figcaption", "section", "details", "summary"), "\n"
    )
    options = {
        **mb_html._HGL_POLICY,
        "hgl-max-line-len": -1,
        "hgl-line-breaks-allowed": True,
        "hgl-add-wbr": False,
        "hgl-lb1": mb_html._HGL_POLICY["hgl-lb1"] | blocks,
        "hgl-lb2": mb_html._HGL_POLICY["hgl-lb2"] | blocks,
    }
    lines = mb_html_get_lines.get_lines_from_html_el(options, document)
    comment = provenance.generated_html_comment(__file__)
    images = [*(f"{page}.jpg" for page in _PHOTOS), *(crop[0] for crop in _CROPS)]
    assets = {
        (path := _ASSET_PATH + name): (build_paths.input_dir() / path).read_bytes()
        for name in images
    }
    return {
        PAGE: (f"<!doctype html>\n<!-- {comment} -->\n" + "\n".join(lines)).encode(
            "utf-8"
        ),
        _WIDTH_SCRIPT: Path(__file__).with_suffix(".js").read_bytes(),
        **assets,
    }
