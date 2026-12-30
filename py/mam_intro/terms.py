"""The technical terms of the English edition of MAM's introduction.

Ben's policy of 2026-12-22, in doc/english-translation-decisions.md: a technical term, the
name of an accent, a point or a mark, or another term of the Masorah's, appears in the
English as unpointed Hebrew, with its transliteration on hover.  An English text file writes
each term as a placeholder, such as ``$dagesh``, and HEBREW gives the placeholder's Hebrew.

Three of the terms are names of codices, and the hover of each says what it is.  EXPLANATIONS has
these hovers.  Ben asked for them on 2026-12-30, as the same document says.

THE TRANSLITERATION IS THE HOUSE'S, NOT THIS MODULE'S.  Where mb_author/author.py has the
placeholder, its spelling is read from there, so that the edition cannot disagree with the
site's other authored pages.  _ROMANIZED_HERE holds only the placeholders that author.py
lacks, and a placeholder in both places raises.  They are not added to author.py because its
own check would then refuse the bare word in every authored page that has it.

A new chapter's new terms are added to HEBREW.
"""

from mb_author import author

HEBREW = {
    "$ah": "אתנח הפוך",
    "$al_taj": "אלתאג׳",
    "$atnax": "אתנח",
    "$azil_veate": "אזיל ואתי",
    "$azla": "אזלא",
    "$azla_legarmeh": "אזלא לגרמיה",
    "$dagesh": "דגש",
    "$dagesh_qal": "דגש קל",
    "$dagesh_xazaq": "דגש חזק",
    "$darga": "דרגא",
    "$dexi": "דחי",
    "$furtive_patax": "פתח גנוב",
    "$galgal": "גלגל",
    "$gaya": "געיה",
    "$geresh": "גרש",
    "$germuq": "גרש מוקדם",
    "$gershayim": "גרשיים",
    "$illuy": "עילוי",
    "$ketiv": "כתיב",
    "$legarmeh": "לגרמיה",
    "$mahapakh": "מהפך",
    "$mahapakh_legarmeh": "מהפך לגרמיה",
    "$mahapakh_metsunnar": "מהפך מצונר",
    "$mappiq": "מפיק",
    "$maqaf": "מקף",
    "$masorah_gedolah": "מסורה גדולה",
    "$masorah_qetanah": "מסורה קטנה",
    "$masorah_sofit": "מסורה סופית",
    "$merkha": "מרכא",
    "$merkha_kefulah": "מרכא כפולה",
    "$meteg": "מתג",
    "$metigah": "מתיגה",
    "$mishneh": "משנה",
    "$munax": "מונח",
    "$munleg": "מונח לגרמיה",
    "$naqdan": "נקדן",
    "$nasog_axor": "נסוג אחור",
    "$oleh": "עולה",
    "$oleh_veyored": "עולה ויורד",
    "$parashah": "פרשה",
    "$paseq": "פסק",
    "$pashta": "פשטא",
    "$patax": "פתח",
    "$pazer": "פזר",
    "$pazer_gadol": "פזר גדול",
    "$pazer_qatan": "פזר קטן",
    "$pesiq": "פסיק",
    "$petuxah": "פתוחה",
    "$qadma": "קדמא",
    "$qamats": "קמץ",
    "$qamats_raxav": "קמץ רחב",
    "$qamats_xatuf": "קמץ חטוף",
    "$qarney_parah": "קרני פרה",
    "$qere": "קרי",
    "$qg": "קמץ גדול",
    "$qq": "קמץ קטן",
    "$qubuts": "קובוץ",
    "$rafeh": "רפה",
    "$revia": "רביע",
    "$revia_gadol": "רביע גדול",
    "$revia_qatan": "רביע קטן",
    "$revmug": "רביע מוגרש",
    "$segol": "סגול",
    "$setumah": "סתומה",
    "$shalish": "שליש",
    "$shalshelet": "שלשלת",
    "$shalshelet_gedolah": "שלשלת גדולה",
    "$shalshelet_qetanah": "שלשלת קטנה",
    "$shewa": "שווא",
    "$shewa_na": "שווא נע",
    "$shewa_nax": "שווא נח",
    "$shuruq": "שורוק",
    "$silluq": "סילוק",
    "$sof_pasuq": "סוף פסוק",
    "$taam_elyon": "הטעם העליון",
    "$taam_taxton": "הטעם התחתון",
    "$taama_qadma": "טעמא קדמא",
    "$taj": "תאג׳",
    "$tarxa": "טרחא",
    "$telisha": "תלישא",
    "$telisha_gedolah": "תלישא גדולה",
    "$telisha_qetannah": "תלישא קטנה",
    "$teres": "טרס",
    "$tevir": "תביר",
    "$tijan": "תיג׳אן",
    "$tipexa": "טפחא",
    "$tiqqun_qorim": "תיקון קוראים",
    "$tiqqun_soferim": "תיקון סופרים",
    "$trei_taamei": "תרי טעמי",
    "$trein_xutrin": "תרין חוטרין",
    "$tsere": "צירה",
    "$tsinnor": "צינור",
    "$tsinnorit": "צינורית",
    "$xataf": "חטף",
    "$xataf_patax": "חטף פתח",
    "$xataf_qamats": "חטף קמץ",
    "$xataf_segol": "חטף סגול",
    "$xataf_xiriq": "חטף חיריק",
    "$xiriq": "חיריק",
    "$xolam": "חולם",
    "$yatir": "יתיר",
    "$yby": "ירח בן יומו",
    "$yetiv": "יתיב",
    "$yored": "יורד",
    "$zaqef": "זקף",
    "$zaqef_gadol": "זקף גדול",
    "$zaqef_qatan": "זקף קטן",
    "$zarqa": "זרקא",
}

_ROMANIZED_HERE = {
    "$al_taj": "al-taj",
    "$azil_veate": "azil ve-ate",
    "$azla_legarmeh": "azla legarmeh",
    "$dagesh_qal": "dagesh qal",
    # author.py's $gaya is the Hebrew word itself, and its $gaya_with_half_ring_for_ayin the
    # transliteration.
    "$gaya": "gaʿya",
    "$furtive_patax": "pataḥ ganuv",
    "$mahapakh_legarmeh": "mahapakh legarmeh",
    "$mahapakh_metsunnar": "mahapakh metsunnar",
    # Ben's spelling, 2026-12-22 (decision 331-1), which shows the doubled pe.
    "$mappiq": "mappiq",
    "$masorah_sofit": "masorah sofit",
    "$merkha_kefulah": "merkha kefulah",
    "$metigah": "metigah",
    "$mishneh": "mishneh",
    "$nasog_axor": "nasog aḥor",
    "$pazer_qatan": "pazer qatan",
    "$pesiq": "pesiq",
    "$qamats_raxav": "qamats raḥav",
    "$qamats_xatuf": "qamats ḥatuf",
    "$qubuts": "qubuts",
    "$revia_gadol": "revia gadol",
    "$revia_qatan": "revia qatan",
    "$shalish": "shalish",
    "$shewa_na": "shewa naʿ",
    "$shewa_nax": "shewa naḥ",
    "$silluq": "silluq",
    "$taam_elyon": "ha-taʿam ha-ʿelyon",
    "$taam_taxton": "ha-taʿam ha-taḥton",
    "$taama_qadma": "taʿma qadma",
    "$taj": "taj",
    "$telisha_qetannah": "telisha qetannah",
    "$teres": "teres",
    "$tijan": "tijan",
    "$tiqqun_qorim": "tiqqun qorim",
    "$tiqqun_soferim": "tiqqun soferim",
    "$trei_taamei": "trei taʿamei",
    "$trein_xutrin": "trein ḥutrin",
    "$xataf_qamats": "ḥataf qamats",
    "$xataf_xiriq": "ḥataf ḥiriq",
    "$yatir": "yatir",
    "$zaqef": "zaqef",
    "$zaqef_gadol": "zaqef gadol",
    "$zaqef_qatan": "zaqef qatan",
}

# The hover of each term that has more on it than a transliteration.  It says what the term is, and
# then gives the word in plain Latin letters: Ben dislikes a bar over a long vowel.
EXPLANATIONS = {
    "$al_taj": "the Crown, that is, the Aleppo Codex (al-taj, in Arabic)",
    "$taj": (
        "a copy of the Bible or of a part of it, usually a Yemenite manuscript (taj, Arabic"
        " for “crown”)"
    ),
    "$tijan": (
        "Yemenite manuscripts of the Bible, known for their accuracy (tijan, Arabic for"
        " “crowns”)"
    ),
}


def hover(key):
    """The text of a term's hover: what it is, for a term of EXPLANATIONS, or its transliteration."""
    return EXPLANATIONS.get(key) or romanized(key)


def romanized(key):
    """A term's transliteration."""
    house = author.romanized_text(key)
    if key in _ROMANIZED_HERE:
        if house is not None:
            raise ValueError(f"{key} is in author.py too: {house!r}")
        return _ROMANIZED_HERE[key]
    if house is None:
        raise ValueError(f"no transliteration for {key}")
    return house
