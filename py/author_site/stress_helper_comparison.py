"""Render the comparison with both printed editions from checked forms and crops.

index.html is the comparison, from in/stress-helpers/common.json, koren.json and
simanim-tanakh.json. Each row shows MAM's word above the printed observations at the
same occurrence, with pages and scan crops. A counterpart records agreement on the
compared mark. Batch 1 is the original set of comparisons. Batch 2 adds the differences
that a census of five accents found. The page's Batch control shows either batch or
both. Every difference has the printed text, page, scan and crops.

in/stress-helpers/character-sets.json declares the printed forms' character set, as Ben's
rule "A transcription declares its character set" asks of each transcription of page
images; the rule is a section of his common instruction body, whose canonical copy is
dot-Codex/user-wide-AGENTS.md.  It declares one region, printed: each record's printed
form, read from the scan that the record names.  Its set admits the 27 Hebrew letters and
lists 30 other characters by code point and Unicode name: SPACE, COMBINING GRAPHEME
JOINER, HEBREW PUNCTUATION MAQAF, and the 12 HEBREW ACCENT and 15 HEBREW POINT characters
that the printed forms use.  In no region are MAM's forms, quoted for comparison; the
notes, locations and coverage; the identifiers, pages, scans, crops and links; this
module's vocabulary; and the editions' credit lines.  Ben approved the region and its set
on 2026-12-02, and the declaration records his answer.

py/tests/test_transcription_character_sets.py, which py/main_test.py runs, reads the
inputs through load_inputs, as render does, and fails on any character of a printed form
outside the set, and on any key of the inputs to which it gives neither the region nor
none.  A printed form that seems to need another character is either a misreading, to be
fixed, or a character that Ben approves for the set; the declaration records each
addition with his words.
"""

from __future__ import annotations

from collections import Counter
from html import escape
import json
from pathlib import Path
import re

from accgram import printed_decalogue_strands as accent_names
from mb_author import author
from mb_cmn import bib_locales, paths, provenance, site_links, uni_denorm
from mb_misc import printed_tradition
from mb_misc.osis_book_abbrevs import BOOK_ABBREVS

DIRECTORY = "stress-helpers"
_FNAME = "index.html"
HREF = f"{DIRECTORY}/{_FNAME}"
# The page's <title> and <h1>, and its link text on the site's index.  Ben asked on
# 2026-11-14 for the title "Stress helpers in MAM, Koren Classic Tanakh, and Feldheim
# Simanim Tanakh" to be shortened to "Stress helpers in MAM, Koren, and Simanim".  His
# words govern this title's bare "Simanim", which the hebrew-prose skill's checklist
# item 7 otherwise avoids; other mentions of the two editions keep their own names.
TITLE = "Stress helpers in MAM, Koren, and Simanim"
# Each edition's name in prose and its abbreviation in a row's labels.
_EDITIONS = {
    "koren": ("Koren", "Kor"),
    "simanim-tanakh": ("the Simanim Tanakh", "Sim"),
}
# A row's editions, abbreviated, beside its printed word, in its difference's label and
# in the Filter menu.
_FILTER_EDITIONS = {
    ("koren", "simanim-tanakh"): "KorSim",
    ("koren",): "Kor",
    ("simanim-tanakh",): "Sim",
}
# Each abbreviation's hover.  Ben, 2026-11-18: "In individual rows, change "Koren /
# SimTan" to "KorSim", hover explained to mean "both Koren and Simanim"."  His words
# govern the hovers' bare "Simanim", as they govern TITLE's.
_ABBREVIATIONS = {
    "Kor": "Koren",
    "Sim": "Simanim",
    "KorSim": "both Koren and Simanim",
}
# Each category has a row label and a filter label.
CATEGORIES = {
    "no-helper": ("no SH in {edition}", "No SH in {edition}"),
    "gerstar-telg": (
        "Geresh or gershayim + telisha gedolah",
        "Gerstar + tel. g. — {edition}",
    ),
    "redundant-mam": ("redundant SH in MAM", "Redundant SH in MAM — {edition}"),
    "redundant-edition": ("redundant SH in {edition}", "Redundant SH in {edition}"),
    "extra-helper": ("SH in {edition} only", "SH in {edition} only"),
    "different-placement": (
        "Different SH placement",
        "Different SH placement — {edition}",
    ),
    "different-accent": ("Different accent", "Different accent — {edition}"),
    "different-grouping": ("Different grouping", "Different grouping — {edition}"),
}
# A record's batch and the batch's label in the Batch control.  Ben, 2026-11-18, when
# results.html was merged into this page: "add another filter control, with options
# batch 1, batch 2, all batches. where batch 1 is pre-merge index.html and batch 2 is
# pre-merge results.html. Default all batches."
_BATCHES = {1: "Batch 1", 2: "Batch 2"}
# A record's strand key, for a word of the Decalogues, and the strand's name in Hebrew
# letters, which keeps the surrounding font (the hebrew-prose skill's rendered-prose
# reference).
_STRANDS = {"taxton": accent_names.TAHTON, "elyon": accent_names.ELYON}
# A record's page section, for a page outside an edition's main text: the letter before
# its page number, and the hover that explains them.  Koren's appendix Decalogues are on
# pages numbered apart from its main text.  Ben, 2026-11-18: "Change "appendix p. 38"
# and the like to "p. A38" with a hover-explanation of what "A38" means".
_PAGE_SECTIONS = {
    "appendix": (
        "A",
        "{edition}’s appendix, page {page}, numbered apart from its main text",
    ),
}
# What in a note gets an abbreviation's hover: a whole abbreviation.  Each "the printed
# tradition" gets the hover of mb_misc/printed_tradition.py.
_ABBREVIATION_RE = re.compile(r"(?<!\w)(KorSim|Kor|Sim)(?!\w)")
DEFAULT_SIZE = 30
_TELISHA_QETANNA = "telisha qetannah"
_ZARQA = "zarqa"
_ACCENT_NAME_RE = re.compile(
    r"(?<!\w)("
    + "|".join(
        map(
            re.escape,
            (
                accent_names.ROM_TELISHA_GEDOLAH,
                _TELISHA_QETANNA,
                accent_names.ROM_GERSHAYIM,
                accent_names.ROM_GERESH,
                accent_names.ROM_QADMA,
                accent_names.ROM_TEVIR,
                accent_names.ROM_SEGOLTA,
                accent_names.ROM_REVIA,
                accent_names.ROM_METEG,
                accent_names.ROM_PASHTA,
                accent_names.ROM_MERKHA,
                accent_names.ROM_MAHAPAKH,
                "yetiv",
                accent_names.ROM_MUNAX,
                _ZARQA,
                accent_names.ROM_TIPEHA,
                accent_names.ROM_ZAQEF_QATAN,
                accent_names.ROM_MAQAF,
            ),
        )
    )
    + r")(?!\w)",
    re.IGNORECASE,
)
# A run of Hebrew -- letters, points, accents, maqaf, sof pasuq, and the CGJ that MAM puts
# between an accent and a meteg -- with the spaces between its words, as accgram's
# wrap_hebrew_runs takes one.
_HEBREW = (
    "\N{COMBINING GRAPHEME JOINER}"
    "\N{HEBREW ACCENT ETNAHTA}-\N{HEBREW PUNCTUATION GERSHAYIM}"
)
_HEBREW_RUN_RE = re.compile(f"[{_HEBREW}]+(?: +[{_HEBREW}]+)*")


def _abbr(name, title=None):
    """The name with a hover: an abbreviation's meaning, unless a title is given."""
    title = escape(title or _ABBREVIATIONS[name], quote=True)
    return f'<abbr title="{title}">{escape(name)}</abbr>'


def _romanize(text):
    return _ACCENT_NAME_RE.sub(r'<span class="romanized">\1</span>', escape(text))


def _abbreviated(text):
    """English with its romanized names italic, and with a hover on each abbreviation."""
    pieces = []
    cursor = 0
    for match in _ABBREVIATION_RE.finditer(text):
        pieces.append(_romanize(text[cursor : match.start()]))
        pieces.append(_abbr(match.group(0)))
        cursor = match.end()
    pieces.append(_romanize(text[cursor:]))
    return "".join(pieces)


def _english(text):
    """English with its romanized names italic, and with a hover on each abbreviation
    and each "the printed tradition"."""
    return printed_tradition.explain_html(text, plain=_abbreviated)


def _prose(text):
    """Prose with its English as _english gives it and its Hebrew isolated for
    direction: pointed Hebrew in the pointed-Hebrew font, and unpointed Hebrew, such as
    a strand's name, in the surrounding font (the hebrew-prose skill's rendered-prose
    reference, "Unpointed Hebrew keeps the surrounding font")."""
    pieces = []
    cursor = 0
    for match in _HEBREW_RUN_RE.finditer(text):
        run = match.group(0)
        lang = "" if author.is_unpointed_hebrew(run) else ' lang="hbo"'
        pieces.append(_english(text[cursor : match.start()]))
        pieces.append(f"<bdi{lang}>{escape(run)}</bdi>")
        cursor = match.end()
    pieces.append(_english(text[cursor:]))
    return "".join(pieces)


def _marked_label(template, edition):
    """A row's label, with a hover on its SH and on its editions' abbreviation."""
    return _abbr(edition).join(
        _romanize(part).replace("SH", '<abbr title="stress helper">SH</abbr>')
        for part in template.split("{edition}")
    )


def _linked_note(note):
    # The input carries authored prose and an optional source link.
    prose = _prose(note["text"])
    href = note.get("href")
    if href:
        href = escape(href, quote=True)
        source = escape(note.get("label", "MAM doc-note"))
        prose += f' <a href="{href}">{source}</a>'
    paragraph = f"<p>{prose}</p>"
    if disclosure := note.get("disclosure"):
        summary = escape(disclosure)
        return f'<details class="source-note"><summary>{summary}</summary>{paragraph}</details>'
    return paragraph


def _reading(label, content, crops=""):
    """One word or mark comparison, with its label and any evidence above it."""
    return (
        f'<div class="reading" dir="ltr"><span class="edition">{label}</span>'
        f'<div class="reading-detail">{crops}{content}</div></div>'
    )


def _word(word):
    return f'<span class="hebrew" dir="rtl" lang="hbo">{escape(word)}</span>'


def _crops(source, edition_id, reference, labeled):
    edition, short = _EDITIONS[edition_id]
    captions = source.get("crop_labels", {})
    crops = []
    for item in source["crops"]:
        src = escape(item, quote=True)
        caption = captions.get(item)
        labels = [_abbr(short)] if labeled else []
        if caption:
            labels.append(escape(caption))
        label = f'<span class="source">{", ".join(labels)}</span>' if labels else ""
        description = f"{edition} scan crop for {reference}"
        if caption:
            description += f", {caption.lower()}"
        alt = escape(description, quote=True)
        crops.append(
            f'<a class="scan" hidden href="{src}">{label}<img src="{src}" alt="{alt}" '
            'loading="lazy" decoding="async"></a>'
        )
    return "".join(crops)


def _notes(sources):
    """The row's notes, each once.  The row names its editions beside their printed word,
    so a note that the editions share needs no names before it."""
    return "".join(
        dict.fromkeys(
            _linked_note(note)
            for source in sources.values()
            for note in source.get("notes", ())
        )
    )


def _outcomes(sources):
    """Each outcome's editions, with identical printed differences shown together."""
    groups = {}
    for edition, source in sources.items():
        groups.setdefault((source["category"], source["printed"]), []).append(edition)
    return [
        (category, _FILTER_EDITIONS[tuple(editions)])
        for (category, _), editions in groups.items()
    ]


def _readings(record, sources, counterparts, reference):
    reading = _reading("MAM", _word(record["mam"]))
    groups = {}
    for edition, source in sources.items():
        groups.setdefault(source["printed"], []).append(edition)
    for printed, editions in groups.items():
        abbreviation = _FILTER_EDITIONS[tuple(editions)]
        crops = "".join(
            _crops(sources[edition], edition, reference, len(editions) > 1)
            for edition in editions
        )
        reading += _reading(_abbr(abbreviation), _word(printed), crops)
    for edition, source in counterparts.items():
        short = _EDITIONS[edition][1]
        outcome = f'<span class="compared-mark">{_english(source["mark"])}</span>'
        reading += _reading(
            _abbr(short), outcome, _crops(source, edition, reference, False)
        )
    return reading


def _row(sources, outcomes):
    record = next(iter(sources.values()))
    counterparts = {
        edition: counterpart
        for source in sources.values()
        for edition, counterpart in source.get("counterparts", {}).items()
    }
    evidence = sources | counterparts
    if len(evidence) != len(sources) + len(counterparts):
        raise ValueError(f"Duplicate edition evidence: {_comparison_key(record)}")
    reference = f'{BOOK_ABBREVS[record["book"]]} {record["chapter"]}:{record["verse"]}'
    location = record.get("location")
    crop_reference = f"{reference}, {location.lower()}" if location else reference
    verse_href = escape(record["verse_href"], quote=True)
    label = f'<a href="{verse_href}">{escape(reference)}</a>'
    for key, source in evidence.items():
        edition, short = _EDITIONS[key]
        scan = escape(source["scan"], quote=True)
        page_prefix = f"{_abbr(short)} " if len(evidence) > 1 else ""
        page = str(source["page"])
        if section := source.get("page_section"):
            letter, hover = _PAGE_SECTIONS[section]
            page = _abbr(f"{letter}{page}", hover.format(edition=edition, page=page))
        label += (
            f'<br><span class="source" title="{scan}">{page_prefix}p. {page}</span>'
        )
    if location:
        label += f"<br><small>{escape(location)}</small>"
    if strand := record.get("strand"):
        label += f"<br><bdi>{_STRANDS[strand]}</bdi>"
    names = []
    for category, editions in outcomes:
        row_label, _ = CATEGORIES[category]
        if len(outcomes) > 1 and "{edition}" not in row_label:
            row_label += " — {edition}"
        names.append(f"<strong>{_marked_label(row_label, editions)}</strong>")
    reading = _readings(record, sources, counterparts, crop_reference)
    filter_values = " ".join(
        f"{category}-{editions}" for category, editions in outcomes
    )
    row_id = f' id="{record["case"]}"' if "case" in record else ""
    return (
        f'<tr{row_id} data-filter="{filter_values}" data-batch="{record["batch"]}">'
        f'<td class="readings" dir="rtl">{reading}</td>'
        f'<th scope="row">{label}</th>'
        f'<td class="difference">{"<br>".join(names)}{_notes(sources)}</td></tr>'
    )


def _comparison_key(record):
    """The MAM occurrence and compared text, independent of the printed outcomes."""
    return (
        bib_locales.get_bknu(record["book"]),
        record["chapter"],
        record["verse"],
        record.get("atom"),
        record.get("strand"),
        record.get("location"),
        record["mam"],
    )


def _rows(records_by_edition):
    """Group the two editions by MAM occurrence within a batch and count their outcomes."""
    comparisons = {}
    for edition_id, records in records_by_edition.items():
        for record in records:
            key = (*_comparison_key(record), record["batch"])
            comparisons.setdefault(key, {})[edition_id] = record
    case_ids = set()
    linked_cases = set()
    counts = Counter()
    batch_counts = Counter()
    rows = []
    # By verse, then by atom where the records give one; otherwise in input order.
    for key in sorted(comparisons, key=lambda key: (*key[:3], key[3] or 0)):
        sources = comparisons[key]
        records = tuple(sources.values())
        record = records[0]
        for field in ("verse_href", "case"):
            if any(r.get(field) != record.get(field) for r in records):
                raise ValueError(f"Inconsistent {field}: {key}")
        if case := record.get("case"):
            if not re.fullmatch(r"[a-z][a-z0-9-]*", case) or case in case_ids:
                raise ValueError(f"Invalid or duplicate case ID: {case}")
            case_ids.add(case)
        for source in records:
            for note in source.get("notes", ()):
                if note.get("href", "").startswith("#"):
                    linked_cases.add(note["href"][1:])
        outcomes = _outcomes(sources)
        counts.update(f"{category}-{editions}" for category, editions in outcomes)
        batch_counts[record["batch"]] += 1
        rows.append(_row(sources, outcomes))
    if missing := linked_cases - case_ids:
        raise ValueError(f"Unknown cases in related-case links: {sorted(missing)}")
    return rows, counts, batch_counts


def _option(value, label, count):
    """A menu choice showing its count of rows, with its label also kept apart from the
    count.  controls.js recounts each menu's choices for the other menu's choice, as Ben
    chose on 2026-11-18 (his answer "2A"), and writes each label anew from data-label.
    """
    label = escape(label)
    return f'<option value="{value}" data-label="{label}">{label} ({count})</option>'


def _filter_choices(rows, counts):
    choices = [_option("", "All differences", len(rows))]
    for category, (_, template) in CATEGORIES.items():
        for edition in _FILTER_EDITIONS.values():
            filter_value = f"{category}-{edition}"
            if count := counts[filter_value]:
                label = template.format(edition=edition)
                choices.append(_option(filter_value, label, count))
    return "".join(choices)


def _batch_choices(rows, batch_counts):
    choices = [_option("", "All batches", len(rows))]
    for batch, label in _BATCHES.items():
        choices.append(_option(batch, label, batch_counts[batch]))
    return "".join(choices)


def _controls(choices, batch_choices, filter_title):
    return f"""<div class="controls">
<div class="size-control">
<label for="hebrew-size">Hebrew size <output id="size-value" for="hebrew-size">{DEFAULT_SIZE} px</output></label>
<input id="hebrew-size" type="range" min="20" max="48" step="1" value="{DEFAULT_SIZE}">
<button id="size-reset" type="button">Reset</button>
</div>
<label>Search <input id="find" type="search" placeholder="Verse or Hebrew"></label>
<label>Filter <select id="filter" title="{filter_title}">{choices}</select></label>
<label>Batch <select id="batch">{batch_choices}</select></label>
<button id="toggle-images" type="button" aria-controls="observations" aria-expanded="false">Show images</button>
<output id="visible" aria-live="polite"></output>
</div>"""


def _mam_credit(page):
    mam_href = site_links.site_href(page, "MAM-with-doc/index.html")
    return f"""<p class="credit">MAM text from <a href="{mam_href}">MAM-with-doc</a>, based on
Miqra according to the Masorah at Hebrew Wikisource, <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>.</p>"""


def _credits(inputs, page):
    """The page's credits: each printed edition's, the crops', and MAM's."""
    editions = "\n".join(
        f'<p class="credit">{escape(data["edition_credit"])}</p>'
        for data in inputs.values()
    )
    return f"""{editions}
<p class="credit">The crops document the marks at the compared locations. The rights in the crops belong to the respective rights holders.</p>
{_mam_credit(page)}"""


def _document(common, inputs, generated_comment):
    rows, counts, batch_counts = _rows(
        {edition_id: data["differences"] for edition_id, data in inputs.items()}
    )
    choices = _filter_choices(rows, counts)
    batch_choices = _batch_choices(rows, batch_counts)
    *meanings, last = (
        f"{name} means {hover}" for name, hover in _ABBREVIATIONS.items()
    )
    filter_title = (
        "SH means stress helper. Gerstar means geresh or gershayim."
        f" Tel. g. means {accent_names.ROM_TELISHA_GEDOLAH}."
        f" {', '.join(meanings)}, and {last}."
    )
    body = "\n".join(rows)
    coverage = "\n".join(f"<p>{_prose(line)}</p>" for line in common["coverage"])
    return f"""<!doctype html>
<!-- {escape(generated_comment)} -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLE}</title>
<link rel="stylesheet" href="../document.css">
<link rel="stylesheet" href="../wlc/style.css">
<link rel="stylesheet" href="style.css">
<script src="controls.js" defer></script>
</head>
<body>
<main>
<h1>{TITLE}</h1>
<details>
<summary>Scope and editions</summary>
{coverage}
<p><a href="#credits">Edition and image credits</a></p>
</details>
{_controls(choices, batch_choices, filter_title)}
<div class="comparison-table">
<table id="observations">
<thead><tr><th scope="col">Text and evidence</th><th scope="col">Verse</th>
<th scope="col">Difference</th></tr></thead>
<tbody>
{body}
</tbody>
</table>
</div>
<footer id="credits">
{_credits(inputs, HREF)}
</footer>
</main>
</body>
</html>
"""


def _check_record(record, key):
    if record["category"] not in CATEGORIES:
        raise ValueError(f"Unknown comparison category: {record}")
    if record.get("batch") not in _BATCHES:
        raise ValueError(f"Missing or unknown batch: {key}")
    if not record["mam"] or not uni_denorm.has_std_mark_order(record["mam"]):
        raise ValueError(f"Missing or out-of-order mam: {key}")
    if "strand" in record and record["strand"] not in _STRANDS:
        raise ValueError(f"Unknown strand: {key}")
    if "atom" in record and not (
        isinstance(record["atom"], int) and record["atom"] > 0
    ):
        raise ValueError(f"Invalid atom: {key}")


def _check_evidence(record, key, output_dir):
    """Check a printed edition's page, scan and crops."""
    if not (isinstance(record["page"], int) and record["page"] > 0):
        raise ValueError(f"Invalid page: {key}")
    if not (isinstance(record["scan"], str) and record["scan"]):
        raise ValueError(f"Invalid scan: {key}")
    if "page_section" in record and record["page_section"] not in _PAGE_SECTIONS:
        raise ValueError(f"Unknown page section: {key}")
    if not record["crops"]:
        raise ValueError(f"Comparison lacks image evidence: {key}")
    if record.get("crop_labels", {}).keys() - set(record["crops"]):
        raise ValueError(f"Label without a crop: {key}")
    for item in record["crops"]:
        crop = Path(item)
        if len(crop.parts) != 2 or crop.parts[0] != "img":
            raise ValueError(f"Unexpected crop path: {item}")
        if not (output_dir / crop).is_file():
            raise FileNotFoundError(output_dir / crop)


def _check(edition_id, data, output_dir):
    """Check an edition's records for repeated occurrences and missing evidence."""
    refs = set()
    for record in data["differences"]:
        key = _comparison_key(record)
        if key in refs:
            raise ValueError(f"Duplicate comparison: {key}")
        refs.add(key)
        _check_record(record, key)
        printed = record["printed"]
        if not printed or not uni_denorm.has_std_mark_order(printed):
            raise ValueError(f"Missing or out-of-order printed: {key}")
        _check_evidence(record, key, output_dir)
        for edition, counterpart in record.get("counterparts", {}).items():
            if (
                edition not in _EDITIONS
                or edition == edition_id
                or not counterpart["mark"]
            ):
                raise ValueError(f"Invalid counterpart for {edition}: {key}")
            _check_evidence(counterpart, key, output_dir)
        if record["batch"] == 2 and not record.get("notes"):
            raise ValueError(f"Batch-2 record lacks notes: {edition_id} {key}")


def load_inputs(input_dir):
    """The comparison's inputs in input_dir: common.json, and each edition's file by its
    edition id.

    render reads them through this, and so does
    py/tests/test_transcription_character_sets.py, which holds each record's printed form
    to the set that in/stress-helpers/character-sets.json declares.
    """
    common = json.loads((input_dir / "common.json").read_text(encoding="utf-8"))
    inputs = {
        key: json.loads((input_dir / f"{key}.json").read_text(encoding="utf-8"))
        for key in _EDITIONS
    }
    return common, inputs


def render(input_dir, output_dir, *, generated_comment):
    """Write the combined report, with crops already in output_dir."""
    common, inputs = load_inputs(input_dir)
    for edition_id, data in inputs.items():
        _check(edition_id, data, output_dir)
    target = output_dir / _FNAME
    page = _document(common, inputs, generated_comment)
    target.write_text(page, encoding="utf-8", newline="\n")
    return [str(target)]


def gen_html_files():
    root = paths.repo_root()
    return render(
        root / "in" / DIRECTORY,
        paths.gh_pages_dir() / DIRECTORY,
        generated_comment=provenance.generated_html_comment(__file__),
    )
