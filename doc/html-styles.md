# Shared HTML styles

State: runbook

The published tree shares styles through relative links. Directory depth changes
the link prefix; it does not require a stylesheet copy in every family.

A page's link to another page of the same site is relative too, never the site's
address, `https://bdenckla.github.io/MAM-basics/` (Ben, 2026-11-11).
`py/mb_cmn/site_links.py` computes such a link from the two pages' paths below
`gh-pages/`, and `py/tests/test_site_links_relative.py` fails on a page that links
the site by its address without a stated reason.

## Prose documents

`gh-pages/document.css` is the hand-authored prose base. It supplies the ordinary
English typography and common document helpers. English uses the browser's
default family, and inline code uses the browser's default monospace family.
MAM abbreviations do not use small caps.

Load `document.css` before a family's extension. Extensions retain the family's
Hebrew display, examples, tables and emphasis conventions. Root pages preserve
their browser-default text size; specialized wide pages retain their width.
Phonetic MAM loads the Yeivin ITM extension before its pronunciation controls and
print styles. Book of Job prose pages share `book-of-job/style.css`.

A table that breaks out of the text column, centered by `margin-left: 50%` and
`translateX(-50%)`, takes the two bounds `document.css` defines,
`--breakout-table-max-width` and `--breakout-table-shift`. Without them, a table
wider than the window reaches past the window's left edge, where no scrolling
reaches; with them, the table wraps to the window's width or, if it cannot wrap
that narrow, starts just inside the window's left edge. Ben asked on 2026-11-11
that such tables adapt to a narrow window.

The base lives directly in the published tree and has no deployment copy.
Family extensions have their existing source locations: authored CSS under
`py/`, or hand-authored sheets in `gh-pages/` for root, WLC and UXLC pages.
Generated sheets identify their source in their banner.

## Edition pages

MAM-with-doc, FOI, MAM-OSIS documentation and near-Aleppo editions load
`gh-pages/MAM-with-doc/two_col_style.css`. Its source remains
`py/mb_misc/styles_mam_with_doc.css`. The stylesheet and the independent
near-Aleppo MAM-mode oracle are unchanged by consolidation. Edition pages retain
their specialized layout rather than loading the prose base.

## Arrow links

All generated near-Aleppo pages load
`gh-pages/near-aleppo/link-presentation.css` after their existing styles: its
documentation, its features of interest in `gh-pages/near-aleppo/foi/`, and its
edition. So do MAM-with-doc's features of interest in
`gh-pages/MAM-with-doc/foi/`, index and pages, which `py/foi/foi_finals.py`
writes. The stylesheet's authored source is
`py/near_aleppo/link_presentation.css`; `py/near_aleppo/link_presentation.py`
supplies the generated banner and inserts link attributes without reserializing
page text. Relative stylesheet paths follow each page's directory depth.

The shared rules remove link underlines and add decorative arrows. Same-page
targets earlier in document order get an up arrow; later targets get a down
arrow. Other MAM-basics pages get a right arrow, and destinations outside
MAM-basics get a boxed outward arrow. Hover backgrounds, focus outlines and
visited colors retain visible interaction cues. The rules apply only to links
marked by this link helper.

The top-level `gh-pages/index.html` also loads this stylesheet and uses the same
link helper with the website root as its page directory. Its source remains
`py/author_site/site_index.py`; regenerate it with `py/main_authored.py gen-site`.
Other deploy-root pages retain their existing link presentation.

The review of the Israel Bible, `gh-pages/israel-bible-review/index.html`, loads
the stylesheet too; `py/author_misc/israel_bible_review_index.py` marks its
links itself, as the helper would.

The pages about places where MAM's Introduction and its doc-notes do not agree,
`gh-pages/intro-doc-evidence/`, load the stylesheet and use the helper, through
`py/intro_doc_evidence/build.py`.

The pages of the introduction's English edition, `gh-pages/mam-intro/`, load the
stylesheet and use the helper, through `py/mam_intro/chapter_page.py`. Their footnote
callouts, and the numbers that lead back to them, are the exception that the helper's
`is_unmarked` names: they keep an underline and get no arrow, by Ben's word of
2026-12-22 in `doc/PLAN-english-intro.md`.

When changing these rules, regenerate the near-Aleppo pages with
`py/main_near_aleppo.py --html`, the top-level index with
`py/main_authored.py gen-site`, MAM-with-doc's features of interest with
`py/main_foi_features_of_interest.py`, the review of the Israel Bible with
`py/main_authored.py gen-israel-bible-review`, the pages of `intro-doc-evidence/` with
`py/main_authored.py gen-intro-doc-evidence`, and the introduction's English edition
with `py/main_authored.py gen-mam-intro`. The completed offline
final-punctuation review extract was retired on 2026-10-11.

## Reports and standalone bundles

`gh-pages/report.css` is the hand-authored report base, shared by the Holman
reports and MAM change logs. Family sheets retain specialized displays, controls
and category colors. `py/mb_misc/report_stylesheet.py` supplies asset routing.

Published reports link to the root base. Temporary differential generation uses
the same logical hrefs as publication. Explicit standalone outputs copy the base
into `report-assets/report.css` inside their output directory. The separate
directory keeps the base clear of specialty sheets even when several standalone
reports share an output directory. The font follows the same routing: a published
report's stylesheet loads the site's one copy beside the root base, and an
explicit standalone output copies that pinned file into `woff2/` inside its
output directory.

CSS font and image URLs resolve from the stylesheet's directory, not from the
HTML page. Keep family-specific font URLs in their extensions when sharing a
base across directories.

## Hebrew font

The shared Taamey D font for published text is one file,
`gh-pages/woff2/Taamey_D.woff2`, through a relative URL from its stylesheet:
`../woff2/Taamey_D.woff2` from a family directory such as `gh-pages/wlc/`, and
`../../woff2/Taamey_D.woff2` from one level deeper. Like the root base, the font
lives directly in the published tree, and no code writes it.
`py/py_html/taamey_d_assets.py` pins its SHA-256. The Phonetic MAM and Yeivin ITM
publishers write its `FONT-NOTICE.txt`, `GPL-2.0.txt` and `SOURCE.txt` beside it. The
Phonetic MAM and Yeivin ITM landing pages link that `SOURCE.txt`. Pages under `doc/`
that use the font reach the same file by a relative path into `gh-pages/woff2/`.

The two Taamey D documentation pages are the explicit exception. Their authored
`Taamey-doc-styles.css` loads `webfont/1.24/Taamey_D.woff2` relative to their own
folder, copied from the immutable 1.24 release. Each page exposes the adjacent
`SOURCE.txt`, with notices and corresponding source on the same host. This pin
is maintained by `py/taamey_d/doc/webfont.py`; it leaves the shared copy alone,
which `py/py_html/taamey_d_assets.py` pins separately.

A page outside MAM-basics with no copy of its own, such as a decision page, loads the
published copy, `https://bdenckla.github.io/MAM-basics/woff2/Taamey_D.woff2`, through
an `@font-face` rule with no `local()` source, since an installed Taamey D may be
older than the copy MAM-basics pins: on 2026-11-08 the copy installed for Ben's
Windows account was version 0.921, when the pinned copy was 1.2; the pinned copy
has been 1.24 since 2026-12-20. Software that draws the
text itself, such as an image renderer, takes the font from a MAM-basics checkout's
`Taamey-D/font-m-TaD/Taamey_D.ttf` rather than from an installed copy.

## Caveats on AI-generated content

Where a page carries a caveat that its AI-generated content has not been
reviewed by a human, as `gh-pages/mam-intro/ch4.html`
does in the box that `p.ai-caveat` in `py/mb_misc/styles_authored.css` draws, an
index that links the page does not repeat the caveat beside the link. Ben,
2026-11-11: "There is no need for this qualification at the index.html level;
the existing qualification if and when the reader gets to the document is fine".

## Side-by-side pages of the Introduction to MAM

The pages under `gh-pages/MAM-with-doc/misc/` that set a section of the
Introduction to MAM in Hebrew and English side by side show Hebrew, English or both,
by Ben's Decision 2A of `doc/PLAN-english-intro.md`. `he_en_gen_html_file` in
`py/mb_author/author.py` writes each with the viewport tag and a view control, and
`he_en_table_wct` marks each cell and label row with its side. The views are rules
of the family's `style.css`, whose source is `py/mb_misc/styles_authored.css`. The
control's script has its source beside that one, `py/mb_misc/he_en_view.js`, and
`py/main_authored.py gen-misc` copies both into the pages' folder. A page whose
script does not run, or whose address asks for `?view=both`, shows both sides;
`?view=he` and `?view=en` show one.

The pages of the introduction's English edition, `gh-pages/mam-intro/`, have the same
builder, tables and view control. Each loads `document.css`, then the
`MAM-with-doc/misc/style.css` just described, for the views, then the edition's own
`style.css`, whose source is `py/mam_intro/chapter_page.css`, then the stylesheet of
“Arrow links” above.
`py/main_authored.py gen-mam-intro` writes that sheet and a copy of the script beside
the pages. A row there is one unit of the text, such as a paragraph or a list's item, so
that the two sides stay level. Headings and the text's own tables stand across the page.
The abstract's page, whose source is `py/mam_intro/abstract.py`, is the same, except that a
section is one row where its two sides have different paragraphs or items.
The edition's opening page, `index.html`, whose source is `py/mam_intro/contents_page.py`, has no view
control: it loads only `document.css`, the edition's `style.css` and the arrow links' stylesheet.

## Regeneration and verification

Run the affected generators, then the mega and suite required by `AGENTS.md`.
Changes to the hand-run OSIS generator also require `py/main_mam_osis.py`.
`py/tests/test_shared_html_styles.py` checks local stylesheet and font references,
requires the shared font everywhere except the declared docs stylesheet and its versioned pin,
and requires each shared base to load before its registered family extensions.
Report differential checks also cover complete standalone asset bundles.
