"""Build the display release from MAM-parsed plus and the maintained sidecar."""

import os
from pathlib import Path
import tempfile

from mb_cmn import bib_locales, paths
from phonetic_mam import (
    display_corrections,
    display_input,
    display_projection,
    display_schema,
    release,
    sheva_dagesh_sidecar,
    source_sidecar,
    strand_layouts,
)
from phonetic_mam.core import dualcant_prepare


def replace_bytes(path, payload):
    """Atomically replace one validated artifact with its complete payload."""
    descriptor, name = tempfile.mkstemp(dir=path.parent, prefix=".export-")
    temporary = Path(name)
    try:
        with os.fdopen(descriptor, "wb") as stream:
            stream.write(payload)
            stream.flush()
            os.fsync(stream.fileno())
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


def export_release():
    """Replace the release books after the inputs and every book pass validation.

    The inputs include both shewa/dagesh sidecars: the projected one, which the
    release applies, and the source-shaped one, which SDS clients apply to
    MAM-parsed plus. Both must match MAM before anything is written.
    """
    release.read_examples()
    books = sheva_dagesh_sidecar.validate_complete_sidecar(apply_marks=True)
    source_sidecar.validate_complete_sidecar()
    layouts = strand_layouts.read(paths.mam_parsed_plus_dir())
    marker_labels = display_corrections.read()["marker_labels"]
    payloads = {}
    for book, verses, dual_source in books:
        untanglers = dualcant_prepare.prepare(dual_source) if dual_source else {}
        display = display_input.build_book(book, verses, untanglers)
        data = display_projection.project_book(
            display, strand_layouts=layouts, marker_labels=marker_labels
        )
        payloads[book] = display_schema.canonical_bytes(data)
    display_schema.require(
        tuple(payloads) == tuple(bib_locales.ALL_BK39_IDS), "incomplete export"
    )
    output = paths.phonetic_mam_dir() / "data"
    output.mkdir(parents=True, exist_ok=True)
    filenames = {book: release.data_path(book) for book in payloads}
    display_schema.require(
        set(output.iterdir()) <= set(filenames.values()),
        "unexpected existing release file",
    )
    for book, payload in payloads.items():
        replace_bytes(filenames[book], payload)
    return tuple(filenames.values())
