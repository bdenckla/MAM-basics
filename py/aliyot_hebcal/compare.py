"""Compare MAM's aliyah labels with hebcal's readings, and render the result as text.

A reading is compared by where it starts, since MAM marks only starts.  For each single
parashah that is its aliyot 1 to 7, its maftir, and its three weekday (Monday and Thursday)
readings, whose end is compared too, through MAM's fourth weekday label at the verse after
them.  For each combined pair it is the pair's aliyot 1 to 7 and maftir.  hebcal gives no
weekday readings for the combined pairs, so MAM's weekday labels for them are counted and
not compared.

Each difference is of one of three kinds:

1. **Numbering:** hebcal and MAM start the reading at the same verse but number it
   differently.  ``NUMBERING`` lists each such verse with its evidence.
2. **Question for Avi:** ``QUESTIONS_FOR_AVI`` lists each, with where it is asked.  When the
   check first found them, on 2026-12-06, Ben wrote "5A is the only one I feel qualified to
   decide upon" and asked for issues for Avi about the others.
3. **New:** any other difference, and any entry of either list that no longer matches.

The check passes only when nothing is new.
"""

from dataclasses import dataclass, field

from aliyot_hebcal import names as nm
from aliyot_hebcal.mam_labels import fmt_verse

# hebcal's verse -> MAM's number for the same verse.  MAM's Exodus 20 ends at 20:22 and
# hebcal's ranges end it at 20:23, so after the Decalogue MAM's verse numbers are one lower:
# MAM's 20:14 and 20:18 are the verses hebcal numbers 20:15 and 20:19.  hebcal's file gives
# no end for Deuteronomy 5, so its entry rests on Exodus 20's offset and on MAM's text: MAM's
# 5:18 is the first verse after the Decalogue, and hebcal's aliyah 4 ends at 5:18.
NUMBERING = {
    (1, 20, 15): (1, 20, 14),  # Yitro, aliyah 7
    (1, 20, 19): (1, 20, 18),  # Yitro, maftir
    (4, 5, 19): (4, 5, 18),  # Vaetchanan, aliyah 5
}
# (kind, parashah, item) -> (MAM's start, hebcal's start, where the question is asked).
_TO_ASK = "to be asked of Avi in a MAM-basics issue, at Ben's request of 2026-12-06"
QUESTIONS_FOR_AVI = {
    ("aliyah", "Bereshit", 6): ((0, 5, 1), (0, 4, 23), _TO_ASK),
    ("maftir", "Mishpatim", "maftir"): ((1, 24, 16), (1, 24, 15), _TO_ASK),
    ("maftir", "Matot", "maftir"): ((3, 32, 40), (3, 32, 39), _TO_ASK),
}
_NOT_COMPARED_KIND = "combined weekday"


class MappingError(ValueError):
    """hebcal's parashot and MAM's disagree in a way the explicit tables do not allow."""


@dataclass
class Result:
    """The comparison: counts, and every row that is not plain agreement."""

    compared: dict = field(default_factory=dict)
    agreeing: int = 0
    not_compared: int = 0
    numbering: list = field(default_factory=list)
    asked: list = field(default_factory=list)
    new: list = field(default_factory=list)

    @property
    def passed(self):
        return not self.new


def compare(singles, combined, mam_verses, labels):
    """Compare every reading of hebcal's with MAM's label for it."""
    order = check_mapping(singles, combined, labels)
    result = Result()
    used, numbering_used, asked_used = set(), set(), set()
    rows = []
    for key in order:
        entry = singles[key]
        readings = entry["fullkriyah"]
        rows += [(("aliyah", key, n), readings[str(n)]) for n in range(1, 8)]
        if "M" in readings:
            rows.append((("maftir", key, "maftir"), readings["M"]))
        weekday = entry["weekday"]
        for part, k in zip(nm.PART_ORDER[:3], ("1", "2", "3")):
            rows.append((("weekday", key, part), weekday[k]))
        after = _next_verse(mam_verses, weekday["3"]["end"])
        rows.append(
            (("weekday", key, nm.PART_ORDER[3]), {"start": after, "note": None})
        )
    for key, entry in combined.items():
        readings = entry["fullkriyah"]
        rows += [(("combined aliyah", key, n), readings[str(n)]) for n in range(1, 8)]
        rows.append((("combined maftir", key, "maftir"), readings["M"]))
    for label_key, reading in rows:
        kind = label_key[0]
        result.compared[kind] = result.compared.get(kind, 0) + 1
        used.add(label_key)
        mam, start = labels.get(label_key), reading["start"]
        line = _line(label_key, mam, reading)
        if mam == start:
            result.agreeing += 1
        elif mam is not None and NUMBERING.get(start) == mam:
            numbering_used.add(start)
            result.numbering.append(line)
        elif mam is not None and QUESTIONS_FOR_AVI.get(label_key, (None, None))[:2] == (
            mam,
            start,
        ):
            asked_used.add(label_key)
            result.asked.append(f"{line}; {QUESTIONS_FOR_AVI[label_key][2]}")
        else:
            result.new.append(line)
    for label_key, verse in labels.items():
        if label_key in used:
            continue
        if label_key[0] == _NOT_COMPARED_KIND:
            result.not_compared += 1
        else:
            result.new.append(
                f"{_name(label_key)}: MAM {fmt_verse(verse)}; hebcal has none"
            )
    for verse in sorted(set(NUMBERING) - numbering_used):
        result.new.append(
            f"NUMBERING's entry for hebcal's {fmt_verse(verse)} no longer applies"
        )
    for label_key in sorted(set(QUESTIONS_FOR_AVI) - asked_used, key=str):
        result.new.append(
            f"QUESTIONS_FOR_AVI's entry for {_name(label_key)} no longer applies"
        )
    return result


def check_mapping(singles, combined, labels):
    """Check the parashah tables both ways; return hebcal's single keys in reading order."""
    if set(singles) != set(nm.SINGLE) or set(combined) != set(nm.DUAL):
        raise MappingError("hebcal's parashot and names.SINGLE or names.DUAL differ")
    for table in (nm.SINGLE, nm.DUAL):
        if len(set(table.values())) != len(table):
            raise MappingError("a MAM name appears twice in names.SINGLE or names.DUAL")
    labelled = {(kind.startswith("combined"), key) for kind, key, _ in labels}
    expected = {(False, key) for key in nm.SINGLE} | {(True, key) for key in nm.DUAL}
    if labelled != expected:
        raise MappingError(
            f"parashot labelled in MAM but not hebcal's, or the reverse: {sorted(labelled ^ expected)}"
        )
    order = sorted(singles, key=lambda key: singles[key]["num"])
    if [singles[key]["num"] for key in order] != list(range(1, len(order) + 1)):
        raise MappingError("hebcal's parashot are not numbered 1 to 54")
    for key, entry in combined.items():
        p1, p2 = singles.get(entry["p1"]), singles.get(entry["p2"])
        if p1 is None or p2 is None or (p1["num"], p2["num"]) != entry["nums"]:
            raise MappingError(f"{key}: hebcal's p1, p2, num1 and num2 disagree")
        if p2["num"] != p1["num"] + 1 or not p1["book"] == p2["book"] == entry["book"]:
            raise MappingError(f"{key}: its parashot are not neighbours in one book")
    return order


def render(result):
    """The comparison as plain text."""
    out = [
        "MAM's aliyot against hebcal's weekly Torah readings",
        "",
        "Compared, by kind: "
        + ", ".join(f"{kind} {n}" for kind, n in sorted(result.compared.items())),
        f"Agreeing: {result.agreeing}",
        f"Not compared: {result.not_compared} weekday labels of combined pairs,"
        " for which hebcal gives no weekday readings",
    ]
    for title, lines in (
        ("Numbering only", result.numbering),
        ("Questions for Avi", result.asked),
        ("New", result.new),
    ):
        out += ["", f"{title}: {len(lines)}"] + [f"  {line}" for line in lines]
    out += ["", "PASS" if result.passed else "FAIL: something is new"]
    return "\n".join(out)


def _line(label_key, mam, reading):
    mam_text = fmt_verse(mam) if mam is not None else "no label"
    hebcal_text = fmt_verse(reading["start"])
    if "end" in reading:
        hebcal_text += f"-{reading['end'][1]}:{reading['end'][2]}"
    note = f" (hebcal's note: {reading['note']})" if reading["note"] else ""
    return f"{_name(label_key)}: MAM {mam_text}; hebcal {hebcal_text}{note}"


def _name(label_key):
    kind, parashah, item = label_key
    combined = "combined " if kind.startswith("combined") else ""
    if kind.endswith("aliyah"):
        return f"{parashah}, {combined}aliyah {item}"
    if kind.endswith("maftir"):
        return f"{parashah}, {combined}maftir"
    return f"{parashah}, {combined}weekday reading, {item}"


def _next_verse(mam_verses, verse):
    bi, c, v = verse
    verses = mam_verses[bi]
    try:
        i = verses.index((c, v))
    except ValueError:
        raise MappingError(
            f"hebcal's {fmt_verse(verse)} is not a verse of MAM's"
        ) from None
    if i + 1 == len(verses):
        raise MappingError(
            f"hebcal's weekday reading ends {fmt_verse(verse)}, MAM's last verse"
        )
    return (bi, *verses[i + 1])
