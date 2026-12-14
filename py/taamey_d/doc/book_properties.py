from taamey_d.doc.book_codes import BK_AMOS, BK_DANIEL, BK_DEUTER, BK_ESTHER, BK_EXODUS
from taamey_d.doc.book_codes import BK_EZEKIEL, BK_EZRA, BK_FST_CHRONICLES, BK_FST_KINGS
from taamey_d.doc.book_codes import BK_FST_SAMUEL, BK_GENESIS, BK_HOSEA, BK_ISAIAH
from taamey_d.doc.book_codes import BK_JEREMIAH, BK_JOB, BK_JOEL, BK_JONAH, BK_JOSHUA
from taamey_d.doc.book_codes import BK_JUDGES, BK_KOHELET, BK_LAMENTATIONS, BK_LEVITICUS
from taamey_d.doc.book_codes import BK_MALAKHI, BK_MIKHAH, BK_NAXUM, BK_NEXEMIAH
from taamey_d.doc.book_codes import BK_NUMBERS, BK_OBADIAH, BK_PROVERBS, BK_PSALMS
from taamey_d.doc.book_codes import BK_RUTH, BK_SND_CHRONICLES, BK_SND_KINGS
from taamey_d.doc.book_codes import BK_SND_SAMUEL, BK_SONG_OF_SONGS, BK_TSEFANIAH
from taamey_d.doc.book_codes import BK_XABAQQUQ, BK_XAGGAI, BK_ZEKHARIAH

BOOK_PROPERTIES = {
    BK_GENESIS: ("Gen.", "A1"),
    BK_EXODUS: ("Exo.", "A2"),  # E in contrast to Ee, Ec, Es, Ezr
    BK_LEVITICUS: ("Lev.", "A3"),  # L in contrast to La
    BK_NUMBERS: ("Num.", "A4"),  # N in contrast to Ne & Na
    BK_DEUTER: ("Deut.", "A5"),  # D in contrast to Da
    BK_JOSHUA: ("Js.", "B1"),  # Jo.*: JsJlJnJb
    BK_JUDGES: ("Ju.", "B2"),
    BK_FST_SAMUEL: ("1Sam.", "BA"),
    BK_SND_SAMUEL: ("2Sam.", "BB"),
    BK_FST_KINGS: ("1Kgs.", "BC"),
    BK_SND_KINGS: ("2Kgs.", "BD"),
    BK_ISAIAH: ("Isa.", "C1"),
    BK_JEREMIAH: ("Jer.", "C2"),
    BK_EZEKIEL: ("Eze.", "C3"),  # Ez.*: EeEr
    BK_HOSEA: ("Ho.", "CA"),
    BK_JOEL: ("Jl.", "CB"),  # Jo.*: JsJlJnJb
    BK_AMOS: ("Amos", "CC"),  # Not abbreviated since already so short
    BK_OBADIAH: ("O.", "CD"),
    BK_JONAH: ("Jn.", "CE"),  # Jo.*: JsJlJnJb
    BK_MIKHAH: ("Mi.", "CF"),
    BK_NAXUM: ("Na.", "CG"),
    BK_XABAQQUQ: ("Hab.", "CH"),  # Ha.*: HbHg
    BK_TSEFANIAH: ("Tsef.", "CI"),  # was Zp (see note below)
    BK_XAGGAI: ("Ḥag.", "CJ"),  # Ha.*: HbHg
    BK_ZEKHARIAH: ("Zc.", "CK"),  # Zc (see note below)
    BK_MALAKHI: ("Mal.", "CL"),
    BK_PSALMS: ("Psa.", "D1"),
    BK_PROVERBS: ("Pro.", "D2"),
    BK_JOB: ("Job", "D3"),  # Not abbreviated since already so short
    BK_SONG_OF_SONGS: ("Song", "E1"),  # Not abbreviated since already so short
    BK_RUTH: ("R.", "E2"),
    BK_LAMENTATIONS: ("La.", "E3"),
    BK_KOHELET: ("Koh.", "E4"),
    BK_ESTHER: ("Esth.", "E5"),
    BK_DANIEL: ("Dan.", "F1"),
    BK_EZRA: ("Ezra", "FA"),  # Not abbreviated since already so short
    BK_NEXEMIAH: ("Ne.", "FB"),
    BK_FST_CHRONICLES: ("1Chr.", "FC"),
    BK_SND_CHRONICLES: ("2Chr.", "FD"),
    # Zechariah is Zc since Ze would have been ambiguous with Tsefaniah when
    # Tsefaniah was spelled Zephaniah.
}
