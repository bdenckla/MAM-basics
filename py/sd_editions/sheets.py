"""Review sheets: crops of located words at the scan's own resolution, many to an image.

Each tile is a word's box with a margin, never scaled. A red bar above the tile marks the
site's letter as the locator placed it, and a cyan frame, drawn a few pixels outside the
ink, surrounds each mark the reader measured. The label under a tile is ASCII only: the
tile's number, which the listing beside the sheets expands into the word, the site and
the reader's answer.

The sheets hold crops of Koren and the Simanim editions, so they are written only to
MAM-private, never to a public repository.
"""

from PIL import Image
from PIL import ImageDraw

# About 1.15 megapixels, the most an image may have and still reach a model unscaled.
SHEET_W = 1400
SHEET_H = 820
LABEL_H = 26
BAR_H = 10
GUTTER = 12
RED = (220, 0, 0)
CYAN = (0, 170, 200)


def tile(model, word, site_result, label):
    """Return a tile image for one site of one located word."""
    gray = model["gray"]
    em = model["em"]
    x0, y0, x1, y1 = word["box"]
    mx = int(0.6 * em)
    cx0, cx1 = max(0, x0 - mx), min(gray.shape[1], x1 + mx)
    cy0, cy1 = max(0, y0), min(gray.shape[0], y1)
    crop = Image.fromarray(gray[cy0:cy1, cx0:cx1]).convert("RGB")
    out = Image.new("RGB", (crop.width, crop.height + BAR_H + LABEL_H), "white")
    out.paste(crop, (0, BAR_H))
    draw = ImageDraw.Draw(out)
    lx0, lx1 = site_result["letter_x"]
    draw.rectangle([lx0 - cx0, 0, lx1 - cx0, BAR_H - 3], fill=RED)
    for bx0, by0, bx1, by1 in site_result["mark_boxes"]:
        draw.rectangle(
            [
                bx0 - cx0 - 4,
                by0 - cy0 + BAR_H - 4,
                bx1 - cx0 + 3,
                by1 - cy0 + BAR_H + 3,
            ],
            outline=CYAN,
            width=2,
        )
    draw.text((4, crop.height + BAR_H + 6), label, fill="black")
    return out


def pack(tiles):
    """Pack (label, image) tiles into sheets of at most SHEET_W by SHEET_H pixels.

    Returns a list of (sheet image, labels on it). A tile wider than a sheet gets a
    sheet of its own width.
    """
    sheets, current, labels = [], [], []
    x = y = row_h = 0
    for label, im in tiles:
        if x and x + im.width > SHEET_W:
            x, y, row_h = 0, y + row_h + GUTTER, 0
        if current and y + im.height > SHEET_H:
            sheets.append((current, labels))
            current, labels, x, y, row_h = [], [], 0, 0, 0
        current.append((x, y, im))
        labels.append(label)
        x += im.width + GUTTER
        row_h = max(row_h, im.height)
    if current:
        sheets.append((current, labels))
    out = []
    for placed, labels in sheets:
        w = max(px + im.width for px, _, im in placed)
        h = max(py + im.height for _, py, im in placed)
        sheet = Image.new("RGB", (w, h), (235, 235, 235))
        for px, py, im in placed:
            sheet.paste(im, (px, py))
        out.append((sheet, labels))
    return out
