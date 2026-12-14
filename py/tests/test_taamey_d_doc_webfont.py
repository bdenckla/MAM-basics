"""Published documentation agrees with its independently pinned font and source."""

import hashlib
import io
import re
import zipfile

import pytest
from fontTools.ttLib import TTFont

import main_taamey_d
from mb_cmn import paths
from taamey_d.doc import gen_doc, webfont


def test_documentation_font_assets_and_same_host_corresponding_source():
    expected = webfont.assets()
    assert len(expected) == 4
    root = paths.gh_pages_dir()
    assert hashlib.sha256(expected[webfont.FONT]).hexdigest() == webfont.FONT_SHA256
    for name, data in expected.items():
        assert (root / name).read_bytes() == data
    source = (webfont.font_path().parent / "SOURCE.txt").read_text()
    references = re.findall(r"^  (\.\./.*)$", source, re.M)
    assert len(references) == 3
    for reference in references:
        target = (webfont.font_path().parent / reference).resolve()
        assert target.is_relative_to(root.resolve()) and target.is_file()
    archive_path = (webfont.font_path().parent / references[0]).resolve()
    with zipfile.ZipFile(archive_path) as archive:
        version = archive.read("py/taamey_d_build/font_version.py").decode()
        assert f'VERSION = "{webfont.VERSION}"' in version
    binary_path = archive_path.with_name("Taamey_D.zip")
    with zipfile.ZipFile(binary_path) as archive:
        font = TTFont(io.BytesIO(archive.read("Taamey_D/Taamey_D.ttf")))
        assert font["name"].getDebugName(5) == f"Version {webfont.VERSION}"
        notice = (webfont.font_path().parent / "FONT-NOTICE.txt").read_text()

        def canonical(text):
            return "\n".join(line.rstrip() for line in text.splitlines())

        assert canonical(font["name"].getDebugName(0)) == canonical(notice)
    assert "As a special exception" in notice
    assert (
        "GNU GENERAL PUBLIC LICENSE"
        in expected[webfont.FONT.rsplit("/", 1)[0] + "/GPL-2.0.txt"].decode()
    )


def test_documentation_matches_rendered_text_and_selects_its_pin():
    pages = gen_doc.render_pages()
    assert {path.name for path in pages} == {
        "Taamey_D.html",
        "Xolam_xaser_for_alef.html",
    }
    for path, text in pages.items():
        assert path.read_bytes() == text.encode()
        assert f'href="{webfont.SOURCE_HREF}"' in text
        assert f"Documentation webfont: {webfont.VERSION}." in text
    assert f"Font version: {webfont.VERSION}</p>" in next(
        text for path, text in pages.items() if path.name == "Taamey_D.html"
    )
    css = (paths.gh_pages_dir() / "taamey-d/Taamey-doc-styles.css").read_text()
    references = re.findall(r'url\("([^\"]+)"\)', css)
    assert references == [f"webfont/{webfont.VERSION}/Taamey_D.woff2"]
    assert (paths.gh_pages_dir() / "taamey-d" / references[0]).resolve() == (
        webfont.font_path().resolve()
    )


def test_doc_webfont_check_uses_normal_cli_and_never_repairs_stale_output(
    tmp_path, monkeypatch
):
    output = tmp_path / "file.woff2"
    output.write_bytes(b"stale")
    monkeypatch.setattr(webfont, "assets", lambda: {"file.woff2": b"expected"})
    monkeypatch.setattr(paths, "gh_pages_dir", lambda: tmp_path)
    with pytest.raises(ValueError, match="Stale Taamey D documentation asset"):
        main_taamey_d.almost_main(["doc-webfont", "--check"])
    assert output.read_bytes() == b"stale"
    assert list(tmp_path.iterdir()) == [output]
    output.write_bytes(b"expected")
    main_taamey_d.almost_main(["doc-webfont", "--check"])
    assert output.read_bytes() == b"expected"


def test_bad_source_release_refuses_before_any_output_write(tmp_path, monkeypatch):
    root = paths.gh_pages_dir()
    snapshot = root / "taamey-d/downloads/snapshots" / webfont._SNAPSHOT
    inputs = tmp_path / "taamey-d/downloads/snapshots" / webfont._SNAPSHOT
    inputs.mkdir(parents=True)
    binary = inputs / "Taamey_D.zip"
    binary.write_bytes((snapshot / binary.name).read_bytes())
    source = inputs / "Taamey_D-sources.zip"
    source.write_bytes(b"damaged source archive")
    before = {p.name: p.read_bytes() for p in inputs.iterdir()}
    monkeypatch.setattr(paths, "gh_pages_dir", lambda: tmp_path)
    with pytest.raises(ValueError, match="corresponding source archive"):
        main_taamey_d.almost_main(["doc-webfont"])
    assert {p.name: p.read_bytes() for p in inputs.iterdir()} == before
    assert not (tmp_path / "taamey-d/webfont").exists()
