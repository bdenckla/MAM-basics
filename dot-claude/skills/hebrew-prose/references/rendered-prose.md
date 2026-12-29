# Rendered prose — the extra rules for published pages

These govern text a reader of a gh-pages page actually sees. They are additional to everything
in `terminology.md`, which applies to comments and docstrings as well.

The home of record is `MAM-basics/py/accgram/printed_decalogue_strands.py`'s module docstring,
whose **SCOPE** paragraph divides its bullets:

- **TRIO-ONLY** (about the printed-Decalogue pages' own subject matter): strand names in Hebrew
  letters, "signal word," the maqaf scale as a verdict ladder, the scoped "no difference
  anywhere," the `ROM_*` single-sourcing and italic wrapping, the two Simanim editions and their
  determiner, the attribute exemption.
- **REPO-WIDE**, applied to every accgram page: atom vs chanted word, "cantillation" over
  "accentuation," the real em dash, never opening an English sentence with a Hebrew word.

## Strand names in Hebrew letters

**תחתון / עליון — never transliterated and never translated.** No "taḥton"/"elyon" and no
"upper"/"lower" in the output: the upper/lower glosses invite confusion with above-letter vs
below-letter accents, which is *not* what the names mean, and for a reader who does not know the
terms no gloss beats a misleading one. The full `טעם תחתון` / `טעם עליון` appears ONLY at first
mention; after that drop the טעם — bare עליון reads as "the [טעם] עליון". Render via the `TAHTON`
/ `ELYON` constants or `render_reading_name`. Verbatim quoted source Hebrew keeps whatever it
says.

Romanized "taḥton"/"elyon" survive only as **internal keys** and inside **attributes**.

**Exactly TWO exempt registers: attributes and internal keys.** `img alt` and `abbr title` text
is announced by screen readers and copied into plain-text contexts, where ASCII romanization
survives and a bidirectional Hebrew run does not — so the hover/screen-reader text being
romanized while the prose is Hebrew-lettered is a **deliberate asymmetry, not an inconsistency
to clean up**. Compact *notation* in visible prose is NOT a third register: an axis gloss like
"(two books × תחתון/עליון × m-trad/p-trad)" is visible prose and takes the Hebrew letters,
however schematic it looks. Only the strand words are governed; `m-trad`/`p-trad` stay.

## Romanized accent names are italic and single-sourced

Every romanized accent/mark name renders inside `<span class="romanized">` — the pages do the
wrapping, aliasing the `ROM_*` strings through `py_html.my_html_span_romanized.rmn` ONCE at
module level. Because the aliases are HTML nodes, not strings, they cannot go into an f-string:
splice them into a contents tuple. Book and apparatus terms (Tiqqun, ḥumash, Keter, qere/ketiv,
pisqa) are NOT accent names and stay unwrapped; nor is the `pashta_phrase` code identifier, which
is a checker error name.

## Typography and sentence shape

- **Real Unicode em dash** `—` (U+2014) in rendered prose. ASCII `--` is fine in code, comments
  and docstrings.
- **Never open an English sentence with a Hebrew word.** "תרצח is that same alternation…" became
  "With תרצח, we have that same alternation…" — give the sentence an English runway and let the
  Hebrew arrive inside it. A sentence-initial RTL run makes the reader resolve the direction
  switch before there is any English context to switch back to; at a paragraph start there is not
  even a preceding word to anchor it. Scoped to *English* prose: a quoted Biblical verse, a
  Hebrew-language note, and the Hebrew cells of a table are untouched. As of 2026-07-25 the trio
  and its siblings had no other violation, so any new one is newly introduced.
  **The cost is mechanical as well as a matter of the reader's comfort, and the rule reaches past
  rendered pages to prose written for Ben** — a bullet or paragraph *beginning* on a Hebrew word
  takes RTL as its base direction and is laid out entirely RTL, English and punctuation and list
  marker with it. Ben, 2026-08-25, of chat bullets that opened that way: *"Your output is hard to
  read because of BiDi issues."* The fixes are in `SKILL.md`, item 8 of its checklist, “Show the
  Hebrew in Unicode”; this bullet stays the home of the rendered-page half.
- **Never open a sentence with an abbreviation that cannot be capitalized.** Ben, 2026-08-03, of
  "p. 298's *qadma* fits no configuration either book allows": *"weird to start a sentence with an
  abbreviation like 'p.' since it can't really be capitalized."* Recast so the abbreviation moves
  inside — "The *qadma* on p. 298 fits no configuration either book allows" — which usually reads
  better anyway. Same session fixed "p. 246's extra *munaḥ* is…" to "The extra *munaḥ* on p. 246
  is…".
- **Cut the sentence that only insists.** Ben, 2026-08-03, of "The transcription is not in doubt:
  the mark was flagged by the diff and re-read off a zoom of the page": *"yank it: it reduces to
  'I really mean it'."* Evidence for a transcribed mark belongs in the transcription's `.txt`
  header, where a primary observation is recorded; on the page it reads as the author bracing
  against a doubt the reader had not formed. This is the sibling of "bounded doubts get no mention
  at all" below — that bans naming the doubt, this bans pre-emptively answering it.
- **Keep inspection audit trails in maintained research notes.** Who inspected which image, when,
  and the reasoning path belong in the maintained research record. A rendered page ordinarily
  states the resulting source classification. Promote the inspector, date, or method to rendered
  prose only when that attribution or method is itself needed for the reader's argument or
  evaluation.

When adjacent Hebrew spans' order matters, separate them with strong Latin text or appropriate
HTML isolation. Neutral punctuation alone can join the RTL run. Use isolation for an observed
ordering problem. Which font a Hebrew run takes is the next section's subject.

Put an English word, not only punctuation, between two pieces of Hebrew of different sorts in an
English sentence. The sorts are a siglum or a list of sigla, pointed Hebrew, and an unpointed
word such as מקף. Write “ל has …” rather than “ל = …”, and “(with a מקף)” rather than “(מקף)”.
The pieces then stand in the order of the English sentence, and nearly always in plain text too.
Ben, 2026-12-28, of such pieces “separated by only punctuation from each other”: “what if we
tried to avoid such situations by, for example, always using "has" or "have" or "has the same
as" instead of equals.”

Isolate as one piece what is one item. A Hebrew word, a quotation of several words, a siglum
with its brackets, or a ketiv with its qere goes in a single right-to-left isolate, even where a
hover, a bracket, a plus sign or unpointed words divide it. Pieces isolated one by one stand
from left to right in an English line, so the item's beginning would land at its left end. The
items of a list, such as its sigla, keep their English order.

## Unpointed Hebrew keeps the surrounding font

`lang="hbo"` is for pointed Hebrew. Its stylesheet rule sets Taamey D at 140% so that points
and accents are legible; a run with neither has nothing for that font and size to show, and in
an English sentence they only make it shout. So Hebrew with no point or accent keeps the font of
the text around it, whatever the browser shows Hebrew in by default: a term or name in prose, a
template name, a strand name, a table's label, a heading's bare letters. Isolate it for
direction with a `<bdi>` that has no `lang`, or leave it bare where nothing needs isolating.
Bare letters with a maqaf or sof pasuq count as unpointed.

The one exception is a form lifted whole from a text and shown with the forms it is compared
with: it keeps their font, pointed or not. Ben, 2026-10-26, of the MAM-for-Sefaria
examples: "keep those in one font (namely the font for pointed hebreW)".

Ben has asked for the rule at least three times, each time of a different page:

- 2026-07-28, of a strand name on an accgram page: "just let it stay in whatever the default
  font is for surrounding Latin-alphabet (English-language) text";
- 2026-10-26, of the MAM-for-Sefaria pages, that "unpointed Hebrew words" not be put "in
  pointed-Hebrew styling";
- 2026-11-08, of the Hebrew Reader review: "don't break into styling intended for pointed
  Hebrew. Just let whatever the browser's default way of showing hebrew kick in."

Before the third time, the rule lived only inside single page families: `wrap_hebrew_runs` in
`py/accgram/almost_errors_html_shared.py`, `unpointed` in `py/author_misc/mam4sef_common.py`,
`py/near_aleppo/doc_style.py` and `py/clc/clc_render.py`. The shared helpers that a new page
reaches for applied it to nothing, and each new page repeated the error. Since 2026-11-08 they
enforce it in MAM-basics: `author.unpointed` is the `<bdi>` without `lang`, `author.hbo` raises
on unpointed Hebrew unless `lifted=True` marks the exception above, and `author.std_table` puts
only pointed cells in `lang="hbo"`. rocc_3's comparison tables use `lifted=True` for wholly
unpointed forms set beside pointed versions of the same words. A page that writes its own
`lang="hbo"` markup still has to apply the rule itself.

Pointed Hebrew's font is the other half of this rule: wherever an agent chooses it, in any
repository, it is Taamey D. The common `~/.codex/AGENTS.md` body says so in its section "Taamey
D is the default font for pointed Hebrew", with Ben's words of 2026-11-08 and how a page outside
MAM-basics loads the font.

## An email draft's Hebrew stays bare

An email draft's page, which Ben copies into the new Outlook, wraps no Hebrew in `<bdi>`.
The new Outlook's editor, roosterjs, keeps a pasted `<bdi>` but puts its content in a
`<div>`, so that every Hebrew word lands on a line of its own. Ben, 2026-12-09: "the way
you compose draft emails seems to always result in line breaks at hebrew when I paste it
into the outlook email composer … I have to go back through and remove all the line
breaks." The same day, session 180 pasted session 172's third column 78 draft into the
roosterjs demo editor: each of its 16 `<bdi>` elements came back holding a `<div>`, and
the draft with only its `<bdi>` tags removed pasted with no break. So the draft leaves
Hebrew bare, as the section above allows where nothing needs isolating, and keeps an
English word between any two Hebrew runs that must not join.

## No line under pointed Hebrew

Never underline pointed Hebrew or draw any other line under it: no `text-decoration` underline,
dotted or solid, and no bottom border on a pointed run, on hover or otherwise. The line runs
through the vowel points and the accents below the letters. Mark such a form some other way,
in Latin text beside it: a row label, a note or a column. A link on pointed Hebrew takes
`text-decoration: none`, as the links that MAM-basics' link-presentation stylesheet marks
already do. Ben, 2026-11-14, of a dotted underline under a CLC form on a local stack page:
“You can't use underlining with pointed hebrew, come on. it makes it unreadable.”

## No bold on pointed Hebrew

Never draw pointed Hebrew in bold unless its font has a bold face of its own. Taamey D has none, so
a browser asked for bold Taamey D fakes one by thickening every glyph, points and accents included,
and the thickened marks crowd one another and the letters. Bold reaches a pointed run without anyone
asking for it: from a heading, a `th`, `<strong>` or `<b>`, or a stylesheet rule that gives a cell,
a caption or a class a heavier weight. So the rule that sets pointed Hebrew's font also sets
`font-weight: normal`, which no inherited weight overrides, and `font-synthesis: none`, which keeps
the browser from faking bold wherever a weight still gets through. Where bold would have marked
something, such as a lemma or the letter at issue, mark it by color or by a Latin label beside it,
never by weight. Software that draws the text itself, such as an image renderer, draws pointed
Hebrew in the font's regular face and does not embolden it.

Ben, 2026-12-18, of four examples of the letter bet that a review page drew bold, since a table
rule gave its legend's cells a weight of 600: “NEVER show pointed Hebrew in bold unless
the font explicitly supports a bold variant, which Taamey D does not. Synthetic bold typically has
bad results.” Until then the rule lived only in two stylesheets, each for its own pages:
`py/mb_misc/styles_authored.css` gives pointed Hebrew in a heading normal weight, after an
instruction of Ben's of 2026-08-31 that its comment paraphrases, and `gh-pages/wlc/style.css` colors
a lemma from the Simanim Tiqqun's page 246 instead of making it bold.

## Compared forms are stacked

When a page invites its reader to compare two or more pointed forms, such as a transcription's
form and MAM's, a lemma and its body-text form, or a form before and after a correction, set
them one above the other, each beside a Latin label naming its source, so that their letters and
marks line up for the eye. Do not set them side by side in one line or row, and do not leave the
second inside a sentence such as “MAM has” followed by the form. An image of a printed or
written form and its Unicode text are stacked the same way, the image directly above the text,
both centred on one vertical line, the image cut to the form, and the image scaled or the text
sized so that the letters of each stand as high as the other's, so that the eye goes straight
down from one to the other. Until 2026-11-27 the rule lived only in single page families' own
specifications, such as `doc/intro-doc-audit/METHODS.md`, after Ben's guidance of 2026-10-14,
and `morphhb-on-mam/in/page-spec.md`, so a new page family could miss it. Ben, 2026-11-27, of a
review page: “are the two pointed hebrew strings not stacked, as I have been asking for,
consistently, for months, coming up on a year, in cases like this in which comparison is
"invited"?” And of its images: “why ask my eye to fly back and forth with the image way over to
the right and the unicode hebrew way over to the left.” Ben, 2026-12-20, of a figure that set its
Unicode text at body size at the far right below a scan crop: “… is presented weirdly small, is
presented weirdly far over to the right (which is far away from the edition scan crop image)....
no visual thought was put into this.” The `text-with-images` skill gives the general rule: show
what a reader would otherwise have to picture from words.

A form that repeats an earlier form of the stack exactly, code point for code point once both are
in MAM-normal mark order, is not shown again: its cell names the first row that has it, as
“[same as Claude]”, so that the reader need not compare identical strings to find the one that
differs. MAM-private's BHL publication pages already do this, as “[same as BHLB]”. Ben,
2026-12-20, of a results page whose tables stacked Claude's, Codex's and MAM's Hebrew and the
transcription's: “don't make it a gamefor the reader to see what is the same, when a string
appears again, name it after the first occurence”, and “we've done this in many projects”.

## Cite the two books as ITM and CoS, with the full title on hover

Ben, 2026-07-28: *"'Breuer, Chapter 9' doesn't say what breuer book … use CoS and ITM
respectively, and make these hover-reveal the full title."* So `<abbr title="Introduction to the
Tiberian Masorah">ITM</abbr>` and `<abbr title="The Cantillation of Scripture">CoS</abbr>`, never
the full title spelled out in the visible prose. Both are single-sourced in
`MAM-basics/py/accgram/almost_errors_html_shared.py` as `itm()` / `cos()` — call those rather than
building an `abbr` locally, and note `COS_TITLE` keeps Breuer's leading "The".

**A CoS page number is from Wengrov's English translation.** Ben's decision, 2026-09-21: in an
isolated citation, put the cross-edition chapter, section and footnote numbers first, spell out
“footnote,” and put the page number last in parentheses: “Breuer, CoS, ch. 8 §46, footnote 54
(p. 355 in the Wengrov English translation).” In a document with many CoS page citations, one
sentence saying that all CoS page numbers use that translation is enough. Apply the
qualification to the page number only.

Recorded here on 2026-08-03 because it had been living **only** in a code comment on
`maqaf_nonfinal_accents_page`, which is not somewhere a session writing a new page will look: a
new paragraph on `printed-decalogue-simanim.html` duly spelled both titles out in full and had to
be corrected.

## Quoting a source that romanizes differently: bracket OUR names in

A quotation keeps its own words, but a translator's romanizations inside one are noise to a reader
who has just read the page's. Substitute in square brackets, and say once that that is what the
brackets are. Ben, 2026-08-03, of Breuer's "a *methiga* will appear in the word of the small
*zakef*": *"use our standard romanizations in square brackets rather than introducing these
jarring, though literal, parts of the quote."*

The rendered result: “a [metigah] will appear in the word of the [zaqef qatan]”, followed by "the
bracketed names being this page's, in place of the translator's."

Two details settled at the same time. **Let the bracket swallow the whole phrase** rather than
leaving a fragment of the original stranded outside it — "the small [zaqef]" was rejected for
"the [zaqef qatan]". And **expand to `zaqef qatan` here** even though `ROM_ZAQEF_QATAN` romanizes
as a bare "zaqef" by default: the section being quoted is about which of the two zaqef accents a word
takes, so the *qatan* is the point rather than a redundancy. The literal wording still belongs in
the docstrings, comments and issue bodies that cite the same passage — a citation should reproduce
what the book says.

## A table cell holding Hebrew is declared `dir="rtl"`

**Unless the whole table is already `dir="rtl"`, every cell whose content is Hebrew gets
`dir="rtl"` on the cell itself.** Right-justification is then a consequence of having said what
the cell holds, rather than a separate thing to remember — which is why the declaration and not
`text-align` is the fix. Ben, 2026-07-29, on being handed one column right-justified and the rest
of the page's tables not: *"this problem afflicts the other tables in the document as well, and
indeed is something I find myself telling you about frequently … this should just be sort of
obvious."* So it is not a per-table decision and not something to wait to be asked for: when you
add or touch a table with a Hebrew column, declare all of them.

- **Put it on the `td`, not on an inner `span`.** The `lang="hbo"` span is about the language of a
  run; the direction is a property of the cell's block.
- **Do the whole column, blank cells included.** A `Total` row's empty example cell is declared
  like the rest — the declaration describes the column, and an exception for the blank one is a
  second rule to keep in step.
- **Leave the English heading alone.** `Chanted word` / `Example` over the column is English, and
  an `rtl` declaration would misdescribe it. If Ben wants the heading moved over its column, that
  is a separate ask.
- **No stylesheet rule, and no class.** A class plus a CSS rule puts the behavior in a second file
  to look in, for something one attribute states outright. In accgram the attribute dict is
  `maqaf_nonfinal_accents_page._HEBREW_CELL`, spliced through each table's single
  `*_CELL_ATTRS` tuple so a table's body rows and its `Total` row cannot come to disagree.
- Also **abbreviate a long accent name in a cell** (`TG` with `abbr title="telisha gedolah"`,
  the title taken from the `ROM_*` constant and never retyped): a fifteen-character name sets the
  column's width and pushes the rest of the row apart. Same trade the `Acc1`/`Acc2`/`C`/`S`
  headings already make. Rendered *prose* still gets the name in full.

## A pointed-Hebrew table keeps its Hebrew/BCV pair together

Ben's decision, 2026-09-20: for a table whose core is a pointed-Hebrew form and its
book-chapter-verse reference, arrange the visible columns from left to right as:

`[additional pointed-Hebrew columns] | pointed Hebrew | BCV | [additional Latin-alphabet columns]`

The bracketed column groups are optional; omit them when the table does not need them. Additional
pointed-Hebrew columns extend to the left, and additional Latin-alphabet columns extend to the
right. This keeps the core pointed Hebrew immediately to the left of its BCV.

Ben's decision, 2026-10-14: when comparing words, place the words one above the
other. This applies to typographic comparisons and other comparisons of words.
In a table, use one cell with line breaks between the words; keep any BCV beside
that cell.

- Let the table and its columns take their natural content widths. Do not stretch the table to
  fill the available width, and do not divide the available width equally between columns.
- Render pointed Hebrew large enough for its pointing to be read comfortably, with adequate line
  height and `dir="rtl"` on each Hebrew cell as required above.
- Keep each BCV on one line, vertically center the BCV cells against the taller pointed Hebrew,
  and give the BCV column modest left padding. The padding should separate the two values without
  visually breaking the Hebrew/BCV pair.

## A big table comes first; the material before it starts collapsed

In a page or document that puts introductory material before a big table, put all of that
material, its prose and any summary or count table alike, in one collapsible element that
starts closed, so that the big table starts as high on the page as it can. In HTML, and in
Markdown that GitHub renders, that is a `<details>` element without `open`, whose `<summary>`
names what it holds. Only the title and the big table's own controls, such as its search,
filters and buttons, stay above the table. This holds for every such page or document, of any
subject, whether a generator writes it or an agent writes it by hand.

Ben, 2026-12-18, of the Sheva-dagesh sidecar's comparison with three printed editions,
MAM-basics' `sheva-dagesh-editions/index.html`: “For this document and indeed all future
documents with some introductory material followed by a big table, make all that introductory
material collapsible and collapsed by default. I.e. by default, take me to the table as early
("high") in the document as possible.”

## Collapsible sections show that they open

Every collapsible section in an authored page or document shows whether it is open or closed. In
HTML that is the `<summary>`'s own disclosure triangle, which points right while its section is
closed and down while it is open. Leave the summary's `display` at its default, `list-item`, and
give it no `list-style: none`, `::marker` or `::-webkit-details-marker` rule that hides the
triangle; for a taller click target, use padding, not `display: flex`. A style that cannot keep
the triangle draws its own, which turns as the section opens. Any other control that opens or
closes something shows a cue of its own too, unless Ben asks for none, as he did for the Cairo
trial's lemma notes on 2026-12-01. Before handing a page over, look at each kind of collapsible
section on it, closed and open.

Ben, 2026-12-18, of a collapsed introduction that showed no triangle: “usually there would be a
cue like a little triangle that shows the collapsed/expanded state, right? Come on, this is
standard stuff, and we've been down this road many times before, even if it weren't standard.”

## No jargon, no previews

The audience is Hebrew-Bible readers, not people who know what the checker does.

- **Expand the jargon.** "Parses clean" → "is grammatical"; "genuinely different parses" →
  "genuinely different accent-grammar trees." Ben's test is *"I'm not sure whether the reader
  will understand what a 'parse' is,"* prefixed with **"as is often the case"** — a standing
  rule, not a one-off. Keep the parsing verb only where the sentence is about the act ("does it
  parse?"), not about the status of a strand.
- **No previews.** A hub sentence that trails off into what a satellite page does gets **cut**,
  not softened with an "as we shall see" cue. Same for forward-referencing a later section of the
  same page. The fact can live in a `#` comment or a docstring explaining *why* the satellite
  says what it says — it just must not be rendered. Cutting a preview usually shortens an
  already-long sentence, which is itself the point.

Grep the rendered strings (not the comments) for `parse`/`clean` as a status and for named
satellite pages.

## Bounded doubts get no mention at all

When a finding rests on a transcribed mark Ben has flagged as uncertain, and the uncertainty is
**bounded** (it discriminates nothing the page claims) and no surprising result hinges on it, the
rendered document says **nothing about it** — not a hedge, not a footnote, not a small line. Its
only reader-facing home is the GitHub issue. The page assumes that the mark is as transcribed and
states its verdict flat. Ben rejected even an optional footnote-style line offered "for the honesty
on the page": he is confident enough to treat such marks as correctly transcribed for the
documents' purposes, and a page that names doubts at that grain invites a reader to weigh them
against findings they cannot affect.

Do not offer "mention it in a small line?" as a middle option — the choice is issue-only vs page.
This governs **rendered documents only**: transcription `.txt` headers, JSON `uncertain_readings`
fields and test pins still record the doubt. An uncertainty that COULD move a verdict is a
different case and is not covered here.

## Scope a verdict's "anywhere" (trio)

Never write a bare "no difference anywhere"; write **"no difference anywhere the comparison
reaches."** What backs these cells is a hand transcription of the printed **accents**, so
"anywhere" can only mean that, and the unscoped phrasing invites a reader to take it for the
whole page — it was already false once. Two things fall outside: the **maqaf**, which the `.txt`
line records but the token stream drops (issue #75), and the **pointing** — the two תחתון strands
part at תרצח in a vowel and nothing else, which the diff cannot see. Where a vowel or a maqaf HAS
been checked off the page, say so in the cell and put the evidence in the transcription's `.txt`
comment block: that is a primary observation, and no test will defend it.

## Methodology stays out of rendered prose

How the harness works belongs in the docstring, not on the page (wlc-utils#79 tracks the sweep;
wlc-utils#77 bare "the strand" and wlc-utils#78 the two senses of "strand" are its siblings).

Keep a page focused on its declared question. Narrowing the presentation does not authorize
dropping data. Preserve useful omitted analysis in an existing suitable reference or an
authorized issue.

## Handing a page to Ben

Lead with the thing he acts on — the full clickable `file://` URL and exactly what to do with it.
Analysis, crop measurements and caveats go below, or get cut. **The bar for including anything
beyond link + instruction is a trap he could actually fall into.** Ben: "this is huge overload, I
just can't read all this. Lots of caveats I'm just going to take as 'transcribe carefully.'"
Collapsing the wall into a `<details>` block is not enough.

**Hand him the link; open nothing.** A markdown link whose href is an absolute `file:///` URL
to the page in the checkout that generated it, forward slashes; from a clone in
`$HOME/GitRepos` it reads:

```
[maqaf-nonfinal-accents.html](file:///C:/Users/BenDe/GitRepos/MAM-basics/gh-pages/wlc/accgram/maqaf-nonfinal-accents.html)
```

A repo-relative link is the wrong thing — it opens the *source* in the editor. And do **not**
launch it. Ben, 2026-07-28: *"in sessions like this, I usually already have the document open, so
particularly after the first turn, this results in multiple copies up in my browser."* No
`Start-Process`, and never the Claude Browser pane — Ben, 2026-07-26, the pane is **"too
unreliable, and has yet to show any advantage over an external browser, for my needs."** Do not
burn a turn diagnosing the pane, do not reach for it as a fallback, and do not treat
the retired full user-level Claude body's `file://`-URLs-work-in-the-pane material as a reason to try. No dev
server and no `.claude/launch.json` is ever needed for a local file.

A link gives no screenshot back, so verify content with the **Read** tool on the file — better
evidence than eyeballing anyway, and now the only evidence you have. Canonical statement: the
common `~/.codex/AGENTS.md` body, section "Show local artifacts with file links", imported by
Claude Code through `~/.claude/CLAUDE.md`. The transcription
workflow's own statement is `MAM-basics/doc/edition-transcription-workflow.md` §2.
