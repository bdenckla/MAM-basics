"""Lint SDS's shewa on the letter before an atom's last letter, where that last letter has no
point: the shewa is resting.

An atom of MAM's data may end in a letter that has no point, after a letter with a shewa.
At Isaiah 53:12 the sidecar's entry for one such atom, path [2, 0], offset 148, made the
tet's shewa vocal. Ben wrote of such shewas, on 2026-12-18: "My claim is that this should
only ever be a silent shewa". By his decision 304-2 B of that day, his claim is this check, in
the sidecar's tests, and not a rule of SDS's. By his decision 304-5 A, also of that day, the
check came with the deletion of that entry, the one place where it failed; without the entry,
SDS's rules give the shewa resting.

Over every atom of MAM's data, with SDS's distinctions (the sidecar's entry where the atom
has one, SDS's rules otherwise), reduced to SDS's declared dependencies: where the atom's last
letter keeps no mark at all (no vowel point, shewa, dot, shin or sin dot, varika or HEBREW
POINT METEG) and the letter before it has a shewa, that shewa must be resting. The check
changes no output. It fails if a future entry, or a change in MAM's data, breaks the
condition, naming the atom and the letter.
"""

import json

from phonetic_mam import sds, source_sidecar


def _marked_text(row, fragments):
    """The text that SDS's marked row has where the raw row has an atom's fragments."""
    parts = []
    for fragment in fragments:
        node = row
        for part in fragment.path:
            node = node[part]
        parts.append(node[fragment.offset : fragment.offset + len(fragment.text)])
    return "".join(parts)


def test_shewa_before_an_unpointed_last_letter_rests():
    """Decisions 304-2 B and 304-5 A: SDS gives such a shewa resting."""
    failures = []
    shewas = 0
    for verse, marked in source_sidecar.iter_marked_verses():
        atoms, _ = sds._source_atoms(verse["row"])
        for (path, offset), fragments, _ in atoms:
            atom = sds.reduce_form(_marked_text(marked["row"], fragments))
            letters = [c for c in sds.clusters(atom) if sds.is_letter(c[0])]
            if len(letters) < 2 or len(letters[-1]) > 1:
                continue
            before = letters[-2]
            if sds.SHEVA not in before and sds.SHEVA_NA not in before:
                continue
            shewas += 1
            if sds.SHEVA_NA in before:
                failures.append(
                    f'{verse["book"]} {verse["chapter"]}:{verse["verse"]}'
                    f" path {json.dumps(list(path), ensure_ascii=False)}"
                    f" offset {offset}: «{atom}», letter {len(letters) - 1}: a vocal"
                    " shewa before an unpointed last letter"
                )
    assert shewas, "no shewa on the letter before an unpointed last letter"
    assert not failures, "\n".join(failures)
