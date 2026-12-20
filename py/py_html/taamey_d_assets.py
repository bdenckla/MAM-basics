"""The site's one Taamey D font, checked against its pin, and its same-host support files.

The shared published text stylesheets load ``gh-pages/woff2/Taamey_D.woff2``
by a relative URL; Taamey D documentation has a separate versioned pin in
taamey_d.doc.webfont. This tracked file remains the shared font: no code writes it, and
``font_bytes`` refuses it unless it is the pinned binary, Taamey D 1.24. ``site_font_assets``
returns bytes and performs no writes: the notices and ``SOURCE.txt`` that stand beside the font
in ``gh-pages/woff2/``, and the source package in ``gh-pages/font-sources/``. A publisher whose
pages link that ``SOURCE.txt`` must include the complete returned mapping in the same
publication; the Phonetic MAM and Yeivin ITM publishers both do. The source archive is the
release's immutable input: its members are copies of this repository's build files at the
release's source commit, which this module neither runs nor rebuilds the font from.
"""

import hashlib
import io
import json
import posixpath
import zipfile

from mb_cmn import paths

# The Pages-root-relative path of the site's one copy of the font.
FONT = "woff2/Taamey_D.woff2"
_VERSION = "taamey-d-1.24"
_FONT_HASH = "36bf444599abbcef7234735228509ef9e23faf19f5774cd52ba918084feee983"
# Taamey_D-sources.zip of the release snapshot 1.24-MAM-basics-e3cbbd96ae99, renamed.
_ARCHIVE = "Taamey_D-1.24-sources.zip"
_ARCHIVE_HASH = "a224e175e1be5952e26fb4862da660e98faa42a52c18679cb29cb18b6f56bcc4"
_SHARED_FILES = (
    _ARCHIVE,
    "FONT-NOTICE.txt",
    "GPL-2.0.txt",
    "SOURCE-INVENTORY.json",
    "BUILD.txt",
    "SOURCE.txt",
)
# The archive holds the sources alone, so every support file is pinned here.
_SUPPORT_SHA256 = {
    "FONT-NOTICE.txt": "25f37bd8a9785e2112994bb0583e6068aab610546b195dfbeb8b93c4ef79b9e1",
    "GPL-2.0.txt": "edaef632cbb643e4e7a221717a6c441a4c1a7c918e6e4d56debc3d8739b233f6",
    "SOURCE-INVENTORY.json": "4c57fc10244cf0f589df256ed9e6377b6a70ccdb89251100510fcc061a3bd82d",
    "BUILD.txt": "6fa44edb8b4de6babefe6c7f5df2cfe1253d9d82eba252938336576aabd7f524",
    "SOURCE.txt": "42c64bb98568dcbbbd605f7b81b13f5bf4be7a9092af87f06c4c12d643cfe235",
    "PRODUCT-WOFF2-SOURCE.txt": "a4e19d27a8e717266b82316e6eb635c64d59ab1a6031a46397684f9f85bcc796",
}


def font_path():
    """Return the path of the site's one tracked copy of the font."""
    return paths.gh_pages_dir() / FONT


def font_bytes():
    """Return the site's font, refusing any file that is not the pinned binary."""
    font = font_path().read_bytes()
    if hashlib.sha256(font).hexdigest() != _FONT_HASH:
        raise ValueError(f"gh-pages/{FONT} differs from the pinned Taamey D 1.24")
    return font


def _archive_members(archive_bytes):
    """Each archive member's path, size and SHA-256, in archive order."""
    with zipfile.ZipFile(io.BytesIO(archive_bytes)) as archive:
        return [
            {
                "path": info.filename,
                "size": info.file_size,
                "sha256": hashlib.sha256(archive.read(info)).hexdigest(),
            }
            for info in archive.infolist()
        ]


def site_font_assets():
    """Return the Pages-root-relative support files of the site's one font."""
    font_bytes()
    support = paths.repo_root() / "in" / "font-support" / _VERSION
    shared = {name: (support / name).read_bytes() for name in _SHARED_FILES}
    template = (support / "PRODUCT-WOFF2-SOURCE.txt").read_bytes()
    if hashlib.sha256(shared[_ARCHIVE]).hexdigest() != _ARCHIVE_HASH:
        raise ValueError("Taamey D source archive differs from its reviewed input")
    for name, data in {**shared, "PRODUCT-WOFF2-SOURCE.txt": template}.items():
        if (
            name != _ARCHIVE
            and hashlib.sha256(data).hexdigest() != _SUPPORT_SHA256[name]
        ):
            raise ValueError(f"Taamey D {name} differs from its recorded SHA-256")
    inventory = json.loads(shared["SOURCE-INVENTORY.json"].decode("utf-8"))
    if _archive_members(shared[_ARCHIVE]) != inventory["source_archive"]["members"]:
        raise ValueError(
            "Taamey D source archive members differ from SOURCE-INVENTORY.json"
        )
    assets = {f"font-sources/{_VERSION}/{name}": data for name, data in shared.items()}
    beside_font = posixpath.dirname(FONT)
    for name in ("FONT-NOTICE.txt", "GPL-2.0.txt"):
        assets[f"{beside_font}/{name}"] = shared[name]
    assets[f"{beside_font}/SOURCE.txt"] = template
    return assets
