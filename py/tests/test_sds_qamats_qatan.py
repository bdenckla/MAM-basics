"""Lint SDS's shewa on the letter after a qamats qatan: it is resting, or its letter has a
dagesh ḥazaq.

A qamats qatan stands in a closed syllable. The letter after it closes that syllable with a
resting shewa, or with a dagesh ḥazaq, whose doubling closes it, and then the letter's shewa
may be vocal. Ben asked, on 2026-12-18, of an atom at Jeremiah 37:1: "I
though we had a condition that by definition a qamats qatan is only on a closed syllable?"
No such condition existed: SDS's rules never consider a qamats qatan. By his decision 304-3 A
of the same day, the condition is this check, in the sidecar's tests, and not a rule of SDS's.

Over every atom of MAM's data, with SDS's distinctions (the sidecar's entry where the atom
has one, SDS's rules otherwise), every shewa on the letter right after a letter with a qamats
qatan (U+05C7) must be resting, unless that letter has a dagesh ḥazaq. The check changes no
output. It fails if a future entry, or a change in MAM's data, breaks the condition, naming
the atom and the letter. At Jeremiah 37:1 itself MAM's data has a plain qamats under the kaf,
so the check does not reach that atom; decision 304-4 C keeps the sidecar's entry there.
"""

import json

from phonetic_mam import sds, source_sidecar

_QAMATS_QATAN = "\N{HEBREW POINT QAMATS QATAN}"


def _marked_text(row, fragments):
    """The text that SDS's marked row has where the raw row has an atom's fragments."""
    parts = []
    for fragment in fragments:
        node = row
        for part in fragment.path:
            node = node[part]
        parts.append(node[fragment.offset : fragment.offset + len(fragment.text)])
    return "".join(parts)


def test_shewa_after_qamats_qatan_rests_unless_its_letter_has_dagesh_xazaq():
    """Decision 304-3 A: SDS gives such a shewa resting, or its letter a dagesh ḥazaq."""
    failures = []
    shewas = 0
    for verse, marked in source_sidecar.iter_marked_verses():
        atoms, _ = sds._source_atoms(verse["row"])
        for (path, offset), fragments, _ in atoms:
            atom = _marked_text(marked["row"], fragments)
            letters = [c for c in sds.clusters(atom) if sds.is_letter(c[0])]
            for number, (before, letter) in enumerate(zip(letters, letters[1:]), 2):
                if _QAMATS_QATAN not in before:
                    continue
                if sds.SHEVA not in letter and sds.SHEVA_NA not in letter:
                    continue
                shewas += 1
                if sds.SHEVA_NA in letter and sds.DAGESH_XAZAQ not in letter:
                    failures.append(
                        f'{verse["book"]} {verse["chapter"]}:{verse["verse"]}'
                        f" path {json.dumps(list(path), ensure_ascii=False)}"
                        f" offset {offset}: «{atom}», letter {number}: a vocal shewa"
                        " after a qamats qatan, on a letter without a dagesh ḥazaq"
                    )
    assert shewas, "no shewa on a letter after a qamats qatan"
    assert not failures, "\n".join(failures)
