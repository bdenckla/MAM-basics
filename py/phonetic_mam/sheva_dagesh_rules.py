"""Supply the agreed shewa and dagesh distinctions within one generic atom.

The rules depend only on the atom, including its letter order. A sidecar entry
replaces the rules for the whole atom; it never supplements a partial verdict.
"""

SHEVA = "\N{HEBREW POINT SHEVA}"
SHEVA_NA = "\U000005c8"  # HEBREW POINT SHEVA NA MUDGASH
DAGESH = "\N{HEBREW POINT DAGESH OR MAPIQ}"
DAGESH_XAZAQ = "\U000005c9"  # HEBREW POINT DAGESH HAZAQ MUDGASH
VAV = "\N{HEBREW LETTER VAV}"
BGDKPT = frozenset(
    "\N{HEBREW LETTER BET}\N{HEBREW LETTER GIMEL}\N{HEBREW LETTER DALET}"
    "\N{HEBREW LETTER KAF}\N{HEBREW LETTER FINAL KAF}\N{HEBREW LETTER PE}"
    "\N{HEBREW LETTER FINAL PE}\N{HEBREW LETTER TAV}"
)
HE_ALEF = frozenset("\N{HEBREW LETTER HE}\N{HEBREW LETTER ALEF}")
TETRAGRAM = (
    "\N{HEBREW LETTER YOD}\N{HEBREW LETTER HE}"
    "\N{HEBREW LETTER VAV}\N{HEBREW LETTER HE}"
)
_FOLD = str.maketrans({SHEVA_NA: SHEVA, DAGESH_XAZAQ: DAGESH})


def is_letter(char):
    """Whether a code point is a Hebrew letter, including a final letter."""
    return "\N{HEBREW LETTER ALEF}" <= char <= "\N{HEBREW LETTER TAV}"


def clusters(atom):
    """Each letter with its following marks; retain any leading punctuation."""
    result = []
    for char in atom:
        if is_letter(char) or not result:
            result.append(char)
        else:
            result[-1] += char
    return result


def fold(atom):
    """The generic spelling, with both distinctions folded to ordinary points."""
    return atom.translate(_FOLD)


def apply_rules(atom):
    """Mark generic text by 2B and R1 to R4, preserving all unrelated code points.

    A shewa on the initial letter is vocal. An interior shewa is vocal on a
    dotted letter or after a letter with a shewa. The remaining shewas rest;
    all shewas rest in an atom whose letters end in the Tetragrammaton.
    A begadkefat dot is qal initially or after a letter with a shewa, and
    ḥazaq otherwise. A dot outside begadkefat, vav, he and alef is ḥazaq.
    """
    if atom != fold(atom):
        raise ValueError("shewa/dagesh rules require generic text")
    parts = clusters(atom)
    tetra = "".join(char for char in atom if is_letter(char)).endswith(TETRAGRAM)
    result = []
    previous_shewa = False
    letter_index = 0
    letter_count = sum(is_letter(cluster[0]) for cluster in parts)
    for cluster in parts:
        if not is_letter(cluster[0]):
            result.append(cluster)
            continue
        shewa = SHEVA in cluster
        dot = DAGESH in cluster
        vocal = not tetra and (
            letter_index == 0
            or (letter_index < letter_count - 1 and (dot or previous_shewa))
        )
        hazaq = (
            letter_index > 0 and not previous_shewa
            if cluster[0] in BGDKPT
            else cluster[0] not in HE_ALEF and cluster[0] != VAV
        )
        marked = cluster.replace(SHEVA, SHEVA_NA) if vocal else cluster
        if dot and hazaq:
            marked = marked.replace(DAGESH, DAGESH_XAZAQ)
        result.append(marked)
        previous_shewa = shewa
        letter_index += 1
    return "".join(result)


def exception_reasons(marked):
    """Why an atom's supplied distinctions differ from the rules, counted once each."""
    predicted = clusters(apply_rules(fold(marked)))
    reasons = set()
    for actual, expected in zip(clusters(marked), predicted, strict=True):
        if not is_letter(actual[0]):
            continue
        if (SHEVA_NA in actual) != (SHEVA_NA in expected):
            reasons.add(
                "vocal shewa the rules miss"
                if SHEVA_NA in actual
                else "resting exception"
            )
        if (DAGESH_XAZAQ in actual) != (DAGESH_XAZAQ in expected):
            if actual[0] in BGDKPT:
                reasons.add("begadkefat exception")
            elif actual[0] == VAV:
                reasons.add("dagesh hazaq in vav")
            elif actual[0] in HE_ALEF:
                reasons.add("dagesh hazaq in he or alef")
            else:
                raise ValueError(
                    "unreadable generic dot outside begadkefat, vav, he or alef"
                )
    return reasons
