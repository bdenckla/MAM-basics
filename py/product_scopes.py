"""What this repository publishes and distributes, and which code generates it.

WHY THIS EXISTS

Ben asked on 2026-09-12, of a list of review findings, which of them concerned
"risky" things, "where 'risky' includes things like code changes that could (or
will!) change MAM-parsed, MAM-with-doc, MAM-simple, gh-pages, or other things you
deem 'public facing'".  Answering it took about fifteen separate measurements --
whether a module is named in ``py/main_0_mega.py``, whether a generated tree holds a
word, whether a tracked image is published -- because the repository had no written
answer to "what are this repository's products".  Ben then asked that the notion be
defined for future use.  This module is that definition, and
``py/tests/test_product_scopes.py`` is what keeps it from going stale.

THE THREE TIERS

1. PUBLISHED.  ``gh-pages/``, deployed from ``main`` only on manual dispatch; Ben
   ended its daily scheduled deployment on 2026-10-22.  Anyone with the URL reads it,
   and a dispatch is the act that makes that true, so a change reaching this tier is
   outward-facing in the ordinary sense.
2. DISTRIBUTED DATA.  ``MAM-parsed/`` (whose current parsed payload is
   ``MAM-parsed/plus/``), ``MAM-simple/``, ``MAM-for-Sefaria/``, ``MAM-with-doc/``,
   ``MAM-doc-notes-en/``, ``MAM-OSIS/``, ``MAM-morphhb/``, ``Phonetic-MAM/``,
   ``Sheva-dagesh-sidecar/``, ``Taamey-D/``, ``Torah-breaks/``, ``Yeivin-ITM/`` and
   ``out/near-aleppo/``. These are consumed by git
   URL whether or not Pages serves them, so "not published" is not the same as "not
   distributed": a consumer pinning a path in one of these trees sees a change here
   without any deploy at all.
3. GENERATORS.  The entry points listed in ``_GENERATOR_ENTRY_POINTS`` below.  This
   is the routine route into tiers 1 and 2; declared hand-run generators are the
   other route.

WHAT A CHANGE OWES

AGENTS.md states it, in "What this repository's products are, and which check a change
owes" and "Integrating a worktree branch here"; this docstring does not restate it, so
the two cannot drift apart.  The next paragraph says why a mega run does not cover the
hand-run generators.

TIER 3 IS THE MEGA'S STEP TABLE, AND THAT IS NOT EVERY ROUTE INTO A PRODUCT

``_GENERATOR_ENTRY_POINTS`` is exactly what the runners of ``_STEPS`` in
``py/main_0_mega.py`` run, wrappers resolved.  It is therefore the ROUTINE route into
tiers 1 and 2, and not the only one.  The hand-run generators write products too:
``py/main_mam4sef.py`` writes ``MAM-for-Sefaria/``, and ``py/main_mam_osis.py``
writes ``MAM-OSIS/`` and ``gh-pages/MAM-OSIS/``.  Ben took both out of the mega on
2026-09-12, and ``py/tests/test_mega_coverage.py`` declares each, with that reason, in
``NOT_IN_MEGA``, as it declares ``py/main_mam_morphhb.py``, which writes
``MAM-morphhb/``.  So "this program is not a mega step" answers a different question
from "this change reaches no product", and reading the first as the second is the
mistake this paragraph exists to stop.

"NOT TIER 3" IS NOT "SAFE"

Whether a change reaches a product is one axis of risk.  The other has nothing to do
with products: outward-facing acts, destructive local acts, writes outside the
repository, records that are receipts, and code paths that cannot be exercised on
this machine.  That axis is stated under "Risk has two independent axes" in Ben's common
user-level instruction body, ``~/.codex/AGENTS.md``, tracked here as
``dot-Codex/user-wide-AGENTS.md``.  Claude Code imports that body from
``~/.claude/CLAUDE.md``, whose tracked copy, ``dot-claude/user-wide-CLAUDE.md``, also
holds Claude-specific instructions.

WHAT THIS MODULE IS NOT

It is not a second ``py/tests/test_mega_coverage.py``.  That lint asks whether every
PROGRAM is either run by the mega or declared with a reason, by an AST pass over the
tree.  This module asks a narrower question -- which entry points the mega's step
table names, written down where a reader can consult it -- and its lint defends that
written answer against drift.  The two fail on different things: a new program with
no justification fails the coverage lint, while a new mega step whose entry point
nobody has recorded here fails this one.
"""

from pathlib import Path

from mb_cmn import paths

_PRODUCT_DIR_NAMES = (
    "MAM-parsed",
    "MAM-simple",
    "MAM-for-Sefaria",
    "MAM-with-doc",
    "MAM-doc-notes-en",
    "MAM-OSIS",
    "MAM-morphhb",
    "Phonetic-MAM",
    "Sheva-dagesh-sidecar",
    "Taamey-D",
    "Torah-breaks",
    "Yeivin-ITM",
    "out/near-aleppo",
)

_MAM_PARSED_CURRENT_FORMAT_DIR = "MAM-parsed/plus"

# Every entry point the runners of _STEPS in py/main_0_mega.py run, by repo-relative
# path, with the _run_* wrappers defined in that file resolved to what they drive.
# Two of them live inside a product tree rather than under py/: the vendored example
# scripts the mega runs to prove that a consumer of MAM-parsed and MAM-simple can run
# them from a clone of that product alone.  There were four until 2026-09-12, when Ben
# retired MAM-simple's Sefaria and OSIS examples: "They were mainly relevant when they
# were in standalone repos, and I've abandoned that system of organization."
_GENERATOR_ENTRY_POINTS = (
    "MAM-parsed/py-examples/main_tmpl_survey_toy_example.py",
    "MAM-simple/py-examples/main_letter_small_job_example.py",
    "py/main_ac_gen_index_flat_annotated.py",
    "py/main_accgram.py",
    "py/main_amb_early_mtg.py",
    "py/main_authored.py",
    "py/main_clc.py",
    "py/main_decnreub.py",
    "py/main_diff.py",
    "py/main_diffable_pointed_hebrew.py",
    "py/main_estimate_uxlc_locations.py",
    "py/main_explicit_xataf.py",
    "py/main_find_uxlc_accent_changes.py",
    "py/main_foi_features_of_interest.py",
    "py/main_fois.py",
    "py/main_gen_misc_authored_english_documents.py",
    "py/main_geresh_words.py",
    "py/main_letter_small_job.py",
    # py/main_mam4sef.py and py/main_mam_osis.py stood here until 2026-09-12, when Ben
    # took their mam4sef-and-ajf and mam-osis steps out of the mega: "I know of no
    # reason to be supplying constantly-updated versions of these."  Both programs and
    # both products remain; they are declared in test_mega_coverage.py's NOT_IN_MEGA
    # with that reason, which is where a hand-run generator belongs.
    "py/main_mam_simple.py",
    "py/main_mam_with_doc.py",
    "py/main_mam_with_engdoc.py",
    "py/main_near_aleppo.py",
    "py/main_map_changes_to_book_of_job.py",
    "py/main_multimark.py",
    "py/main_pipeline_graph.py",
    "py/main_phonetic_mam.py",
    "py/main_yeivin_itm.py",
    "py/main_render_uxlc_corrections.py",
    "py/main_search_final_hiriq_verse_text.py",
    "py/main_search_holam_he_qere.py",
    "py/main_sigil_inventory.py",
    "py/main_taamey_d.py",
    "py/main_tmpl_survey.py",
    "py/main_tmpl_survey_toy.py",
    "py/main_uxlc_check_changes.py",
    "py/main_uxlc_grammar_test.py",
    "py/main_uxlc_word_list.py",
    "py/main_verify_and_render_table.py",
    "py/main_wlc_a_notes.py",
    "py/main_wlc_diffs_420422.py",
    "py/main_wlc_json_and_unicode.py",
    "py/main_wordlist.py",
    "py/main_write_page_break_info.py",
    "py/subcommands/diff_mpplus.py",
    "py/subcommands/parse_ws.py",
    "py/subcommands/ws_bot_proto.py",
)

# Each _run_* wrapper defined in py/main_0_mega.py itself, and the entry point it
# drives.  A wrapper is how a step reaches a program that takes a subcommand or a
# flag, or a script run in another directory, so its runner's module is main_0_mega
# rather than the program's.  The lint resolves a step through this table rather than
# skipping it, so a wrapper added without an entry here fails rather than passing
# unclassified.
_MEGA_WRAPPER_DELEGATES = {
    "_run_near_aleppo_census": "py/main_near_aleppo.py",
    "_run_near_aleppo_build": "py/main_near_aleppo.py",
    "_run_near_aleppo_html": "py/main_near_aleppo.py",
    "_run_ac_gen_index_flat_annotated": "py/main_ac_gen_index_flat_annotated.py",
    "_run_accgram_dual_cant": "py/main_accgram.py",
    "_run_accgram_generate_html": "py/main_accgram.py",
    "_run_accgram_grammaticality": "py/main_accgram.py",
    "_run_accgram_poetic": "py/main_accgram.py",
    "_run_accgram_printed_decalogue": "py/main_accgram.py",
    "_run_accgram_prose": "py/main_accgram.py",
    "_run_accgram_servi_xcheck": "py/main_accgram.py",
    "_run_accgram_survey_chanted_word_accents": "py/main_accgram.py",
    "_run_accgram_survey_post_stress_meteg": "py/main_accgram.py",
    "_run_accgram_survey_meteg_before_stress": "py/main_accgram.py",
    "_run_phonetic_mam_export": "py/main_phonetic_mam.py",
    "_run_phonetic_mam_render": "py/main_phonetic_mam.py",
    "_run_phonetic_mam_change_log": "py/main_phonetic_mam.py",
    "_run_yeivin_itm_survey_meteg_claims": "py/main_yeivin_itm.py",
    "_run_yeivin_itm_render": "py/main_yeivin_itm.py",
    "_run_accgram_test_fixes": "py/main_accgram.py",
    "_run_accgram_xcheck_poetic": "py/main_accgram.py",
    "_run_clc": "py/main_clc.py",
    "_run_diff_ctr_vs_mam": "py/main_diff.py",
    "_run_find_uxlc_accent_changes": "py/main_find_uxlc_accent_changes.py",
    "_run_gen_site": "py/main_authored.py",
    "_run_vendored_letter_small_job": (
        "MAM-simple/py-examples/main_letter_small_job_example.py"
    ),
    "_run_vendored_tmpl_survey_toy": (
        "MAM-parsed/py-examples/main_tmpl_survey_toy_example.py"
    ),
    "_run_taamey_d_doc": "py/main_taamey_d.py",
    "_run_taamey_d_qa": "py/main_taamey_d.py",
    "_run_taamey_d_release_check": "py/main_taamey_d.py",
    "_run_taamey_d_corpus": "py/main_taamey_d.py",
}


def published_tree() -> Path:
    """Tier 1: the tree published from ``main`` on manual dispatch."""
    return paths.repo_root() / "gh-pages"


def product_dirs() -> list[Path]:
    """Tier 2: the declared data products, consumed by git URL as well as by Pages."""
    root = paths.repo_root()
    return [root / name for name in _PRODUCT_DIR_NAMES]


def mam_parsed_current_format_dir() -> Path:
    """The surviving current parsed-data format within the MAM-parsed product."""
    return paths.repo_root() / _MAM_PARSED_CURRENT_FORMAT_DIR


def generator_entry_points() -> list[Path]:
    """Tier 3: every entry point the mega's step table runs, wrappers resolved."""
    root = paths.repo_root()
    return [root / rel for rel in _GENERATOR_ENTRY_POINTS]


def generator_entry_point_rels() -> list[str]:
    """Tier 3 as repo-relative paths, the spelling the lint compares and reports."""
    return list(_GENERATOR_ENTRY_POINTS)


def mega_wrapper_delegates() -> dict[str, str]:
    """For each ``_run_*`` wrapper in ``py/main_0_mega.py``, the entry point it drives."""
    return dict(_MEGA_WRAPPER_DELEGATES)
