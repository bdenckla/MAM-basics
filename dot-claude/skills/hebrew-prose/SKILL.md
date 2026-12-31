---
name: hebrew-prose
description: Ben's house rules for writing, editing, or reviewing any prose about Hebrew accentuation or cantillation, including rendered pages, docstrings, comments, commit messages, issue text, and chat. Use whenever text discusses accents, cantillation, maqaf, meteg, paseq or legarmeh, strands, the Decalogues' two cantillations, or the prose and poetic systems. Also use for terminology for unpointed Biblical Hebrew, for any prose that defines or explains ketiv or qere, for manuscript-versus-transcription prose beyond accentuation, for any prose that names a manuscript page or folio, such as "page F159A", for any transcription of a Masoretic note, whose dots are COMBINING DOT ABOVE, and for any prose that names the parts of a MAM documentation note, which are doc-parts or clauses, never lines, and for any English rendering of a MAM documentation note, whose דפוסים is "the printed tradition". Also use for the layout of any page or document, on any subject, that puts introductory material before a big table.
---

# Hebrew accentuation prose

This skill is canonical. A repository may add a narrowly scoped exception; when it does, read
the repository-specific reference before writing. Load only the references needed for the task.

## Checklist that applies to every accentuation task

1. **Name the unit.** An **atom** is what stands between spaces or maqaf marks. A **chanted
   word** is one atom or a whole maqaf compound, the unit on which cantillation operates. Do
   not leave a loose "word" for the reader to resolve, and name a compound whole rather than
   naming a bare half.
2. **Use one scale of separating force.** Disjunctives, conjunctives, then maqaf. Maqaf has the
   weakest *separating* force and binds most tightly. Count a maqaf difference once and state it
   as an exchange with both markings named. Do not create a separate "word division" ledger.
3. **Distinguish grammar from code points.** The paseq code point (U+05C0) can be narrow-sense
   **paseq** or **legarmeh**. U+05BD is **silluq** only on the stressed syllable of the verse's
   final word before sof pasuq; elsewhere it is **meteg**. A maqaf-joined atom is not verse-final.
   A glyph is a shape that a font or a page draws; text and a text layer hold code points, and a
   regular expression matches them. A word that locates a mark, such as after, before, follows or
   between, says which of the mark's two places it means: its code point's place in the code-point
   string, as in "a Masorah circle encoded after a maqaf", or where the mark renders, as in
   "Taamey D draws the circle above the maqaf" (`references/terminology.md`, “Encoded place and
   rendered place”). Where neither place is the point, use a word with neither, as in "a varika
   with the shewa". A letter or a maqaf, which renders in the order it is encoded, takes "after"
   or "next" with no qualifier.
4. **Write prose and poetic verses, never prose and poetic books.** Psalms, Job, and Proverbs
   contain both systems. Identify the system of the verse being discussed.
5. **Describe structure, not transformation.** An accent does not turn into another accent,
   acquire a mark, replace a neighboring accent, or govern deliberately. State what the text,
   atom, chanted word, syllable, or tradition **has**. Preserve real historical change only when
   the source and evidence establish it.
6. **Name the source relation precisely.** An edition, manuscript, codex, and strand are not
   interchangeable. Do not call any of them a "witness" unless the task is expressly about
   textual criticism. A grammatical claim takes MAM as its corpus unless another corpus is
   explicitly named; WLC is a comparison text, not a substitute corpus.
   MAM's data and an edition of MAM are not interchangeable either. MAM's data, the wikitext of
   MAM's pages on Hebrew Wikisource, records every word that a template holds as a parameter,
   such as the pointed ketiv, the unpointed ketiv and the pointed qere of a trivial ketiv/qere;
   each edition shows some of them, and editions differ in which and how. So MAM's data has or
   records, and a named edition shows, as in "Hebrew Wikisource's rendering of MAM's pages
   shows"; never write "MAM shows". Where the meaning is perfectly clear, plain "MAM" serves and
   burdens the prose less, as in "takes MAM as its corpus" above. A dataset, such as MAM-simple
   or Phonetic MAM, has or holds and does nothing: give each act to the command or module that
   does it. Name a dataset made for one program for that program, in its name and in its path.
   See “MAM's data, editions of MAM, and the datasets made from them” in
   `references/terminology.md`.
7. **Use the established names.** Write "the Simanim Tiqqun", not bare "Simanim". On the
   printed-Decalogue pages, keep the strand names תחתון and עליון in Hebrew letters in
   reader-facing prose; `references/rendered-prose.md` gives that rule's scope and its exempt
   registers. Elsewhere, keep the strand names a page or data product already uses, such as
   MAM-simple's `cant-alef` and `cant-bet` strands. Distinguish narrow-sense meteg from
   secondary stress, and do not infer vowels from secondary-stress placement. Treat
   stress-helper templates as choices among strands, not as a license to traverse all
   branches. Reserve `MUDGASH` and `mudgash` for literal Unicode code-point names.
   Rephrase English possessives when ’s would attach to a Hebrew word in Hebrew letters or
   romanization. See “Possessives of Hebrew words” in `references/terminology.md`.
   Never confuse a **shuruq**, a vav plus its shuruq dot, with the **shuruq dot** alone,
   which is not any kind of vowel; keep a **ḥolam male** and its **ḥolam male dot** apart in
   the same way.
8. **Show the Hebrew in Unicode.** Do not replace a Hebrew word with a transliteration or an
   English gloss. In chat, where pointed Hebrew is barely legible, a report whose findings turn
   on Hebrew words also shows those words large enough to read their points and accents.
   Legibility is the goal, not any particular way of achieving it: a local HTML page in Taamey D,
   an artifact, and an image such as a PNG or SVG are examples. In mixed-direction prose, the
   first strong character of a line must be Latin; give Hebrew an English runway or its own RTL
   table cell. A section sign and a backtick are neutral; an ASCII digit has a weak directional
   type. None is a strong character.
9. **Give the pointed-Hebrew font only to pointed Hebrew.** On a rendered page, `lang="hbo"`
   sets Taamey D at 140% so that points and accents are legible. Hebrew with no point or
   accent, such as a vowel's or accent's name in an English sentence, a template name, a strand
   name or a table's label, keeps the surrounding font: isolate it for direction with a `<bdi>`
   that has no `lang`, except on an email draft's page, where it stays bare
   (`references/rendered-prose.md`, "An email draft's Hebrew stays bare"). In MAM-basics that is
   `author.unpointed`; `author.hbo` raises on unpointed Hebrew, and `author.std_table` puts only
   pointed cells in `lang="hbo"`. Ben has asked for this on 2026-07-28, 2026-10-26 and 2026-11-08;
   `references/rendered-prose.md`, "Unpointed Hebrew keeps the surrounding font", gives his words
   and the one exception.
10. **Never the noun "reading".** Name the concrete thing instead: a word, an atom, a chanted
    word, a strand, a page, the qere. Above all, never call a pointing or a spelling a "reading",
    especially at a ketiv/qere: the qere is often called "what is read", as against the ketiv,
    "what is written", so "the ketiv reading" contradicts itself. The rule holds in every
    register, chat included. The verb stays, and so does the noun for a public reading, as in
    "the weekly Torah reading"; a quotation and the identifiers listed in
    `references/terminology.md`, “Never the noun "reading"”, which also gives Ben's words, keep
    it too. Prefer "word" or "atom" to "form" as well, except in a phrase such as "the ketiv form
    of this word".
11. **Use "unpointed ketiv" or "letter-only ketiv".** Never call unpointed Biblical Hebrew
    "consonantal". Hebrew letters can represent vowel sounds even without points. Use
    "consonantal" for a consonant sound or function. See `references/terminology.md`,
    “Unpointed Hebrew”, for quotation practice.
12. **Define ketiv and qere in Ben's words.** Where a text defines or explains either word, use
    his definitions, in `references/terminology.md`, “Ketiv and qere”. "What is written" and
    "what is read" are names for the two, not definitions. Points shown against a ketiv's
    letters belong to the qere: never say that they are the ketiv's. A word that has only a qere
    is "read aloud but not officially written", and a word that has only a ketiv is "officially
    written but not read aloud".

## Load only the references the task needs

- **General writing rules, corpus choice, and the checklist's reasoning:** read
  `references/core-rules.md`.
- **A precise term, transliteration, name, or exemption:** read `references/terminology.md`.
- **A manuscript page or folio locator, such as "page F159A":** read `references/terminology.md`,
  “A manuscript page is named as a page, never as "folio 57a"”.
- **A transcription of a Masoretic note:** the dot above its letters is Unicode COMBINING DOT
  ABOVE, never Unicode UPPER DOT; read `references/terminology.md`, “The dot of a Masoretic note is
  Unicode COMBINING DOT ABOVE”.
- **An English translation of a Masoretic note that has ל̇ with חס̇ or מל̇:** a vav between them makes
  two statements of one; read `references/terminology.md`, “A Masoretic note's ל̇ חס̇ says one thing,
  and its ל̇ וחס̇ says two”.
- **A claim about which word a Masoretic note is about, or whether a codex's Masorah contradicts one of
  its spellings:** read `references/sources-and-corpora.md`, “Which word a Masoretic note is about”.
- **The parts of a MAM documentation note that the `ש` template separates:** call them doc-parts
  or clauses, never lines, and paragraphs only where their `<p>` formatting is the subject; read
  `references/terminology.md`, “A doc-note's parts are doc-parts or clauses, never lines”.
- **An English rendering of a MAM documentation note:** its דפוסים is "the printed tradition", and
  its המקליד and הקלדה are "WLC" or "UXLC"; read `references/terminology.md`, “MAM's דפוסים is "the
  printed tradition"” and “MAM's המקליד and הקלדה are "WLC" or "UXLC"”.
- **Rendered HTML, tables, captions, headings, tooltips, or alt text:** read
  `references/rendered-prose.md`. Every table cell holding Hebrew is `dir="rtl"` unless the
  whole table already is. Pointed forms that a page invites its reader to compare are stacked,
  one above the other, each beside its label; a form that repeats an earlier one is named, as
  “[same as Claude]”, not shown again; and an image of a form stands directly above its Unicode
  text. Pointed Hebrew is never drawn bold unless its font has a bold face,
  which Taamey D lacks. A page or document that puts introductory material before a big table,
  on any subject, puts all of that material in one collapsible element that starts closed, so
  that the table starts as high as it can. Every collapsible section shows whether it is open or
  closed, as a `<summary>`'s own triangle does; read “Collapsible sections show that they open”.
- **MAM-basics prose:** also read `references/mam-basics.md`. In particular, the pages in
  `gh-pages/post-stress-meteg/` deliberately use plain "word" because their
  introduction fixes the meaning; never change those pages to "chanted word".
- **Manuscript-versus-transcription prose, claims about corpora, Yeivin, Breuer, CTR, manuscript practice, or the prose-poetic
  asymmetry:** read `references/sources-and-corpora.md`. Search the full local OCR, not only
  Ben's partial Yeivin adaptation, before saying that a source is silent.
- **Counts, regeneration, generators, Black, or Unicode mechanics:** read
  `references/verifying.md`. Regenerate the tracked artifact, read its diff, and read every
  reported number back from the generated file.

## Claude cloud applicability

The checklist and repository exceptions apply in cloud sessions. Source research and
regeneration require their actual inputs: private OCR, account-local source books and private
surveys do not arrive with a single MAM-basics checkout. Read a supplied source before making
its claim; report unavailable source evidence instead of inferring what the source says.
Machine paths and dated measurements in the references identify their original evidence,
rather than a resource that must exist in the cloud.

Run active command recipes from the verified checkout with its own environment. Windows
full clones use `.venv/Scripts/python.exe`; a Linux cloud checkout uses `.venv/bin/python`
after hydration against tracked requirements and constraints. A linked worktree uses its home
clone's interpreter by absolute path. Windows verification does not prove Linux dependency
compatibility. Follow the repository's declared cloud skips and distinguish their limited
verification from a generator requiring unavailable private inputs.

## Canonical copy

This skill is canonical at `MAM-basics/dot-claude/skills/hebrew-prose/` and is shared with
Codex through `dot-claude/shared-skills.txt`. Change the canonical copy first, then use the
deployment procedure in `dot-claude/README.md`.
