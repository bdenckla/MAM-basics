# Terminology — every rule with its reasoning and its exemptions

The quick table in `SKILL.md` is the checklist; this is why each row is there, what is exempt,
and which known holdouts are deliberate.

## Atom vs chanted word (wlc-utils#81)

- **Atom** — one written word, between spaces or maqaf marks; the thing a maqaf joins to the next.
- **Chanted word** — a lone atom *or* a whole maqaf compound. The unit cantillation operates on,
  normally with one accent. A maqaf compound is ONE chanted word, not two words joined.

Since #81 these are the terms the **rendered prose** must use too, not just the terms for
talking about the prose. `MAQAF_IS_THE_LAST_RUNG` introduces "atom" to the reader with an
appositive gloss, and that gloss is what licenses the bare term elsewhere on the pages.

Name a compound whole: **על־פני**, **לא־תעשה**. Never name a bare **פני** and then qualify or
apologize that it is "maqaf-joined as על־פני" or that "the accent is on its פני half" — Ben
rejected exactly that parenthetical. The hedge is the error, not just the wording.

Plain "word" survives where it means an ordinary English word ("in other words," "a great many
Hebrew words take one vowel where the reading pauses") and inside quoted or translated source
material — MAM's notes rendering תיבה, the WLC manual's bracket-note counts, the Breuer quotation
— which keeps whatever it says. Scan-box code comments may still say which half of a compound a
highlight rectangle covers: that is geometry, not a claim about which word is meant.

**And plain "word" survives wherever the context already settles which sense is meant.** What #81
bans is a loose "word" the reader has to resolve from nothing; the qualifier is owed where the
sense is genuinely in doubt and is noise where it is not. Ben, 2026-07-29, on a table heading
shortened from "Chanted word" to "Word": *"even a column having only compound words, or simple and
compound words, might still be labelled word since what definition of 'word' is active is clear
from the contents of the column! Also in many contexts it is unnecessary to qualify a word as
chanted because it is clear from context."*

- **A table heading is read with its column**, never alone, so the forms below it show the sense.
  This holds whether the column is all simple, all compounds, or mixed — do NOT reason that a
  column containing compounds must say "chanted word".
- The same goes for running prose whose subject has already been established a sentence or two
  above. Qualify at the point where a reader could take it the other way.
- Where the qualifier costs nothing, it can still go in the **hover text** while the visible label
  stays short: accgram's one-letter appendix heading is `Word` with `title="The chanted
  word; …"`.

Call base characters letters. Name the specific edition rather than generalizing a finding to all
printed editions. “Paseq vs legarmeh” below distinguishes Unicode PASEQ from the grammatical term.

## Naming an atom by position, not by role

Say **"a non-final atom of a compound."**

- Never **"proclitic"** — it asserts a grammatical role the scan never checks, where the atom's
  *position* is exactly what is measured.
- Never call a lone atom **"maqaf-joined"** full stop: it is joined *to* the next atom, or else
  the two of them are joined to each other. That was Ben's actual objection, so "Maqaf-Joined
  Atom" is not the repair.
- **"A joined atom" is ambiguous too**: in a two-atom compound both atoms are joined.
- Phrase the normal case as "a non-final atom of a compound normally **has** no accent," or
  flipped, "normally only the final atom of a compound has an accent."

The rendered title that came out of this is "Accents on a Non-Final Atom of a Compound" —
"maqaf" dropped there only for space, since there is no other kind of compound.

## Naming a letter in an atom or chanted word

Name a letter by itself when it occurs once in the atom or chanted word under discussion, as in
“the tsadi”. When a letter recurs, count occurrences of that letter, as in “the second kaf”.
When a repeated letter ends the atom or chanted word, name it by its final position, as in
“the final mem” or “the final tav”. This applies to letters with and without a distinct final
shape (Ben's decision, 2026-12-22).

Name the source and give any letter position or boundary detail needed to follow a difference
in spelling or division.

## Maqaf is the last rung of one scale

Every chanted atom's marking sits on ONE scale of separating force: disjunctives → conjunctives
→ **maqaf** at the bottom.

- Say "the weakest **separating** force," never a bare "weakest."
- **No second ledger.** The convention "word division is counted apart from accents" was rejected
  (2026-07-25): it fixed a real double-counting problem by declaring one of the two facts
  non-existent, and it contradicted `supplied_marks.py`'s own published prose (maqaf is coupled
  to the lack of an accent so tightly that detangling accents and punctuation "can be regarded as
  one and the same activity").
- **Counted once**, at the atom whose marking changed.
- **Stated as an exchange, both marks named.** Naming only the absent maqaf is the replaced
  convention surviving in the phrasing.
- **Do not define** a maqaf as "the atom left blank of an accent." **The implication runs one way**
  (Ben, 2026-07-26): *if an atom has no accent, it had better have a maqaf* — that direction is
  always true. The converse — *an atom with a maqaf also lacks an accent* — holds only in the vast
  majority of cases. So it is a good way to think about most maqaf use, and a fair gloss for the
  normal case (Yeivin §292 states it as a near-rule for the best manuscripts), but it is not a
  definition: `koren_dt_elyon`'s `mun-mun` on לא־תעשה keeps a munaḥ on the joined atom, as do the
  Simanim Tiqqun's two munaḥ-on-לא. Phrase it in the direction that is always true, or say
  explicitly that the other direction is the usual case rather than the rule.
- Cost accepted: "all four follow their strand in every accent" is gone; two Koren Decalogues now
  read "differ only at the maqaf."

Verdicts became a ladder — chanted verse boundaries → disjunctive skeleton → conjunctives →
maqaf marks — each cell naming the first rung that breaks. The reader-facing statement is the verbatim
`printed_decalogue_strands.MAQAF_IS_THE_LAST_RUNG`: **splice that constant, do not paraphrase
it.** Its guardrail comment records the replaced convention so it does not get reinstated.

## Chanted verse, not pasuq

The cantillation unit delimited by a sof pasuq is a **chanted verse**; the BHS unit is a
**numbered verse** (bcv). The distinction is central — the elyon chants Exod 20:8–11 as one
chanted verse where the taḥton makes each its own; Gen 35:22 is one numbered verse and two
chanted verses.

Keep the **mark** name "sof pasuq" and identifiers like `SOF_PASUQ` — only the unit is renamed.

**Refinement:** a sof pasuq does not by itself make a chanted verse. A chanted verse is a
well-formed cantillation unit, which minimally means **silluq** on the last word before the sof
pasuq. A span that, in Ben's test, "doesn't even seem to be trying to obey the rules of
cantillation" is a **sof pasuq span**. CTR's Exodus 20 = the elyon's nine chanted verses cut into
sixteen sof pasuq spans. Same care in identifiers: `sof_pasuq_spans()`, not `chanted_verses()`.

## Meteg vs silluq; meteg not gaʿya

Both are Unicode `\N{HEBREW POINT METEG}` (U+05BD) — **no separate codepoint** for silluq, which
is why code that names the constant broadly spells it `MTGOSLQ`.

- **Meteg** (= gaʿya) is a purely metrical mark, not an accent, not part of the cantillation
  system; it can sit on any word anywhere in a verse.
- **Silluq** is the same code point *only* on the stressed syllable of the verse's own **last
  word**, paired with sof pasuq. There is no silluq on a non-verse-final word, however accented.
- **Check verse-finality before naming a bare U+05BD "silluq."** A word joined by maqaf to a
  following word is by definition not verse-final, so a U+05BD there is always an ordinary meteg.
  This is the commonest way the mistake happens, and it has reached rendered output before (a
  2026-07-02 CLC note claimed Deut 5:7's mid-verse יִהְיֶה־ "calls for a silluq").
- In **accgram** say **"meteg"**, never "gaʿya" and never "gaʿya meteg." (Other codebases do not
  standardize this way.) Do not reword quotations that cite gaʿya, or established phenomenon
  names like "qadma-as-gaʿya."

Implementations that already do the disambiguation, both in MAM-basics:
`py/accgram/meteg_silluq_context.py` (`u05bd_is_silluq()`), and `py/clc/clc_dual_cant.py`'s
`_accent_name`, which is CLC's and arrived in MAM-basics with the CLC code on 2026-08-03.

## Paseq vs legarmeh

Both are Unicode `\N{HEBREW PUNCTUATION PASEQ}` (U+05C0) — again **no separate codepoint**, which
is why the shared constant in `mb_cmn/hebrew_punctuation.py` is called `PASOLEG`.

- **Narrow-sense paseq** — an ordinary separating stroke, not an accent, not part of the musical
  system; a reader's cue to pause slightly. "Not part of the accent grammar, not tracked."
- **Legarmeh** — the same code point after a conjunctive (usually *munaḥ* in the prose system; *azla
  legarmeh* / *mahapakh legarmeh* in the poetic) **transforms that accent into a disjunctive**,
  with its own melody and its own servants (typically *merkha*). Graphically identical to a
  genuine conjunctive munaḥ plus an independent paseq; the difference is grammatical, adjudicated
  by Masoretic tradition, not derivable from the bare text.
- **Broad-sense paseq** = the Unicode character itself. Write "broad-sense paseq" or "Unicode
  PASEQ" (capitals significant). Always disambiguate unless context makes it 100% obvious.

Canonical treatment: the section “פסק and לגרמיה” of Chapter 2 of Avi Kadish's introduction to MAM,
in English facing its Hebrew at MAM-basics' `gh-pages/mam-intro/ch2.html#paseq-and-legarmeh`, from
`in/mam-intro-edition/english/ch2.mediawiki`. It
has the rules (legarmeh almost always precedes *revia*; the sole Biblical exception is Isa. 42:5)
and the manuscripts' own marginal `לג׳`/`פס׳` annotations. MAM-basics `uxlc/doc/clc-design.md` §7.16 is
the design-doc summary; note its §2 "under-bar" is a *separate* ambiguous-vertical-bar problem —
do not conflate the two. MAM-basics' `py/accgram` already models munaḥ legarmeh as its own
grammatical category.

## Stress helpers, and why U+0598 beside U+05AE is not a pair

**This is the single fact agents most reliably re-derive from scratch and get wrong.** Ben, 2026-07-29:
*"they are absolutely not two separate accents; this is just a result of unicode naming and
annotation confusion … they are an accent and its stress helper, just like the telishas."*

Six accents can need a **stress helper**: *segol*, *pashta*, *zarqa*/*tsinnor*, *telisha qetannah*,
*telisha gedolah*, *deḥi*. Each is prepositive or postpositive — it docks at an edge of its chanted
word, so it does not itself say where the stress falls. The helper is a second copy of the same
accent placed on the first letter of the stressed syllable. About 7,800 words in the Hebrew Bible
need one; roughly 3,800 of those need a *pashta* helper and nearly always have it, while how many
of the rest have theirs depends on the edition. The most authoritative Tiberian manuscripts use
helpers infrequently or not at all outside *pashta*; reader-friendly editions of the last two
centuries (Heidenheim 1818, Baer 1869) use them consistently.

**An accent and its helper share a codepoint — except for the zarqa.** A helped *pashta*, *telisha
gedolah* or *telisha qetannah* is one codepoint written twice, so nothing about it looks like a
pair. Ben's term for that is **self-help**. The zarqa is the sole exception, and only for an
encoding reason:

| codepoint | Unicode's name | what it actually is, in a **prose** verse | in a **poetic** verse |
| --- | --- | --- | --- |
| U+0598 | HEBREW ACCENT **ZARQA** | the zarqa's stress **helper** | *tsinnorit*, a real conjunctive |
| U+05AE | HEBREW ACCENT **ZINOR** | the **zarqa** itself | *tsinnor* |

The names are, in effect, swapped: the codepoint called ZARQA is not the zarqa, and the zarqa is
the codepoint called ZINOR. `mb_cmn/hebrew_accents.py` is named for exactly this — **`ZSH_OR_TSIT`**
(U+0598: "**z**arqa **s**tress **h**elper **or** **tsi**nnori**t**") and **`Z_OR_TSOR`** (U+05AE:
"zarqa or tsinnor"). Read those constants and their comment block before writing anything about
either mark.

So a **prose** chanted word carrying U+0598 then U+05AE has **one accent and its helper**. Never
call it two accents, never "two of the same accent", and never give it a row in a table of accent
pairs — the exclusion is not a judgement call but a consequence of the encoding. In a **poetic**
verse the same two codepoints are two genuinely distinct accents, so the prose/poetic split is
load-bearing here and a merged count is meaningless.

Why the encoding is like this: in most fonts *pashta*, *zarqa*/*tsinnor* and *deḥi* each have a
centered **lookalike** accent — *qadma*, *tsinnorit* and *tarḥa* respectively — whose codepoint
*could* be pressed into service as the helper. Unicode, as Ben puts it, "pretty much prescribes"
it for the zarqa, and the editions Ben considers worth considering do it only there, with one
exception: Mechon Mamre's online edition writes the pashta's helper as U+05A8 too, as its encoding
tables prescribe (Helmut Richter, "Hebrew Cantillation Marks And Their Encoding"). Although Ben
respects Mechon Mamre as an important online edition, he does not respect its decision in this
regard. morphhb, which made the same change to WLC's text in 2014, is no precedent (Ben,
2026-11-14). Ben considers the practice a bad idea and has proposed deprecating it.

**Primary sources — read these rather than reconstructing the argument.** `../document-index`
(repo `bdenckla/document-index`) indexes every proposal Ben has authored, in
`Unicode-and-ISO-Proposals.md`:

- **"Adding Hebrew stress helper accents," L2/25-242** — the full account, 27 pages, publicly at
  `https://www.unicode.org/L2/L2025/25242-hebrew-accents.pdf`. §9G, "Tsinnor as the helper for
  zarqa," is the passage that settles this entry; §9M has per-accent counts. Withdrawn after
  feedback that it was unlikely to be accepted, so it is a statement of the facts, not of a
  standard. The PDF needs a text extractor — `WebFetch` returns raw stream data. `pypdf` is in
  no venv that anything rebuilds (wlc-utils', the last that had it, was orphaned by the
  2026-08-01 evacuation and removed from disk soon after). Expect to install it.
- **"Re-documenting ZARQA and ZINOR"** — the proposal specifically about the misleading names.
  Google Doc only, no L2 number, linked from the same index.
- **"Forced helper forms of Hebrew accents"** — the follow-on. Word doc on OneDrive.

In accgram the scanners already fuse a helper into its accent, so a **token** count never sees a
pair where a **mark** count does: `prose_scanner`'s `ZARQA` rule fuses U+0598 with U+05AE, and
`PASHTA` and `TELISHAQETANNA` fuse the self-help cases. A survey that counts marks has to exclude
them by hand, which is what `maqaf_nonfinal_accents.simple_exclusion` does. Also relevant:
`gh-pages/MAM-with-doc/misc/tsinnorit_and_oleh_on_ivs.html` ("Tsinnorit & Oleh on Initial Vocal
Shewa").

## Never "word-division"

Maqaf is word-*forming* — it **joins** atoms into a chanted word. Sof pasuq is not word-level at
all — it **ends** a chanted verse. Only a space truly divides words. Umbrella noun =
**punctuation**, or **grouping** where a process noun is needed. Re-express, do not relabel.

## "Accent," not "cantillation accent" — and "cantillation" over "accentuation"

**These are two rules, not one, and they are compatible.** Confirmed by Ben, 2026-07-26.

- **Ban "cantillation accent"** — the phrase is, in his words, crazy. In accent-grammar contexts
  the subject is already cantillation, so the qualifier is redundant: "two cantillation accents
  crowding one letter" → "two accents…". Keep "cantillation" where it carries real contrast —
  "dual-cant," "single-cant," strand labels, "carrying a meteg, with no accent of its own." Watch
  for the phrase split across two source lines: a line-based grep for "cantillation accent"
  misses `…no cantillation\n" "accent…`.
- **Prefer the noun "cantillation" to "accentuation"** when naming the system or the subject
  matter. This is a separate choice about which noun to reach for, and it does not license
  gluing the two words together.

## Just say "has"

Full list in `SKILL.md`. Do not describe co-located marks as stacked without verified spatial
evidence. Name the letter and marks and use “has”. Two extra notes:

- The rule is **not only about corpora** — the subject that "has" an accent is just as often an
  atom, a chanted word, or a compound. The false-agency argument is not what makes *bears* wrong
  there; plain-word aversion is.
- **"prints" / "is printed"** is banned as agency *and* as a tic Ben dislikes — he calls it
  flatly inappropriate for a digital edition. For a publisher or site, agency is real but use
  "shows." KEEP "printed" only where it means literal print: the `"tradition": "printed"` key,
  the `ws/…/printed` strand names, and hand transcriptions read off a printed page.
- Still open, not swept: the normative "WLC and UXLC **should code** the mark … as a pashta" in
  `prose_ob_notes_1k.py` — a different sense; confirm with Ben before touching it.
- **A rule "restricts X **to** Y", it does not "put X **in** Y."** Ben's rewrite, 2026-08-03, of
  "both Yeivin and Breuer put the metigah in the chanted word of the zaqef". "Put … in" describes
  where the mark goes and leaves the boundary to be inferred; "restrict … to" states the boundary,
  which is usually the whole reason the source is being cited. It also makes a trailing "and
  nowhere earlier" redundant — delete that rather than keep both.

## Name the mark

Two rulings from 2026-08-03, on one sentence about the Simanim Tanakh's p. 298.

- **Never "an עליון-shaped accent."** Ben: *"are you referring to the fact that pashta and qadma
  have the same shape? this is confusing. why not just say 'an עליון accent'?"* The hazard is
  sharpest exactly where such a sentence is most tempting: *pashta* and *qadma* really are
  near-identical marks, so "-shaped" reads as a claim about the glyph rather than about which
  strand the accent belongs to. Say "an עליון accent."
  The suffix itself is not banned. Ben, 2026-11-26: *"I don't see a reason to forbid "-shaped"
  suffix; there are times when that is useful to say."*
- **Name the mark rather than referring to it.** Ben, of "So the mark is very likely the edition's
  error": *"why be coy? name the mark (qadma) or even 'qadma on ויום'."* This is the rendered-prose
  face of the global "name the referent, don't leave me to reconstruct it" rule — a mark that has
  been named three sentences earlier still gets named again here.

**And check the scope word while you are in the sentence.** The same draft said the accent sat
"inside a תחתון phrase rather than an עליון phrase". Ben struck the trailing negation as saying
nothing the positive had not, and then: *"isn't it inside much more than a תחתון phrase? Isn't
inside an otherwise תחתון-conforming Decalogue?"* — which the transcription's own header bears out,
166 accents against 166 with one divergence. Take the scope from the measurement, not from the
nearest grammatical unit.

## Short Unicode names, as in "Unicode QADMA"

Ben, 2026-11-26, of a draft that named Unicode QADMA as "HEBREW ACCENT QADMA (U+05A8)":
*""Unicode QADMA" would not only suffice, but be better (more succinct with no loss of
intelligibility)"*. Where prose names a Hebrew code point rather than the accent or point it
encodes, write "Unicode" and the code point's name without "HEBREW" and its class word,
"ACCENT", "POINT", "PUNCTUATION" or "MARK", as in "Unicode QADMA", "Unicode PASEQ" and
"Unicode RAFE". Where two names would then be the same, drop only "HEBREW", as in "Unicode
ACCENT GERESH" and "Unicode PUNCTUATION GERESH". Ben, the same day: *"no need to fall back to
the full name; in particular "HEBREW" is in common and thus adds nothing."*

## Two names of one sign take "aka", not "or"

Join two names of one sign with "aka", as in "a מתג (aka געיה) sign", and keep "or" for two signs,
as in "geresh or gershayim". Where a word such as "called" already says that they are names, "or"
may stay, as in "also called מאריך or מעמיד". Ben, 2026-12-29: *"My issue with "or" is that it
could suggest that these are two alternative signs, rather than what they are, which is two
alternative names for the same sign."*

Between two names of one manuscript or edition, "or" is usually clear, as in "Ms. NY JTS 401 or
L44a". "Aka" is allowed there, but it is rarely, if ever, needed. Ben, the same day: "usually the
meaning of "or" is clear in the case of manuscripts and editions. While I don't mean to *forbid*
the use of aka in the context of a manuscript or edition, I think it would rarely, if ever, be
needed."

## Never "witness"

Two objections. In the printed-Decalogue work the subjects are contemporary **printed editions**,
so manuscript-studies vocabulary is misapplied; and even for real manuscripts Ben prefers to just
call them manuscripts. Say "edition," "printed edition," "manuscript," or the name — "the Koren
Tanakh," "the Aleppo Codex." For a page *about* such a source, name the source, not a "witness
page." Applies to identifiers too (`_chabad_witness` → `_chabad_aside`).

Swept: the printed-Decalogue trio. **Not** swept and worth offering if you touch them:
`almost-errors.html` ("three standard witnesses (Aleppo, Leningrad, Cairo)"), `poetic.html`,
`telg-doc-notes.html`.

## MAM's data, editions of MAM, and the datasets made from them

MAM's data is the wikitext of MAM's pages on Hebrew Wikisource; MAM-parsed plus holds it
parsed. Where it records several words at one place, a template holds each as a parameter: the
trivial ketiv/qere template, מ:קו״כ-אם-2, holds the pointed ketiv, the unpointed ketiv and the
pointed qere as its parameters 1, 2 and 3. Each edition of MAM shows some of them. At a
trivial ketiv/qere, Hebrew Wikisource's rendering of MAM's pages shows only the pointed ketiv,
as MAM's introduction says (`in/mam-ws-intro/ch2.mediawiki`, on the qere and ketiv of a mater
lectionis), and MAM-basics' near-Aleppo edition shows the pointed qere above the pointed ketiv.

Ben, 2026-12-11, of a decision page that said of a trivial ketiv/qere "There MAM shows only the
ketiv's letters, pointed, and documents the qere out of sight": *"you are confusing what is
admittedly an easily confusable (but I expect more from you) distinction between MAM the dataset
and the way that dataset happens to be used by some MAM editions. When you say "There MAM shows
only the ketiv's letters, pointed", do you mean "There many editions of MAM show only the
ketiv's letters, pointed"? See MAM-for-JPS and/or MAM-for-CCAR for counter-examples for why we
can't say "all editions of MAM", we just have to say "many". Even if it was all editions, it is
confusing to say, effectively, MAM contains x and y but only shows y. Are we supposed to know
that "contains" applies tot he dataset and "shows" applies only to editions?"* So MAM's data has
or records, and a named edition shows. Here "shows" is the verb that “Just say "has"” keeps for
a publisher or a site: it says which of the data's words an edition displays. MAM-basics' prose
lint, `py/tests/test_prose_conventions.py`, flags "MAM shows" and "the edition shows" in Python
sources and accgram's pages.

Ben, 2026-12-13, approving the rule in `SKILL.md`'s checklist item 6: *"yes please distinguish
the MAM dataset from MAM editions, though as with all rules, there are many exceptions, where it
is perfectly clear (and makes the prose less burdened) to just say the generic "MAM""*. So plain
"MAM" serves wherever the meaning is perfectly clear, as in a claim that takes MAM as its
corpus; keep MAM's data and an edition of MAM apart where a reader could take one for the other,
as at a trivial ketiv/qere.

In MAM-basics #382, Ben rewrote a session's "MAM's data marks these three
places with `{{מ:קו"כ-אם-2}}`, so Hebrew Wikisource's rendering of MAM's pages shows only the
pointed ketiv" as "MAM encodes these three cases of k/q with `{{מ:קו"כ-אם-2}}`, so some
editions (e.g. Wikisource) show only the pointed ketiv for them". He also rewrote "leaves a
ketiv/qere of a mater lectionis unmarked only where" as "explains that MAM considers a
ketiv/qere of a mater lectionis trivial only where": a trivial ketiv/qere is not unmarked,
since its template marks it, and MAM's introduction says when MAM considers a ketiv/qere
trivial.

A dataset has or holds and does nothing. Ben, 2026-12-11, of the third version of the decision
page quoted above: *"You still say, in the decision document, "The Phonetic MAM exporter
transcribes the projected text" even though you also say in the chat "The page said things like
"Phonetic MAM transcribes", but Phonetic MAM is a dataset and does nothing. The page now names
the exporter.""* The Phonetic MAM exporter, `py/phonetic_mam/exporter.py`, computes no
transliteration; the phonetic core, `py/phonetic_mam/compute.py` with `py/phonetic_mam/core/`,
computes the transliterations. Give each act to the command or module that does it.

A dataset made for one program is named for that program, in its name and in its path. Ben,
2026-12-12, of a dataset in `in/sheva-dagesh-sidecar/` that only the Phonetic MAM exporter
read: *"this "projected sidecar" sounds Phonetic-MAM specific, though your name for it
"projected sidecar", gives no hint of that (IMO poor naming), and neither does its path
(in/sheva-dagesh-sidecar)"*. He asked that it be removed, or stored in "an obviously
phonetic-mam-specific path" and called "something like "the phonetic mam sidecar"". MAM-basics
removed the Phonetic MAM sidecar that day.

## Phonetic MAM transliterates; it does not transcribe

Phonetic MAM's output is a transliteration, or more exactly a romanization, of MAM's Hebrew. In
prose, call it a transliteration, call the program that makes it the transliterator, and say that
it transliterates; never transcription, transcriber or transcribe. In this work a transcription is
of a manuscript or a printed page, as WLC, the UXLC and MAM are. Ben, 2026-12-13, after editing
MAM-basics #382, whose draft called the phonetic core "the transcriber behind Phonetic MAM":
*"Although the notion of "a phonetic transcription" exists, "transcribing" has so many other uses
and meanings with regard to manuscripts that I prefer what seems to me the more specific and more
appropriate notion of transliteration (or romanization, to be really specific). I think "phonetic
transcription" makes a lot of sense for something done, for example, from a recording of someone
speaking. That is far, far from what is going on here."* Like the choices under
“Transliteration (accgram)”, this applies to new and touched text and starts no sweep, as Ben
chose that day; Phonetic MAM's published keys and schema, such as `transcriptions` and
`transcriptionColumns`, keep their names.

Say what a transliteration's marks mean where a reader needs them, as Ben did in the same issue:
"Phonetic MAM transliterates xiriq gadol using an acute accent above the 'i'".

## Never a bare "Simanim"

Feldheim publishes **two** editions in play, and they do not even agree — the **Simanim Tiqqun**
(tiqqun qorim; Decalogues pp. 83-84, 208-209, 246, 247; p-trad) and the **Simanim Tanakh**
(pp. 119-120, 297-298, 350, 351; m-trad). The repo's vocabulary predates the second, so an
unqualified "Simanim" reads as the Tiqqun by historical accident alone.

- **Code, comments, docstrings, tests, docs, `.txt` transcription headers:** `SimTiq` / `SimTan`
  (`simtiq` / `simtan` lowercase in identifiers and stems).
- **Rendered prose:** the full "Simanim Tiqqun" / "Simanim Tanakh," or a bare "the Tiqqun" once
  the passage has named it — the shorthand is repo jargon a published page's reader has not met.
- **The full name takes a determiner in running prose:** "the Simanim Tiqqun" or "Simanim's
  Tiqqun," never "Simanim Tiqqun has X at Y." "Simanim" is the publisher, doing a possessive's
  work. Contrast **"Koren"**, which by metonymy IS the edition's name and correctly takes no
  determiner. Use “Simanim's Tiqqun” when it parallels a neighbouring “Koren's Classic Tanakh.”
  **Exempt**, as reference tags rather than sentences: citation labels and the
  captions/headings built on them, `img alt` text, filenames, design-doc table cells.
- **THE TEST IS WHETHER THE TWO COULD BE CONFUSED HERE, not the bare word itself** (Ben,
  2026-07-30): *"it is only critical to distinguish tiqqun from tanakh where there would be
  possibility of confusion, e.g. in a document discussing both."* So the qualification is owed in
  the printed-Decalogue pages, which put the Tiqqun and the Tanakh side by side, and is not owed
  in a document where only one of them is ever in play. **And even in a document that does
  discuss both, exceptions are allowed** (Ben, same day): *"where from context it is clear or, as
  in a title, where context *will* make it clear."* A title is read with the page under it, so it
  may leave the disambiguation to the body it introduces. Read the rest of this section as the
  house default rather than as a ban to enforce sight-unseen; the surrounding rules — the
  determiner, the code/prose register split — hold wherever the full name is used.
- **A page title may say bare "Simanim."** `maqaf-nonfinal-accents.html` is titled "Strange
  Spreaders in Koren and Simanim" (Ben, 2026-07-30). Raising it was right and he settled it twice
  over: *"I consider it an acceptable breaking of the rule on the basis of the need for brevity in
  a title,"* and then, more exactly, *"it is a strange spreader in a simanim edition"* — the
  title's "Simanim" is the **publisher**, the surviving sense two bullets down, so it is barely an
  exception at all. A `title` and its matching `h1` are where the full name's cost is paid in a
  browser tab and a search result. **Do not revert it**; the body prose under such a title still
  takes "the Simanim Tiqqun" in full, that page's own material being the Tiqqun's.
- **Three senses of bare "Simanim" deliberately survive** — do not "finish the job": the *page*
  ("the Simanim page," which documents both editions), the publisher or both books at once ("the
  two Simanim editions," "a Simanim edition"), and non-prose identifiers (`simanim-lemma` CSS class,
  `#simanim-conclusion` anchor, scan filenames, the `printed-decalogue-simanim` subcommand, the
  `printed_decalogue_simanim_page` module, `doc/simanim-tanakh-signs.md`). Any stem substitution
  must be anchored on the book-and-strand suffix, such as `_ex_taxton`, or it corrupts that
  module name.
- One holdout left on purpose: the edition list in `ps17v14_mam_doc_notes_body.py` — Psalms rules
  out a tiqqun so it is almost certainly SimTan, but it may be quoted from MAM's own apparatus.
  Ask Ben.

## Never a bare "the Keter edition"

The same shape as the Simanim rule above, and found the same way — Ben, 2026-09-02, of a sentence
reading "MAM itself says the Keter edition marks one at every place the codex has one": *"When you
say 'the Keter edition', do you mean the 'Keter Yerushalayim' edition (as opposed to the
mgketer.org edition)? If so, please spell it out."* **Two editions carry the word, they are
different books, and MAM's own notes cite both.**

- **`מקראות גדולות הכתר`**, Mikra'ot Gedolot Haketer, abbreviated `מג"ה` in MAM's apparatus and
  served at mgketer.org. Write the Hebrew, or "Mikra'ot Gedolot Haketer", the edition's English
  title as its publisher, Bar-Ilan University, prints it.
- **`כתר ירושלים`**, the Jerusalem Crown — Breuer's edition, the one Yosef Ofer did the detailed
  work on. Write "the Jerusalem Crown" or the Hebrew.
- **And `כתר ארם צובה` is neither**: that is the Aleppo Codex itself, the manuscript both editions
  are named after, which MAM's notes also call `הכתר` and `כתי"א`.

**It is a live hazard rather than a point of taste.** A test for the codex in MAM's prose looks for
`בכתר`, and `נוסח המקרא בכתר ירושלים` inside a note at Judges 7:13 matches it — so a census reading
MAM's prose for the manuscript reports a printed edition unless it excludes that phrase.
`MAM-private/near-aleppo/census/qere_not_encoded.py` carries the exclusion as `NOT_THE_CODEX`, and
`PLAN-near-aleppo.md`'s step 40 row records what it cost before it was there.

**Its English name is the publisher's title.** Ben, 2026-11-18, asked on what authority this
section prescribed "Mikra'ot Gedolot ha-Keter": *"Is that somehow the official transliteration of
the title?"* It had none. That spelling came in with this section, in github-misc `fc13c18c` of
2026-09-02, which Claude co-authored, and nothing there cites a source for it. Bar-Ilan
University, the publisher, writes "Mikra’ot Gedolot “Haketer”" on its English page for the
project, and Open Library's record of a 1992 volume, OL20685522M, transcribes the English title on
the back of its title page as "Mikra'ot gedolot 'Haketer'". That record's romanization of the
Hebrew title, "Miḳraʾot gedolot ha-Keter", was the nearest thing to the old spelling. Ben chose
the publisher's title the same day, without the quotation marks around Haketer, which Bar-Ilan's
own headings drop: *"I concur with all 3 of your recommendations."* A title keeps its own
spelling, so its k stands beside his preference for q under “Transliteration (accgram)” below.
Changed on adoption, 2026-11-18: the live text of the pages the printed-tradition sweep had
touched, which are MAM-with-doc's FOI page for deḥi with a stress meteg, accgram's telisha gedolah
and Psalms 17:14 notes, `doc/sigil-decoding.md`, `doc/near-aleppo-avi-ketiv-investigation.html`
and the intro-doc audit's translations. Other live spellings change when their text is next
touched; dated records, receipts and executed plans keep their words.

## "Song at the Sea," not "Song of the Sea"

Ben, 2026-12-06, about df-tiqqun's design document: "I prefer "Song at the Sea" (note "at") or אז ישיר". Authored prose names the song
of Exodus 15 "the Song at the Sea", or in Hebrew אז ישיר. Quotations, frozen inputs and code
identifiers keep the name they have; other existing text changes when it is next edited.

## A doc-note's parts are doc-parts or clauses, never lines

Ben's decision, 2026-10-30, about the parts of a MAM documentation note, a **doc-note**, that the
`ש` template separates: *"The shin-template-separate parts of a doc-note shall be called
"clauses" or "doc-parts". I believe "doc-parts" has existing precedent."* And: *"They shall not
be called "lines"."* And: *"They shall not be called "paragraphs" except in contexts where they
are formatted as such (e.g. using HTML `<p>`) and the specifics of that formatting is what is
being discussed."* He had just edited MAM-basics#343 to remove "lines"; the issue now gives the
note on Deuteronomy 4:3 "three clauses". MAM-parsed/plus has the `ש` template only inside
parameter 2 of `נוסח`, the claim `mp.plus.templates.sh.only-in-docnote-param2`.

- **"Doc-part" has the precedent.** MAM-basics' renderer keeps a doc-note's parts as `doc_parts`
  (`render_wt/render_element.py`'s `mk_ren_el_tc_and_doc`), `py_misc/unbury_doc_parts.py` splits
  parameter 2 at each `ש`, MAM-with-doc's pages give the first part the class `mam-doc-part-0`
  and list the rest in a `<ul class="mam-doc-parts">`, and the FOI pages' stack qualifier is
  `doc-part-n`. All of these were in that code's first snapshot in MAM-basics, 2026-03-09.
  **"Clause"** is the word of the near-Aleppo code and plans, as in
  `near_aleppo/phase3_policies.py`'s `_CLAUSE_SEPARATOR = "ש"`, and of MAM-basics#343 since Ben's
  edit.
- **Either name, and one name in one text.** Ben allows both. A text keeps to the name it chose,
  as the common instruction body's “Prose names its subject” asks: the near-Aleppo code says
  "clause", and the renderer's symbols say `doc_parts`.
- **The rule is about what a doc-part is called, not about a layout.** Where a page's layout is
  the subject, its real line breaks and `<p>` elements keep their names. The sigil inventory
  renders each `ש` as a newline. `doc/near-aleppo-avi-ketiv-investigation.html` shows each
  doc-part of a quoted note in a `<p>` and says that it "renders `{{ש}}` as a paragraph break",
  the formatting case Ben allows. MAM-with-doc lists a note's later doc-parts in a `<ul>`, so a
  doc-note there is never "multi-paragraph". Manuscript lines and lines of a file are not
  doc-parts at all.

Swept on adoption, 2026-10-30: the docstrings, comments and live documents of MAM-basics and
MAM-private that called a doc-part a line or a paragraph. Swept later that day, with Ben's
approval: the near-Aleppo renderer's identifiers, among them the module now named
`render_wt/render_wikitext_added_clauses.py`, its `labelled_clause` and `flag_clauses`, and
`render_wt/render_wikitext_handlers.py`'s `_mam_target_clause`; the locals of MAM-private's
`mgketer/py/python_modules/nusach_match.py`, now `doc_parts` and `doc_part`; and the generator
text of four published pages, MAM-parsed's `mpplus.html` and `mpplus-template-call-graphs.html`,
MAM-with-doc's `foi/foi-slh-word.html` and near-Aleppo's `choices.html`. Receipts, executed
plans, dated records, Ben's request files and pushed commit messages keep their words.

## MAM's דפוסים is "the printed tradition"

Ben's instruction, 2026-11-18, for every English rendering of a MAM documentation note, given while
the stress-helpers page was being edited: *"When translating MAM doc-notes, in this document and
elsewhere (so make a note in whatever skill and/or other documents help with MAM doc-note
translation) for דפסים or whatever the word is you sometimes translate as "printed editions", please
instead use "the printed tradition" (this means, typically, the 2nd Venice MG and its descendents,
which is pretty much all printed traditions before some 20th century editions such as BHS started
being manuscript-based. Note that there were plenty of 20th century editions, even late into the
20th century, that resisted this trend towards being manuscript-based, and are still in the 2nd
Venice MG tradition, i.e. the "printed tradition") (admittedly a slightly confusing term now).
Another way of putting this is that by "the printed tradition" we mean "editions in the lineage of
traditional printed editions")"*

MAM's introduction gives the sigil a narrower scope than that gloss, and the two agree on the
lineage. Its appendices, mirrored in MAM-basics' `in/mam-ws-intro/appendices.mediawiki`,
define דפוסים (line 272) as a selection of Bible editions from the beginning of the 19th century to
the beginning of the 20th, and say that the term does not mean the Venice Miqraot Gedolot, which the
notes cite as מ"ג (line 271); Koren has a sigil of its own, קורן (line 281). Its chapter 3,
`ch3.mediawiki`, says that the notes cite by this sigil the customary text of the printed
editions, הנוסח המקובל בדפוסים, which rests mainly on the Venice Miqraot Gedolot (lines 728 and
730). Yeivin's ITM, §§59–60, says "printed editions" and calls the Venice edition, the "Second
Rabbinic Bible", the "Received Edition"; neither source has a phrase like "the printed tradition".

- **Every form of the sigil is "the printed tradition":** the
  forms בדפוסים, ובדפוסים, וכמו כן בדפוסים and דפוסים=. A part of it, as
  in בחלק מהדפוסים, בדפוסים אחרים or יש דפוסים, is "part of the printed tradition".
- **MAM's distinctions stay.** Its בדפוסים וקורן is "the printed tradition and Koren", never "Koren
  and other printed editions", and its מ"ג or מ"ג דפוס ונציה is the Venice Miqraot Gedolot, never
  "the printed tradition".
- **"A printed edition" in our own voice still names one edition,** such as Koren or the Simanim
  Tanakh, and "the printed editions" never renders a note's דפוסים.
- **A rendered page explains the term where its readers meet it.** The stress-helpers page gives
  each "the printed tradition" a hover: "In MAM’s notes, דפוסים, which we usually translate as “the
  printed tradition”, means the customary text of a selection of widespread editions from the 19th
  and early 20th centuries, in the lineage of the second Venice Miqraot Gedolot. The notes cite that
  Venice edition, and Koren, apart." Asked on 2026-11-18 whether the other pages should have it,
  Ben took the recommendation: a hover on each, defined once, with a dotted underline (*"I concur
  with all 3 of your recommendations."*). MAM-basics' `py/mb_misc/printed_tradition.py` defines it,
  as `HOVER`, `CLASS` and `STYLE`, and wraps each occurrence with `explain()` for an element tree
  or `explain_html()` for HTML built as a string. A page's own definition of the term, such as the
  key of sigils on the telisha gedolah notes, takes none. Eight pages gained it that day:
  MAM-with-doc's FOI page for deḥi with a stress meteg, accgram's telisha gedolah and Psalms 17:14
  notes, near-Aleppo's choices, Daniel, Genesis 43:28 and Avi-ketiv investigation pages, and the
  intro-doc audit's review. Near-Aleppo's FOI page of qere without ketiv, whose translation of
  MAM's note at Jeremiah 31:37 already said "the printed tradition", gained it on 2026-11-19,
  when Ben took the same recommendation for it (*"yes, I concur with your recommendation"*).
  The rule covers the pages that readers other than Ben and his agents meet, not MAM-private's
  reports: mgketer's suppression reports for 1 Chronicles, Psalms and Micah, whose reasons
  paraphrase MAM's notes, keep "the printed tradition" without a hover, as Ben decided the same
  day (*"I concur with your recommendation."*).

`doc/sigil-decoding.md` decodes the sigil the same way. Adopted on 2026-11-18 on the stress-helpers
page, `gh-pages/stress-helpers/index.html`, and swept the same day through the other live
renderings of MAM's notes in MAM-basics and MAM-private, where רוב הדפוסים became "most of the
printed tradition". Dated records, receipts and executed plans keep their words.

The introduction's own דפוסים is "the printed tradition" only where the introduction cites it as a
sigil, as chapter 5's list for Isaiah 59:19 does; in the introduction's prose, where the word can
take in Koren, it stays "printed editions". Ben chose this on 2026-11-18 from three choices put to
him: *"I concur with all 3 of your recommendations."* The intro-doc audit's translation of that
list changed the same day. The translation of the introduction in
`py/author_misc/he_ws_intro_to_mam_*.py` renders only its prose, so it keeps "printed editions".

## MAM's המקליד and הקלדה are "WLC" or "UXLC"

Ben's decisions, 2026-12-26, for every English rendering of a MAM documentation note. MAM's notes
call the digital transcription of the Leningrad Codex from which MAM began המקליד, "the
transcriber", and הקלדה, "the transcription". The English names it instead:

- **Both words are "WLC",** with a version where the Hebrew gives one: "WLC 4.14".
- **"UXLC" stands where only UXLC can be meant,** as at 2 Kings 17:15, where UXLC has corrected the
  word and WLC has not.
- **WLC may itself correct, remark and decide,** as in "WLC corrected it without remarking on it".
- **A version that the Hebrew leaves out goes into square brackets,** if what the note says is not
  true of the newest WLC: "WLC [up to version 4.20]".

MAM-basics' `doc/english-translation-decisions.md`, “WLC and UXLC for המקליד and הקלדה”, has the
whole policy and Ben's words.

## Ketiv and qere

Ben's definitions, 2026-12-31, with the change that he made to the second one the same day:

> For a given word,
>
> The ketiv is the official letter-text for that word. If those letters are pointed, those points
> belong to the qere, even though they are shown against the ketiv letters.
>
> The qere is the phonetic notation (letters and points) for how that word should, in practice, be
> read aloud (including chanting). The points of the qere may be shown against the ketiv letters
> and/or against the qere letters.

The second one had "read or chanted aloud" until he read it on a page: *"Otherwise it is not clear
whether "aloud" applies only to chanting, or applies to both reading and chanting (it applies to
both)."*

Use these words wherever a page, a hover, a table or a document defines or explains either word,
and shorten them only where the place is too small for all of them. A definition that stands by
itself has "a given word" for "that word". "What is written" and "what is read" are names that the
two often have in English, not definitions.

Points are shown against the ketiv's letters; they are not the ketiv's. The names "pointed ketiv"
and "ketiv pointing" may stay, and so may a quotation or a translation of MAM's own words, such as
the heading "The points in the ketiv" in the Introduction's English.

**A word that has only a qere is "read aloud but not officially written", and a word that has only a
ketiv is "officially written but not read aloud".** Ben calls these "short-form definitions". He
added "aloud" and "officially" to them on 2026-12-31. What is officially written is, in his words of
2026-12-29, "written in unpointed scrolls or in the body-text (as opposed to the margins) of pointed
codexes".

The English of MAM's own words has the same phrases, with "[officially]" in gray square brackets,
since the Hebrew has no such word: נקרא ולא נכתב is "read aloud but not [officially] written". Its
vav is "but" there, not "and". A vav is either, by its context, as Ben pointed out: *"Can't vav mean
both "and" and "but", depending on context?"* MAM-basics' `doc/english-translation-decisions.md` has
the whole policy. Code comments and dated records from before that day may lack "aloud" and
"officially".

## Unpointed Hebrew

Use **unpointed ketiv** or **letter-only ketiv** in every register. Use **unpointed** or
**letter-only** for Biblical Hebrew text more generally. Ben, 2026-12-14, rejects
**consonantal** for this purpose because it can lead a beginning student to mistake Biblical
Hebrew for a pure abjad. Biblical Hebrew regularly uses letters to represent vowel sounds.
Use **consonantal** for a consonant sound or function. For example, in a hypothetical spelling
with two adjacent vavs, it is appropriate to ask whether either vav has a consonantal role.

In a direct quotation, prefer the bracketed substitution `[unpointed]` when it preserves the
author's meaning. Retain the original term verbatim when its wording is itself the evidence.
The rule itself may name the term it prohibits.

## Never the noun "reading"

Ben, 2026-07-28: *"You use 'reading', your favorite word for a lot of things, and one that is …
not my favorite."* In one intro it stood for a maqaf compound, for a whole printed Decalogue
page, and for an abstract "what Koren does here" — three referents behind one word, leaving the
reader to work out which. **Name the concrete thing**: Koren's *compound*, one printed *page*,
one printed *edition*, what the strand *has*. Same complaint as the nameless possessive "its
strand" and as the exterminated verb synonyms for *has*.

Ben, 2026-11-17: *"Here and everywhere, for months, despite my admonitions … you keep using the
word "reading" to mean a form of a word. I would really prefer you to not use the word
"reading." It's vague."* So do not use the noun in prose, in any register, chat included,
except where Ben's words of 2026-12-13, below, allow it: name the concrete thing, a word, an
atom, a chanted word, a strand or a page. Of identifiers, only those named below keep it.

Ben, 2026-12-11, asking for a decision to be posed again: *"ask for re-framing in various ways,
not the last of which is to ask, for the umpteenth time, that you not use "reading" to mean...
basically.. anything, including such choice phrases as "what its edition reading reads"."* The
session that had posed it had loaded this skill but not this reference, where alone the rule
then stood. Since 2026-12-13, `SKILL.md`'s checklist item 10 states the rule.

Ben, 2026-12-13, approving that item: *"like most rules there are some exceptions such as
"weekly Torah reading" (although probably "weekly Torah portion" is as good or better, there's
no reason to forbid "reading" in this context). The main thrust is that a *pointing* or even a
*spelling* should not be called a *reading* particularly in the context of ketiv/qere, since
"qere" is often referred to in English as "what is read" as opposed to "what is written", so a
phrase like "the ketiv reading" is mind-boggling."* So the noun stays where it means a public
reading, as in "the weekly Torah reading", though "the weekly Torah portion" serves as well. The
rule's main thrust is that the noun never names a pointing or a spelling, especially at a
ketiv/qere.

**The identifiers that keep it** are not holdouts to sweep: the elyon/taḥton `reading` JSON
field and dataclass attribute, `dual_cant_readings`' grouped chanted verse,
`printed_decalogue_strands.resolve_readings` and its `READING_SPECS`, `render_reading_name`, and a
transcription's `uncertain_readings` header. The ordinary verb stays, and a quotation keeps its
words. `maqaf_nonfinal_accents_page` was swept 2026-07-28 — its "Koren's reading" heading is now
"Koren's compound."

**"Form" is the same habit.** Ben, 2026-10-13, on plural nouns for ketiv and qere, with the
parenthetical as he corrected it on 2026-10-14: *"You are a big fan of 'forms'. I am not against it in this context (I am against it
in most or all other contexts, and have struggled with you about it in many other contexts)"*,
and in summary, *"'form' is okay, and perhaps even better than other alternatives in phrases such
as 'the ketiv form of this word has a yod after ...' but in general prefer 'word' or 'atom'."*
Prefer "word", or "atom" where the distinction from a chanted word matters.

## Strand vocabulary

- **strand** = a dual-cant passage's text with only one of its two cantillations
  (alef/תחתון/peshutah, bet/עליון/midrashit). Precedent: MAM-basics' "singly-accented strands."
  Never "thread."
- **unpaired** = a stress-helper written without its fusion partner. Never "stranded."
- **marooned** = an accent or verse number displaced by BHS versification.
- **orphaned** = a point that belongs to no letter: the ḥiriq of the implicit yod in ירושלם-style
  spellings, a qere point that no letter of the ketiv carries, or a point left between two written
  words. Never "unattached", a second name for the same thing. A stress-helper written without its
  fusion partner is unpaired, and an accent or verse number displaced by BHS versification is
  marooned; neither is orphaned.

The point is **search hygiene**: a grep for one sense must not turn up the other. Python
`threading` and the weaving-sense "thread … together" are unrelated and stay.

The Wikisource strands are written **`ws/ex/taxton/printed`** — a display prefix, never a
change to the data keys, and **full triples only** (a bare `ex/taxton` pair stays as it is).
Render via `edition_transcription.strand_name(key)`, not open-coded joins. No `ws/` on the CTR
strand; `p-trad`/`m-trad` are tradition abbreviations, not strand names.

Elyon and taḥton are **arbitrary labels** — no positional meaning; do not gloss them "upper" and
"lower" (see `references/rendered-prose.md`).

**Never a bare "the strand": say which text it is (wlc-utils#77).** What an edition's Decalogue is
measured against is Hebrew Wikisource's version of a strand — an idealization, and our model of
one, not the tradition itself — so write "the Wikisource strand" / "its Wikisource strand",
keeping the strand as the grammatical subject: "the Wikisource strand has a maqaf", never
"Wikisource has a maqaf", which makes the website the author of a cantillation choice long
predating it. **The exemption is the quantifier, not the plural** (Ben's amendment, in
wlc-utils#77's 2026-08-03 comment, which is where it lives): "the four strands" and "all eight
strands" pass because they say which, while a bare "the strands", with nothing but an earlier
sentence to resolve it, is the same defect as a bare "the strand". The worked fix on
`printed-decalogue-simanim.html` put a quantifier where the bare plural had been, and
`printed_decalogue_simanim_page._vayom_forms` renders all four strands and requires the set to have
one member, so its "all four" is asserted rather than claimed.

**Never say never, though** (Ben, 2026-08-04): *"I'm sure there are exceptions where 'the strand'
or 'the strands' is clear from context. This rule is mainly about failing to be explicit that we
use the Wikisource strands as references, but some degree of implicitness (e.g. mention earlier in
a sentence!) is always acceptable."* The rule is about leaving the reference implicit where nothing
settles it, not about the words themselves, and context that already settles which text is meant —
a mention earlier in the same sentence included — is fine. **No sweep has been run against the
amended rule**, and recording it does not start one (Ben, same day): wlc-utils#77's open items 1
(docstrings and comments) and 2 (accgram pages outside the printed-Decalogue trio) still stand, so
existing prose may not conform.

## BIL / AIL, not "preposed"

**BIL** = "before-its-letter," the WLC/M-C digital-stream convention where the accent's code
precedes its base letter's; **AIL** = "after-its-letter," the Unicode order. "Preposed" conflates
three layers Ben keeps apart: (1) BIL stream order, (2) Masoretic *prepositive* — the accent docks
at the start of the atom, (3) the right-biased glyph placement. Keep "prepositive" strictly for
sense (2); say "preposed" only when quoting the M-C manual or naming `_PREPOS_*` identifiers.

## Encoded place and rendered place

A mark has two places: where it is encoded, which is its code point's place in the code-point
string, and where it renders, which is where a font draws it on the page. A word that locates a
mark, such as after, before, follows, precedes or between, can name either, so make it say which,
as in "a Masorah circle encoded after a maqaf" or "Taamey D draws the circle above the maqaf",
and never leave a bare "a circle after a maqaf". The two places seldom coincide: a point or accent
encoded after its letter renders above, below or inside that letter, and a mark encoded after a
character that gives it no anchor renders wherever the font leaves it. “BIL / AIL, not
"preposed"”, above, is one case of this distinction.

Ben, 2026-12-13, of the phrase "Place Taamey D's Masorah circle after a maqaf or a bracket" in
MAM-basics issue 326's title: it *"falls into the usual trap of describing "encoding location"
(location of a unicode code point within the code-point string) and not making that explicit,
i.e. allowing it to be confused with the rendered location of the mark"*.

When neither place is the point, use a word that has neither place nor order in it. A sentence
that only says which mark a varika accompanies says "a varika with the shewa", never "a varika
after the shewa"; even "a varika encoded after the shewa", which is unambiguous, brings in an
encoding that the sentence is not about.

The rule is for marks. A letter, a maqaf or another character that stands on its own renders in
the order it is encoded, so "after a maqaf" and "the next letter" are already unambiguous and need
no rewording.

Ben, 2026-12-16, of "Both of these words have a varika after the shewa" on a decision page about
the shewas of three printed editions: *"Basically never say that unless you are discussing
encoding, which here you are not."* He gave "with" as the word that has neither place nor order,
and "a varika over the shewa's letter" as rendered wording that is correct but irrelevant there.
When the page's fix also reworded "after a maqaf" and "the next letter", he said: *"freestanding
symbols like letters and maqaf don't have the same vocabulary issues as diacritic marks, since
their order of encoding and order of presentation (rendering) are the same."*

## "The LC," not bare "L"

In free-text comments and docstrings spell out **"the LC"** for the manuscript, parallel to
"MAM"; keep **"WLC"** for the digital text and its scanner, and call that scanner "the scanner,"
never "the L scanner" (the LC is a manuscript, not software). Bare "L" is widespread legacy
across the poetic files — a pending sweep, not the standard.

## A manuscript page is named as a page, never as "folio 57a"

Ben's terminology, 2026-09-27: a **folio** is one leaf of a manuscript, and it has two
**pages**, its A and B sides, a recto and a verso. A page identifier, which carries the side,
names a page. So write "page F159A", or just "F159A", for the Leningrad Codex, never
"folio 159A", and "page 83r" for the Aleppo Codex, never "leaf 83r". Each manuscript keeps its
own form of page identifier: "F159A" in the Leningrad Codex, "83r" in the Aleppo Codex, "0073B"
in Cambridge Add. 1753 and "57a" in Evr. II B 55. "Folio" and "leaf" stay the words for the leaf
itself: a folio number, a count of folios or leaves, the two pages of one folio.

Published books and web sites often write "folio 57a". Ben, the same day: *"One more note
regarding phrases like "folio 57a". I think we should avoid them, but they are common in
existing references in published books and web sites. They should be taken to imply a
parenthesized meaning of "(folio 57)a""*, the A page of folio 57. A quotation or citation of
such a source keeps its wording, as a catalog's "fol. 78b" does where the catalog is cited;
this repository's own prose avoids the form.

The decision's [archived record](https://github.com/bdenckla/MAM-basics/blob/6d3426fda4176a9a69f948761490988d8ba43e25/doc/dual-agent-review-2026-09-26-turn-01-claude-update.md)
is item 4 of its first entry; it also says why Ben's first statement there is not quoted as exact.
The [base review](https://github.com/bdenckla/MAM-basics/blob/6d3426fda4176a9a69f948761490988d8ba43e25/doc/dual-agent-review-2026-09-26-turn-01-claude.md)
remains beside that update in Git history.

Swept on adoption: the maintained prose, skills and tool messages that called a page a folio
or a leaf. **Not** swept, and worth offering when touched: the generated Holman
UXLC-corrections page's "folio 035A" links, its "Holman cites folio …" notes and its
introduction's "folio link" (`py/py_render/uc_case_card.py` and `py/py_render/uc_html.py`);
the "folio col line" row label of the generated WLC a-notes full-record pages
(`py/py_wlc_a_notes/my_wlc_a_notes_full.py`); the generated goerwitz page's "folio 009B"
(`py/accgram/prose_ob_notes_gn.py`); the note of `holman/data/uxlc_atom_locations.json` that
`py/main_estimate_uxlc_locations.py` writes; and the note in
`evr-ii-b-55/evr-ii-b-55-page-index.json`. Receipts, among them the dated Holman research
records under `holman/doc/`, and external captures keep their words, and so does wording that
follows a source's own term or citation form: the "LC folio index" that `in/lci_recs.json`
compiles, the "folio references" of MAM's daf-and-amud citations such as `(8ב)`, and a
catalog's "fol." locators.

## A manuscript line is counted with its blank lines, and given both ways where that differs

Ben's decision, 2026-10-31: number a column's lines from its top, counting every ruled line, blank
lines included (his "cartesian" count). Where a layout defeats a plain count, keep the count and
add a description, in prose or in structured data. In his words: *"that doesn't mean the cartesian
system isn't still the best default, to be supplemented with sometimes-freeform descriptions,
sometimes-structured descriptions."* The page that prompted this was F094A: its column 1 has 27
lines of text and two gaps after open paragraphs, which Charles Loder's TEI counts as blank lines
17 and 25, in the height of column 3's 29 lines of text.

Where a blank line lies above the line named, give both counts: "line 13 including two blank lines
(line 11 if only non-blank lines are counted)", or "line 13/11 IB/NIB", IB including blank lines
and NIB not. Define IB and NIB once wherever a reader may not know them. A blank line has no
writing on it. A line holding only erased writing or only a Masorah note is not blank, and its
description says what it holds. Charles Loder's TEI, MAM-basics' Leningrad index and its line
data for other manuscripts count IB; the UXLC's change records count NIB.

## The dot of a Masoretic note is Unicode COMBINING DOT ABOVE

A Masoretic note has a dot above a letter that is a numeral or an abbreviation, as in ל̇, "nowhere
else", and כת̇, "written". Transcribe that dot with Unicode COMBINING DOT ABOVE, which the SBL Hebrew
manual calls the masorah or number dot (page 15; MAM-private's `sbl-hebrew-manual/` has a copy).
Unicode UPPER DOT is only for the extraordinary points of the Bible's text, as at Psalm 27:13 (page 14
of the manual). Where a digital source, such as the *Masora Thesaurus* in Accordance, has Unicode UPPER
DOT in a Masoretic note, change it too, and say so where the source is recorded (Ben, 2026-12-30).

Ben, 2026-12-30, of a page that had transcribed the dots of a note in BHS's margin: *"are you using
extraordinary dot above to transcribe the above-dot in BHS? If so, please use COMBINING DOT ABOVE
instead, and note this as a policy"*. He had already chosen that character for such dots on
2026-11-18, for a private OCR export, as MAM-basics#372 records.

Taamey D has no anchor for this dot, and so does not place it above its letter; MAM-basics#372 asks
for one. Until it has one, a letter with the dot keeps the font of the text around it.

## A Masoretic note's ל̇ חס̇ says one thing, and its ל̇ וחס̇ says two

Without a vav, ל̇ חס̇ says that a word's spelling is defective nowhere else. The word itself does
occur elsewhere, if the note is exact. Translate it "nowhere else defective", or where a reader needs
more, "nowhere else [is the spelling of this word] defective". Both are Ben's, of 2026-12-31. An
issue had "nowhere else, and defective", and he wrote: *"what really throws me is the "and defective"
after the comma, as if it were a separate comment on this word"*.

With a vav, ל̇ וחס̇ does say two things: the word occurs nowhere else, with any spelling, and here it
is defective. Translate it "nowhere else [does this word occur], and [it is] defective", by Ben's
decision of the same day. The same goes for ל̇ מל̇ and ל̇ ומל̇, with "full".

Translate the note that stands there, even where a count of the word shows that the other would have
fitted better, and say so beside it: some manuscripts do not keep the two apart. The English of MAM's
doc-notes has words of its own for the same distinction, "no other is defective" and "there is no
other, and it is defective", and keeps them. MAM-basics' `doc/masoretic-note-nowhere-else.md` has the
sources.

## Sheva, shewa, and `MUDGASH`

- **Use `sheva` only when the text stays close to a Unicode code point.** A short lowercase name
  derived from `HEBREW POINT SHEVA` uses `sheva`; one derived from `HEBREW POINT SHEVA NA
  MUDGASH` may use `sheva na`, `sheva-na`, or `sheva_na`, as the surrounding convention requires.
- **Use `shewa` for the abstract concept**, divorced from a particular Unicode character. The
  boundary can be ambiguous; decide from whether the immediate subject is a coded character or
  the abstract Masoretic or linguistic concept, and make the distinction explicit where it
  matters.
- **Treat this as an aspirational rule for new and touched text, not as a spelling sweep.** Do not
  sweep established prose, labels, identifiers, or generated artifacts from `shewa` to `sheva`
  or from `sheva` to `shewa` solely to conform to this rule.
- **`MUDGASH` and `mudgash` name Unicode code points; they do not describe the marks.** Use the
  word only when literally naming U+05C8 or U+05C9, whose full names are `HEBREW POINT SHEVA NA
  MUDGASH` and `HEBREW POINT DAGESH HAZAQ MUDGASH`. Do not put `mudgash` in a short display
  name, internal label, or semantic description.
- **For these two code points, ASCII internal labels use `sheva-na` and `dagesh-xazaq`.**
  These are Unicode-close names; they do not establish terminology for the abstract concepts.

## Qamats gadol and qamats qatan

In an edition or dataset that distinguishes the two sizes of qamats, as MAM's data, Koren, the
Simanim Tanakh and the Simanim Tiqqun all do, its two qamats vowels are the qamats gadol and the
qamats qatan. Never call the qamats gadol a "plain qamats" there, and never let a bare "qamats"
stand for either; a difference between them is a difference in qamats size. "Plain qamats"
describes a glyph, and names a vowel only where an edition is known not to mark qamats qatan, so
that every qamats is generic.

Ben, 2026-12-20, of a decision page's "plain qamats": *"in editions we know to (try to) make
qamats size distinction, there really isn't such a thing as a plain qamats. a plain qamats is a
qamats gadol in such editions. and all the editions in question here try to make qamats size
distinctions, so there is no such thing as a "plain qamats' in them: (MAM (well, really a dataset
not an edition, but that distinction doesn't matter here), Koren, SimTan, and SimTiq. In other
words "plain qamats" is a description of a glyph, which may be used in one of two ways: as a
generic qamats, in contexts (e.g. editions) known to not use qamats qatan, and the other way is as
qamats gadol."* Earlier that day, of a bare "qamats" that stood for a qamats qatan, he wrote: *"in
this context you could say that the differnce "flows from the difference in qamats size""*. He
added the rule here the same day: *"yes, Add this rule to the skill's terms"*.

**New and reworded text follows the rule; it is not a sweep.** Text already written, such as
maintained text that says "plain qamats" of MAM's data or of these editions, keeps its words until
it is next reworded. Ben chose that on 2026-12-20 over rewording such text at once.

## Conjunctive vav

Ben's decision, 2026-12-14: use **conjunctive vav** for the ordinary prefixed conjunction in
new and revised prose. Preserve the wording of quotations and exact source records.

## CGJ, never a bare "joiner"

Name U+034F **CGJ**, or COMBINING GRAPHEME JOINER, and any other joiner by its own name, such as
ZWJ. A bare "joiner" is ambiguous wherever more than one is in view, as MAM's CGJs and the UXLC's
ZWJs were in the Taamey D 1.1 work of 2026-10-28. Ben, that day: *"If you mean CGJ, say CGJ, not
"joiner"."*

## Ungrammatical verses and checker statuses

Use “ungrammatical verse” as the umbrella while preserving the distinct `error`, `no_parse`,
and `illegal_mark` statuses. Existing oddball identifiers remain compatibility identifiers.

## Possessives of Hebrew words

Rephrase a possessive when an English apostrophe and s would attach to a Hebrew word in Hebrew
letters or romanization. For the Koren note, Ben chose “on the authority of רוו״ה” on 2026-12-12.
Choose the construction that reads naturally in each sentence. Preserve literal quotations.

## Plurals of romanized Hebrew words

Do not pluralize romanized Hebrew words with English suffixes or Hebrew plural endings in
authored prose. Pluralize an English noun instead: "three alef letters", "two meteg marks",
"two tsinnor accents", "two qere words", or "aliyah portions". The noun must fit the sentence;
a lint's default suggestion does not settle the noun a sentence needs. Preserve literal
quotations, source titles, technical identifiers and data strings. Ordinary English words and
names are not subject to a blanket suffix replacement. Repository-specific exceptions,
including MAM-basics' entire Yeivin ITM adaptation, remain in force.

Ben's choice, 2026-10-13: use `parashot`, rather than `parashiyot`, when using the Hebrew plural
in our own prose. This accepted plural is an exception to the general English-noun preference.
Quotations and adaptations preserve whichever spelling they use.

**Default nouns.** On 2026-10-13 Ben asked for one default noun for each thing, to use where
nothing favors another noun, and on 2026-10-14 he approved these principles and this table.
A row whose source is "Ben" states a choice he made himself on 2026-10-13, while the table was
being drafted; the other rows were proposed for his approval.

1. **Avoid the plural when a singular reads naturally.** Ben's example: "It is sometimes hard
   to tell a dexi from a meteg."
2. **Otherwise use the thing's default noun from the table.**
3. **Written signs.** The default noun is still correct when the sentence is about the written
   signs: "the first two pataḥ vowels are shifted late", "two qamats vowels and pashta".
   "Marks" also works there. When a plural pairs accents or vowels with other marks, "dexi
   accents and meteg marks" is right, and "dexi marks and meteg marks" is fine if it reads
   better. "Marks" is required when the plural counts signs that are not separate accents: a
   tsinnor and its stress helper are two tsinnor marks but one accent, while "two adjacent
   tsinnor accents" means two real accents.
4. **Do not let the noun leave a homonym ambiguous**, which Ben called "rarely, if ever wanted".
   Segol takes "segol accents" or "segol vowels", not "segol marks". Geresh and gershayim take
   "accents" as accents and "marks" as punctuation.
5. **An acceptable noun already in place can stay**, especially where changing it would mean
   many diffs; the default governs new and rewritten text. Ben, of oleh and yored: *"if there is
   existing prose saying 'yored accents' all over a file that we don't want a zillion diffs in,
   it could be left alone."*

| Thing | Default noun | Also fine | Source |
| --- | --- | --- | --- |
| Letters, final forms included | letters | | |
| Accents: deḥi, tsinnor, revia, zaqef, pashta, qadma, tevir, geresh, telisha, pazer, munaḥ, merkha, mahapakh, darga, azla, yetiv, atnaḥ, segolta, shalshelet, tipeḥa, oleh veyored, tsinnorit, silluq and the rest | accents | | Ben: "dexi accents" |
| Legarmeh | marks | | Ben |
| Oleh or yored alone, the parts of oleh veyored | marks | accents | Ben |
| Segol | segol accents or segol vowels | | Ben |
| Pataḥ, qamats, tsere, qubuts, shuruq, ḥataf vowels | vowels | | |
| Ḥiriq | vowels or dots, equally | | Ben |
| Ḥolam, ḥolam ḥaser, ḥolam male | dots | | Ben |
| Sheva | marks | | a silent sheva marks no vowel |
| Meteg | marks | | |
| Shin dot, sin dot | dots | | Ben |
| Dagesh, mappiq | marks | dots | Ben, for "dots" |
| Rafeh, varika | marks | | |
| Maqaf, paseq, sof pasuq, inverted nun, and geresh or gershayim as punctuation | marks | | |
| Pasoleg | marks | stroke, for technical pen-on-ink description | Ben |
| Ketiv, qere | words, or atoms where the distinction from chanted words matters | forms, as in "the ketiv form of this word has a yod after ..." | Ben |
| Masorah | notes | | |
| Aliyah | portions | | `notes_on_aliyot` keeps `aliyot` by Ben's exception |
| Parashah | parashot | | Ben |
| Setumah, petuḥah | sections | | |
| Ḥilluf | variants | | |
| Ta'am | accents | | |

**Shuruq and shuruq dot.** The table's shuruq is a vav plus its shuruq dot; the shuruq dot is
the mark alone, and *"a shuruq dot is not any kind of vowel, under or otherwise"* (Ben,
2026-11-03). Keep a ḥolam male, a vav plus its ḥolam male dot, apart from the ḥolam male dot in
the same way; that dot is not any kind of vowel either. Ben, the same day: *"Both you (Claude)
and Codex constantly confuse 'shuruq' (vav plus shuruq dot) with shuruq dot."* A Claude session
made the confusion both ways that day. Its table of the letters before stress helpers gave a
vav the vowel "shuruq", as if the dot were a vowel point on it. It then read Ben's ruling on
the dot as a reason to take shuruq out of this table's vowels.

**Stroke.** Ben, 2026-10-13: *"Any straight mark can be referred to as a stroke, in the context
of describing a manuscript. But it can also be described as a mark, whether in manuscript or
typographic (screen or paper) form. narpas stroke, legarmeh stroke, silluq stroke, meteg stroke,
even merkha stroke, dexi stroke, etc. But I would rarely see need to call any of these strokes
unless discussing very technical pen-on-ink issues like 'the stroke appears to widen towards its
top'"* Narpas is MAM-basics' short name for narrow-sense paseq.

**Ketiv and qere.** Ben, 2026-10-13: *"I would prefer 'words' where meaning is either clear
(chanted words vs atoms) or ambiguity (clarity) is not important, atoms where that distinction is
important."* Of "reading": *"Reading is okay but I'm not sure it is ever better than word, atom,
or even form."* His words of 2026-11-17 supersede that, so the table no longer lists "readings"
among the nouns also fine for ketiv and qere. Those words and his wider objection to "form" are
recorded under “Never the noun "reading"”.

MAM-basics' plural lint, `py/mb_cmn/hebrew_name_plurals.py`, suggests these default nouns on
rendered pages, as its `doc/hebrew-name-plurals.md` describes.

## Atnaḥ in authored prose

Ben's decision, 2026-10-21: use **atnaḥ** in authored prose. Reserve **ETNAHTA**
for literal Unicode-name quotations such as HEBREW ACCENT ETNAHTA. Preserve
source quotations and technical identifiers.

## Tipeḥa and tarḥa depend on the verse's accent system

Use **tipeḥa** in prose accentuation and **tarḥa** in poetic accentuation. Do not
name a poetic mark tipeḥa merely because Unicode calls U+0596 HEBREW ACCENT TIPEHA.
Determine the system of the verse, not just its book: Job's narrative frame uses
prose accentuation. Literal Unicode names and source quotations remain exact.

## Zaqef where brevity matters

Ben's decision, 2026-10-21: in headings, compact labels, and other places where
brevity matters, use **zaqef** with **qatan** implicit. Name **zaqef gadol** explicitly
where it applies. For example, write "zaqef–revia" rather than "zaqef qatan–revia".
Keep full names when they clarify a contrast, and preserve literal quotations,
Unicode names and technical identifiers.

## Gerstar where brevity matters

Ben, 2026-11-26: *"We frequently refer to "geresh or gershayim" as "gerstar" or "ger-star"; feel
free to do so for brevity (explaining it the first time it is used in any given document)"*. He
prefers the spelling **gerstar**, without a hyphen (Ben, the same day: *"gerstar (no hyphen)
preferred"*). So "gerstar" may stand for "geresh or gershayim", as in "a gerstar followed by
darga and tevir", once a document has explained it at its first use. accgram's almost-errors
page, the UXLC features-of-interest pages and Taamey D's `@gerstar_tg` class already use it.

## Transliteration (accgram)

Ben's rendered-prose choices, 2026-10-13: use `qere`, `aliyah`, `parashah`, and `masorah`,
rather than `qeri`, `aliya`, `parasha`, and `masora`, in our own prose. Retain literal source
wording, external work titles, technical identifiers and the repository's adaptation exceptions.
This choice does not start a sweep of other transliteration variants.

Ben's choice, 2026-10-14: use `rafeh` in authored prose. Retain `RAFE` when
citing the Unicode name, as in `U+05BF HEBREW POINT RAFE` or `Unicode RAFE`.

Ben's choice, 2026-11-14: romanize MAM's פשוטה, the name of Genesis 35:22's `cant-alef`
strand, as `peshutah`, rather than `pashut` or `pashutah`. MAM's column heading הטעמה "פשוטה"
makes the name a feminine adjective, so it keeps the final `-ah`, as `midrashit` keeps the
ending of הטעמה "מדרשית"; and its first syllable has the feminine's shewa, as in `setumah`,
`qetannah` and `gedolah`. CLC's and accgram's visible labels keep the romanization rather than
Hebrew letters (Ben, the same day).

Ben's choice, 2026-11-18: transliterate qof as `q`, as in "Miqraot Gedolot", rather than "Mikraot
Gedolot". Ben, of a draft that said "Mikraot": *"I prefer Miqraot to Mikraot, as in general I prefer
to transliterate qof with a q. Unless you have specific reason to use 'k' here."* Like the choices
above, it applies to new and touched text and starts no sweep. A work's title keeps its own
spelling: the English title of מקראות גדולות הכתר is "Mikra'ot Gedolot Haketer", with k, as
“Never a bare "the Keter edition"” says.

Ben's decision, 2026-12-22: a romanized term doubles a letter that has dagesh ḥazaq in the Hebrew
term, as in `mappiq`, `silluq`, `illuy`, `tsinnor` and `qetannah`. Two settled spellings are
exceptions: `maqaf` and `qubuts`.

Ben's decisions of the same day, for our own text: `telisha gedolah`, `telisha qetannah`, `shalshelet
qetannah`, `qarney parah`, `ḥolam male`, `gaʿya`, and `maqaf`, never `maqqef`. The coded point is
`sheva`, never `shva`. Quotations, and other sources' names that our code matches, keep their own
spellings.

Tet and tav both use plain `t`/`T` in Ben's transliteration; do not introduce ṭ/Ṭ.

Ben, 2026-12-30, of “tījān” in the English doc-notes: *"I don't like the over-bars in tījān, i.e. I
don't like the technical transliteration style."* So no transliteration of ours has a bar over a
vowel. The name of the Yemenite codices stays in Hebrew, as תיג׳אן, with a hover that says what they
are. MAM-basics' `doc/english-translation-decisions.md` has the rest.

- **ḥet (ח) is never `h`.** ASCII **`x`/`X`** almost everywhere hand-written — identifiers
  (`DEXI`, `MUNAX`, `TARXA`) and free-text comments/docstrings (`dexi`, `munax`, `tarxa`). Real
  Unicode **ḥ** is reserved for string-literal *values* that flow to rendered output or test
  expectations. Issue #13 (closed) established the never-`h` rule and **already deprecates**
  `munah`/`tarha` itself, in a blockquote marked "Refinement (supersedes an earlier draft)" — the
  h-forms appear there only as the thing being retired, not as a live target. Do not read that
  paragraph as a competing standard.
- **ḥ is the precomposed single codepoint U+1E25** (NFC), since #49 (2026-07-01). This is the one
  place #13's text is genuinely out of date: its body requires the **decomposed** `h` + U+0323
  form, and step 3 of its proposed approach was to normalize precomposed ḥ *to* decomposed. #49
  inverted that. `test_no_decomposed_composites_tree_wide` catches regressions.
- The h-forms that survive in the tree are all deliberate and individually tagged
  **`# translit-ok`** — meta-cites that name a spelling in order to reject it, external UXLC
  vocabulary keys, Unicode codepoint names, and finding-aid citations of a source's own spelling.
  `tests/test_transliterations.py` (#26) is the lint that enforces the denylist and honours those
  pragmas. Before "fixing" an `h`-form, check for the pragma and the reason on the line.
- **Keep the kaf**: `merkha` (not `merka`), `mahapakh` (not `mahpak`).
- **`tsinnor`** — never `sinnor` (the grammar's internal nonterminal spelling, which leaks) and
  never `tzinnor` (Breuer's English-translation spelling). `tsinnorit` stays distinct.
- **`oleh veyored`**, two words, with v for vav, never `weyored`: our names reflect modern
  pronunciation (Ben, 2026-12-22).
- **Breuer quotes**: render the accent name in the repo-standard spelling wrapped in **square
  brackets** to flag the divergence — `"[deḥi]"` for his "dekhi"; inside a `#`/docstring context
  use the ASCII form in brackets, `"[dexi]"`.
- Names are single-sourced as `ROM_*` constants in `printed_decalogue_strands.py`; do not retype
  the spellings inline. `tests/test_transliterations.py` (#26) guards them tree-wide.
- Unrelated X: the scanner's base-letter placeholder `accent_marks.LETTER` is **alef (א)**, not
  `"X"`. Do not reintroduce `X` or a display-conversion step.
