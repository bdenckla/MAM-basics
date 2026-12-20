"""The marks layer of Phonetic MAM's change log: SDS's marks and MAM's row, verse by verse.

A boundary of the change log is Phonetic MAM's display (``Phonetic-MAM/data/``) together
with this layer, which the display does not hold: for each verse, MAM-parsed plus's row
as SDS reads it, and each atom whose generic form has a shewa or a dot, with the marks SDS
gave it. ``verse_layer`` computes one verse's layer with the code it is imported with, so a
snapshot taken at a commit records that commit's SDS, its rules and its sidecar.

An atom is a list ``[path, offset, text, marked, rules, form]``:

``path`` and ``offset``
    SDS's address of the atom's first letter (``sds._source_atoms``), the address the
    sidecar's entries and its provenance records use.
``text``
    The atom as MAM spells it, accents included.
``marked``
    The atom's form reduced as SDS reduces it (``sds.reduce_form``), with SDS's marks:
    the sidecar entry's when the sidecar has one, else the rules'.
``rules``
    What SDS's rules alone give an atom that the sidecar marks, or None for an atom the
    rules mark, whose ``marked`` is already the rules' form.
``form``
    The sidecar entry's form, or None when the rules mark the atom.

The layer is an intermediate: ``marked`` and ``rules`` hold the vocal-shewa and
dagesh-hazaq marks, which never reach a published page. The change log names them in
words.
"""

from phonetic_mam import sds, source_sidecar

SCHEMA = "phonetic-mam-change-log-layer-v1"


def _anchor_key(anchor):
    path, offset = anchor
    return [[0, part] if isinstance(part, int) else [1, part] for part in path], offset


def has_sd_point(generic):
    """Whether an atom's generic form has a point SDS marks: a shewa or a dot."""
    return sds.SHEVA in generic or sds.DAGESH in generic


def verse_layer(verse, bundle):
    """Return one verse's layer record from ``source_sidecar.iter_verses``'s pair."""
    entries = {}
    for entry in bundle["entries"]:
        address = sds.validate_source_entry(entry)
        if address in entries:
            raise sds.SDSError(f"duplicate source sidecar entry {address!r}")
        entries[address] = entry["form"]
    found, _ = sds._source_atoms(verse["row"])
    atoms = []
    for anchor, _fragments, text in sorted(
        found, key=lambda atom: _anchor_key(atom[0])
    ):
        generic = sds.reduce_form(text)
        rules = sds.reduce_form(sds.apply_rules(text))
        form = entries.pop(anchor, None)
        if form is None:
            marked = rules
        else:
            if generic != sds.fold(form):
                raise sds.SDSError(
                    f"{verse['book']} {verse['chapter']}:{verse['verse']} {anchor!r}:"
                    f" the sidecar's form {form!r} is not MAM's {generic!r}"
                )
            marked = sds.reduce_form(sds._marked_atom(text, form))
        if not has_sd_point(generic):
            continue
        atoms.append(
            [
                list(anchor[0]),
                anchor[1],
                text,
                marked,
                None if form is None else rules,
                form,
            ]
        )
    if entries:
        raise sds.SDSError(
            f"{verse['book']} {verse['chapter']}:{verse['verse']}: sidecar entries at"
            f" no atom with a shewa or a dot: {sorted(entries)!r}"
        )
    return {
        "book": verse["book"],
        "chapter": verse["chapter"],
        "verse": verse["verse"],
        "row": verse["row"],
        "atoms": atoms,
    }


def iter_layer(*, mam_parsed_dir=None, sidecar_dir=None):
    """Yield every verse's layer record, in canonical order."""
    for verse, bundle in source_sidecar.iter_verses(
        mam_parsed_dir=mam_parsed_dir, sidecar_dir=sidecar_dir
    ):
        yield verse_layer(verse, bundle)
