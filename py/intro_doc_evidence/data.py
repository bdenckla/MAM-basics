"""The data of gh-pages/intro-doc-evidence/, read and checked.

in/intro-doc-evidence/README.md says what the files hold and how they were made.
"""

import json
import re
import unicodedata
from functools import lru_cache

from mb_cmn import paths
from mb_cmn.uni_denorm import has_std_mark_order

FOLDER = paths.repo_root() / "in" / "intro-doc-evidence"
LETTERS = "the Hebrew letters"
DIGITS = "the digits"
# what an entry of printed-passages.json may have; the README says what each means
_KEYS = {"region", "he", "en", "entries", "goes_on", "left_to_right", "remark"}


@lru_cache(maxsize=None)
def load(name):
    return json.loads((FOLDER / name).read_text(encoding="utf-8"))


def quoted(slug):
    """The passages of the Introduction and of the doc-notes that a page quotes."""
    return load("passages.json")["pages"][slug]


def quoted_on(slug):
    """The day on which a page's passages were as the page quotes them."""
    return quoted(slug).get("quoted_on") or load("passages.json")["quoted_on"]


def image(name):
    return load("images.json")["images"][name]


def photograph(name):
    return load("images.json")["photographs"][name]


def transcription(name):
    """The text of the passage that an image shows, with any translation, or None."""
    return load("printed-passages.json")["passages"].get(name)


def characters(region):
    """The characters that a region of the books' pages may hold, from its declaration."""
    out = set()
    for named in load("printed-passages.json")["characters_of_each_region"][region]:
        if named == LETTERS:
            out |= {chr(code) for code in range(0x5D0, 0x5EB)}
        elif named == DIGITS:
            out |= set("0123456789")
        else:
            out.add(unicodedata.lookup(named))
    return out


def _unmarked_words(line):
    """The Hebrew words of a line that have neither a point nor an accent."""
    first, last = "\N{HEBREW ACCENT ETNAHTA}", "\N{HEBREW POINT QAMATS QATAN}"
    return [
        word
        for word in re.split(r"[\s\N{HEBREW PUNCTUATION MAQAF}]+", line)
        if re.search("[\N{HEBREW LETTER ALEF}-\N{HEBREW LETTER TAV}]", word)
        and not any(
            first <= char <= last and unicodedata.combining(char) for char in word
        )
    ]


def check():
    """Raise if a transcription has a character outside its region's set, or marks out of MAM's order.

    Raise too if one that has more than words of the Bible has no translation.  Ben, 2026-12-30: "only translate
    Bible words in the rare case in which their meaning is at issue".  A word with neither a point nor an accent is
    taken to be the book's own.

    Raise as well unless each image has either the height of its letters or a width of its own.
    """
    for name, entry in load("images.json")["images"].items():
        if ("letters" in entry) == ("rem" in entry):
            raise ValueError(f"{name}: an image has one of letters and rem")
    for name, entry in load("printed-passages.json")["passages"].items():
        if unknown := set(entry) - _KEYS:
            raise ValueError(f"{name}: unknown keys: {sorted(unknown)}")
        allowed = characters(entry["region"]) | set("{^}")  # {^11} is a raised number
        for line in entry["he"]:
            if "en" not in entry and (words := _unmarked_words(line)):
                raise ValueError(f"{name}: no translation: {ascii(words)}")
            if outside := {
                unicodedata.name(char) for char in line if char not in allowed
            }:
                raise ValueError(
                    f"{name}: characters outside the set of {entry['region']}: {sorted(outside)}"
                )
            if not has_std_mark_order(line):
                raise ValueError(f"{name}: marks out of MAM's order: {ascii(line)}")
        image(name)
