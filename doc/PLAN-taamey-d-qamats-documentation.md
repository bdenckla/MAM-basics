# Plan: document Taamey D’s redesigned qamats glyphs

State: executed 2026-12-14

Both generated documentation pages now use the 1.24 webfont. The main page describes the
redesigned vowels and their stylistic sets.

Codex wrote this plan on 2026-12-14. Ben asked to “plan (and maybe implement, if it can be done in
parallel) how the HTML documentation should be changed for this (if needed)” and pointed out that
“the documentation may refer to the inverted qamats as being an inverted qamats qatan shape but now
it is just an inverted ordinary qamats shape.” The implementation and verification below are Codex’s
reconstruction.

## What the 1.23 pages showed

`_upside_down_qq` in `py/taamey_d/doc/tad_distinctive.py` described qamats qatan as “slightly
taller” and said that “the qamats qatan shape is upside-down” with `ss03`. The TTF in
`1.23-MAM-basics-c8bf5ab67dc0/Taamey_D.zip` uses a vertically flipped `qamatsqatan` component
in `qamatsqatan.hafukh`. HarfBuzz selects that glyph in the Genesis 6:15 example when `ss03` is
active. The 1.23 WOFF2 matches the WOFF2 member of that same archive byte for byte.

The descriptions of the active stylistic sets in the Isaiah 66:12 and Genesis 19:34 tables apply to
both designs. The landing page’s description of the documentation’s versioned webfont also applies
to both designs. Those edits can ship with the 1.23 pin.

## Inputs and checkout

- **Documentation baseline.** MAM-basics commit `327fd10a54ddff1d43d9ff07ac034824dd0a7f16`. The
  parallel documentation work began from clean `main` at that commit in
  `C:/Users/BenDe/GitRepos3/MAM-basics`. Use that full clone for source, development and
  integration, and run the commands below from its root. The documentation executor owns integration
  on `main`. Verify the top level, exact `HEAD`, branch and porcelain status before writing. Check
  that the baseline, the documentation edits above and the eventual release snapshot commit are
  ancestors of the selected `HEAD`. Record the exact execution `HEAD`.
- **Design reference.** Ben’s 2026-12-14 target and the illustration
  `C:/Users/BenDe/.codex/visualizations/2026/12/14/01a27675-a4c3-7ed3-8410-edbf154491d5/taamey-d-qamats-pair-0.85-1.40-wplb.svg`
  set the ordinary upright at 0.85 crossbar widths and the qamats qatan upright at 1.40, measured
  from the underside of the 296-font-unit crossbar. Ordinary qamats retains its rounded bulb. Qamats
  qatan has a flat-based triangular bulb. The ordinary-size vertical flip supplies the qamats
  component of `ss03`, `ss04` and `ss05`.
- **Font evidence.** The font session in `C:/Users/BenDe/GitRepos4/MAM-basics` owns the font build
  and its contact sheet. Use the sheet to compare the build with the target. Use the eventual
  immutable release snapshot on `origin/main` as the source of the public documentation font. Record
  the snapshot identity and source commit before editing. Confirm the released glyphs against the
  design, even if a pre-release sheet agrees.
- **Instructions and tools.** Read `AGENTS.md`, `Taamey-D/README.md` under “Generating the pages”
  and “Publication,” `doc/review-trial.md`, and the `hebrew-prose` and `iterative-document-editing`
  skills. Use the checkout’s `.venv/Scripts/python.exe`. For an authorized linked worktree, load
  `linked-worktrees`, verify and record its path and `HEAD`, and use its home clone’s interpreter by
  absolute path for the same commands.

## Revise the live examples with the new pin

Update `py/taamey_d/doc/tad_distinctive.py` and regenerate `gh-pages/taamey-d/Taamey_D.html`.
Preserve the example strings, highlighting, anchor IDs and verse references. The feature
combinations in `gh-pages/taamey-d/Taamey-doc-styles.css` already select the intended alternatives.

1. **“Upside-down qamats qatan,” Genesis 6:15.** Replace the slight-height and hard-to-distinguish
   description in `_upside_down_qq`. After verifying the release outlines, use “Ordinary qamats has a
   rounded bulb. Qamats qatan is taller and has a flat-based triangular bulb. With `ss03`, Taamey D
   draws qamats qatan with the ordinary qamats outline flipped vertically at its usual size.” The
   heading and two reference labels name the encoded vowel. The existing two rows already show
   ordinary qamats beside default or upside-down qamats qatan in the same atom.
2. **“The ḥataf qamats qatan vowel,” Isaiah 66:12.** In `_xataf_qq`, explain that the qamats
   component follows ordinary qamats by default and qamats qatan with `ss01`. State that `ss04`
   gives the vowel component the same vertically flipped ordinary-qamats shape as `ss03`. Verify
   that the right column still pairs the default ḥataf vowel with ordinary qamats and that the
   left column pairs the ḥataf vowel with the selected qamats qatan glyph.
3. **“The qamats qatan vowel with a short meteg,” Genesis 19:34.** Keep the two pointings in
   `_QQ_VARIANT_TABLE`. In `_short_meteg`, explain that `ss02` uses the taller default qamats qatan
   with the short meteg and `ss05` uses the vertically flipped ordinary qamats outline with the
   short meteg. Verify both short-meteg rows in `_METEG_QATAN_TABLE`, including the accompanying
   ḥataf vowel selected by `ss01` or `ss04`.
4. **“The qamats qatan vowel with merkha or munaḥ,” Psalms 35:10 and Ezekiel 44:13.** In
   `py/taamey_d/doc/tad_challenging.py`, `_subsection_qq_with_mer_or_mun`, check the two full live
   examples and the live Taamey D cell in `dis_qq_with_mer_or_mun`. Check the “collision-free” claim
   against the new rendering. Change that claim only if the new font falsifies it. In
   `_stress_helper_dexi`, check the live Psalms 25:3 cell in `dis_stress_helper_dexi` for the new
   qamats qatan. The prose there describes the accent. Spot-check ordinary qamats in “Orphan sheva in
   yerushalayemah,” especially the description of two points that can resemble ḥataf qamats.

The 102 SVGs in `gh-pages/taamey-d/img/comparison/` and their `PROVENANCE.json` record the frozen
Taamey Frank CLM, SBL Hebrew and Ezra SIL renderings. The two comparison rows with qamats qatan are
`dis_qq_with_mer_or_mun-r1` and `dis_stress_helper_dexi-r2`. Those six SVGs remain evidence of the
comparison fonts. The first cell of each row draws Taamey D from the documentation pin. That pin
also refreshes the Taamey D cells in the other 15 comparison rows with ordinary qamats and the other
live examples throughout the page. Preserve all comparison assets, texts, highlights and spacing.
The three main stylistic-set examples are entirely live. The design illustration and contact sheet
are verification inputs for this plan.

## Advance the pin and verify

1. Wait for a separately authorized immutable release snapshot containing the built redesign, with
   its binary and corresponding-source archives available on `origin/main`. Advance `VERSION`,
   `_SNAPSHOT`, `_SOURCE_COMMIT` and the applicable hashes in `py/taamey_d/doc/webfont.py` from that
   snapshot. Use its exact WOFF2 member and license notice. Update the stylesheet’s `@font-face` URL
   and the pin descriptions in `Taamey-D/README.md` under “Publication” and `doc/html-styles.md`
   under “Hebrew font.” Add the new versioned path to `Taamey-D/LICENSE.md` and `DATA-LICENSES.md`,
   including the WOFF2 hash and snapshot in the latter. Preserve the 1.23 assets and their
   provenance so the old versioned URLs still resolve.
2. Format the changed Python, regenerate and run the focused checks. Run these sequentially from the
   verified development checkout. Run `release-check` as a read-only check of the existing release
   snapshots.

   ```powershell
   ./.venv/Scripts/python.exe -m black py/taamey_d/doc/tad_distinctive.py py/taamey_d/doc/webfont.py
   ```

   ```powershell
   ./.venv/Scripts/python.exe py/main_taamey_d.py doc
   ```

   ```powershell
   ./.venv/Scripts/python.exe py/main_taamey_d.py doc-webfont --check
   ```

   ```powershell
   ./.venv/Scripts/python.exe py/main_taamey_d.py release-check
   ```

   ```powershell
   ./.venv/Scripts/python.exe py/main_test.py py/tests/test_taamey_d_doc_webfont.py py/tests/test_shared_html_styles.py
   ```

   ```powershell
   git diff --check
   ```

3. Read both generated HTML diffs. Expect the new pin and the qamats prose in `Taamey_D.html`, and
   only the new pin and source link in `Xolam_xaser_for_alef.html`. Check the version and source
   notices in both pages and verify that the new CSS URL resolves. Use the release’s actual font to
   check the live examples and collisions listed above. The release TTF in the same archive can be
   shaped with HarfBuzz to check the substitutions. For the visual check, use the built contact
   sheet where it covers the exact examples, and render the remaining examples from the new
   documentation pin. Confirm that ordinary qamats, the taller triangular qamats qatan, the three
   inverted combinations, and both short-meteg glyphs agree with the design. Preserve the shared
   `gh-pages/woff2/Taamey_D.woff2` pin at 1.2, the immutable release files, font build outputs and
   comparison assets.
4. Commit the prose, the pin source and CSS, the four generated versioned assets, both generated
   pages, the license inventory and the plan’s new State together. In the full clone fetch `origin`,
   merge `origin/main` if it advanced, repeat affected checks and push `main` normally. This reaches
   the documentation generator and the published Pages product, which deploys on a separate manual
   dispatch. Release publication and Pages dispatch are separate outward-facing actions for Ben to
   authorize.

## Execution on 2026-12-14

Execution in `C:/Users/BenDe/GitRepos3/MAM-basics` started at
`a7b8d413862a67998d9d2c76f7daa4b5b1709f94` after fast-forwarding to the release. The 1.24 release
was built from source commit `e3cbbd96ae9947b9bde0b1210d6e022c20269178`. The new CSS loads the
byte-identical release WOFF2. Its source notice links the matching source archive, provenance and
checksums. [Release provenance](../gh-pages/taamey-d/downloads/snapshots/1.24-MAM-basics-e3cbbd96ae99/provenance.json),
[source notice](../gh-pages/taamey-d/webfont/1.24/SOURCE.txt).

HarfBuzz agreed on the glyphs and positions from the released TTF and the documentation WOFF2 in
all 18 examples and cells checked. The outlines match the design and all 11 outlines in the
build's contact sheet. In Psalms 35:10 and Ezekiel 44:13, qamats qatan clears the neighboring
glyphs in both full examples and the comparison cell. The Psalms 25:3 stress-helper cell and
both Ezekiel 8:3 orphan sheva examples were checked as well.

The published font inventory lint now includes the retained 1.23 webfont. The stylesheet lint
still requires the active documentation pin wherever `Taamey-doc-styles.css` loads a WOFF2.
