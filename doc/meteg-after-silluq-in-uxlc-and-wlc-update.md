# Updates to the meteg-after-silluq report for UXLC and WLC

State: open, first entry 2026-09-13. Every entry here corrects or supplements
`doc/meteg-after-silluq-in-uxlc-and-wlc.md`, which is left exactly as written.

Ben's decision, 2026-09-11: a finished dated document — a review, a remediation plan, a completed
plan, an execution record — is left as written. A correction or later disposition goes in a
sibling file named `<stem>-update.md`, which is what this file is for that report.

## Finding 11.5: narrative romanizations should use `pataḥ` and `ḥataf`

Recorded by Codex on 2026-09-13. A fresh census found two `patah` sites and two `hataf` sites in
the finished report. The corrected readings are:

1. In the opening **Terms** paragraph, “a furtive patah” should read “a furtive pataḥ,” and “a
   sheva or a hataf” should read “a sheva or a ḥataf.”
2. In section 8's **Syllables** item, “a furtive patah” should read “a furtive pataḥ,” and “a
   sheva or a hataf” should read “a sheva or a ḥataf.”

The finished report's substantive bytes match historical blob
`fad8f1836286e3fbb76ce0da39918f23cdb9e4b9`; its only additional line is the authorized update
pointer.

## 1 Samuel 17:5: Koren and the Simanim Tanakh have the silluq alone

Recorded from Ben's readings on 2026-09-21. Koren and the Simanim Tanakh each have only one
metsil in **נְחֹֽשֶׁת׃**. Because this verse-final word has only one metsil, the mark is the
silluq. The silluq is on **ח** (xet), as expected. This establishes both printed editions on the
no-later-metsil side of the contrast with the Leningrad Codex.

## 1 Kings 14:14: Koren and the Simanim Tanakh have the silluq alone

Recorded from Ben's readings on 2026-09-21. Koren and the Simanim Tanakh each have only one
metsil in **גַּם־עָֽתָּה׃**: the silluq on **ע** (ayin), as expected.

UXLC acquired its second metsil through Daniel Holman's
[change proposal 2022.08.31-17](https://tanach.us/Changes/2022.12.07%20-%20Changes/2022.12.07%20-%20Changes.html?2022.08.31-17).
The record proposes adding a meteg under the tav and changes the complete chanted word from
**גַּם־עָֽתָּה׃** to **גַּם־עָֽתָּֽה׃**. Ben independently inspected the manuscript image supplied
with the change record on 2026-09-21 and concludes that UXLC's form is the content of the
Leningrad Codex. The second metsil is likely a meteg after silluq; Breuer also notes this second
metsil in *Da'at Miqra*.

The Leningrad Codex is therefore classified on the later-metsil side, and Koren and the Simanim
Tanakh are classified on the no-later-metsil side. WLC remains a transcription that records only
the earlier mark; WLC's form is not evidence against Ben's independent reading of the manuscript.

The summary passage “Section 6 has the links for the other three, 1 Kings 14:14, Psalms 60:10
and Psalms 70:2” should now say that all five class 1 cases are settled from manuscript images:
1 Samuel 17:5, 1 Kings 14:14, Psalms 60:10, Psalms 70:2 and Psalms 72:15. No class 1 case
remains for Leningrad manuscript inspection. “The other three” belongs to that summary passage,
not to section 6's lead. The separate lead beginning “Built by `py/main_verse_links.py`” should
say that its table gives locators for the five settled cases.

## Psalms 60:10: Aleppo, Cambridge, Koren, and the Simanim Tanakh contrast with Leningrad

Recorded from Ben's inspection on 2026-09-21. The Aleppo Codex has the silluq alone in the
verse-final atom **הִתְרוֹעָֽעִי׃**: the stroke is on the first ayin, with no later stroke on the
second ayin. The Leningrad Codex has the silluq and a second metsil. The second metsil is the
likely meteg after the silluq.

On 2026-09-23 Ben supplied and interpreted a Cambridge Add. 1753 crop. Cambridge Add. 1753
has the silluq alone, without a meteg after the silluq. The Aleppo Codex and Cambridge Add.
1753 thus contrast with the Leningrad Codex's later metsil. The manuscript page or folio of
the Cambridge crop is not recorded.

On 2026-09-22 Ben inspected Koren scan page `D1-Ps-031`. Koren has only the silluq in this
verse-final atom, beside the qamats under the first ayin; Koren has no metsil under the second
ayin. The Koren edition therefore joins the Aleppo Codex on the no-later-metsil side of the
contrast.

On 2026-09-23 Ben reported that the Simanim Tanakh, page 1043, likewise has only the silluq
in this verse-final atom, with no later metsil. The Simanim Tanakh therefore joins Koren and
the Aleppo Codex on the no-later-metsil side of the contrast.

## Psalms 70:2: Aleppo, Cambridge, Koren, and the Simanim Tanakh contrast with Leningrad

Recorded from Ben's inspection on 2026-09-21. The Aleppo Codex and Cambridge Add. 1753 have the
silluq alone in the verse-final atom. The Leningrad Codex has two metsil marks. The first is the
silluq, and the later mark is the likely meteg after the silluq.

The three manuscript crops settle the case: Leningrad is on the later-metsil side, while Aleppo
and Cambridge Add. 1753 are on the no-later-metsil side.

On 2026-09-23 Ben inspected Koren scan page `D1-Ps-037`. Koren has only the silluq on ח (xet)
in the verse-final atom, with no later metsil. Koren therefore joins the Aleppo Codex and
Cambridge Add. 1753 on the no-later-metsil side of the contrast.

On 2026-09-23 Ben reported that the Simanim Tanakh, page 1051, likewise has only the silluq
on ח (xet) in the verse-final atom, with no later metsil. The Simanim Tanakh therefore joins
Koren, the Aleppo Codex, and Cambridge Add. 1753 on the no-later-metsil side of the contrast.

The finished report's statement “Four of the five have more on disk” should now say that all five
class 1 cases have supporting material on disk.

## Complete chanted-word forms in the seven-case register

Audited by Codex on 2026-09-21 against the tracked MAM-simple and UXLC 2.5 data. Six of the seven
case-register forms were already complete chanted words. Only 1 Kings 14:14 had been reduced to
its final atom in the generated page.

Two atom-only forms in the finished report should also be read as complete chanted words:

1. In section 3, item 2, “It changes **עָֽתָּה׃** to **עָֽתָּֽה׃**” should read “It changes
   **גַּם־עָֽתָּה׃** to **גַּם־עָֽתָּֽה׃**.”
2. In section 6, the column heading “MAM's final atom” should read “MAM's verse-final chanted
   word,” and the 1 Kings 14:14 form should be **גַּם־עָֽתָּה׃**, not **עָֽתָּה׃**.

The maintained generator now takes the final atom together with every preceding atom joined to
it by maqaf, so a future case-register form cannot silently lose the beginning of a compound.

## 2026-12-26: “UXLC 3.9” should read “UXLC 2.5”

Recorded by Claude (Opus 5.6) on 2026-12-26, New York time. There is no UXLC 3.9. The finished
report uses that name throughout, from its title, “Verse-final chanted words where UXLC 3.9 or
WLC 4.22 records a U+05BD later than MAM's last”, to its section 10. The name is evidently a
misreading of the folder name `in/UXLC-39/`, which the folder's row in `DATA-LICENSES.md` explains.
When the report was written the folder held UXLC 2.5, of 1 April 2026, so every “UXLC 3.9” in the
report should read “UXLC 2.5”. The report's findings stand, since the run read the folder's files.

Two earlier entries in this file used the same name until 2026-12-26:

1. In “1 Kings 14:14: Koren and the Simanim Tanakh have the silluq alone”, “UXLC 3.9 acquired its
   second metsil” now reads “UXLC acquired its second metsil”.
2. In “Complete chanted-word forms in the seven-case register”, “the tracked MAM-simple and
   UXLC 3.9 data” now reads “the tracked MAM-simple and UXLC 2.5 data”.
