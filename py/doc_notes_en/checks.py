"""The checks on the English of MAM's doc-notes, each entry against its own Hebrew.

1. The English parses: its terms and sigla are in the shared tables, no term stands in
   transliteration, and no Hebrew stands outside a construct.
2. Each siglum with its signs, and each other quotation, is in the Hebrew.
3. Whatever the English must keep is in it as many times as in the Hebrew: each siglum with its
   signs, each pointed word, each link, each square bracket, and the signs ! and ? of the notation.
   A bracket or a siglum that only the English has is in {{added|...}}, and checks 2 and 3 leave it
   out.  In place of the notation's equals sign the English has words, so it shows none, and a
   doc-part that opens with an equals sign opens with "MAM has ".
4. Each source that the Hebrew names in a whole word has its English name in the English
   (named_sources.py).  A shelf mark of St. Petersburg stands there without its city, so the
   English does not name that city.
5. The references to verses agree, each abbreviated as the Hebrew abbreviates it.
6. The same Hebrew has the same English everywhere.
7. The files are in their canonical form (data.py), in the order of verses, with the Hebrew in MAM's
   order of marks and the Latin letters precomposed.
8. The tables of what the constructs stand for are as tables.py makes them.

An entry's ``why``, such as "check 4: סימנים here is “signs”", exempts it from the checks of 3 to 6
that it names.  A ``why`` that no longer exempts the entry from anything is a problem too.

An entry that marks its doc-part as untranslated has None for its English and a ``why`` that begins
"untranslated: ", and neither may stand without the other.  Checks 1 to 6 are not made on it.

A doc-part that is behind, or has no English yet, is no problem here: behind.py lists it.
"""

import re
from collections import Counter, defaultdict

from doc_notes_en import data, hebrew_side, named_sources, tables
from mam_intro import verse_refs
from mb_cmn import bib_locales as tbn
from mb_cmn import uni_denorm
from mb_misc import doc_note_english

_WHY_RE = re.compile(r"checks? (?P<numbers>[3-6](?:(?:, | and )[3-6])*): .+")
_UNTRANSLATED_RE = re.compile("untranslated: .+")
_COMBINING_LATIN_RE = re.compile("[\u0300-\u034e\u0350-\u036f]")


def problems():
    """Every problem of every file, each as a line."""
    found = []
    english_of = defaultdict(set)
    for bk24id in tbn.ALL_BK24_IDS:
        contents = data.read_file(bk24id)
        found.extend(_problems_of_form(bk24id, contents))
        for book in contents["book39s"]:
            for entry in book["entries"]:
                place = f"{book['book']} {entry['cv']} {entry['he']!r}"
                if entry["en"] is not None and 6 not in _exempt_from(entry):
                    english_of[entry["he"]].add((entry["en"], place))
                found.extend(f"{place}: {x}" for x in problems_of(entry))
    for renderings in english_of.values():
        if len({english for english, _place in renderings}) > 1:
            places = "; ".join(f"{place}: {en}" for en, place in sorted(renderings))
            found.append(f"check 6: one Hebrew, more than one English: {places}")
    return found + [f"check 8: {x}" for x in tables.problems()]


def problems_of(entry):
    """The problems of one entry that need no other entry, those of checks 1 to 5 and of a mark."""
    says_untranslated = _UNTRANSLATED_RE.fullmatch(entry.get("why", "")) is not None
    if entry["en"] is None:
        if says_untranslated:
            return []
        return ['no English, and no why that begins "untranslated: "']
    if says_untranslated:
        return ['English, and a why that begins "untranslated: "']
    try:
        doc_note_english.translation(entry["en"], entry["he"])
        english, hebrew = doc_note_english.without_corrections(entry["en"], entry["he"])
    except ValueError as error:
        return [f"check 1 or 2: {error}"]
    if "why" in entry and not _WHY_RE.fullmatch(entry["why"]):
        return [f"a why that names no check of 3 to 6: {entry['why']!r}"]
    by_check = {
        3: _missing_or_added(hebrew, english) + _equals_signs(entry["en"]),
        4: _unnamed_sources(hebrew, english) + _named_city(english),
        5: _references(hebrew, english),
    }
    exempt = _exempt_from(entry)
    found = [
        f"check {number}: {x}"
        for number, its_problems in by_check.items()
        if number not in exempt
        for x in its_problems
    ]
    idle = [x for x in exempt if x in by_check and not by_check[x]]
    return found + [f"a why with nothing to exempt from check {x}" for x in idle]


def _exempt_from(entry):
    match = _WHY_RE.fullmatch(entry.get("why", ""))
    return {int(x) for x in re.findall("[3-6]", match["numbers"])} if match else set()


def _missing_or_added(hebrew, english):
    plain_hebrew = hebrew_side.plain(hebrew)
    quoted = doc_note_english.quotations(english)
    signless = [x for is_siglum, x in quoted if is_siglum and x.strip("?!")]
    words = [
        word
        for is_siglum, x in quoted
        if not is_siglum
        for word in hebrew_side.pointed_words(x)
    ]
    pairs = [
        ("siglum", hebrew_side.sigla_with_signs(hebrew), signless),
        ("pointed word", hebrew_side.pointed_words(plain_hebrew), words),
        ("link", doc_note_english.links(hebrew), doc_note_english.links(english)),
        ("sign", _signs(hebrew), _signs(english)),
        ("bracket", _brackets(hebrew), _brackets(english)),
    ]
    found = []
    for kind, in_hebrew, in_english in pairs:
        in_hebrew, in_english = Counter(in_hebrew), Counter(in_english)
        for x, count in (in_hebrew - in_english).items():
            found.append(f"the English lacks {count} of the {kind} {x!r}")
        for x, count in (in_english - in_hebrew).items():
            found.append(f"the Hebrew lacks {count} of the {kind} {x!r}")
    if hebrew.startswith("=") and not english.startswith("MAM has "):
        found.append('the English does not open with "MAM has "')
    return found


def _equals_signs(english):
    """The problem of an English that shows an equals sign, with its corrections as they show."""
    shown = _without_addresses(doc_note_english.with_corrections_as_shown(english))
    return ["the English has an equals sign, not words"] if "=" in shown else []


def _signs(text):
    """The signs of doubt and of surprise in a text, apart from those of a link's address."""
    return re.findall("[!?]", _without_addresses(text))


def _brackets(text):
    """The opening square brackets of a text, apart from those of its links and its additions."""
    typed = doc_note_english.without_additions(text)
    return re.findall(r"\[", doc_note_english.without_constructs(typed))


def _without_addresses(text):
    for href in doc_note_english.links(text):
        text = text.replace(href, "")
    return text


def _unnamed_sources(hebrew, english):
    return [
        f"the Hebrew names {name} {in_hebrew} time(s) and the English {in_english}"
        for name, in_hebrew, in_english in named_sources.missing(
            hebrew_side.plain(hebrew), english
        )
    ]


def _named_city(english):
    """The problem of an English that names St. Petersburg, as the Hebrew does in a shelf mark."""
    count = english.count("Petersburg")
    return [f"the English names St. Petersburg {count} time(s)"] if count else []


def _references(hebrew, english):
    in_hebrew = Counter(
        (book, form, chapter, verse)
        for _match, book, form, chapter, verse in hebrew_side.references(
            hebrew_side.plain(hebrew)
        )
    )
    in_english = Counter(verse_refs.in_english(english))
    return [
        *(f"the English lacks the reference {x}" for x in in_hebrew - in_english),
        *(f"the Hebrew lacks the reference {x}" for x in in_english - in_hebrew),
    ]


def _problems_of_form(bk24id, contents):
    path = data.path_for(bk24id)
    found = []
    if path.read_bytes() != data.canonical_text(contents).encode("utf-8"):
        found.append(f"check 7: {path.name} is not in its canonical form")
    if tuple(x["book"] for x in contents["book39s"]) != tbn.bk39ids_of_bk24(bk24id):
        found.append(f"check 7: {path.name} has other books than its own")
    for book in contents["book39s"]:
        entries = book["entries"]
        verses = [data.verse_order(x["cv"]) for x in entries]
        if verses != sorted(verses):
            found.append(f"check 7: {book['book']} is not in the order of its verses")
        keys = Counter((x["cv"], x["he"]) for x in entries)
        found.extend(f"check 7: {k} is there twice" for k, n in keys.items() if n > 1)
        for entry in entries:
            place = f"check 7: {book['book']} {entry['cv']} {entry['he']!r}"
            # All but the English of a mark, which problems_of checks.
            texts = {key: x for key, x in entry.items() if (key, x) != ("en", None)}
            if not set(entry) <= {"cv", "he", "en", "why"} or not all(texts.values()):
                found.append(f"{place} has an unknown key or an empty value")
            for side in ("he", "en"):
                if not uni_denorm.has_std_mark_order(texts.get(side, "")):
                    found.append(f"{place}: marks not in MAM's order in its {side}")
            if _COMBINING_LATIN_RE.search(texts.get("en", "")):
                found.append(f"{place}: a Latin letter with a combining mark")
    return found
