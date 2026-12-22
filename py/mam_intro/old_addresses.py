"""The old addresses of the introduction's excerpts, each of which leads to its section now.

Before the edition, the site had excerpts of the introduction in English, each on a page of its
own.  By Ben's decision 328-4 of 2026-12-22 (doc/PLAN-english-intro.md), an excerpt joins the
edition with its chapter, and its old address then leads to the section.  All of them have
joined, and MOVED lists them.  Facts about the past, the addresses are spelled out here.
"""

from pathlib import Path

from mam_intro import edition
from mb_author import forwarding_stub

# Each old page, below the deploy root, with the chapter and the id of its section.
MOVED = {
    "MAM-with-doc/misc/he_ws_intro_to_mam_gray_maqaf_1.html": (
        "ch2",
        "secondary-accent",
    ),
    "MAM-with-doc/misc/he_ws_intro_to_mam_pasleg.html": (
        "ch2",
        "paseq-and-legarmeh",
    ),
    "MAM-with-doc/misc/he_ws_intro_to_mam_qamats_qatan.html": (
        "ch2",
        "qamats-qatan",
    ),
    "MAM-with-doc/misc/he_ws_intro_to_mam_gaya_text.html": (
        "ch3",
        "gaya-in-our-edition",
    ),
    "aleppo/missing_sections_torah.html": ("ch3", "foundations"),
    "aleppo/missing_sections_nakh.html": ("ch4", "missing-places"),
}


def write_stubs(deploy_root: Path):
    """Write the page at each old address that sends its reader on to the section."""
    the_edition = edition.Edition()
    ids = {
        slug: {pair.english.id for pair in the_edition.pairs(slug) if pair.english}
        for slug in {slug for slug, _id in MOVED.values()}
    }
    for old_page, (slug, section_id) in MOVED.items():
        if section_id not in ids[slug]:
            raise ValueError(f"{old_page}: {slug} has no section {section_id!r}")
        forwarding_stub.write(
            deploy_root,
            old_page,
            edition.english_title(slug),
            f"mam-intro/{slug}.html#{section_id}",
            __file__,
        )
