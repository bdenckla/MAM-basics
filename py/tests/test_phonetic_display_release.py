"""Complete-release validation and mechanical lints for the public display."""

from collections import Counter
import json

from lxml import html

from mb_cmn import bib_locales, paths
from phonetic_mam import (
    change_log,
    display_corrections,
    display_schema,
    example_display,
    release,
    renderer,
    source_sidecar,
)
from py_html.forbidden_phonetic_marks import refuse_forbidden_phonetic_marks


def test_complete_release_and_display_corrections():
    release.validate_complete_release()
    display_corrections.read()


def _selected_note_reasons():
    selected = Counter()
    for record in source_sidecar.read_changed_shewas():
        if record.get("publish_on_verse_page") is True:
            stem = renderer._book_stem(record["book"])
            chapter = renderer._chapter_filename(record["chapter"])
            selected[
                f"tnkh/{stem}/{chapter}", f"v{record['verse']}", record["reason"]
            ] += 1
    return selected


def _published_note_reasons(document, page):
    for note in document.xpath('//details[@class="pronunciation-note"]'):
        assert note[0].tag == "summary" and "open" not in note.attrib, page
        table = note.getprevious()
        assert table.tag == "table" and table.getparent().tag == "main", page
        heading = table.getprevious()
        assert heading.tag == "h2" and heading.get("class") == "verse-number", page
        atoms = {
            atom
            for cell in table.xpath('.//td[@lang="hbo"]')
            for atom in cell.text_content()
            .replace("\N{HEBREW PUNCTUATION MAQAF}", " ")
            .split()
        }
        for paragraph in note.xpath("./p"):
            labels = paragraph.xpath("./bdi")
            assert labels, page
            (rationale,) = paragraph.xpath('./span[@class="pronunciation-rationale"]')
            reason = " ".join(rationale.text_content().split())
            for label in labels:
                assert label.get("lang") == "hbo" and label.get("dir") == "rtl", page
                assert label.text in atoms, page
                yield page, heading.get("id"), reason


def test_unified_site_controls_and_public_output_boundary():
    site = paths.gh_pages_dir() / "phonetic-mam"
    pages = list(site.rglob("*.html"))
    # The site's pages are exactly those the renderer and the change log name, so that a
    # stale page, which publication.render never deletes, fails too.
    expected = {"index.html", *example_display.PAGE_NAMES}
    change_log_pages = {f"change-log/{name}" for name in change_log.page_names()}
    expected.update(change_log_pages)
    for book in release.iter_books():
        stem = renderer._book_stem(book["book"])
        expected.add(f"tnkh/{stem}.html")
        expected.update(
            f"tnkh/{stem}/{renderer._chapter_filename(chapter['number'])}"
            for chapter in book["chapters"]
        )
    assert {path.relative_to(site).as_posix() for path in pages} == expected
    assert not (site / "tnkh-ashkenaz").exists()
    published_notes = Counter()
    for path in pages:
        text = path.read_text(encoding="utf-8")
        refuse_forbidden_phonetic_marks(text, str(path))
        document = html.fromstring(text)
        page = path.relative_to(site).as_posix()
        published_notes.update(_published_note_reasons(document, page))
        ids = document.xpath("//@id")
        assert len(ids) == len(set(ids)), path
        # Neither the examples nor the change log, which shows both pronunciations side by
        # side, has the pronunciation controls.
        if path.name in example_display.PAGE_NAMES:
            continue
        if page in change_log_pages:
            continue
        assert [
            value.strip() for value in document.xpath("//fieldset/legend/text()")
        ] == ["Pronunciation"]
        radios = document.xpath('//input[@name="pronunciation"]')
        assert [node.get("value") for node in radios] == list(
            display_schema.PRONUNCIATIONS
        )
        assert all(node.get("type") == "radio" for node in radios)
        assert document.xpath("//label/@for") == [node.get("id") for node in radios]
        assert document.xpath("//input[@checked]/@value") == ["sephardic"]
        assert "</input>" not in text
        for link in document.xpath("//a[@data-pronunciation-link]"):
            assert "?pronunciation=sephardic" in link.get("href"), path
    assert published_notes == _selected_note_reasons()


def test_example_pages_match_their_display_input():
    expected = example_display.page_texts(release.read_examples())
    site = paths.gh_pages_dir() / "phonetic-mam"
    for name, text in expected.items():
        assert (site / name).read_text(encoding="utf-8") == text


def test_no_public_record_quality_layer():
    root = paths.phonetic_mam_dir()
    allowed = {
        root / "LICENSE.md",
        root / "README.md",
        root / "schema/phonetic-mam-public-v1.schema.json",
        root / "examples/display.json",
    }
    allowed.update(release.data_path(book) for book in bib_locales.ALL_BK39_IDS)
    assert {path for path in root.rglob("*") if path.is_file()} == allowed
    schema = json.loads(
        (root / "schema/phonetic-mam-public-v1.schema.json").read_text(encoding="utf-8")
    )
    assert schema["additionalProperties"] is False
    assert schema["properties"]["schema"]["const"] == display_schema.SCHEMA_ID
    assert (
        tuple(schema["$defs"]["readingLabel"]["enum"]) == display_schema.READING_LABELS
    )
    # The schema's text pattern refuses exactly the marks the validator refuses.
    forbidden = "".join(
        f"\\u{ord(mark):04x}" for mark in sorted(display_schema._FORBIDDEN)
    )
    assert schema["$defs"]["text"]["pattern"] == f"^[^<>{forbidden}]+$"
