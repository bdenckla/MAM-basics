"""Crops of a verse or phrase from the word index's three editions: ``main_scan_pages.py crops``.

doc/scan-pages.md, "Word-level index of Koren, the Simanim Tanakh and the Simanim Tiqqun",
5.4, is the design, for the ``verse-links`` skill's "Showing a verse or word in Ben's scanned
editions". For each page of Koren, the Simanim Tanakh and the Simanim Tiqqun that has the
query, one PNG of the lines that hold it, with a line of context and padding above and below
(``PAD_ABOVE``, ``PAD_BELOW``), across the text column, each placed box of the query outlined;
and ``crops.json`` beside them, naming each crop's scan, printed page, lines and boxes, and
each atom that is unplaced or on a page the word index lacks. At a Koren slot flagged 'kq',
the crop takes in the page's outer margin, where Koren has the pointed qere if it has one.

The crops are Ben's private copies of his scans, so the output folder must be one that Git
ignores or one outside every Git working tree. Nothing is opened.
"""

import json
import statistics
import subprocess
from pathlib import Path

from PIL import Image
from PIL import ImageDraw

from scan_pages import editions
from scan_pages import lookup
from scan_pages import words

Image.MAX_IMAGE_PIXELS = None

# Padding in line pitches, as py/accgram/zoom_line.py pads a line so that no accent is cut,
# and one line of context above and below.
PAD_ABOVE = 1.0
PAD_BELOW = 0.5
CONTEXT_LINES = 1
# How far the crop reaches beyond the text column on each side, in line pitches: far
# enough for the verse numbers.
SIDE = 1.0
RED = (220, 0, 0)  # a placed box with no flag
ORANGE = (255, 140, 0)  # a placed box with a flag, or on a page with a page flag


def _refuse_tracked(folder):
    """Refuse a folder in a Git working tree unless Git ignores it."""
    for parent in (folder, *folder.parents):
        if (parent / ".git").exists():
            relative = folder.relative_to(parent).as_posix()
            result = subprocess.run(
                ["git", "-C", str(parent), "check-ignore", "-q", "--", relative],
                check=False,
            )
            if result.returncode == 1:
                raise ValueError(
                    f"{folder} is in the Git working tree {parent}, unignored"
                )
            if result.returncode != 0:
                raise RuntimeError(f"git check-ignore failed in {parent}")
            return


def _pitch(bands):
    """The page's line pitch, from the line bands that consecutive lines have."""
    steps = [bands[line + 1][0] - bands[line][0] for line in bands if line + 1 in bands]
    if not steps:
        raise ValueError("no two consecutive lines have a placed box")
    return statistics.median(steps)


def _crop(edition, place, out_dir, number):
    """Write one page's crop; return its entry in crops.json."""
    entry = {
        "edition": edition,
        "page": place["page"],
        "scan": (editions.edition_dir(edition) / place["page"]).as_uri(),
        "printed_page": place["printed_page"],
        "rotation_clockwise": place.get("rotation_clockwise"),
        "page_flags": place.get("page_flags"),
        "atoms": place["atoms"],
        "png": None,
        "crop": None,
        "margin": None,
    }
    placed = [atom for atom in place["atoms"] if atom["status"] == "placed"]
    if not placed:
        return entry
    bands = {int(line): band for line, band in place["line_bands"].items()}
    pitch = _pitch(bands)
    width, height = place["size"]
    left, right = place["column"]
    first = min(atom["line"] for atom in placed)
    last = max(atom["line"] for atom in placed)
    top = bands[first][0] - (CONTEXT_LINES + PAD_ABOVE) * pitch
    bottom = bands[last][1] + (CONTEXT_LINES + PAD_BELOW) * pitch
    x0, x1 = left - SIDE * pitch, right + SIDE * pitch
    if edition == editions.KOREN and any(words.KQ in a["flags"] for a in placed):
        # The outer margin: the right on an even printed page, the left on an odd one.
        printed = place["printed_page"]
        if printed is None or printed % 2:
            x0, entry["margin"] = 0, "left" if printed else "both"
        if printed is None or not printed % 2:
            x1 = width
            entry["margin"] = "right" if printed else "both"
    box = [
        max(0, int(x0)),
        max(0, int(top)),
        min(width, int(x1)),
        min(height, int(bottom)),
    ]
    with Image.open(editions.edition_dir(edition) / place["page"]) as image:
        image = image.convert("RGB")
        if place["rotation_clockwise"]:
            image = image.rotate(-place["rotation_clockwise"], expand=True)
        if list(image.size) != [width, height]:
            raise ValueError(f"{place['page']}: the scan is not the size the index has")
        crop = image.crop(box)
    draw = ImageDraw.Draw(crop)
    stroke = max(3, int(pitch / 40))
    for atom in placed:
        flagged = place["page_flags"] or set(atom["flags"]) - {words.KQ}
        bx0, by0, bx1, by1 = atom["box"]
        draw.rectangle(
            [bx0 - box[0], by0 - box[1], bx1 - box[0], by1 - box[1]],
            outline=ORANGE if flagged else RED,
            width=stroke,
        )
    name = f"{number:02d}-{edition}-{Path(place['page']).stem}.png"
    crop.save(out_dir / name)
    return entry | {"png": name, "crop": box}


def write_crops(bkid, chapter, verse, phrase, out_dir, *, rite=None):
    """Write the crops and crops.json into ``out_dir``; return crops.json's entries."""
    out_dir = Path(out_dir).resolve()
    _refuse_tracked(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    entries = []
    for edition in words.WORD_EDITIONS:
        if rite is not None and edition != editions.SIMANIM_TIQQUN:
            continue
        try:
            places = lookup.word_places(
                edition, bkid, chapter, verse, phrase, rite=rite
            )
        except lookup.UncensusedError as error:
            entries.append({"edition": edition, "error": str(error)})
            continue
        for place in places:
            entries.append(_crop(edition, place, out_dir, len(entries) + 1))
    query = {"book": bkid, "chapter": chapter, "verse": verse, "phrase": phrase}
    (out_dir / "crops.json").write_text(
        json.dumps({"query": query, "crops": entries}, ensure_ascii=False, indent=1)
        + "\n",
        encoding="utf-8",
    )
    return entries
