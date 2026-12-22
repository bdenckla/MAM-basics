"""Lint: the English edition of MAM's introduction goes with the Hebrew that it follows.

``Edition.disagreements`` in ``py/mam_intro/edition.py`` compares each English section, unit
by unit, with the followed Hebrew, which is its independent oracle, and requires MAM's order
of marks in every English line.  ``chapter_page.write`` raises on the same list, so
this lint reports a disagreement before the mega does.

It does not ask whether the followed Hebrew is still the current Hebrew: a section that is
behind is no defect, and a refresh of the mirror lists it.  A missing input raises.
"""

from mam_intro import edition


def test_the_english_goes_with_the_hebrew_that_it_follows():
    assert edition.CHAPTERS, "the edition has no chapter to compare"
    disagreements = edition.Edition().disagreements()
    assert not disagreements, "\n".join(
        [
            f"{len(disagreements)} disagreement(s) between in/mam-intro-edition/english/ and"
            " in/mam-intro-edition/hebrew-followed/ (in/mam-intro-edition/README.md):",
            *disagreements,
        ]
    )
