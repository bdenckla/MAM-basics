"""Mark each verse of MAM-parsed plus with SDS and make its projected text.

SDS marks each verse from the source-shaped sidecar, and the projection then
makes the marked verse's projected text. In a verse with two cantillations the
projection takes the combined text, which SDS passes through unmarked: each of
its atoms takes the distinctions of the same atom in the two cantillations'
texts, which must agree. Nothing here is written to disk.
"""

from mb_cmn import bib_locales
from mb_cmn.minirow import MinirowExt
from phonetic_mam import display_schema, mam_projection, sds, source_sidecar

_REQUIRE = display_schema.require


def marked_books():
    """Each book's marked projected verses and its dual-cantillation source.

    Each item is (book, verses, dual_source), in the order of ALL_BK39_IDS. Each
    verse is (bcvt, its marked projected text, its annotations), and each
    annotation's text is generic. The dual source holds column E of each
    unmarked verse of a book with two cantillations, and is empty for every
    other book.
    """
    books = {}
    for raw, marked in source_sidecar.iter_marked_verses():
        book = raw["book"]
        bcvt = bib_locales.mk_bcvtmam(book, raw["chapter"], raw["verse"])
        row = MinirowExt(*(tuple(cell) for cell in marked["row"]), ())
        verse, annotations = mam_projection.project_verse(bcvt, row)
        if bib_locales.has_dualcant(bcvt):
            verse = _mark_combined(bcvt, verse, row)
        verses, dual_source = books.setdefault(book, ([], []))
        notes = [{**note, "text": sds.fold(note["text"])} for note in annotations]
        verses.append((bcvt, verse, notes))
        if book in bib_locales.BK39IDS_OF_BOOKS_WITH_DUALCANT:
            dual_source.append(tuple(raw["row"][2]))
    return [(book, verses, dual) for book, (verses, dual) in books.items()]


def _letter_atoms(verse):
    """Each atom of a projected verse that has a letter, with where it stands."""
    atoms = []
    for index, element in enumerate(verse["elements"]):
        kind = element["kind"]
        if kind == "layout":
            continue
        if kind == "text":
            parameters = ("text",)
        elif kind == "qamats":
            parameters = ("first", "second")
        else:
            raise display_schema.PublicReleaseError(f"unknown element kind {kind!r}")
        for parameter in parameters:
            for piece, text in enumerate(sds._SPLIT.split(element[parameter])):
                if any(sds.is_letter(char) for char in text):
                    atoms.append((index, parameter, piece, text))
    return atoms


def _distinctions(atom):
    """Each letter of an atom, with whether it has a vocal shewa and a dagesh ḥazaq."""
    return [
        (cluster[0], sds.SHEVA_NA in cluster, sds.DAGESH_XAZAQ in cluster)
        for cluster in sds.clusters(atom)
        if sds.is_letter(cluster[0])
    ]


def _mark_atom(bcvt, text, distinctions):
    """Give an atom's letters the distinctions given, in place of any it has."""
    clusters = sds.clusters(sds.fold(text))
    letters = [cluster[0] for cluster in clusters if sds.is_letter(cluster[0])]
    _REQUIRE(
        letters == [letter for letter, _, _ in distinctions],
        f"{bcvt}: the combined atom {text!r} has other letters than its cantillations",
    )
    marked, position = [], 0
    for cluster in clusters:
        if sds.is_letter(cluster[0]):
            _, vocal, hazaq = distinctions[position]
            position += 1
            _REQUIRE(
                (sds.SHEVA in cluster or not vocal)
                and (sds.DAGESH in cluster or not hazaq),
                f"{bcvt}: the combined atom {text!r} lacks a shewa or dot to mark",
            )
            if vocal:
                cluster = cluster.replace(sds.SHEVA, sds.SHEVA_NA)
            if hazaq:
                cluster = cluster.replace(sds.DAGESH, sds.DAGESH_XAZAQ)
        marked.append(cluster)
    return "".join(marked)


def _mark_combined(bcvt, verse, row):
    """Mark the combined text with the distinctions both cantillations give it."""
    combined = _letter_atoms(verse)
    strands = [
        _letter_atoms(mam_projection.project_verse(bcvt, row, cantillation=key)[0])
        for key in mam_projection.CANTILLATIONS
    ]
    _REQUIRE(
        all(len(atoms) == len(combined) for atoms in strands),
        f"{bcvt}: the cantillations' texts and the combined text differ in atoms",
    )
    texts = {}
    for (index, parameter, piece, text), *others in zip(combined, *strands):
        first, second = (_distinctions(other[3]) for other in others)
        _REQUIRE(
            first == second,
            f"{bcvt}: the cantillations disagree on the combined atom {text!r}",
        )
        pieces = texts.setdefault(
            (index, parameter),
            sds._SPLIT.split(verse["elements"][index][parameter]),
        )
        pieces[piece] = _mark_atom(bcvt, text, first)
    elements = [dict(element) for element in verse["elements"]]
    for (index, parameter), pieces in texts.items():
        elements[index][parameter] = "".join(pieces)
    return {**verse, "elements": elements}
