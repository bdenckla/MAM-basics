"""Declared character sets of MAM-basics' transcriptions.

Ben's rule "A transcription declares its character set", a section of his common instruction
body (its canonical copy is `dot-Codex/user-wide-AGENTS.md`), asks each transcription of page
images to declare, for each region of its pages, the fixed set of characters that the region
may hold, and asks a check to fail on any character outside it. A reading that seems to need
another character is either a misreading, to be fixed, or a character that Ben approves for
the set, never one adopted silently.

A declaration is a JSON file whose `schema` is `mb-character-sets-1`. Each region admits whole
alphabets where it uses them and lists every other character by its code point and Unicode
name. The file records each decision of Ben's that made or changed a set, in his words.
`load` reads a declaration, checks its form and returns each region's set; `outside` counts
the characters of a text that a set does not admit.
"""

import json
import unicodedata
from collections import Counter

SCHEMA = "mb-character-sets-1"

# Every alphabet that a declaration may admit whole, by the name the declaration uses.
_ALPHABETS = {
    "Hebrew letters": frozenset(chr(cp) for cp in range(0x05D0, 0x05EB)),
    "basic Latin letters": frozenset(
        [chr(cp) for cp in range(0x41, 0x5B)] + [chr(cp) for cp in range(0x61, 0x7B)]
    ),
    "digits": frozenset(chr(cp) for cp in range(0x30, 0x3A)),
}

# Control characters have no Unicode names; a declaration lists one by its Unicode alias.
_ALIASES = {
    "\N{CHARACTER TABULATION}": "CHARACTER TABULATION",
    "\N{LINE FEED}": "LINE FEED",
    "\N{CARRIAGE RETURN}": "CARRIAGE RETURN",
}

_TOP_KEYS = {
    "schema",
    "transcription",
    "rule",
    "changing_a_set",
    "decisions",
    "alphabets",
    "regions",
}
_DECISION_KEYS = {"typed", "timestamp_utc", "words", "approved", "source"}
_REGION_KEYS = {"what", "alphabets", "characters"}
_CHARACTER_KEYS = {"code_point", "name"}


def name_of(ch):
    """The Unicode name of a character, or its alias where it has no name."""
    if ch in _ALIASES:
        return _ALIASES[ch]
    return unicodedata.name(ch)


def describe(ch):
    """A character as its code point and name, as a declaration lists it.

    Unlike `name_of`, it never raises, so that a check can name any character it finds.
    """
    name = _ALIASES.get(ch) or unicodedata.name(
        ch, "(a character with no Unicode name)"
    )
    return f"U+{ord(ch):04X} {name}"


def load(path):
    """Each region's set of characters, from the declaration at `path`.

    Raises ValueError on any departure from the schema: an unknown key, alphabet or
    character name, a character that its region's alphabets already admit, or characters out
    of code-point order or repeated.
    """
    with open(path, encoding="utf-8") as in_fp:
        decl = json.load(in_fp)
    where = str(path)
    _expect_keys(decl, _TOP_KEYS, where)
    if decl["schema"] != SCHEMA:
        raise ValueError(f"{where}: schema {decl['schema']!r}, not {SCHEMA!r}")
    for key in ("transcription", "rule", "changing_a_set"):
        _expect_text(decl[key], f"{where}: {key}")
    _check_decisions(decl["decisions"], where)
    alphabets = decl["alphabets"]
    if not isinstance(alphabets, dict):
        raise ValueError(f"{where}: alphabets is not an object")
    for alphabet, description in alphabets.items():
        if alphabet not in _ALPHABETS:
            raise ValueError(f"{where}: unknown alphabet {alphabet!r}")
        _expect_text(description, f"{where}: alphabet {alphabet!r}")
    regions = decl["regions"]
    if not isinstance(regions, dict) or not regions:
        raise ValueError(f"{where}: regions is not a nonempty object")
    return {
        region: _region_set(spec, alphabets, f"{where}: region {region!r}")
        for region, spec in regions.items()
    }


def outside(text, allowed):
    """The characters of `text` that the set `allowed` does not admit, with their counts."""
    return Counter(ch for ch in text if ch not in allowed)


def _region_set(spec, alphabets, where):
    _expect_keys(spec, _REGION_KEYS, where)
    _expect_text(spec["what"], f"{where}: what")
    admitted = set()
    for alphabet in spec["alphabets"]:
        if alphabet not in alphabets:
            raise ValueError(f"{where}: alphabet {alphabet!r} is not declared")
        admitted |= _ALPHABETS[alphabet]
    previous = -1
    for entry in spec["characters"]:
        _expect_keys(entry, _CHARACTER_KEYS, where)
        code_point = entry["code_point"]
        if not code_point.startswith("U+"):
            raise ValueError(f"{where}: code point {code_point!r}")
        ch = chr(int(code_point[2:], 16))
        if f"U+{ord(ch):04X}" != code_point:
            raise ValueError(
                f"{where}: code point {code_point!r} is not in canonical form"
            )
        if entry["name"] != name_of(ch):
            raise ValueError(
                f"{where}: {code_point} is {name_of(ch)}, not {entry['name']}"
            )
        if ord(ch) <= previous:
            raise ValueError(f"{where}: {code_point} is out of order or repeated")
        if ch in admitted:
            raise ValueError(
                f"{where}: {code_point} is already in an admitted alphabet"
            )
        previous = ord(ch)
        admitted.add(ch)
    return frozenset(admitted)


def _check_decisions(decisions, where):
    if not isinstance(decisions, list) or not decisions:
        raise ValueError(f"{where}: decisions is not a nonempty list")
    for decision in decisions:
        _expect_keys(decision, _DECISION_KEYS, f"{where}: decision")
        for key in ("typed", "timestamp_utc", "words", "source"):
            _expect_text(decision[key], f"{where}: decision {key}")
        approved = decision["approved"]
        if not isinstance(approved, dict) or not approved:
            raise ValueError(f"{where}: a decision's approved is not a nonempty object")
        for answer, meaning in approved.items():
            _expect_text(meaning, f"{where}: decision {answer}")


def _expect_keys(obj, keys, where):
    if not isinstance(obj, dict):
        raise ValueError(f"{where}: not an object")
    if set(obj) != keys:
        missing = sorted(keys - set(obj))
        unknown = sorted(set(obj) - keys)
        raise ValueError(f"{where}: missing keys {missing}, unknown keys {unknown}")


def _expect_text(value, where):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{where} is not a nonempty string")
