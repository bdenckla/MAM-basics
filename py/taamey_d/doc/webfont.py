"""The documentation's versioned webfont, copied from an immutable release.

This pin is separate from the shared site font in py_html.taamey_d_assets.
Its corresponding source stays in the same-host immutable release snapshot.
No font is built and no release snapshot or shared asset is written here.
"""

import hashlib
import io
import zipfile

from mb_cmn import paths

VERSION = "1.24"
FONT = f"taamey-d/webfont/{VERSION}/Taamey_D.woff2"
SOURCE_HREF = f"webfont/{VERSION}/SOURCE.txt"
FONT_SHA256 = "36bf444599abbcef7234735228509ef9e23faf19f5774cd52ba918084feee983"
_SNAPSHOT = "1.24-MAM-basics-e3cbbd96ae99"
_SOURCE_COMMIT = "e3cbbd96ae9947b9bde0b1210d6e022c20269178"
_BINARY_HASH = "67751758ab2a48194c8a343e5dcc2fba387125d1168917a61820b0bd434a90d9"
_SOURCE_HASH = "a224e175e1be5952e26fb4862da660e98faa42a52c18679cb29cb18b6f56bcc4"
_NOTICE_HASH = "25f37bd8a9785e2112994bb0583e6068aab610546b195dfbeb8b93c4ef79b9e1"
_GPL_HASH = "edaef632cbb643e4e7a221717a6c441a4c1a7c918e6e4d56debc3d8739b233f6"


def font_path():
    """The docs-only font path below the Pages root."""
    return paths.gh_pages_dir() / FONT


def _checked(data, expected, label):
    if hashlib.sha256(data).hexdigest() != expected:
        raise ValueError(f"Taamey D documentation {label} differs from its release pin")
    return data


def assets():
    """Return all four docs assets after validating their complete source inputs."""
    snapshot = paths.gh_pages_dir() / "taamey-d/downloads/snapshots" / _SNAPSHOT
    binary = _checked(
        (snapshot / "Taamey_D.zip").read_bytes(), _BINARY_HASH, "binary archive"
    )
    _checked(
        (snapshot / "Taamey_D-sources.zip").read_bytes(),
        _SOURCE_HASH,
        "corresponding source archive",
    )
    with zipfile.ZipFile(io.BytesIO(binary)) as archive:
        font = _checked(archive.read("Taamey_D/Taamey_D.woff2"), FONT_SHA256, "WOFF2")
        # As in the existing font-support notice, strip blank-line indentation
        # and trailing whitespace, preserving the copyright and exception wording.
        notice = (
            "\n".join(
                line.rstrip()
                for line in archive.read("Taamey_D/license.txt").decode().splitlines()
            )
            + "\n"
        ).encode()
    _checked(notice, _NOTICE_HASH, "copyright and embedding-exception notice")
    gpl = _checked(
        (paths.repo_root() / "in/font-support/taamey-d-1.24/GPL-2.0.txt").read_bytes(),
        _GPL_HASH,
        "GPL version 2 text",
    )
    source = f"""Taamey D documentation webfont {VERSION}
=====================================

Taamey_D.woff2 is the unmodified {len(font):,}-byte member of the immutable
{_SNAPSHOT}/Taamey_D.zip release archive.
SHA-256: {FONT_SHA256}

The font is GNU GPL version 2 with the font-embedding exception. See the
adjacent FONT-NOTICE.txt for the copyright, grant and exception, and
GPL-2.0.txt for the full license. No additional font license is granted here.

Download the corresponding source from this same website:
  ../../downloads/snapshots/{_SNAPSHOT}/Taamey_D-sources.zip
Source archive SHA-256: {_SOURCE_HASH}
Source commit: {_SOURCE_COMMIT}
Release provenance, archive members and checksums:
  ../../downloads/snapshots/{_SNAPSHOT}/provenance.json
  ../../downloads/snapshots/{_SNAPSHOT}/SHA256SUMS.txt

Keep this source download and these notices available while distributing
the font. The shared site webfont is pinned independently; its version,
notices and source are given in ../../../woff2/SOURCE.txt.
""".encode()
    directory = FONT.rsplit("/", 1)[0]
    return {
        FONT: font,
        f"{directory}/FONT-NOTICE.txt": notice,
        f"{directory}/GPL-2.0.txt": gpl,
        f"{directory}/SOURCE.txt": source,
    }


def write_assets(*, check=False):
    """Write just the docs font assets, or check their exact bytes without writes."""
    expected = assets()  # Validate all inputs before touching any output.
    root = paths.gh_pages_dir()
    if check:
        for name, data in expected.items():
            if (root / name).read_bytes() != data:
                raise ValueError(f"Stale Taamey D documentation asset: {name}")
    else:
        for name, data in expected.items():
            target = root / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
    action = "checked" if check else "written"
    print(f"Taamey D {VERSION} documentation assets: {len(expected)} {action}")
