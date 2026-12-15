"""Hold every active Graphviz output to the full pin, without reading other SVGs.

Git supplies the complete tracked pathname inventory, even in a sparse checkout.
Every SVG must be a declared active Graphviz output, a named non-Graphviz output,
or a member of the retained HarfBuzz comparison product. Unknown paths fail before
any contents are read: a new graph needs a generator/scope decision, not an implicit
exemption. Missing declared diagrams fail too; no is_file filter can hide them.

Only active Graphviz outputs are opened. All eight diagrams, including the six
MAM-parsed plus call graphs, must carry the exact pinned stamp. A lost stamp is a
failure, never evidence that an active diagram became non-Graphviz. The comparison
product is classified by pathname, without reading its assets or PROVENANCE.json.
"""

from pathlib import Path, PurePosixPath
import subprocess
import unittest

import pytest

from mb_cmn import graphviz_pin

REPO_ROOT = Path(__file__).resolve().parents[2]

# Generator ownership: main_pipeline_graph.py owns the two process diagrams;
# main_tmpl_survey.py / tmpl_survey.survey_dot owns all six plus call graphs.
_GRAPHVIZ_OUTPUTS = frozenset(
    {
        "doc/process-documentation/MAM-process.dot.svg",
        "doc/process-documentation/pipeline.svg",
        "gh-pages/MAM-parsed/plus/svg/plus-call-graph-c.svg",
        "gh-pages/MAM-parsed/plus/svg/plus-call-graph-d.svg",
        "gh-pages/MAM-parsed/plus/svg/plus-call-graph-e.svg",
        "gh-pages/MAM-parsed/plus/svg/plus-dexi-call-graph.svg",
        "gh-pages/MAM-parsed/plus/svg/plus-dualcant-call-graph.svg",
        "gh-pages/MAM-parsed/plus/svg/plus-kvq-call-graph.svg",
    }
)

# Google Drawing, favicon, pen-stroke/region exemplars and concrete-transcription
# renderer output: known non-Graphviz products, classified without opening them.
_NON_GRAPHVIZ_OUTPUTS = frozenset(
    {
        "doc/process-documentation/MAM process original.svg",
        "gh-pages/favicon.svg",
        "doc/pen-stroke-snips/leningrad-043A-col2-Ex20v2-PNY.strokes.svg",
        "doc/pen-stroke-snips/leningrad-043A-col2-Ex20v3-MFXF.strokes.svg",
        "doc/pen-stroke-snips/leningrad-043A-col2-line4-Ex19v23.strokes.svg",
        "doc/pen-stroke-snips/leningrad-102A-col2-line2-Deut4v42.strokes.svg",
        "doc/pen-stroke-snips/leningrad-102A-col3-Deut5v6-3L0PNY.strokes.svg",
        "doc/pen-stroke-snips/leningrad-102A-col3-Deut5v7-MFXF.strokes.svg",
        "doc/pen-stroke-snips/leningrad-043A-col2-Ex20v2-PNY.regions.svg",
        "doc/pen-stroke-snips/leningrad-043A-col2-Ex20v3-MFXF.regions.svg",
        "doc/pen-stroke-snips/leningrad-043A-col2-line4-Ex19v23.regions.svg",
        "doc/pen-stroke-snips/leningrad-102A-col2-line2-Deut4v42.regions.svg",
        "doc/pen-stroke-snips/leningrad-102A-col3-Deut5v6-3L0PNY.regions.svg",
        "doc/pen-stroke-snips/leningrad-102A-col3-Deut5v7-MFXF.regions.svg",
        "doc/pen-stroke-snips/glyphs.svg",
        "doc/concrete-transcription-2026-11-03/production/"
        "concrete-transcription-3-with-stray-stroke.svg",
        "doc/concrete-transcription-2026-11-03/production/"
        "concrete-transcription-3-without-stray-stroke.svg",
    }
)

# The direct dis_*.svg members of this retained HarfBuzz comparison product are
# frozen non-Graphviz output. New names or nested products need classification;
# neither the images nor their PROVENANCE.json is input to this Graphviz lint.
_COMPARISON_DIR = "gh-pages/taamey-d/img/comparison"


def _tracked_svg_paths():
    completed = subprocess.run(
        ["git", "ls-files", "-z", "--", "*.svg"],
        cwd=REPO_ROOT,
        capture_output=True,
        encoding="utf-8",
        check=True,
    )
    return frozenset(rel for rel in completed.stdout.split("\0") if rel)


def _graphviz_outputs(tracked):
    """Classify all paths before reading or statting any SVG."""
    comparisons = {
        rel
        for rel in tracked
        if str(PurePosixPath(rel).parent) == _COMPARISON_DIR
        and PurePosixPath(rel).name.startswith("dis_")
    }
    unknown = tracked - _GRAPHVIZ_OUTPUTS - _NON_GRAPHVIZ_OUTPUTS - comparisons
    missing = _GRAPHVIZ_OUTPUTS - tracked
    assert not unknown, (
        "Unclassified tracked SVGs; declare their generator or non-Graphviz product "
        f"scope before reading them: {sorted(unknown)}"
    )
    assert not missing, f"Missing declared Graphviz outputs: {sorted(missing)}"
    return _GRAPHVIZ_OUTPUTS


def _read_graphviz_stamps():
    outputs = _graphviz_outputs(_tracked_svg_paths())
    return {
        rel: graphviz_pin.stamp_in_svg_text(
            (REPO_ROOT / rel).read_text(encoding="utf-8")
        )
        for rel in sorted(outputs)
    }


class TestGraphvizVersionPin(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.stamps = _read_graphviz_stamps()

    def test_every_stamped_svg_matches_the_pin(self):
        offenders = sorted(
            f"{rel}: {stamp}"
            for rel, stamp in self.stamps.items()
            if stamp != graphviz_pin.PINNED_STAMP
        )
        self.assertEqual(
            offenders,
            [],
            "Every declared Graphviz output must have the full pinned stamp, "
            f"{graphviz_pin.PINNED_STAMP!r}; absent stamps fail too. " + str(offenders),
        )

    def test_active_and_non_graphviz_declarations_do_not_overlap(self):
        self.assertTrue(_GRAPHVIZ_OUTPUTS.isdisjoint(_NON_GRAPHVIZ_OUTPUTS))
        self.assertFalse(
            any(
                str(PurePosixPath(rel).parent) == _COMPARISON_DIR
                for rel in _GRAPHVIZ_OUTPUTS
            )
        )

    def test_the_scan_read_every_declared_graphviz_output(self):
        self.assertEqual(set(self.stamps), _GRAPHVIZ_OUTPUTS)


@pytest.fixture
def synthetic_svg_inventory(monkeypatch, tmp_path):
    """Complete normal-repo inventory; excluded bodies must never be consulted."""
    from types import SimpleNamespace

    excluded = _NON_GRAPHVIZ_OUTPUTS | {
        f"{_COMPARISON_DIR}/dis_retained-comparison.svg"
    }
    inventory = set(_GRAPHVIZ_OUTPUTS | excluded)
    for rel in _GRAPHVIZ_OUTPUTS:
        path = tmp_path / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            f"<!-- Generated by graphviz version {graphviz_pin.PINNED_STAMP} -->\n<svg/>\n",
            encoding="utf-8",
        )
    monkeypatch.setattr(f"{__name__}.REPO_ROOT", tmp_path)

    def listing(command, **kwargs):
        assert command == ["git", "ls-files", "-z", "--", "*.svg"]
        assert kwargs["cwd"] == tmp_path
        return SimpleNamespace(stdout="\0".join(sorted(inventory)) + "\0")

    monkeypatch.setattr(subprocess, "run", listing)
    original_read = Path.read_text

    def read(path, *args, **kwargs):
        assert path not in {tmp_path / rel for rel in excluded}
        return original_read(path, *args, **kwargs)

    original_is_file = Path.is_file

    def no_stat(path):
        if path.is_relative_to(tmp_path) and path.suffix == ".svg":
            raise AssertionError(f"SVG selection must not stat paths: {path}")
        return original_is_file(path)

    monkeypatch.setattr(Path, "read_text", read)
    monkeypatch.setattr(Path, "is_file", no_stat)
    return inventory, tmp_path


def _check_synthetic_stamps():
    # Exercise the maintained lint's assertion, not a second implementation.
    check = TestGraphvizVersionPin("test_every_stamped_svg_matches_the_pin")
    check.stamps = _read_graphviz_stamps()
    check.test_every_stamped_svg_matches_the_pin()
    check.test_the_scan_read_every_declared_graphviz_output()


def test_complete_inventory_reads_only_active_diagrams(synthetic_svg_inventory):
    _check_synthetic_stamps()


@pytest.mark.parametrize("rel", sorted(_GRAPHVIZ_OUTPUTS))
@pytest.mark.parametrize("stamp", [None, "15.1.1 (old-build)"])
def test_each_active_diagram_requires_the_pin(synthetic_svg_inventory, rel, stamp):
    _, root = synthetic_svg_inventory
    (root / rel).write_text(
        (
            "<svg/>"
            if stamp is None
            else f"<!-- Generated by graphviz version {stamp} -->"
        ),
        encoding="utf-8",
    )
    with pytest.raises(AssertionError, match=rel):
        _check_synthetic_stamps()


def test_missing_worktree_diagram_is_not_silently_skipped(synthetic_svg_inventory):
    _, root = synthetic_svg_inventory
    (root / min(_GRAPHVIZ_OUTPUTS)).unlink()
    with pytest.raises(FileNotFoundError):
        _read_graphviz_stamps()


@pytest.mark.parametrize(
    "change", ["missing", "unknown", "unknown-comparison", "nested-comparison"]
)
def test_inventory_refuses_unclassified_or_missing_outputs_before_reads(
    synthetic_svg_inventory, monkeypatch, change
):
    inventory, _ = synthetic_svg_inventory
    if change == "missing":
        inventory.remove(min(_GRAPHVIZ_OUTPUTS))
        expected = "Missing declared"
    else:
        inventory.add(
            {
                "unknown": "doc/new-unknown.svg",
                "unknown-comparison": f"{_COMPARISON_DIR}/unknown.svg",
                "nested-comparison": f"{_COMPARISON_DIR}/new-product/unknown.svg",
            }[change]
        )
        expected = "Unclassified"

    def no_read(path, *args, **kwargs):
        raise AssertionError(f"Inventory must be classified before reads: {path}")

    monkeypatch.setattr(Path, "read_text", no_read)
    with pytest.raises(AssertionError, match=expected):
        _read_graphviz_stamps()


if __name__ == "__main__":
    unittest.main()
