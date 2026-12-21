"""Publish the validated public corpus and its complete licensed asset set."""

from collections import defaultdict

from mb_cmn import paths
from phonetic_mam import (
    change_log_layer,
    display_schema,
    example_display,
    release,
    renderer,
    sds,
    source_sidecar,
)
from py_html.forbidden_phonetic_marks import refuse_forbidden_phonetic_marks
from py_html.taamey_d_assets import site_font_assets


def _write(path, data):
    if path.is_file() and path.read_bytes() == data:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def _note_for_record(record, source_atoms):
    where = f"{record['book']} {record['chapter']}:{record['verse']}"
    address = record["path"], record["offset"]
    matches = [
        (text, marked)
        for path, offset, text, marked, *_ in source_atoms
        if (path, offset) == address
    ]
    display_schema.require(
        len(matches) == 1,
        f"{where}: expected one atom for pronunciation note at {address!r}",
    )
    text, marked = matches[0]
    letters = [cluster for cluster in sds.clusters(marked) if sds.is_letter(cluster[0])]
    number = record["letter_number"]
    display_schema.require(
        type(number) is int and 1 <= number <= len(letters),
        f"{where}: invalid letter number in pronunciation note at {address!r}",
    )
    letter = letters[number - 1]
    expected = {"resting": sds.SHEVA, "vocal": sds.SHEVA_NA}[record["after"]["mark"]]
    display_schema.require(
        letter[0] == record["letter"] and expected in letter,
        f"{where}: pronunciation note at {address!r} disagrees with the marked atom",
    )
    return sds.fold(text), number, record["reason"]


def _pronunciation_notes():
    """Group the selected provenance reasons with their source atoms by verse."""
    pending = defaultdict(list)
    for record in source_sidecar.read_changed_shewas():
        if "publish_on_verse_page" in record:
            display_schema.require(
                record["publish_on_verse_page"] is True,
                "publish_on_verse_page must be true when present",
            )
            key = record["book"], record["chapter"], record["verse"]
            pending[key].append(record)

    notes = defaultdict(dict)
    books = {book for book, _, _ in pending}
    for verse, bundle in source_sidecar.iter_verses(books=sorted(books)):
        book, chapter, number = verse["book"], verse["chapter"], verse["verse"]
        records = pending.pop((book, chapter, number), ())
        if records:
            source_atoms = change_log_layer.verse_layer(verse, bundle)["atoms"]
            notes[book][chapter, number] = [
                _note_for_record(record, source_atoms) for record in records
            ]
    display_schema.require(
        not pending, f"missing source verses for notes: {list(pending)}"
    )
    return notes


def render():
    """Generate one public site; never read or write a sibling repository."""
    release.validate_complete_release()
    pronunciation_notes = _pronunciation_notes()
    examples = release.read_examples()
    example_pages = example_display.page_texts(examples)
    # The index links the site font's SOURCE.txt, so the publication carries its support set.
    assets = site_font_assets()
    for name, data in renderer.source_assets().items():
        assets[f"phonetic-mam/{name}"] = data
    for name in example_display.IMAGE_NAMES:
        source = paths.in_dir() / "phonetic-mam-images" / name
        assets[f"phonetic-mam/img/{name}"] = source.read_bytes()
    root = paths.gh_pages_dir()
    for relative, data in assets.items():
        _write(root / relative, data)
    site = root / "phonetic-mam"
    for name, text in {"index.html": renderer.render_index(), **example_pages}.items():
        refuse_forbidden_phonetic_marks(text, name)
        _write(site / name, text.encode("utf-8"))
    for book in release.iter_books():
        book_pages = renderer.render_book_pages(
            book, notes=pronunciation_notes.get(book["book"])
        )
        for name, text in book_pages.items():
            refuse_forbidden_phonetic_marks(text, name)
            _write(site / name, text.encode("utf-8"))
