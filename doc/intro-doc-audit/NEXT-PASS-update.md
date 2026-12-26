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
