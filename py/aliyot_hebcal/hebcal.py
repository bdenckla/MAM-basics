"""hebcal's weekly Torah readings, fetched from hebcal's leyning library each time the check runs.

The file is ``src/aliyot.json`` of github.com/hebcal/hebcal-leyning, pinned to release
v10.1.1 and to that file's size and SHA-256, so that a change of hebcal's stops the check
rather than changing its result.  Taking a later release is Ben's decision.  hebcal-leyning
is under the BSD 2-Clause license; nothing of it is stored in this repository.
"""

import hashlib
import json
import re

from aliyot_hebcal import names as nm
from mb_cmn import polite_download as pd

RELEASE = "v10.1.1"
COMMIT = "ea071698ec26d9c5fd7bc3a61692762b2300d5ac"
URL = (
    f"https://raw.githubusercontent.com/hebcal/hebcal-leyning/{COMMIT}/src/aliyot.json"
)
_BYTES = 25188
_SHA256 = "9f71b236ccc2301a6a3f8edd31fe7d10306942dceae133d41a8bddf8dae0fffc"
# raw.githubusercontent.com had no robots.txt on 2026-12-06, so it sets no Crawl-delay; the
# one second between the robots.txt request and the file's is a courtesy.
_CONFIG = pd.PoliteDownloadConfig(
    user_agent="MAM-basics aliyot check (https://github.com/bdenckla/MAM-basics)",
    throttle=pd.ThrottleConfig(min_delay_s=1.0),
    obey_robots_txt=True,
)
_ALIYAH_KEYS = tuple(str(n) for n in range(1, 8))
_WEEKDAY_KEYS = ("1", "2", "3")
_SINGLE_FIELDS = {"num", "book", "fullkriyah", "weekday"}
_COMBINED_FIELDS = {"num", "book", "fullkriyah", "combined", "p1", "p2", "num1", "num2"}
_HAFTARAH_FIELDS = {"haft", "seph", "chabad", "haftTheme"}  # not read
_CV = re.compile(r"([1-9][0-9]*):([1-9][0-9]*)\Z")


class HebcalError(ValueError):
    """hebcal's file is not the pinned one, or holds a shape this reader does not handle."""


def fetch():
    """Return hebcal's file, fetched now and checked against its pinned size and hash."""
    with pd.PoliteDownloader(_CONFIG) as downloader:
        body = downloader.get_bytes(URL, allow_cache=False)
    sha256 = hashlib.sha256(body).hexdigest()
    if len(body) != _BYTES or sha256 != _SHA256:
        raise HebcalError(
            f"{URL}: {len(body)} bytes, SHA-256 {sha256}: not the pinned file"
        )
    return body


def parse(body):
    """Return hebcal's single parashot and combined pairs, each keyed by hebcal's name.

    A single parashah is a dict of "book" (an index into ``names.BOOKS``), "num" (1 to 54),
    "fullkriyah" (readings "1" to "7", and "M" for each parashah but the last) and
    "weekday" (readings "1" to "3").  A combined pair is a dict of "book", "p1" and "p2"
    (its two parashot) and "fullkriyah" (readings "1" to "7" and "M").  A reading is a
    dict of "start" and "end", each (book index, chapter, verse), and "note", hebcal's
    note on it or None.
    """
    data = json.loads(body.decode("utf-8"))
    if not isinstance(data, dict):
        raise HebcalError("the top level is not an object")
    singles, combined = {}, {}
    for key, entry in data.items():
        if not isinstance(entry, dict):
            raise HebcalError(f"{key}: not an object")
        fields = set(entry) - _HAFTARAH_FIELDS
        book = entry.get("book")
        if type(book) is not int or not 1 <= book <= len(nm.BOOKS):
            raise HebcalError(f"{key}: unexpected book {book!r}")
        bi = book - 1
        fullkriyah = entry.get("fullkriyah")
        if not (
            isinstance(fullkriyah, dict)
            and set(_ALIYAH_KEYS) <= set(fullkriyah) <= {*_ALIYAH_KEYS, "M"}
        ):
            raise HebcalError(f"{key}: unexpected fullkriyah")
        readings = {k: _reading(v, bi, f"{key} {k}") for k, v in fullkriyah.items()}
        if fields == _COMBINED_FIELDS:
            if entry["combined"] is not True or "M" not in readings:
                raise HebcalError(f"{key}: unexpected combined entry")
            if entry["num"] != [entry["num1"], entry["num2"]]:
                raise HebcalError(f"{key}: num is not [num1, num2]")
            combined[key] = {
                "book": bi,
                "p1": entry["p1"],
                "p2": entry["p2"],
                "nums": (entry["num1"], entry["num2"]),
                "fullkriyah": readings,
            }
        elif fields == _SINGLE_FIELDS:
            weekday = entry["weekday"]
            if type(entry["num"]) is not int or not (
                isinstance(weekday, dict) and set(weekday) == set(_WEEKDAY_KEYS)
            ):
                raise HebcalError(f"{key}: unexpected num or weekday readings")
            singles[key] = {
                "book": bi,
                "num": entry["num"],
                "fullkriyah": readings,
                "weekday": {
                    k: _reading(weekday[k], bi, f"{key} weekday {k}")
                    for k in _WEEKDAY_KEYS
                },
            }
        else:
            raise HebcalError(f"{key}: unexpected fields {sorted(fields)}")
    return singles, combined


def _reading(raw, bi, where):
    if not (
        isinstance(raw, list)
        and len(raw) in (2, 3)
        and all(isinstance(x, str) for x in raw)
    ):
        raise HebcalError(f"{where}: unexpected reading {raw!r}")
    ends = []
    for text in raw[:2]:
        match = _CV.match(text)
        if not match:
            raise HebcalError(f"{where}: unexpected verse {text!r}")
        ends.append((bi, int(match[1]), int(match[2])))
    return {"start": ends[0], "end": ends[1], "note": raw[2] if len(raw) == 3 else None}
