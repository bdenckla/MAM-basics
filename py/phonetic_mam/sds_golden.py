"""Write versioned SDS cases from public MAM-parsed plus and sidecar inputs."""

import json
from pathlib import Path
import tempfile

from mb_cmn import bib_locales, paths
from phonetic_mam import sheva_dagesh_sidecar

_SCHEMA = "mam-sds-golden-v1"
_ATTRIBUTION = {
    "text": "Miqra according to the Masorah",
    "attribution": "Hebrew Wikisource",
    "source": "https://en.wikisource.org/wiki/User:Dovi/Miqra_according_to_the_Masorah#beginning",
    "license": "https://creativecommons.org/licenses/by-sa/4.0/",
    "distinctions": "Al-Hatorah Mikraot Gedolot",
    "distinctions_source": "https://mg.alhatorah.org",
}


def _write_record(stream, record):
    stream.write(json.dumps(record, ensure_ascii=False, separators=(",", ":")) + "\n")


def _expected_text(verse, reading):
    texts = []
    for element in verse["elements"]:
        kind = element["kind"]
        if kind == "text":
            texts.append(element["text"])
        elif kind == "qamats":
            texts.append(element["second" if reading == "qamats-sam" else "first"])
        elif kind != "layout":
            raise ValueError(f"unknown marked element kind {kind!r}")
    return texts


def _write_cases(stream, books, mam_parsed_dir, sidecar_dir):
    for book, _, verses in sheva_dagesh_sidecar.iter_checked_books(
        apply_marks=True,
        books=books,
        mam_parsed_dir=mam_parsed_dir,
        sidecar_dir=sidecar_dir,
    ):
        for bcvt, generic, marked, _ in verses:
            edition = sheva_dagesh_sidecar.edition_reading(bcvt)
            readings = (
                (edition, "qamats-sam")
                if any(element["kind"] == "qamats" for element in generic["elements"])
                else (edition,)
            )
            for reading in readings:
                _write_record(
                    stream,
                    {
                        "record": "case",
                        "book": book,
                        "chapter": generic["chapter"],
                        "verse": generic["number"],
                        "reading": reading,
                        "edition_reading": edition,
                        "projected": generic["elements"],
                        "expected": _expected_text(marked, reading),
                    },
                )


def generate(
    output_dir, *, books, source_revision, sidecar_revision, mam_parsed_dir, sidecar_dir
):
    """Replace the selected scratch file only after the cases pass validation."""
    output_dir = output_dir.resolve()
    root = paths.repo_root().resolve()
    if output_dir.is_relative_to(root) and not output_dir.is_relative_to(
        root / ".novc"
    ):
        raise ValueError(
            "select a scratch directory under .novc or outside the checkout"
        )
    sidecar_revision = source_revision if sidecar_revision is None else sidecar_revision
    if not (source_revision.strip() and sidecar_revision.strip()):
        raise ValueError("supply nonempty public revision identifiers")
    selected = tuple(bib_locales.ALL_BK39_IDS if books is None else books)
    output_dir.mkdir(parents=True, exist_ok=True)
    output = output_dir / "sds-golden-v1.ndjson"
    stream = tempfile.NamedTemporaryFile(
        dir=output_dir,
        prefix=".sds-golden-",
        mode="w",
        encoding="utf-8",
        newline="\n",
        delete=False,
    )
    temporary = Path(stream.name)
    try:
        with stream:
            _write_record(
                stream,
                {
                    "record": "manifest",
                    "schema": _SCHEMA,
                    "mam_parsed_revision": source_revision,
                    "sidecar_revision": sidecar_revision,
                    "books": selected,
                    "attribution": _ATTRIBUTION,
                },
            )
            _write_cases(stream, selected, mam_parsed_dir, sidecar_dir)
        temporary.replace(output)
    finally:
        temporary.unlink(missing_ok=True)
    return output
