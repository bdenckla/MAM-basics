"""Lint SDS's shewa after the qamats template's samekh qamats: it is vocal.

MAM's qamats template, {{מ:קמץ|ד=…|ס=…}}, holds two variants of an atom. The dalet
variant follows the rules of grammar and has a qamats qatan where the samekh variant, which
follows the Sephardic system, has a plain qamats on the same letter. Where the next letter
has a shewa, the qamats qatan stands in a closed syllable and the shewa is resting, as
decision 304-3 A's lint, `test_sds_qamats_qatan.py`, checks. The plain qamats stands in an
open syllable, and the shewa is vocal. SDS's rules look at one atom at a time and give such a
shewa resting, so the sidecar has an entry on the samekh atom at each one. By Ben's decision
307-1 B of 2026-12-18, "a lint beside 304-3's", that link is this check, in the sidecar's
tests.

Over every pair of the template's atoms that SDS reads, with SDS's distinctions (the
sidecar's entry where the atom has one, SDS's rules otherwise), at every letter where the
dalet atom has a qamats qatan and the samekh atom a plain qamats, the next letter's shewa in
the samekh atom must be vocal, unless that letter is the atom's last. The check changes no
output. It fails if the loss of an entry, or a change in MAM's data, breaks the condition,
naming the atom and the letter, and if the two variants' atoms do not pair letter for
letter.
"""

import json

from mb_cmn.template_names import QAMATS_VARIANT
from phonetic_mam import sds, source_sidecar

_QAMATS = "\N{HEBREW POINT QAMATS}"
_QAMATS_QATAN = "\N{HEBREW POINT QAMATS QATAN}"
_DALET = "ד"
_SAMEKH = "ס"


def _marked_text(row, fragments):
    """The text that SDS's marked row has where the raw row has an atom's fragments."""
    parts = []
    for fragment in fragments:
        node = row
        for part in fragment.path:
            node = node[part]
        parts.append(node[fragment.offset : fragment.offset + len(fragment.text)])
    return "".join(parts)


def _variant(row, fragments):
    """Where the atom's fragments lie in a qamats template's variant: the template's path,
    the variant's parameter, and a key that orders the variant's atoms as its text does.
    """
    found = {}
    for fragment in fragments:
        path = fragment.path
        for index in range(len(path) - 1):
            if path[index] != "tmpl_params" or path[index + 1] not in (_DALET, _SAMEKH):
                continue
            node = row
            for part in path[:index]:
                node = node[part]
            if node.get("tmpl_name") != QAMATS_VARIANT:
                continue
            place = tuple((isinstance(part, str), part) for part in path[index + 2 :])
            variant = tuple(path[:index]), path[index + 1]
            found[variant] = min(
                found.get(variant, (place, fragment.offset)), (place, fragment.offset)
            )
    if len(found) > 1:
        raise ValueError(f"an atom in more than one qamats variant: {sorted(found)}")
    return next(((*variant, order) for variant, order in found.items()), None)


def _letters(atom):
    return [c for c in sds.clusters(atom) if sds.is_letter(c[0])]


def _place(verse, anchor, atom):
    path, offset = anchor
    return (
        f'{verse["book"]} {verse["chapter"]}:{verse["verse"]}'
        f" path {json.dumps(list(path), ensure_ascii=False)} offset {offset}: «{atom}»"
    )


def _template_pairs():
    """Every pair of the template's dalet and samekh atoms, marked, in their text's order.

    Yields the verse, the samekh atom's anchor, the two marked atoms, and a failure, or
    None, saying why the template's atoms do not pair."""
    for verse, marked in source_sidecar.iter_marked_verses():
        atoms, _ = sds._source_atoms(verse["row"])
        by_template = {}
        for anchor, fragments, _ in atoms:
            variant = _variant(verse["row"], fragments)
            if variant is None:
                continue
            template, key, order = variant
            sides = by_template.setdefault(template, {_DALET: [], _SAMEKH: []})
            sides[key].append((order, anchor, _marked_text(marked["row"], fragments)))
        for sides in by_template.values():
            dalet, samekh = (
                [
                    (anchor, atom)
                    for _, anchor, atom in sorted(sides[key], key=lambda a: a[0])
                ]
                for key in (_DALET, _SAMEKH)
            )
            if len(dalet) != len(samekh):
                anchor, atom = (samekh or dalet)[0]
                yield verse, anchor, None, atom, (
                    f"{len(dalet)} dalet atoms but {len(samekh)} samekh atoms"
                )
                continue
            for (_, d_atom), (anchor, s_atom) in zip(dalet, samekh):
                d_letters, s_letters = _letters(d_atom), _letters(s_atom)
                if [c[0] for c in d_letters] != [c[0] for c in s_letters]:
                    yield verse, anchor, d_atom, s_atom, f"its letters differ from «{d_atom}»"
                    continue
                yield verse, anchor, d_atom, s_atom, None


def promoted_shewas():
    """Every shewa on the letter after a letter that the template promotes.

    Yields the verse, the samekh atom's anchor, the marked samekh atom, the letter's
    number in it, the letter's marked cluster, and whether it is the atom's last letter.
    Raises if the template's atoms do not pair."""
    failures = []
    for verse, anchor, d_atom, s_atom, failure in _template_pairs():
        if failure:
            failures.append(f"{_place(verse, anchor, s_atom)}: {failure}")
            continue
        d_letters, s_letters = _letters(d_atom), _letters(s_atom)
        for number in range(2, len(s_letters) + 1):
            before_d, before_s = d_letters[number - 2], s_letters[number - 2]
            if _QAMATS_QATAN not in before_d or _QAMATS not in before_s:
                continue
            letter = s_letters[number - 1]
            if sds.SHEVA not in letter and sds.SHEVA_NA not in letter:
                continue
            yield verse, anchor, s_atom, number, letter, number == len(s_letters)
    if failures:
        raise AssertionError("\n".join(failures))


def test_shewa_after_samekh_qamats_is_vocal():
    """Decision 307-1 B: SDS gives such a shewa vocal in the samekh atom."""
    failures = []
    shewas = 0
    for verse, anchor, atom, number, letter, last in promoted_shewas():
        if last:
            continue
        shewas += 1
        if sds.SHEVA_NA not in letter:
            failures.append(
                f"{_place(verse, anchor, atom)}, letter {number}: a resting shewa after"
                " the samekh variant's plain qamats"
            )
    assert shewas, "no shewa on a letter after the samekh variant's plain qamats"
    assert not failures, "\n".join(failures)
