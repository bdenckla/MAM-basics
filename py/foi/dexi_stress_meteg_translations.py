"""English translations of the documentation notes on the dexi-stress-meteg FOI page.

Each translation stores the note it translates, its lemma and parts exactly as
MAM-with-doc shows them, with one English part for each part. A row whose note is not
stored here raises, so that a changed note or a new row gets a revised translation
rather than a stale one or none. Nothing checks for a translation that no row uses:
such a check would pin the population of notes, and a vanished row already shows in
the page's own diff. The English omits the lemma, which the row shows beside the note.

The English follows the policy of doc/english-translation-decisions.md, and
mb_misc/doc_note_english.py, whose docstring lists the constructs of its text, renders
it: terms and sigla are in unpointed Hebrew, each with a hover. That module also checks
that each siglum and each Hebrew word in an English part is quoted from the part it
translates. A question mark after a siglum, which MAM's introduction
(in/mam-ws-intro/ch5.mediawiki) uses where what that source has is only in doubt, stays
beside the siglum. The Psalms 139:7 note's כי"ל, a rarer way to write כתי"ל, is ל here.

The translations are AI-generated. Claude, an AI model, wrote them on 2026-10-27, at
Ben Denckla's request, and revised them on 2026-12-22 to follow that policy. No human
has reviewed them yet. The page says so in its
introduction and under each translation. Remove those caveats and this paragraph only
once a human has reviewed the translations.
"""

from mb_misc import doc_note_english
from mb_misc import mb_html

_CAVEAT = mb_html.para(
    mb_html.emphasis("AI-generated translation, not yet reviewed by a human.")
)


def english_note(note):
    """Return the English translation of the note, a note as MAM-with-doc shows it,
    followed by the caveat that no human has reviewed the translation."""
    lemma, hebrew_parts = _lemma_and_parts(note)
    english_parts = _BY_NOTE.get((lemma, hebrew_parts))
    if english_parts is None:
        raise ValueError(
            f"{__name__} has no translation of the note on {lemma}"
            f" with the parts {hebrew_parts}"
        )
    part_0, *others = (
        doc_note_english.translation(english, hebrew)
        for hebrew, english in zip(hebrew_parts, english_parts, strict=True)
    )
    if others:
        return (*part_0, mb_html.unordered_list(others), _CAVEAT)
    return (*part_0, _CAVEAT)


def _lemma_and_parts(note):
    """The note's lemma and its parts, as strings. A note is a span of its lemma, a
    space, a span of its part 0 and, if it has other parts, a list of those."""
    if len(note) not in (3, 4) or note[1] != " ":
        raise ValueError(f"unexpected note: {note!r}")
    lemma = _string(note[0], "span", {"class": "mam-doc-lemma"})
    parts = [_string(note[2], "span", {"class": "mam-doc-part-0"})]
    if len(note) == 4:
        parts.extend(_string(item, "li") for item in _items(note[3]))
    return lemma, tuple(parts)


def _items(parts_list):
    """The items of the list of a note's other parts."""
    if not (
        _is_element(parts_list, "ul", {"class": "mam-doc-parts"})
        and parts_list["contents"]
    ):
        raise ValueError(f"unexpected list of a note's parts: {parts_list!r}")
    return parts_list["contents"]


def _string(element, tag, attr=None):
    """The one string that the element, a tag element with attr, holds."""
    if not (
        _is_element(element, tag, attr)
        and len(element["contents"]) == 1
        and isinstance(element["contents"][0], str)
    ):
        raise ValueError(f"unexpected {tag} in a note: {element!r}")
    return element["contents"][0]


def _is_element(obj, tag, attr):
    keys = {"_htel_tag", "contents"} | ({"attr"} if attr else set())
    return (
        mb_html.is_htel(obj)
        and set(obj) == keys
        and mb_html.htel_get_tag(obj) == tag
        and obj.get("attr") == attr
    )


def _by_note(translations):
    """The English parts of each note, by the note's lemma and Hebrew parts."""
    by_note = {}
    for lemma, pairs in translations:
        hebrew_parts, english_parts = zip(*pairs)
        if (lemma, hebrew_parts) in by_note:
            raise ValueError(f"{__name__} translates the note on {lemma} twice")
        by_note[lemma, hebrew_parts] = english_parts
    return by_note


# One (lemma, ((hebrew_part, english_part), ...)) for each note, in the order of the
# books.
_TRANSLATIONS = (
    # Ps44:27
    (
        "ק֭וּמָֽ֭ה",
        (
            (
                "=א?,ל ובדפוסים (דחי וקו של געיה להורות על מקום הטעם, וכך הכריעו במג״ה)",
                "MAM = {א?}, {ל} and the printed tradition ($dexi, and a $gaya stroke to show where the stress is; and so {מג״ה} decided).",
            ),
            (
                "א?=ק֭וּמָ֥ה (הקו קצת נטוי כמרכא, וכן הכריע ברויאר בשתי מהדורותיו האחרונות ועל פיו במכון ממרא)",
                "{א?} = ק֭וּמָ֥ה (the stroke slants slightly, like a $merkha; and so Breuer decided in his last two editions, and Mechon Mamre follows him).",
            ),
        ),
    ),
    # Ps57:9
    (
        "ע֭וּרָֽ֭ה",
        (
            (
                "=א?,ל? (קו של דחי וקו של געיה להורות על מקום הטעם) וכך במהדורותיו הראשונות של ברויאר (מוסד הרב קוק וחורב) ובמג״ה ובדפוסים וקורן וסימנים. והשוו לפסוק המקביל בתהלים קח,ג (שם הקווים לדחי ולגעיה ברורים).",
                "MAM = {א?}, {ל?} (a $dexi stroke, and a $gaya stroke to show where the stress is), and so in Breuer's first editions (Mossad Harav Kook and Ḥorev), in {מג״ה}, in the printed tradition, in Koren and in the Simanim Tanakh. Compare the parallel verse, Psalms 108:3 (there the strokes for the $dexi and the $gaya are clear).",
            ),
            (
                "א?,ל?=ע֖וּרָ֥ה (טרחא ומרכא?); וראו ברויאר, טעמי המקרא, יא.43 עמ' 285 על טרחא ומרכא כשני המשרתים הסמוכים לרביע. וכך נדפס אצל ברויאר בכתר ירושלים וכמו כן במכון ממרא.",
                "{א?}, {ל?} = ע֖וּרָ֥ה ($tarxa and $merkha?); see Breuer, ''Taʿamei ha-Miqra'', 11.43 (p. 285), on $tarxa and $merkha as the two conjunctives nearest $revia. And so it is printed in Breuer's Jerusalem Crown, and likewise in Mechon Mamre.",
            ),
        ),
    ),
    # Ps69:29
    (
        "יִ֭מָּחֽ֭וּ",
        (
            (
                "=א?,ל (דחי וקו של געיה להורות על מקום הטעם); הקו קצת נטוי כמרכא אך גם יכול להיות געיה (וכך במג״ה).",
                "MAM = {א?}, {ל} ($dexi, and a $gaya stroke to show where the stress is); the stroke slants slightly, like a $merkha, but it could also be a $gaya (and so in {מג״ה}).",
            ),
            (
                "א?=יִ֭מָּח֥וּ (דחי ומרכא?); וכך הכריע ברויאר ובעקבותיו במכון ממרא",
                "{א?} = יִ֭מָּח֥וּ ($dexi and $merkha?); and so Breuer decided, and Mechon Mamre follows him.",
            ),
        ),
    ),
    # Ps86:7
    (
        "צָ֭רָתִֽ֭י",
        (
            (
                "=א?,ל?,ש1? (דחי וקו של געיה להורות על מקום הטעם), וכך במהדורתו הראשונה של ברויאר (מוסד הרב קוק) ובמג״ה, וכמו כן בדפוסים וקורן וסימנים",
                "MAM = {א?}, {ל?}, {ש1?} ($dexi, and a $gaya stroke to show where the stress is), and so in Breuer's first edition (Mossad Harav Kook) and in {מג״ה}, and likewise in the printed tradition, in Koren and in the Simanim Tanakh.",
            ),
            (
                'א?,ל?,ש1?=צָ֭רָתִ֥י (דחי ומרכא?); הקו די נוטה לשמאל בכתבי־היד הקרובים, חוץ מכתי"ק-מ שאין בו קו בכלל באות תי״ו (צָ֭רָתִי), עובדה שמצביעה על געיה ולא מרכא. במהדורותיו האחרונות של ברויאר (חורב וכתר ירושלים) נדפסה התיבה במרכא, וכן במכון ממרא.',
                "{א?}, {ל?}, {ש1?} = צָ֭רָתִ֥י ($dexi and $merkha?); the stroke leans rather to the left in the manuscripts close to the Aleppo Codex, except {כתי״ק-מ}, which has no stroke at all on the letter {h:ת} (צָ֭רָתִי), a fact that points to a $gaya and not a $merkha. In Breuer's last editions (Ḥorev and the Jerusalem Crown) the word is printed with a $merkha, and so in Mechon Mamre.",
            ),
        ),
    ),
    # Ps108:3
    (
        "ע֭וּרָֽ֭ה",
        (
            (
                "=א?,ל (קו של דחי וקו של געיה להורות על מקום הטעם), וכך במהדורותיו הראשונות של ברויאר (מוסד הרב קוק וחורב) ובמג״ה, וכמו כן בדפוסים וקורן וסימנים. והשוו לפסוק המקביל בתהלים נז,ט (שם הקווים לדחי ולגעיה פחות ברורים).",
                "MAM = {א?}, {ל} (a $dexi stroke, and a $gaya stroke to show where the stress is), and so in Breuer's first editions (Mossad Harav Kook and Ḥorev) and in {מג״ה}, and likewise in the printed tradition, in Koren and in the Simanim Tanakh. Compare the parallel verse, Psalms 57:9 (there the strokes for the $dexi and the $gaya are less clear).",
            ),
            (
                "א?=ע֖וּרָ֥ה (טרחא ומרכא?); וראו ברויאר, טעמי המקרא, יא.43 עמ' 285 על טרחא ומרכא כשני המשרתים הסמוכים לרביע. וכך נדפס אצל ברויאר בכתר ירושלים וכמו כן במכון ממרא.",
                "{א?} = ע֖וּרָ֥ה ($tarxa and $merkha?); see Breuer, ''Taʿamei ha-Miqra'', 11.43 (p. 285), on $tarxa and $merkha as the two conjunctives nearest $revia. And so it is printed in Breuer's Jerusalem Crown, and likewise in Mechon Mamre.",
            ),
        ),
    ),
    # Ps138:3
    (
        "קָ֭רָֽ֭אתִי",
        (
            (
                "=א?,ל (דחי וקו של געיה להורות על מקום הטעם) וכך במג״ה",
                "MAM = {א?}, {ל} ($dexi, and a $gaya stroke to show where the stress is), and so in {מג״ה}.",
            ),
            (
                "א?=קָ֭רָ֥אתִי (דחי ומרכא?) וכך אצל ברויאר",
                "{א?} = קָ֭רָ֥אתִי ($dexi and $merkha?), and so in Breuer.",
            ),
        ),
    ),
    # Ps139:7
    (
        "אָ֭נָֽ֭ה",
        (
            (
                '=א?,ל?,ק-מ? (דחי וקו של געיה להורות על מקום הטעם), וכך במהדורתו הראשונה של ברויאר (מוסד הרב קוק) ובמג״ה, וכמו כן בדפוסים וקורן וסימנים. הקו די ישר בכתר ובכי"ל, אך נטוי באופן ניכר בכתי"ק-מ. בכתי״ש1 אין קו בכלל באות נו״ן (אָ֭נָה), עובדה שמצביעה על געיה ולא מרכא.',
                "MAM = {א?}, {ל?}, {ק-מ?} ($dexi, and a $gaya stroke to show where the stress is), and so in Breuer's first edition (Mossad Harav Kook) and in {מג״ה}, and likewise in the printed tradition, in Koren and in the Simanim Tanakh. The stroke is fairly straight in the Aleppo Codex and in {ל}, but noticeably slanted in {כתי״ק-מ}. {כתי״ש1} has no stroke at all on the letter {h:נ} (אָ֭נָה), a fact that points to a $gaya and not a $merkha.",
            ),
            (
                "א?,ל?,ק-מ?=אָ֭נָ֥ה (דחי ומרכא?); במהדורותיו האחרונות של ברויאר (חורב וכתר ירושלים) נדפסה התיבה במרכא וכן במכון ממרא.",
                "{א?}, {ל?}, {ק-מ?} = אָ֭נָ֥ה ($dexi and $merkha?); in Breuer's last editions (Ḥorev and the Jerusalem Crown) the word is printed with a $merkha, and so in Mechon Mamre.",
            ),
        ),
    ),
    # Pr13:25
    (
        "אֹ֭כֵֽ֭ל",
        (
            (
                "=א?,ש1 (דחי וקו של געיה להורות על מקום הטעם); למרות שקו הגעיה קצת נטוי, אין הכרח לראות בו מרכא (וכן הכריעו ברויאר במהדורתו הראשונה ומג״ה)",
                "MAM = {א?}, {ש1} ($dexi, and a $gaya stroke to show where the stress is); although the $gaya stroke slants slightly, there is no need to see it as a $merkha (and so Breuer decided in his first edition, as did {מג״ה}).",
            ),
            (
                "אמנם לפי ברויאר א=אֹ֭כֵ֥ל (דחי ומרכא) בשתי מהדורותיו האחרונות (וכן במכון ממרא)",
                "However, according to Breuer, {א} = אֹ֭כֵ֥ל ($dexi and $merkha) in his last two editions (and so in Mechon Mamre).",
            ),
            (
                "ל=אֹ֭כֵל (דחי בלבד) וכמו כן בדפוסים ובקורן",
                "{ל} = אֹ֭כֵל ($dexi only), and likewise in the printed tradition and in Koren.",
            ),
        ),
    ),
    # Jb29:16
    (
        "אָ֭נֹכִֽ֭י",
        (
            (
                "=א?,ל (דחי וקו של געיה להורות על מקום הטעם); למרות שקו הגעיה קצת נטוי, אין הכרח לראות בו מרכא (וכן הכריעו ברויאר במהדורתו הראשונה ומג״ה)",
                "MAM = {א?}, {ל} ($dexi, and a $gaya stroke to show where the stress is); although the $gaya stroke slants slightly, there is no need to see it as a $merkha (and so Breuer decided in his first edition, as did {מג״ה}).",
            ),
            (
                "אמנם לפי ברויאר א=אָ֭נֹכִ֥י (דחי ומרכא) בשתי מהדורותיו האחרונות (וכן במכון ממרא)",
                "However, according to Breuer, {א} = אָ֭נֹכִ֥י ($dexi and $merkha) in his last two editions (and so in Mechon Mamre).",
            ),
            (
                "ש1=אָ֭נֹכִי (דחי בלבד) וכן בדפוסים (קורן=אָֽ֭נֹכִי דחי וגעיה באל״ף)",
                "{ש1} = אָ֭נֹכִי ($dexi only), and so in the printed tradition (Koren = אָֽ֭נֹכִי, $dexi and $gaya on the {h:א}).",
            ),
        ),
    ),
)
_BY_NOTE = _by_note(_TRANSLATIONS)
