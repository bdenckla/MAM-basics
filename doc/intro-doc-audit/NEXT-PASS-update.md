# Later status for the cached audit boundary register

State: open; first entry 2026-10-16

## 2026-10-16 — Ben-authorized main integration and continuation

The base's passages saying that no main integration is authorized and that the
research remains isolated describe its earlier boundary. Ben explicitly authorized
integrating this audit into MAM-basics main and requested a local continuation
runbook on 2026-10-16. [RUNBOOK.md](RUNBOOK.md) is the current guide; the original
source snapshot, proposals and substantive decisions remain preserved.

Subsequent authorized history research is recorded separately in the history
plans, results and literal sources. All 94 applicable cases have dispositions,
including explicitly inconclusive cases. The current completion and follow-up
inventories supersede earlier checkpoint totals, without certifying every reading.

This integration authorizes no source-data edits, deployment or further external
submission. The separate index-label and issue-writing-policy branches are outside
its scope. Open the main checkout's sibling [review.html](review.html) rather than
relying on the original temporary checkout path.

## 2026-10-17 — Wikisource links and submitted proposals

Ben asked that every review entry link to Hebrew Wikisource; each quoted passage
now links to the live page at the heading above it, or at its verse
([RUNBOOK.md](RUNBOOK.md)). He then authorized issues for every approved
proposal: #311 (the appendix's date) and #312 (the Job 9:10 reference), and
#313–#324 for the twelve corrections approved earlier. Each
decision record in [adjudications.json](adjudications.json) holds its issue and
Ben's authorization; no proposal was then applied. Proverbs 30:17's ḥataf addition
then still awaited Ben's review.

## 2026-10-18 — the Introduction's note templates

Ben asked that every `{{נוסח}}` call in the Introduction take the chapter pages'
form, the note as parameter 2 written `2=`. The Wikisource bot's new `intro` mode
made the six edits on chapters 2, 3 and 4 (`py/ws/ws_bot_edit_history.md`), the
mirror was refreshed, and #323's before and after now show the `2=` form. The
audit's snapshot quotations are unchanged.

## 2026-10-29 — five proposals applied

On 2026-10-19 skadish1 reported five of the submitted proposals done, each with a
link to the Wikisource revision that made it: #311 (revision 3092644), #312
(3092653), #313 (3092656), #314 (3092657) and #315 (3092658). The Introduction
mirror holds the first two from `0cb9332a` and the chapter mirror the other three
from `fd0d1b1d`, both of 2026-10-28; chapter 1's mirrored revision, 3095761, is
later than 3092653 and keeps the change. #313's quotation was applied without the
optional masorah circle. skadish1 closed #314 and #315 on 2026-10-19, and a Claude
session closed #311–#313 on 2026-10-29 at Ben's request. Ben approved recording the
applications here the same day: “Yes, record them”.

Each of those five decisions in [adjudications.json](adjudications.json) now holds
its application, and its case in [review.html](review.html) shows the applied text
after the proposal. The review build checks each applied text against the mirror
commit that holds it. The other nine proposals, #316–#324, were then still recorded
as unapplied, and the audit's snapshot quotations are unchanged.

The same Introduction refresh corrected the spelling of Westminster in a heading of
the Westminster page, and the review build stopped there. `RENAMED_HEADINGS` in
`py/intro_doc_audit/human_review.py` now maps the snapshot heading to its current
text for that page's links.

## 2026-10-29 — four more proposals applied

Later that day skadish1 reported four more of the submitted proposals done, each
with a link to the Wikisource revision that made it: #321 (chapter 3, revision
3098995), #322 (chapter 2, 3098993), #323 (3098992) and #324 (3098991). A Claude
session checked each revision against its issue and closed the four issues at
Ben's request. The Introduction mirror holds chapter 2 at revision 3099100 and
chapter 3 at the later revision 3099123 from `f82138dd`. Ben approved recording
the applications the same day, answering a plan that recommended it: “Yes, as
recommended”.

#321, #322 and #324 were applied exactly as proposed. #323 went further: the
layout example's whole verse now copies MAM's Proverbs 30:19, whose note gives the
printed editions' word pair with a space, and a footnote in section עולה ויורד had
the maqaf form at the audit's snapshot. Its application record declares the
context of each occurrence of the old and the new word pair, and the review build
checks that every occurrence lies in one of them. Nine proposals are now recorded
as applied, #311–#315 and #321–#324.

#316–#320 were then still recorded as unapplied. The same refresh took chapter 3's
revision 3099123 and chapter 5's revision 3099114, which add Genesis 30:27 and
2 Samuel 8:10 to their ḥataf lists as #320 and #318 propose; skadish1 reported
both done later on 2026-10-29, and the last 2026-10-31 entry below records their
applications.

## 2026-10-31 — the page served from gh-pages

Ben asked for an overall issue to track the possible issues this audit raised, pointing
to its overall document, and asked that the document, being HTML, be served from
gh-pages: “it doesn't need to be "official" in particular it doesn't need a link-path
to it from gh-pages/index.html, i.e. it should be an "orphan" that you need to know its
URL and that is the only way to get to it”. The `review` subcommand now also writes
`gh-pages/intro-doc-audit/index.html`, served at
<https://bdenckla.github.io/MAM-basics/intro-doc-audit/>. It differs from
[review.html](review.html) only in its font path and in linking this directory's notes
on GitHub, and no other page links to it. For this one page, this supersedes the base's
exclusion of gh-pages edits; the site changes only when Ben dispatches the Pages
workflow. #346, filed the same day with Ben's approval, is the overall issue for the
page's open discrepancies and questions.

## 2026-10-31 — two more proposals applied

A Claude session checked Avi's revisions against #318 and #320 and closed both at
Ben's request. Revision 3099114 of chapter 5 adds 2 Samuel 8:10 to the Samuel list,
and revision 3099123 of chapter 3 adds Genesis 30:27 to the Genesis list, each after
the entry its proposal names and with its heading's count raised by one, exactly as
proposed. Ben then asked that the applications be recorded: “File + record 318/320”.
Each decision in [adjudications.json](adjudications.json) now holds its application,
checked against `f82138dd`, the mirror commit that holds both revisions. Because an
added entry lands away from the heading shown with it, these two records set
`mirror_check` to `full-list`: the build requires the mirror to hold each decision's
whole proposed list once and its snapshot list nowhere. Eleven proposals are now
recorded as applied: #311–#315, #318 and #320–#324.

The same reports answer the other two additions: “Song of Songs 1:6 does not belong,
the hataph is not in AC” (#317) and “Numbers 10:9 is not relevant” (#319). Both
issues were then still open, and the next entry records their closing. #316, #317
and #319 remain recorded as unapplied.

## 2026-10-31 — two proposals declined, and Proverbs 30:17 not planned

On 2026-10-29 skadish1 also answered on the two issues themselves, declining both
additions: “Song of Songs 1:6 does not belong, the hataph is not in AC.” (#317) and
“Num 10:9 does not belong here. It is off-topic, because it is a "typo" in LC that has
nothing to do with showing that a shewa is vocal.” (#319). Ben decided on 2026-10-31:
“Close issues 317 and 319 as not planned.” A Claude session closed both that day, and
their decisions in [adjudications.json](adjudications.json) now record each reply and
the closing. Both stay unapplied.

Proverbs 30:17, the one all-book ḥataf candidate Ben had not yet decided, has no issue.
Ben decided the same day that it is not planned either, citing the reasoning of Avi's
answer for Song of Songs 1:6: “So let's just close it as "not planned", citing that
reasoning.” Its decision, `PROV-30-17-BEN-20261031`, proposes no change, so its proposed
quotation is its current heading, and the review now lists the case under Reviewed.
[all-books-hataf.md](all-books-hataf.md) gives the doc-note evidence. Fifteen cases now
have recorded Ben decisions, and eleven proposals remain recorded as applied.

## 2026-12-13 — three wording approvals

Ben approved the three proposed wording corrections in the audit session on
2026-12-13. [Adjudications](adjudications.json) gives each exact edit and the
audit page shows the frozen and proposed wording. The three decisions bring the
audit to eighteen Ben-reviewed cases.

- At [Leviticus 7:22](review.html#LEV-7-PARASHAH-LOCATOR), the proposal cites
  verse 28 as the start of the second open section. The note in chapter revision 2990921
  quotes the opening at 7:28–29 and points to 7:27. The same chapter puts
  the section marker before verse 28.
- At [Deuteronomy 28:27](review.html#DESCRIPTION-DEUT-28-27), the proposal names
  tet in the doc-note’s missing-dagesh clause. Chapter revision 3079374 still calls
  the letter tav in that clause. The quoted qere and Introduction revision
  3101873 identify tet.
- For [Genesis 36:13](review.html#GEN-36-13), the proposal names munaḥ in the
  Introduction’s description of its quotation. Introduction revision 3101873 still names
  merkha. The corresponding doc-note correction is already reflected in
  chapter revision 3099490 and was verified in
  [issue 354](https://github.com/bdenckla/MAM-basics/issues/354#issuecomment-6576728828).
  WLC 4.22 transcribes the two munaḥ marks. The Leningrad Codex image
  remains unverified here.

At Ben’s request, Codex opened and verified three GitHub issues for Avi on
2026-12-13. [Issue 383](https://github.com/bdenckla/MAM-basics/issues/383)
covers the Leviticus 7:22 locator,
[issue 384](https://github.com/bdenckla/MAM-basics/issues/384) covers the
Deuteronomy 28:27 letter name, and
[issue 385](https://github.com/bdenckla/MAM-basics/issues/385) covers the
Genesis 36:13 accent name in the Introduction. The audit records the approval
to open each issue and the verified issue link. The three proposals await
Wikisource edits.

## 2026-12-13 — four wording issues and a verified closure

Ben approved recording these five dispositions and opening four issues for
Avi in one reply, “Yes, I approve of all of those actions”. The review holds
22 Ben-reviewed cases, including the Psalm 53:6 confirmation request. The four
proposals await Avi’s review. The frozen quotations and earlier adjudications
retain their original evidence.

- [EX-7-13-METEG-QUOTATION](review.html#EX-7-13-METEG-QUOTATION) is fixed.
  [Revision 3098988](https://he.wikisource.org/w/index.php?diff=3098988&oldid=2987644)
  deleted the contradictory parenthetical quotation and kept the statement about
  light meteg on yod. The chapter mirror first took the edit at
  [9302dcf8](https://github.com/bdenckla/MAM-basics/blob/9302dcf8ec09bcf6e0638da25951a1905e265337/in/mam-ws/A2-Exodus.json#L263)
  and still holds revision 3098988. The audit links the
  [closure of issue 327](https://github.com/bdenckla/MAM-basics/issues/327#issuecomment-6500100272).
  [EXOD-7-13-SCOPE](review.html#EXOD-7-13-SCOPE) still asks about attribution.
- [PS-53-6-LETTER-NAME](review.html#PS-53-6-LETTER-NAME) asks Avi to confirm
  yod and the final he in [issue 386](https://github.com/bdenckla/MAM-basics/issues/386).
  [Chapter revision 3099295](https://he.wikisource.org/w/index.php?oldid=3099295)
  still names resh. [Revision 2715106](https://he.wikisource.org/w/index.php?diff=2715106&oldid=2707692)
  added the clause while moving the encoded oleh mark from final he to yod.
  The [Introduction’s Aleppo quotation at revision 3101874](https://he.wikisource.org/w/index.php?oldid=3101874#%D7%A2%D7%95%D7%9C%D7%94_%D7%95%D7%99%D7%95%D7%A8%D7%93)
  encodes the mark on the final he. The proposal leaves confirmation of the
  description in both codices and the three cited editions to Avi.
- [DESCRIPTION-NUM-22-23](review.html#DESCRIPTION-NUM-22-23) proposes
  naming dalet and preserving uncertainty in
  [issue 387](https://github.com/bdenckla/MAM-basics/issues/387).
  [Introduction revision 3101873](https://he.wikisource.org/w/index.php?oldid=3101873)
  names bet and states the omission categorically.
  [Chapter revision 2947571](https://he.wikisource.org/w/index.php?oldid=2947571)
  adds the uncertainty and the report of a blurred dot,
  [2947628](https://he.wikisource.org/w/index.php?oldid=2947628) names dalet, and
  [2990907](https://he.wikisource.org/w/index.php?oldid=2990907) keeps both.
  The photograph remains unverified here.
- [SONG-2-17-ACCENT-NAME](review.html#SONG-2-17-ACCENT-NAME) proposes naming
  qadma in [issue 388](https://github.com/bdenckla/MAM-basics/issues/388).
  [Chapter revision 2705681](https://he.wikisource.org/w/index.php?diff=2705681&oldid=1379873)
  added the name pashta. [Revision 2988377](https://he.wikisource.org/w/index.php?oldid=2988377)
  still names pashta in the parenthesis and qadma in the report about Breuer.
  MAM body text and [Introduction revision 3101874](https://he.wikisource.org/w/index.php?oldid=3101874)
  support qadma. The retained history bounds the Introduction’s correction
  between May 2023 and revision 3087740.
- [SHARED-EXPLANATIONS-SONG-4-16](review.html#SHARED-EXPLANATIONS-SONG-4-16)
  proposes naming zayin in [issue 389](https://github.com/bdenckla/MAM-basics/issues/389).
  [Introduction revision 3101065](https://he.wikisource.org/w/index.php?oldid=3101065)
  names lamed. Its Leningrad quotation agrees with
  [chapter revision 2988379](https://he.wikisource.org/w/index.php?oldid=2988379).
  The dagesh distinguishing MAM body text from that quotation is in zayin,
  as in the [2016 import](https://he.wikisource.org/w/index.php?diff=671303&oldid=404985).
  The earliest retained matching Introduction revision,
  [2707149](https://he.wikisource.org/w/index.php?oldid=2707149), already names
  lamed. The manuscript pointing remains unverified here.

## 2026-12-15 — Ecclesiastes verification and two Introduction proposals

- [Ecclesiastes 1:17](review.html#ECCLESIASTES-1-17-SPELLING-DESCRIPTION) is fixed on Wikisource.
  Ben approved the spelling description on 2026-12-14. Avi’s
  [revision 3108478](https://he.wikisource.org/w/index.php?diff=3108478&oldid=2988393)
  says both ḥolam sites in the Leningrad quotation have a vav. A Codex session
  verified the edit and
  [closed issue 394 as completed](https://github.com/bdenckla/MAM-basics/issues/394#issuecomment-7736938810).
  The chapter mirror still has revision 2988393, so verification against a
  committed mirror remains pending. The Introduction’s
  [separate Leningrad Masorah question](review.html#SPELLING-SOURCE-ECCLESIASTES)
  remains open.
- [Daniel 2:17](review.html#DAN-2-17) is filed in
  [issue 395](https://github.com/bdenckla/MAM-basics/issues/395). Ben approved
  removing the meteg from the dalet in the Introduction’s Leningrad quotation.
  [Revision 2821664](https://he.wikisource.org/w/index.php?diff=2821664&oldid=2760064)
  made that correction in the chapter. The physical pointing in Leningrad remains
  unverified.
- [Psalm 150:3](review.html#PS-150-3-HATAF) is filed in
  [issue 396](https://github.com/bdenckla/MAM-basics/issues/396). Ben approved
  giving the first Aleppo quotation in the Introduction’s list ḥataf pataḥ under
  the first lamed, following the
  [doc-note correction in revision 2995847](https://he.wikisource.org/w/index.php?diff=2995847&oldid=2988302).
  Entry [2] already agrees with its doc-note. The words in MAM use sheva with
  a varika in both occurrences.

## 2026-12-15 — Psalm 57:9 Introduction proposal filed

[Psalm 57:9](review.html#PS-57-9-ALTERNATIVE) is filed in
[issue 397](https://github.com/bdenckla/MAM-basics/issues/397). Ben approved asking Avi whether the
Introduction’s uncertain Aleppo alternative should have tarxa and merkha as
in the doc-note. The November 2024 Introduction and the March 2025 doc-note
both give deḥi and merkha. On 9 November 2025 the doc-note revised the name and
its encoding to tarxa and expanded the reference to Breuer’s discussion of the
two conjunctives before revia.
The October 2026 Introduction revision still gives deḥi and merkha, as does
[revision 3108507](https://he.wikisource.org/w/index.php?oldid=3108507), checked before filing.
The issue asks whether the Introduction meant to retain a separate possibility
for Aleppo. The pointing in both codices remains unverified here.

The [umbrella comment](https://github.com/bdenckla/MAM-basics/issues/346#issuecomment-7745211893) links all four filings.

## 2026-12-15 — Psalms and Daniel comparisons

The frozen case panels keep their original sources. This pass compared those
panels with the saved Introduction revisions 3108505, 3108506 and 3108507,
and with the verse pages and their doc-note views checked on 2026-12-15.
The revision numbers for the verse chapters identify the source of the
doc-notes included in those views.

- [PS-17-14-MAQAF](review.html#PS-17-14-MAQAF) remains inconsistent across
  the Introduction and the doc-note. Chapter 2 quotes two Leningrad
  alternatives with a space and says there is no maqaf. Chapter 4 quotes
  those alternatives with maqaf. The doc-note attributes its corresponding
  quotations with maqaf to the transcriber and to Dotan, and says Koren
  has the transcriber's accentuation with a space. WLC 4.22 and UXLC 1.0
  have merkha and a space. UXLC 2.6 has two meteg marks and maqaf, as
  the doc-note attributes to Dotan. (Until 2026-12-26 this entry called
  that version “UXLC 3.9”, which does not exist. The name is evidently a
  misreading of the folder name `in/UXLC-39/`, which the folder's row in
  `DATA-LICENSES.md` explains. UXLC 2.5 still had merkha and a space.)
  Daniel Holman's inspection for UXLC
  change 2026.08.05-49 reports a clear maqaf on Leningrad page F368A
  and gives the same account of Dotan. The available Leningrad image did
  not independently settle the mark for this pass. The extra first alternative
  in [L-CANDIDATE-PS-17-14](review.html#L-CANDIDATE-PS-17-14) remains an
  attribution question. The note supports that accent pattern in other
  manuscripts, and chapter 4 marks the Leningrad attribution as possible.
  [Introduction chapter 2](https://he.wikisource.org/w/index.php?oldid=3108505) ·
  [Introduction chapter 4](https://he.wikisource.org/w/index.php?oldid=3108506) ·
  [Psalm 17 chapter revision](https://he.wikisource.org/w/index.php?oldid=3108070) ·
  [UXLC change record](../../in/UXLC-misc/all_changes.json#L45238) ·
  [Leningrad image](../../gh-pages/wlc/accgram/img/LC-Ps-17v14.png)
- [PS-31-12-HATAF](review.html#PS-31-12-HATAF) remains inconsistent. Chapter 2
  puts the atom in its list of examples without an Aleppo ḥataf after
  secondary merkha. Both chapter 5's Aleppo quotation and the verse's
  doc-note give ḥataf pataḥ under shin. MAM body text has sheva with a
  varika. The Aleppo photograph remains unverified.
  [Introduction chapter 2](https://he.wikisource.org/w/index.php?oldid=3108505) ·
  [Introduction chapter 5](https://he.wikisource.org/w/index.php?oldid=3108507) ·
  [Psalm 31 chapter revision](https://he.wikisource.org/w/index.php?oldid=3101086)
- [PS-108-3-ALTERNATIVE](review.html#PS-108-3-ALTERNATIVE) remains inconsistent
  in the accent assigned to ayin in the alternative. The Introduction names
  and encodes deḥi. The doc-note names and encodes tarxa; it cites Breuer on
  tarxa and merkha before revia and cites the Jerusalem Crown and Mechon Mamre
  for the combination. Both sources prefer deḥi with meteg and express
  uncertainty about the alternative. The Aleppo photograph remains unverified.
  [Introduction revision](https://he.wikisource.org/w/index.php?oldid=3108507) ·
  [Psalm 108 chapter revision](https://he.wikisource.org/w/index.php?oldid=2988260) ·
  [Parallel Psalm 57:9 issue](https://github.com/bdenckla/MAM-basics/issues/397)
- [PS-108-11](review.html#PS-108-11) retains the sign encoded with the tipeḥa
  character on yod. Both the verse and the doc-note's quotation attributed to
  Breuer have deḥi. The matching report about the displaced ḥiriq and the
  shared question about dagesh in nun identify the intended comparison. The
  note reports that the photograph is blurred and questions Breuer's dagesh;
  the photograph remains unverified here.
  [Introduction revision](https://he.wikisource.org/w/index.php?oldid=3108507) ·
  [Psalm 108 chapter revision](https://he.wikisource.org/w/index.php?oldid=2988260)
- [DAN-5-7](review.html#DAN-5-7) retains an extra yod after nun in the
  Introduction's quotation of the Leningrad ketiv. The note's Leningrad
  ketiv at 5:7 and the parallel note at 5:29 have the same spelling without
  that yod. The qere has the yod and agrees across sources. The placement
  of vav in MAM's selected ketiv is a separate spelling difference. The
  Leningrad photograph remains unverified.
  [Introduction revision](https://he.wikisource.org/w/index.php?oldid=3108506) ·
  [Daniel 5 chapter revision](https://he.wikisource.org/w/index.php?oldid=2988417)
- [DAN-7-9-SELECTION](review.html#DAN-7-9-SELECTION) still has opposite
  selection stars in the two Introduction lists. The unusual-spellings list
  and MAM body text select the spelling with one yod. The difficult-decisions
  list stars the two-yod spelling attributed to Leningrad in the doc-note.
  At the nearby [Daniel 7:15 case](review.html#SPELLING-SPECIMEN-DANIEL),
  both lists agree with MAM's selected spelling. The merkha on the rejected
  spelling differs from Breuer's munaḥ in the doc-note, and the Introduction's
  decision list supplies no source attribution for that specimen. The accent
  difference does not establish a separate contradiction.
  [Introduction revision](https://he.wikisource.org/w/index.php?oldid=3108506) ·
  [Daniel 7 chapter revision](https://he.wikisource.org/w/index.php?oldid=3079366)
- [ALL-HATAF-PS-17-14-SOURCE](review.html#ALL-HATAF-PS-17-14-SOURCE) is resolved
  in [issue 347](https://github.com/bdenckla/MAM-basics/issues/347). The
  revised list includes both occurrences and its footnote explains the use
  of additional manuscripts where Aleppo does not survive. The update leaves
  a count mismatch in [ALL-HATAF-LIST-COUNTS](review.html#ALL-HATAF-LIST-COUNTS).
  The current Psalms heading says 172 and the list has 173 entries. Judges
  and Chronicles still have 23 and 63 entries under headings of 24 and 61.
  [Introduction revision](https://he.wikisource.org/w/index.php?oldid=3108507)

The earlier Daniel 2:17 and Psalm 150:3 proposals are fixed on Wikisource.
Ben authorized closure after the verification of Introduction revisions
[3108506](https://he.wikisource.org/w/index.php?oldid=3108506) and
[3108507](https://he.wikisource.org/w/index.php?oldid=3108507). Their application
records still await a committed mirror that holds the changes.
[Daniel 2:17 closure](https://github.com/bdenckla/MAM-basics/issues/395#issuecomment-7740639026) ·
[Psalm 150:3 closure](https://github.com/bdenckla/MAM-basics/issues/396#issuecomment-7740645487)

## 2026-12-15 — Psalm 57:9 Introduction correction applied

The Introduction’s uncertain Aleppo alternative now has tarxa and merkha,
matching the Psalm 57:9 doc-note. Avi named both accents and moved the
parenthetical in [revision 3108545](https://he.wikisource.org/w/index.php?diff=3108545&oldid=3108507).
Ben offered to correct the pointed alternative, and Avi accepted in
[issue 397](https://github.com/bdenckla/MAM-basics/issues/397#issuecomment-7747991083).
Ben’s bot then saved [revision 3108576](https://he.wikisource.org/w/index.php?diff=3108576&oldid=3108545).
The revision’s only source change is the accent on ayin in the alternative.
The entry preserves the starred preferred pointing, the uncertainty and the
parenthetical as Avi left them. The Introduction mirror holds revision 3108576.

## 2026-12-21 — Deuteronomy 6:21 correction applied

[Deuteronomy 6:21](review.html#deuteronomy-leningrad-spelling) is recorded as applied in
[revision 3108622](https://he.wikisource.org/w/index.php?curid=236575&diff=3108622&oldid=2987745).
The refreshed mirror confirms that the revision removed the bare lamed siglum and comma
from the beginning of the first clause as proposed in #316. Ben approved recording the
application on 2026-12-21.

## 2026-12-26 — Chapter 4 corrected at three verses, and settled cases recorded

A check of Avi’s work on
[issue 407](https://github.com/bdenckla/MAM-basics/issues/407) found three
verses where chapter 4 of the Introduction disagreed with the doc-note. On
2026-12-26 Ben approved correcting all three, and recording them here together
with the work that was already on Wikisource. His bot made the corrections that
day, in
[revision 3110734](https://he.wikisource.org/w/index.php?diff=3110734&oldid=3110679).
A Claude session read the photographs of the Leningrad Codex and the scans of
the printed books. The pages that Ben decided from show crops of them.

- [ECC-9-11](review.html#ECC-9-11) is a new case. At the audit snapshot this row
  of the unusual-spellings list had no siglum. Issue 407 asked for the codex’s
  siglum at the defective spelling, by mistake, and Avi put it there. The codex
  has the full spelling, with a vav after the bet (page F428B, column 3, line
  20). Breuer gives the codex that spelling in *The Biblical Text in the
  Jerusalem Crown Edition*, page 319. Dotan prints it in BHL, page 1043, and
  BHL’s Appendix A has no entry for the verse.
- [DAN-5-7](review.html#DAN-5-7) was the one of the three that this audit
  already had. The codex’s ketiv has no yod after the nun (page F442A, column
  1, line 11). Breuer gives the codex that ketiv in the same book, page 333, and
  in Da’at Miqra on Daniel, page 132, and Dotan prints it in BHL, page 1072. The
  difficult-decisions list had gained an entry for the verse on 2026-12-24, with
  the same extra yod, and the bot deleted the yod from both lists.
- [DESCRIPTION-NEH-6-19](review.html#DESCRIPTION-NEH-6-19) is a new case. This
  audit had counted the remark as agreeing with the doc-note. Breuer gives the
  codex a ḥataf pataḥ in Da’at Miqra on Ezra and Nehemiah, page 40, and Dotan
  gives it one with a question mark in BHL’s Appendix A, page 1237. The
  photograph shows the two dots of a shewa and no clear stroke (page F457B,
  column 1, line 14), so the remark stays a question.
  [ALL-HATAF-NEH-6-19](review.html#ALL-HATAF-NEH-6-19), on chapter 5’s list,
  stays open.

Work on issue 407 had already settled thirteen open cases. They are now under
“Already tracked” and not “Reviewed”, because they were settled on that issue
and not by a decision recorded in this audit:

- [Daniel 7:9](review.html#DAN-7-9-SELECTION),
  [Daniel 7:15](review.html#SPELLING-SPECIMEN-DANIEL),
  [Daniel 12:2](review.html#NAV-DAN-12-2) and
  [Ecclesiastes 5:17](review.html#NAV-ECC-5-17). Avi agreed to these
  corrections, and Ben’s bot made them on 2026-12-23, in
  [revision 3110034](https://he.wikisource.org/w/index.php?diff=3110034&oldid=3109984).
- The nine entries that the difficult-decisions list lacked, at Daniel
  [3:5](review.html#SPELLING-COVERAGE-DAN-3-5),
  [4:33](review.html#SPELLING-COVERAGE-DAN-4-33),
  [5:7](review.html#SPELLING-COVERAGE-DAN-5-7),
  [5:16](review.html#SPELLING-COVERAGE-DAN-5-16),
  [5:29](review.html#SPELLING-COVERAGE-DAN-5-29),
  [6:25](review.html#SPELLING-COVERAGE-DAN-6-25),
  [6:28](review.html#SPELLING-COVERAGE-DAN-6-28),
  [7:21](review.html#SPELLING-COVERAGE-DAN-7-21) and
  [8:8](review.html#SPELLING-COVERAGE-DAN-8-8). Avi added them on 2026-12-24.
  In the mirror of
  [revision 3110679](https://he.wikisource.org/w/index.php?oldid=3110679) each
  has the spellings of its row.

The ten corrections that Ben approved from 2026-12-13 to 2026-12-15, and that
were still recorded here as unapplied, are all on Wikisource. The build checks
each against the mirror that holds it. Seven have the proposed wording: #383,
#384, #385, #388, #394, #395 and #396. Avi worded three differently:

- [Psalm 53:6](review.html#PS-53-6-LETTER-NAME), #386: Avi confirmed that the
  mark hangs between yod and the final he in both codices. The note now says
  separately that the three editions have the mark on yod.
- [Numbers 22:23](review.html#DESCRIPTION-NUM-22-23), #387: the entry names
  dalet and has the doubt, and leaves the report about the photograph to the
  doc-note. Avi linked no revision, so the record cites the range from 3108083
  to 3108344.
- [Song of Songs 4:16](review.html#SHARED-EXPLANATIONS-SONG-4-16), #389: the
  entry says “the letter zayin” where the proposal had “zayin”.

## 2026-12-28 — Outside evidence for nine cases, and Ben’s decisions on them

A pilot gathered evidence from outside MAM for nine cases of this audit: Breuer’s
and Dotan’s printed books, Yeivin’s book on the Aleppo Codex, UXLC’s change
records, the older versions of WLC, and photographs of the codices. A Claude
session gathered it from 2026-12-26 to 2026-12-28. Ben decided from a page that
showed it, and on 2026-12-28 he approved every recommendation there: “I concur
with all your recommendations on the decisions page and authorize you to do all
that bot work.” His bot made nine corrections to the Introduction that day, and
[`ws_bot_edit_history.md`](../../py/ws/ws_bot_edit_history.md) records them. Eight
of them belong to seven cases below. The ninth, at Exodus 14:5 in chapter 3,
belongs to no case here. The images, each with its source, are in MAM-private.

Three contradictions are settled, each by a correction of the Introduction:

- [Psalm 17:14](review.html#PS-17-14-MAQAF), in
  [revision 3111257](https://he.wikisource.org/w/index.php?diff=3111257&oldid=3110676).
  The Leningrad Codex has the maqaf that chapter 2 denied it. Breuer gives it one
  in Da’at Miqra on Psalms (page [36], with note 11) and in the list of the
  Jerusalem Crown’s supplement (page [19]). Dotan prints it in BHL (page 871).
  Daniel Holman, who examined the place for UXLC, calls it “clear and dark”
  ([change 2026.08.05-49](https://tanach.us/Changes/2026.10.19%20-%20Changes/2026.10.19%20-%20Changes.xml?2026.08.05-49)).
  A [comment on #411](https://github.com/bdenckla/MAM-basics/issues/411#issuecomment-8163684754)
  reports the correction. It also asks Avi what the rest of chapter 2’s remark
  means, that there is no clear merkha at the beginning of the word.
- [Deuteronomy 12:30](review.html#L-CANDIDATE-DEUT-12-30), in
  [revision 3111258](https://he.wikisource.org/w/index.php?diff=3111258&oldid=3111246).
  The Leningrad Codex has revia.
  [Ben’s article on this atom](https://bdenckla.github.io/MAM-basics/MAM-with-doc/misc/urwotm_1_tale_of_the_qadma.html)
  establishes it “with high confidence” from the color photograph. UXLC changed
  qadma to revia in [change 2019.09.01-1](https://tanach.us/Changes/2020.02.19%20-%20Changes/2020.02.19%20-%20Changes.xml?2019.09.01-1).
  WLC has qadma in its versions from 4.12 to 4.20, and revia in 4.22. BHL (page
  278) and the Jerusalem Crown (page 179) have revia.
- [Deuteronomy 20:1](review.html#SEDER-DESCRIPTION-STRENGTH), in the same
  revision. Dotan marked the seder as doubtful, not as an error. BHL’s foreword
  says on page xviii: “Two questionable divisions, with contradictory testimony,
  are enclosed in curly brackets {ס} (Deut 20:1; 2 Kgs 20:8).” Dotan’s Hebrew
  editions were not checked. A
  [comment on #410](https://github.com/bdenckla/MAM-basics/issues/410#issuecomment-8163684383)
  reports the correction.

The evidence confirms two corrections that Avi made on 2026-12-15:

- [Psalm 150:3](review.html#PS-150-3-HATAF): the Aleppo Codex has ḥataf pataḥ, by
  Yeivin (section 3.33, page 43) and by Breuer, in Da’at Miqra on Psalms (page
  [59]) and in the supplement’s list (page [20]).
- [Daniel 2:17](review.html#DAN-2-17): the Leningrad Codex has no meteg, by BHL’s
  Appendix A (page 1236), by the supplement’s list (page [21]) and by UXLC’s
  approved [change 2023.09.12-2](https://tanach.us/Changes/2024.04.01%20-%20Changes/2024.04.01%20-%20Changes.xml?2023.09.12-2).
  WLC has a meteg in every version from 4.12 to 4.22.

A third correction of that day seems to have gone the wrong way, so #397 is open
again:

- [Psalm 57:9](review.html#PS-57-9-ALTERNATIVE) and
  [Psalm 108:3](review.html#PS-108-3-ALTERNATIVE). Both doc-notes cite the
  Jerusalem Crown and Mechon Mamre for tarxa and merkha, and this audit relied on
  that without looking. Those two editions have deḥi and merkha (the Jerusalem
  Crown on pages 603 and 638). Yeivin lists both atoms among nine in the Aleppo Codex that have
  deḥi and a stroke in the stressed syllable (section 44.1, page 301). The
  [comment on #397](https://github.com/bdenckla/MAM-basics/issues/397#issuecomment-8163685168)
  gives this evidence. It asks Avi whether the second possibility should be deḥi
  and merkha again, in chapter 5 at 57:9 and in both doc-notes. Until Avi answers,
  nothing changes, and #414 now says so of 108:3.

Three cases lacked only a source, and Breuer is that source. Nothing changes in
MAM:

- [Psalm 17:14](review.html#L-CANDIDATE-PS-17-14): the first of chapter 4’s three
  pointings for the Leningrad Codex is in the same two books, on the same pages.
- [2 Kings 14:7](review.html#IMPLICIT-MS-KINGS-14-7): the points that chapter 5
  gives the ketiv in the Aleppo Codex are in Da’at Miqra on Kings (page [219]) and
  in the supplement’s list (page [16]).
- [2 Kings 15:25](review.html#SPELLING-SOURCE-2KINGS): what chapter 4’s footnote
  says of the Leningrad Codex’s two Masorah notes is in *The Biblical Text in the
  Jerusalem Crown Edition* (page 128, with note 46\*).

Four small slips are corrected too:

- [The second list of WLC’s notes](review.html#westminster-version-label), in
  [revision 3111262](https://he.wikisource.org/w/index.php?diff=3111262&oldid=3092678),
  is version 4.16’s and not 4.14’s. WLC’s own file of 4.16 has as many notes of
  each kind as the list.
- [Esther 9:2](review.html#NAV-ESTH-9-2), in
  [revision 3111259](https://he.wikisource.org/w/index.php?diff=3111259&oldid=3110734):
  chapter 4’s table named and linked 9:3.
- [The link to the Twelve](review.html#NAV-SECTION-TWELVE), in
  [revision 3111261](https://he.wikisource.org/w/index.php?diff=3111261&oldid=3101880),
  and [the two links to the list of templates](review.html#NAV-SECTION-TEMPLATES),
  in [revision 3111260](https://he.wikisource.org/w/index.php?diff=3111260&oldid=3085151):
  each asked for a heading that does not exist.

Five cases are doubts that both passages state, so they are not inconsistencies.
Ben wrote of two such doubts in the pilot: “To me, these uncertainties will remain
indefinitely.” He approved recording these five as uncertain. No evidence was
gathered for them:

- [Jeremiah 48:32](review.html#ALL-HATAF-JER-48-32),
  [Daniel 2:41](review.html#L-CANDIDATE-DAN-2-41),
  [Daniel 5:3](review.html#L-CANDIDATE-DAN-5-3),
  [Daniel 12:2](review.html#ALL-HATAF-DAN-12-2) and
  [Nehemiah 12:47](review.html#L-CANDIDATE-NEH-12-47).

This audit’s lines on the older versions of WLC now say that the files of 4.12,
4.14, 4.16 and 4.18 have been in MAM-basics since 2026-12-26.

What is still open after this entry:

1. Avi’s answers in #397 and #411, as above.
2. The doc-note at Psalm 17:14 quotes WLC with a maqaf. No version of WLC from
   4.12 to 4.22 has one there, and neither does UXLC 1.0. No issue asks about it
   yet.
3. [Numbers 10:8](review.html#NUM-10-8-B17-METEG) and
   [Deuteronomy 1:33](review.html#DEUT-1-33-SASSOON-METEG). Avi settled both on
   #423, as items 4 and 6. Their cases here wait for the refresh that brings
   Avi’s edits, as
   [the list of such work](../waiting-on-wikisource-refresh.md) says.
4. Twenty-eight more cases, which Ben approved resolving in the same way: say what
   is inconsistent, give the answer and its source, and ask him only about
   corrections. He sees each comment before it is posted. Where the sources cannot
   settle a contradiction, the question goes to Avi with the evidence.
   - Fourteen are questions in open issues, where the answer goes with its source:
     - #410: [Genesis 2:10](review.html#GEN-2-10-CHRONOLOGY),
       [Numbers 1:10 with 10:19](review.html#TORAH-SPELLING-NAMES),
       [Numbers 22:5](review.html#NUM-22-5-QUALIFIED) and
       [Deuteronomy 32:6](review.html#TORAH-SPELLING-DEUT32-SHEVA);
     - #411: [Psalm 31:12](review.html#PS-31-12-HATAF) and
       [Psalm 39:13](review.html#PS-39-13);
     - #414: [Joshua 14:7](review.html#JOSH-14-7-SELECTION),
       [2 Samuel 21:12](review.html#SAM-21-12),
       [Isaiah 10:15](review.html#ISA-10-15),
       [55:5](review.html#ISA-55-5-EDITION) and
       [59:19](review.html#ISA-59-19-MAQAF), and
       [Psalm 119:138](review.html#PS-119-138);
     - #425: [Leviticus 3:17](review.html#LEV-3-17-METEG-LABEL);
     - #427: [Psalm 27:13](review.html#ALEPPO-SPECIAL-PS27).
   - Fourteen are in no open issue: [Exodus 7:13](review.html#EXOD-7-13-SCOPE),
     [Deuteronomy 5:13](review.html#STRAND-SCOPE),
     [2 Samuel 6:5](review.html#ALL-HATAF-SAM-6-5) and
     [16:23](review.html#IMPLICIT-MS-SAM-16-23),
     [2 Kings 18:27](review.html#IMPLICIT-MS-KINGS-18-27),
     [Isaiah 44:14](review.html#ALEPPO-SPECIAL-ISA44),
     [Jeremiah 31:27](review.html#SPELLING-SOURCE-JEREMIAH),
     [Ezekiel 17:17](review.html#HATAF-EZEKIEL-SOURCE),
     [Amos 8:13 to Micah 5:1](review.html#AMOS-MISSING-PAGES),
     [Psalm 18:2](review.html#PS-18-2-ATTRIBUTION) and
     [18:7](review.html#L-CANDIDATE-PS-18-7),
     [Ecclesiastes 1:17](review.html#SPELLING-SOURCE-ECCLESIASTES),
     [Daniel 5:16](review.html#SPELLING-SOURCE-DANIEL-CHAIN) and
     [the list of legarmeh before revia](review.html#LEGARMEH-LIST-SCOPE).

## 2026-12-29 — Outside evidence for the 28 other cases, and a public page for each question

Claude sessions gathered evidence from outside MAM, of the pilot’s kinds, for the
twenty-eight cases that item 4 at the end of the entry above lists, and for the
doc-note at Psalm 17:14 that its item 2 is about. On 2026-12-28 a session put
twenty-three decisions to Ben on a private page. Ben answered on 2026-12-29:

> Rather than resolving all (or any) of these decisions here, I suggest that each one
> of them be made a GitHub Pages-served web page of its own, pointed to from the
> relevant github issue (they are all already mentioned in a github issue right? If
> not, give each one not already pointed to its own thin github issue). Assume that
> the small amount of copyrighted material involved (e.g. Da'at Miqra crops and
> Unicode transcriptions) is within fair use.

So nothing was decided, and nothing has changed in MAM. Twenty-five questions have a
page each, and [the pages’ index](../../gh-pages/intro-doc-evidence/index.html) gives
every question with Claude’s answer.
[`in/intro-doc-evidence/README.md`](../../in/intro-doc-evidence/README.md) says how the
pages are made, and what must follow when a question is settled. The cards of these
cases are now under “Already tracked”. Each question is followed in an issue:

- #410: [Genesis 2:10](review.html#GEN-2-10-CHRONOLOGY),
  [Numbers 1:10 with 10:19](review.html#TORAH-SPELLING-NAMES), which has two pages,
  [Numbers 22:5](review.html#NUM-22-5-QUALIFIED) and
  [Deuteronomy 32:6](review.html#TORAH-SPELLING-DEUT32-SHEVA).
- #411: [Psalm 31:12](review.html#PS-31-12-HATAF), which is in #414 too, and
  [Psalm 39:13](review.html#PS-39-13).
- #414: [Joshua 14:7](review.html#JOSH-14-7-SELECTION),
  [2 Samuel 21:12](review.html#SAM-21-12), which is in #412 and #413 too,
  [Isaiah 10:15](review.html#ISA-10-15), [55:5](review.html#ISA-55-5-EDITION) and
  [59:19](review.html#ISA-59-19-MAQAF), and
  [Psalm 119:138](review.html#PS-119-138).
- #425: [Leviticus 3:17](review.html#LEV-3-17-METEG-LABEL).
- #427: [Psalm 27:13](review.html#ALEPPO-SPECIAL-PS27), which is in #430 too.
- #46: [the list of legarmeh before revia](review.html#LEGARMEH-LIST-SCOPE), whose four
  verses are in #413 too.
- Nine issues of 2026-12-29, one for each question that no open issue asked:
  [Deuteronomy 5:13](review.html#STRAND-SCOPE) in #439,
  [2 Samuel 6:5](review.html#ALL-HATAF-SAM-6-5) in #440,
  [2 Samuel 16:23](review.html#IMPLICIT-MS-SAM-16-23) in #441,
  [Ezekiel 17:17](review.html#HATAF-EZEKIEL-SOURCE) in #442,
  [Amos 8:13](review.html#AMOS-MISSING-PAGES) in #443,
  [the doc-note at Psalm 17:14](review.html#PS-17-14-MAQAF) in #444,
  [Psalm 18:2](review.html#PS-18-2-ATTRIBUTION) in #445,
  [Psalm 18:7](review.html#L-CANDIDATE-PS-18-7) in #446 and
  [Ecclesiastes 1:17](review.html#SPELLING-SOURCE-ECCLESIASTES) in #447.

On twenty-two pages Claude proposes a change, and shows its words. On three the
evidence leaves the question open: 2 Samuel 6:5, Isaiah 55:5 and Psalm 18:7.

Five of the twenty-eight cases are no contradiction: the two passages agree, or one of
them is only silent. Nothing needs to change, and these cases have a section of their
own here, “No contradiction”. This is Claude’s finding, not a decision of Ben’s. The
images are in MAM-private.

- [Exodus 7:13](review.html#EXOD-7-13-SCOPE). The doc-note’s opening, which names the
  Leningrad Codex, is about a heavy meteg, under the vav. For the light meteg, under the
  yod, the doc-note names four other manuscripts. The photograph of page F035A shows no
  meteg in the atom, and by Yeivin one was erased there (*The Aleppo Codex of the Bible*,
  page 99).
- [2 Kings 18:27](review.html#IMPLICIT-MS-KINGS-18-27). The photograph of page 100r of
  the Aleppo Codex has every mark that chapter 5 gives the ketiv and the qere.
- [Isaiah 44:14](review.html#ALEPPO-SPECIAL-ISA44). The Masorah note on the small nun
  stands in the side margin of page 121v of the Aleppo Codex, so it is Masorah Parva.
- [Jeremiah 31:27](review.html#SPELLING-SOURCE-JEREMIAH). The Masorah note on the
  spelling stands beside Jeremiah 18:9, in the side margin of page 141r of the Aleppo
  Codex. It is Masorah Parva, and Breuer calls it that (*The Biblical Text in the
  Jerusalem Crown Edition*, pages 176 and 183).
- [Daniel 5:16](review.html#SPELLING-SOURCE-DANIEL-CHAIN). The photograph of page F442A
  of the Leningrad Codex has the ketiv and the qere that chapter 4 gives it.

The entry above says that fourteen of the twenty-eight are in no open issue. Thirteen
were in none. The fourteenth, the list of legarmeh before revia, was the subject of #46.

What is still open after this entry:

1. The twenty-five questions, each in its issue. Five of the pages also have a related
   question at the end: Genesis 2:10, on two other examples in the same footnote; Psalm
   18:7, on what the doc-note says of Mikra’ot Gedolot Haketer; Psalm 27:13, on what it
   says of the printed tradition; Ecclesiastes 1:17, on an exclamation mark that the
   doc-note at Daniel 5:7 seems to lack; and the list of legarmeh, on nine places that it
   does not have.
2. A comment on each of the older issues that links its pages. The issues of 2026-12-29
   link theirs. The links work once the site has been deployed.
3. Items 1 and 3 of the entry above: Avi’s answers in #397 and #411, and Numbers 10:8
   and Deuteronomy 1:33, which wait for a refresh.

## 2026-12-30 — The pages are served, and the older issues link them

On 2026-12-29 Ben was asked whether the site may be deployed with the pages of the entry
above, and whether the older issues may then link them. On 2026-12-30 Ben answered “1A”,
which is yes. The pages are now served at
<https://bdenckla.github.io/MAM-basics/intro-doc-evidence/>, and the older issues link
them:

- a comment on each of #346, #410, #411, #412, #413, #414, #425 and #427;
- in #46, the issue’s own text, which now also says what Wickes’s and Breuer’s lists have.

So item 2 at the end of the entry above is done. Its items 1 and 3 are still open.

Before the pages were served, three of them changed. Each had said that some of the
manuscripts that MAM names had not been seen. On the evening of 2026-12-29 Claude saw all
of these in photographs, and they agree with MAM’s doc-notes:

- [Isaiah 59:19](review.html#ISA-59-19-MAQAF). None of the five manuscripts that chapter 5
  names here has a maqaf between the two atoms.
- [Psalm 18:2](review.html#PS-18-2-ATTRIBUTION). Each of the doc-note’s four manuscripts
  has a qamats under the ḥet, and no meteg.
- [Leviticus 3:17](review.html#LEV-3-17-METEG-LABEL). Firkovich B 17 is blurred here, as
  the doc-note says. Its photograph does not settle whether a meteg stood under the bet.

What the pages propose has not changed.

## 2026-12-30 — Avi’s corrections at Numbers 10:8 and Deuteronomy 1:33 are in the mirror

The refresh from Wikisource of 2026-12-30 brought both corrections, which Avi made on
2026-12-28 for #423. The two cases are now under “Already tracked” and not “Reviewed”,
because that issue settled them and no decision recorded in this audit did. In each, a
manuscript was on both sides of the question whether an atom has a meteg. Avi took it out
of the list of manuscripts that agree with MAM’s text, which has the meteg:

- [Numbers 10:8](review.html#NUM-10-8-B17-METEG), item 4 of the issue: Firkovich B17, in
  [revision 3111227](https://he.wikisource.org/w/index.php?diff=3111227&oldid=2990906).
- [Deuteronomy 1:33](review.html#DEUT-1-33-SASSOON-METEG), item 6: Sassoon 1053, in
  [revision 3111235](https://he.wikisource.org/w/index.php?diff=3111235&oldid=2987740).

So item 3 at the end of the entry of 2026-12-28 is done. Still open are the twenty-five
questions of 2026-12-29, each in its issue, and Avi’s answers in #397 and #411.

## 2026-12-30 — The question about the doc-note at Daniel 5:7 is dropped

The page on [Ecclesiastes 1:17](review.html#SPELLING-SOURCE-ECCLESIASTES) had a related
question at its end: whether the doc-note at Daniel 5:7 lacks an exclamation mark. On
2026-12-30 Ben asked why a spelling that has one in chapter 4 should have one in its
doc-note too, and that evening he agreed to drop the question. Only MAM’s practice speaks
for it. Of the 194 doc-notes that name the Leningrad Codex’s own Masorah for MAM’s spelling
and against the codex’s, 174 have an exclamation mark at the codex’s spelling, and 20 do
not. But no key of the Introduction asks for one, and nothing that the 20 say is wrong. So
four of the pages have a related question now, and not five.

The page’s own question is still open, in #447.

## 2026-12-31 — Three more exclamation marks in question have an issue of their own

The work on Ecclesiastes 1:17 came upon three more places of chapter 4’s lists of spellings
where an exclamation mark is in question: Daniel 7:24, Nehemiah 11:26 and Ecclesiastes 8:2.
Late on 2026-12-30 Ben agreed that they get an issue of their own, which is #448. So #447,
on Ecclesiastes 1:17 alone, does not wait for them.

At all three, the doc-note names the Leningrad Codex’s own Masorah for MAM’s spelling, and
chapter 4 has no exclamation mark at the codex’s spelling. This audit compared the
spellings there, which agree. It has no case about the exclamation marks.

- At Daniel 7:24 and Nehemiah 11:26 the codex has a note beside the word that contradicts
  its spelling. So chapter 4 seems to lack an exclamation mark.
- At Ecclesiastes 8:2 no such note was found. The codex’s note on the word gives its
  spelling to the Westerners, and MAM’s to the Easterners. So the doc-note seems to have
  its exclamation mark by mistake.

Nothing has been changed in MAM.

## 2026-12-31 — Ecclesiastes 1:17 is settled, and how the lists put a spelling in doubt

On 2026-12-31 Ben settled the question about
[Ecclesiastes 1:17](review.html#SPELLING-SOURCE-ECCLESIASTES), which #447 followed. The
exclamation mark at the Leningrad Codex’s spelling is deleted, since by the *Masora
Thesaurus* the codex has no Masoretic note on the word. Both spellings have a question mark
now, since the codex may have either: its second ו may serve as the right leg of the ת after
it. Ben’s bot changed the item and its footnote that day, in
[revision 3111907](https://he.wikisource.org/w/index.php?diff=3111907&oldid=3111537), and the
doc-note to fit, in
[revision 3111908](https://he.wikisource.org/w/index.php?diff=3111908&oldid=3108478).
[The question’s page](../../gh-pages/intro-doc-evidence/ecclesiastes-1v17.html) has the
evidence, the decision and the changed passages. Still open are the other twenty-four
questions of 2026-12-29, each in its issue, and Avi’s answers in #397 and #411.

Ben had asked how the lists usually say that a codex may have either of two spellings. So a
script went through every list of the Introduction, as `in/mam-ws-intro/` had it before that
change, and through the doc-notes at the places that it found:

1. **Both spellings in doubt.** Two items of chapter 4’s list of the Leningrad Codex’s
   spellings have `ל?=[…]* / ל?=[…]`: 2 Kings 17:31 and Nehemiah 10:13. Ecclesiastes 1:17
   now has this form too. In chapter 5 the item on Song of Songs 2:7, which is about an
   accent, has `א?` on both sides of the slash. In chapter 3’s list of joined words, Numbers
   1:10 and 10:19 have `[…]*=ל? / ל=[…]?`, and #410 asks whether their question marks should
   go.
2. **Points and accents.** In the lists of chapters 3 to 5, 27 items leave a codex in doubt
   between two or three possibilities, as `ל?=… או …`. All 27 have the question mark at the
   siglum.
3. **Exclamation marks and question marks do not stand alike.** That list of chapter 4 has
   179 items. All its 91 exclamation marks followed the spelling, and 90 are left. Of its six
   question marks five stood at the siglum. The sixth, at Ezra 2:42, follows the spelling, as
   `?!`. The list’s key does not mention question marks.
4. **One spelling in doubt.** In the two lists of the codex’s spellings, four items had a
   question mark only at the spelling that MAM does not adopt: Genesis 47:24 and Exodus 36:21
   in chapter 3, and Ezra 2:42 and Ezra 10:44 in chapter 4.

Ben decided about these four items later that day, after a session had looked at each word in
Sefaria’s photograph of the codex’s page:

- **Ezra 10:44** (page F454A, column 2, line 12). Ben wanted a question mark at both spellings
  there too, if the doubt was between those two alone, and to see the photograph first. The
  doubt is between those two alone: only the word’s last letter is in doubt, and it can only
  be a ו or a י. As it stands, it is as long as this scribe’s ו. But the codex’s own note
  beside it gives נשאו as the qere, so the ketiv had other letters. And by BHQ, which the
  doc-note cites, a later hand lengthened the י into a ו.
- **Genesis 47:24** (page F029B, column 3, line 15), **Exodus 36:21** (page F053B, column 3,
  line 14) **and Ezra 2:42** (page F448A, column 3, line 18). At each of them the codex may
  have MAM’s spelling, and the item did not say so. At Genesis 47:24 the second י may have
  run into the right leg of the ת, and at Exodus 36:21 the ו was joined to the ת, it seems to
  correct the spelling. The doc-notes say so, and have the codex’s siglum with a question mark
  for both spellings. At Ezra 2:42 only the top of the ו is left, and a gray smear lies where
  its stroke was. The doc-note calls that an unsuccessful attempt to erase the ו, and had the
  codex’s siglum only at the spelling with the ו. This audit had compared the spellings at the
  three places, which agree, and not the question marks.

Ben saw the photographs of all four, with the proposed texts, and answered “follow your
recommendations”. His bot then made these changes:

- All four items have a question mark at the codex’s siglum for both spellings, in
  [revision 3111933](https://he.wikisource.org/w/index.php?diff=3111933&oldid=3111778)
  of chapter 3 and
  [revision 3111934](https://he.wikisource.org/w/index.php?diff=3111934&oldid=3111907)
  of chapter 4. So no item of the two lists puts only one of two spellings in doubt any more.
- Chapter 4’s footnote at Ezra 10:44 says what the correction was towards: the qere.
- The doc-note at Ezra 2:42 has the codex’s siglum with a question mark at MAM’s spelling too,
  in [revision 3111935](https://he.wikisource.org/w/index.php?diff=3111935&oldid=2988426).

## 2026-12-31 — Twenty doc-notes without an exclamation mark have a page, and a closed issue

The entry of 2026-12-30 on the doc-note at Daniel 5:7 counts twenty doc-notes that have no
exclamation mark at the Leningrad Codex’s spelling, though they name the codex’s own
Masorah for MAM’s. The question whether they should have one was dropped that evening, and
no issue had it. On 2026-12-31 Ben asked where it was tracked. Then he wrote that he
thought he had dropped it “because the doc-notes are not wrong per se, unless we insist
that the doc-notes always contain the "bang" information in the chapter four
tables/lists”, and asked:

> Please write this all up as a thin github issue pointing to a github-pages evidence
> page and then close the issue as not planned.

So the question has
[a page of its own](../../gh-pages/intro-doc-evidence/doc-notes-without-exclamation-mark.html)
and an issue, #449, which is closed as not planned. The doc-notes stay as they are, and
nothing has been changed in MAM. The page shows each doc-note, what the Introduction has
on the same word, and the codex’s Masoretic note, by Breuer’s *The Biblical Text in the
Jerusalem Crown Edition*. The twenty are:

- in the Torah: Genesis 46:14, Leviticus 19:4, and Numbers 9:7 and 13:32;
- in the Prophets: Jeremiah 31:17, Micah 2:7 and 5:4, and Zechariah 1:17, 5:8 and 8:21;
- in the Writings: Ruth 2:13, Lamentations 4:13, 4:15 and 5:19, Esther 9:22, Daniel 5:7,
  5:19 and 7:24, and Nehemiah 7:61 and 11:26.

Since the change at Ecclesiastes 1:17, the Introduction’s lists of spellings, in chapters 3
and 4, have an exclamation mark at 183 spellings of the codex. At 166 of them the doc-note
has one too. At the other 17 it has none: at 16 of the twenty, and at Exodus 28:28, which is
in #410. At four of the twenty the Introduction has no exclamation mark either: its lists do
not have Micah 5:4 and Ruth 2:13, and #448 asks about its items on Daniel 7:24 and Nehemiah
11:26. The Introduction gives no rule that a doc-note must have the mark wherever its lists
have it.

This audit has no case on the question, and so no card.

## 2026-12-31 — Psalm 57:9 and Psalm 108:3 are settled: deḥi and merkha again

On 2026-12-31 Avi ticked both boxes of the
[comment on #397](https://github.com/bdenckla/MAM-basics/issues/397#issuecomment-8163685168)
that the entry of 2026-12-28 tells of. So the second possibility for the Aleppo Codex, at
[Psalm 57:9](review.html#PS-57-9-ALTERNATIVE) and at
[Psalm 108:3](review.html#PS-108-3-ALTERNATIVE), is deḥi and merkha again, not tarxa and
merkha. The correction of 2026-12-15 had gone the wrong way. Ben asked that the approved
changes be made, and his bot made them that day:

- chapter 5’s item on 57:9, in
  [revision 3111946](https://he.wikisource.org/w/index.php?diff=3111946&oldid=3111779), has
  the words that it had until 2026-12-15;
- the doc-note on 57:9, in
  [revision 3111948](https://he.wikisource.org/w/index.php?diff=3111948&oldid=2988209), and
  the one on 108:3, in
  [revision 3111949](https://he.wikisource.org/w/index.php?diff=3111949&oldid=2988260), name
  and encode deḥi there, as until 9 November 2025. Both lose their reference to Breuer’s
  section 11.43, which is about tarxa and merkha as the two conjunctives before revia.

Whether the stroke under the resh is a meteg or a merkha stays uncertain, in the
Introduction and in the doc-notes. Chapter 5’s item on 108:3 needed no change.

That settles #397. So of the two answers of Avi’s that the entry of 2026-12-28 left open,
only the one in #411 is left. The twenty-four questions of 2026-12-29 are open too, each in
its issue.
