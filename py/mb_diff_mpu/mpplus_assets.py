"""
CSS and JS asset generation for MAM-parsed-plus diff reports.

Exports:
    CATEGORY_INFO       — category key → (display label, color)
    css                 — return the change-log-specific CSS string
    js                  — return the full JS string
    write_shared_assets — write style.css and filter.js into a directory
"""

import os
from pathlib import Path

from mb_misc.report_stylesheet import prepare_report_font, prepare_report_stylesheet

CATEGORY_INFO = {
    "meteg-removal": ("Meteg removal", "#1565c0"),
    "meteg-addition": ("Meteg addition", "#1e88e5"),
    "rafeh": ("Rafeh", "#2e7d32"),
    "varika": ("Varika", "#00695c"),
    "accent-change": ("Accent change", "#ef6c00"),
    "accent-addition": ("Accent addition", "#e65100"),
    "accent-removal": ("Accent removal", "#f57c00"),
    "vowel-change": ("Vowel change", "#6a1b9a"),
    "legarmeih-paseq": (  # translit-ok: published category key
        "Legarmeh / paseq",
        "#ad1457",
    ),
    "maqaf-afor": ("Gray maqaf", "#78909c"),
    "dexi-removal": ("Deḥi removal", "#c62828"),
    "tsinnor-removal": ("Tsinnor removal", "#0097a7"),
    "template-change": ("Template change", "#795548"),
    "misc": ("Miscellaneous", "#37474f"),
    "division-label": ("Division label", "#827717"),
    "section-break": ("Section break", "#3949ab"),
}


def css(font_href):
    """Return change-log-specific CSS layered over the shared report base.

    ``font_href`` is Taamey D's URL from the stylesheet's own directory.
    """
    lines = [
        """/* Generated file - DO NOT EDIT DIRECTLY.
   Edit py/mb_diff_mpu/mpplus_assets.py in MAM-basics and regenerate. */
:root {
  --muted-text: var(--muted);
  --detail-text: light-dark(#555, #b7b0aa);
  --link: var(--accent);
  --table-heading-bg: var(--th-bg);
  --row-hover-bg: var(--hover-bg);
  --active-text: var(--text);
  --button-bg: var(--card-bg);
  --button-hover-bg: var(--hover-bg);
  --old-bg: light-dark(#fdd, #4a2424); --new-bg: light-dark(#dfd, #203d2a);
  --old-mark-bg: light-dark(#f9a0a0, #7a3636); --new-mark-bg: light-dark(#a0d8a0, #326342);
  --note-border: light-dark(#f9a825, #fbc02d); --note-bg: light-dark(#fffde7, #3a3216); --note-label: light-dark(#f57f17, #ffb74d);
  --arrow: light-dark(#888, #aaa); --ruby-text: light-dark(#888, #aaa);
  --ketiv: light-dark(#6a1b9a, #ce93d8); --qere: light-dark(#1565c0, #64b5f6); --gray-maqaf: light-dark(gray, #aaa);"""
    ]
    for cat, (_, color) in CATEGORY_INFO.items():
        lines.append(f"  --cat-{cat}: {color};")
    lines.append("}")
    lines.append(
        """.subtitle { color: var(--muted-text); font-size: .9rem; margin-bottom: 1.5rem; }
table.subtitle {
  border-collapse: collapse; margin-bottom: .5rem; max-width: 420px;
}
table.subtitle th, table.subtitle td {
  text-align: left; padding: .2rem .75rem; border-bottom: 1px solid var(--border);
}
table.subtitle th { background: var(--table-heading-bg); font-weight: 600; }
table.summary {
  border-collapse: collapse; margin-bottom: 1.5rem; width: 100%; max-width: 500px;
}
table.summary th, table.summary td {
  text-align: left; padding: .35rem .75rem; border-bottom: 1px solid var(--border);
}
table.summary th { background: var(--table-heading-bg); font-weight: 600; }
table.summary .cat-swatch {
  display: inline-block; width: 12px; height: 12px;
  border-radius: 2px; margin-right: 6px; vertical-align: middle;
}
table.summary tr[data-cat] { cursor: pointer; }
table.summary tr[data-cat]:hover { background: var(--row-hover-bg); }
table.summary tr.active { background: var(--active-bg); color: var(--active-text); }
table.summary tr.total-row { font-weight: 600; cursor: default; }
.filter-bar { display: flex; flex-wrap: wrap; gap: .4rem; margin-bottom: 1rem; }
.filter-btn {
  font-size: .8rem; padding: .25rem .6rem;
  border: 1px solid var(--border); border-radius: 4px;
  background: var(--button-bg); color: var(--text);
  cursor: pointer; transition: background .15s;
}
.filter-btn:hover { background: var(--button-hover-bg); }
.filter-btn.active {
  background: var(--active-bg); color: var(--active-text); border-color: var(--active-bg);
}
.diff-card { margin-bottom: .4rem; }
.verse-ref { display: flex; align-items: baseline; gap: .4rem; flex-wrap: wrap; }
.ref-text { font-weight: 600; font-size: .9rem; }
.ref-link {
  font-size: .75rem; font-weight: normal;
  color: var(--link); text-decoration: none; margin-left: .3rem;
}
.ref-link:hover { text-decoration: underline; }
.cat-badge {
  font-size: .7rem; padding: .1rem .45rem; border-radius: 3px;
  color: #fff; white-space: nowrap;
}
.heb {
  font-family: "Taamey D WOFF2", "SBL Hebrew", "Ezra SIL", "David", "Times New Roman", serif;
  font-size: 20pt; direction: rtl; unicode-bidi: embed;
  font-feature-settings: 'ss01';
}
.change-display {
  display: flex; align-items: center; gap: .5rem; margin-top: .2rem; flex-wrap: wrap;
}
.old-side, .new-side { padding: .15rem .5rem; border-radius: 4px; }
.old-side { background: var(--old-bg); }
.new-side { background: var(--new-bg); }
.old-side mark.diff-hi { background: var(--old-mark-bg); border-radius: 2px; }
.new-side mark.diff-hi { background: var(--new-mark-bg); border-radius: 2px; }
.arrow { font-size: 1.1rem; color: var(--arrow); }
.change-desc { font-size: .85rem; color: var(--detail-text); }
.credit { font-size: .85rem; color: var(--detail-text); margin: .2rem 0 0; }
.book-header { margin-top: 1.2rem; margin-bottom: .3rem; }
.book-header.hidden { display: none; }
.docnote-note {
  border-left: 3px solid var(--note-border);
  background: var(--note-bg);
  padding: .3rem .6rem;
  margin-top: .3rem;
  border-radius: 4px;
}
.docnote-label {
  font-weight: 600;
  color: var(--note-label);
  font-size: .8rem;
}
.docnote-body {
  direction: rtl;
  unicode-bidi: embed;
  margin-top: .1rem;
  font-size: .85rem;
}
.pointed-heb {
  font-family: "Taamey D WOFF2", "SBL Hebrew", "Ezra SIL", "David", "Times New Roman", serif;
  font-size: 20pt;
  font-feature-settings: 'ss01';
}
.letter-large { font-size: 130%; }
.letter-small { font-size: 75%; }
.letter-hung { vertical-align: super; font-size: 85%; }
.quoted-sigil { font-family: "Courier New", monospace; }
.letter-attention { color: light-dark(#b117b1, #ef79ef); }
@media (max-width: 700px) {
  .change-display { flex-direction: column; align-items: flex-start; }
}
ruby.paseq-ruby {
  ruby-position: over;
}
ruby.paseq-ruby rt {
  font-size: 60%;
  font-weight: normal;
  color: var(--ruby-text);
}
ruby.kq-pair rt {
  font-size: 20pt;
  font-family: "Taamey D WOFF2", "SBL Hebrew", "Ezra SIL", "David", "Times New Roman", serif;
  font-feature-settings: 'ss01';
}
.kq-k { color: var(--ketiv); }
.kq-q { color: var(--qere); }
.gray-maqaf { color: var(--gray-maqaf); }

.change-log-index h1 { margin-bottom: 1rem; }
.change-log-index ul { padding-left: 1.5rem; }
.change-log-index li { margin: .3rem 0; }"""
    )
    for cat in CATEGORY_INFO:
        lines.append(f".cat-{cat} {{ background: var(--cat-{cat}); }}")
    lines.append(
        "@font-face {\n"
        '    font-family: "Taamey D WOFF2";\n'
        f'    src: url("{font_href}");\n'
        "}"
    )
    return "\n".join(lines)


def js():
    """Return the full JS string for diff reports."""
    return """(function() {
  var activeFilters = new Set();
  var cards = document.querySelectorAll('.diff-card');
  var buttons = document.querySelectorAll('.filter-btn');
  var summaryRows = document.querySelectorAll('table.summary tr[data-cat]');
  var bookHeaders = document.querySelectorAll('.book-header');
  var catLabels = {};
  summaryRows.forEach(function(r) {
    var cat = r.getAttribute('data-cat');
    var td = r.querySelectorAll('td')[1];
    if (cat && td) catLabels[cat] = td.textContent;
  });
  function filterSuffix() {
    if (activeFilters.size === 0) return '';
    if (activeFilters.size === 1) {
      var cat = activeFilters.values().next().value;
      var label = catLabels[cat] || cat;
      return ' diffs are of type \u201c' + label + '\u201d';
    }
    return ' diffs are of the selected categories';
  }
  function update() {
    var suffix = filterSuffix();
    cards.forEach(function(card) {
      var cat = card.getAttribute('data-categories');
      card.classList.toggle('hidden',
        activeFilters.size > 0 && !activeFilters.has(cat));
    });
    bookHeaders.forEach(function(hdr) {
      var next = hdr.nextElementSibling;
      var visCount = 0;
      while (next && !next.classList.contains('book-header')) {
        if (next.classList.contains('diff-card') && !next.classList.contains('hidden')) {
          visCount++;
        }
        next = next.nextElementSibling;
      }
      hdr.classList.toggle('hidden', visCount === 0);
      var span = hdr.querySelector('.book-count');
      if (span) {
        var total = parseInt(hdr.getAttribute('data-total'), 10);
        if (activeFilters.size === 0) {
          span.textContent = total + (total === 1 ? ' diff' : ' diffs');
        } else {
          span.textContent = visCount + ' of ' + total + suffix;
        }
      }
    });
  }
  function toggleFilter(cat) {
    if (activeFilters.has(cat)) activeFilters.delete(cat);
    else activeFilters.add(cat);
    buttons.forEach(function(b) {
      b.classList.toggle('active', activeFilters.has(b.getAttribute('data-cat')));
    });
    summaryRows.forEach(function(r) {
      r.classList.toggle('active', activeFilters.has(r.getAttribute('data-cat')));
    });
    update();
  }
  buttons.forEach(function(btn) {
    btn.addEventListener('click', function() {
      var cat = btn.getAttribute('data-cat');
      if (cat) toggleFilter(cat);
    });
  });
  summaryRows.forEach(function(row) {
    row.addEventListener('click', function() {
      var cat = row.getAttribute('data-cat');
      if (cat) toggleFilter(cat);
    });
  });
  var showAll = document.getElementById('show-all-btn');
  if (showAll) {
    showAll.addEventListener('click', function() {
      activeFilters.clear();
      buttons.forEach(function(b) { b.classList.remove('active'); });
      summaryRows.forEach(function(r) { r.classList.remove('active'); });
      update();
    });
  }
})();"""


def write_shared_assets(
    out_dir, *, report_css_href: str | None = "../../report.css"
) -> str:
    """Write local specialty assets and return the shared or packaged base href.

    A report that links the shared base loads the site's one Taamey D font; a
    standalone report, whose ``report_css_href`` is None, gets its own copy.
    """
    base_href = prepare_report_stylesheet(Path(out_dir), shared_href=report_css_href)
    font_href = prepare_report_font(Path(out_dir), report_css_href=report_css_href)
    css_path = os.path.join(out_dir, "style.css")
    js_path = os.path.join(out_dir, "filter.js")
    css_content = css(font_href)
    js_content = js()
    for path, content in ((css_path, css_content), (js_path, js_content)):
        existing = None
        if os.path.isfile(path):
            with open(path, "r", encoding="utf-8") as f:
                existing = f.read()
        if existing != content:
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write(content)
    return base_href
