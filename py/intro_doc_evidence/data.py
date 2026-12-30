"""The data of gh-pages/intro-doc-evidence/, read and checked.

in/intro-doc-evidence/README.md says what the files hold and how they were made.
"""

import json
import unicodedata
from functools import lru_cache

from mb_cmn import paths
from mb_cmn.uni_denorm import has_std_mark_order

FOLDER = paths.repo_root() / "in" / "intro-doc-evidence"
LETTERS = "the Hebrew letters"
DIGITS = "the digits"


@lru_cache(maxsize=None)
def load(name):
    return json.loads((FOLDER / name).read_text(encoding="utf-8"))


def quoted(slug):
    """The passages of the Introduction and of the doc-notes that a page quotes."""
    return load("passages.json")["pages"][slug]


def quoted_on():
    return load("passages.json")["quoted_on"]


def image(name):
    return load("images.json")["images"][name]


def photograph(name):
    return load("images.json")["photographs"][name]


def transcription(name):
    """The text and the translation of the passage that an image shows, or None."""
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


def check():
    """Raise if a transcription has a character outside its region's set, or marks out of MAM's order."""
    for name, entry in load("printed-passages.json")["passages"].items():
        allowed = characters(entry["region"]) | set("{^}")  # {^11} is a raised number
        for line in entry["he"]:
            if outside := {
                unicodedata.name(char) for char in line if char not in allowed
            }:
                raise ValueError(
                    f"{name}: characters outside the set of {entry['region']}: {sorted(outside)}"
                )
            if not has_std_mark_order(line):
                raise ValueError(f"{name}: marks out of MAM's order: {ascii(line)}")
        image(name)
