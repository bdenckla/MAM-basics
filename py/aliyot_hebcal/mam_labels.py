"""MAM's aliyah, maftir and weekday-reading labels, read from MAM-parsed/plus/.

Each verse row's second cell, column D, holds at most one item: a ``names.T_VERSE`` call, or
a ``names.T_VARIANT`` call whose reading, its parameter 1, is that call; the variant call's
note, its parameter 2, is documentation and is not read.  The verse call's parameter
``names.P_ALIYAH``, when present, is a ``names.T_ALIYAH`` call.  Of that call's fields,
``F_DISPLAY`` is MAM's displayed label and is not read; ``F_S_NAME`` to ``F_S_MAFTIR`` are the
single parashah's name, aliyah ordinal, weekday-reading part and maftir; and ``F_D_NAME`` to
``F_D_MAFTIR`` are the same for a combined pair.  Ben's "Notes on Aliyot",
``gh-pages/MAM-with-doc/misc/notes_on_aliyot.html``, calls the weekday labels teasers:
kohen, levi and yisrael, with a fourth label at the first verse after yisrael.

Every template, parameter and field is dispatched by name and every value through an
explicit table in ``names``; anything else raises.  A census walk counts the aliyah calls
anywhere in each row and requires the dispatch to have found them all.
"""

import json

from aliyot_hebcal import names as nm
from mb_cmn import hebrew_verse_numerals as hvn

_SINGLE_KEY = {mam: key for key, mam in nm.SINGLE.items()}
_DUAL_KEY = {mam: key for key, mam in nm.DUAL.items()}
_D_FIELDS = (nm.F_D_ORD, nm.F_D_WEEKDAY, nm.F_D_MAFTIR)
_OPTIONAL_FIELDS = {nm.F_S_ORD, nm.F_S_WEEKDAY, nm.F_S_MAFTIR, nm.F_D_NAME, *_D_FIELDS}


class MamLabelError(ValueError):
    """MAM-parsed holds a shape this reader does not handle."""


def fmt_verse(verse):
    """The English form of a (book index, chapter, verse) triple."""
    bi, c, v = verse
    return f"{nm.BOOKS[bi][1]} {c}:{v}"


def read_labels(plus_dir):
    """Return MAM's verses and labels.

    The verses are a list for each book of its (chapter, verse) pairs, in order.  The
    labels map a key (kind, parashah, item) to the label's (book index, chapter, verse).
    The kind is "aliyah", "maftir" or "weekday", or one of those after "combined "; the
    parashah is hebcal's key for it; the item is an aliyah's number, "maftir", or a
    weekday-reading part from ``names.PART_ORDER``.
    """
    verses_by_book, labels = [], {}
    for bi, (stem, book) in enumerate(nm.BOOKS):
        data = json.loads((plus_dir / f"{stem}.json").read_text(encoding="utf-8"))
        if set(data) != {"header", "book39s"} or len(data["book39s"]) != 1:
            raise MamLabelError(f"{stem}: unexpected file shape")
        (bk39,) = data["book39s"]
        verses = []
        for chkey, chapter in bk39["chapters"].items():
            c = _int_key(chkey, f"{book} chapter")
            for vrkey, row in chapter.items():
                if vrkey in nm.PSEUDO_VERSE_KEYS:
                    if _count_named(row, nm.T_ALIYAH):
                        raise MamLabelError(
                            f"{book} {c}: an aliyah call in a pseudo-verse"
                        )
                    continue
                verse = (bi, c, _int_key(vrkey, f"{book} {c}"))
                verses.append(verse[1:])
                for key in _read_row(row, verse):
                    if key in labels:
                        raise MamLabelError(
                            f"{key}: labelled at {fmt_verse(labels[key])} and {fmt_verse(verse)}"
                        )
                    labels[key] = verse
        if verses != sorted(verses):
            raise MamLabelError(f"{book}: verses out of order")
        verses_by_book.append(verses)
    return verses_by_book, labels


def _read_row(row, verse):
    where = fmt_verse(verse)
    if not (isinstance(row, list) and len(row) == 3):
        raise MamLabelError(f"{where}: the row is not three cells")
    cell_d = row[1]
    if not (isinstance(cell_d, list) and len(cell_d) <= 1):
        raise MamLabelError(f"{where}: column D is not a list of at most one item")
    keys, found = [], 0
    for item in cell_d:
        name = item.get("tmpl_name") if isinstance(item, dict) else None
        if name == nm.T_VERSE:
            call = item
        elif name == nm.T_VARIANT:
            params = _params(
                item, {nm.P_VARIANT_READING, nm.P_VARIANT_NOTE}, set(), where
            )
            call = params[nm.P_VARIANT_READING]
            if isinstance(call, list) and len(call) == 1:
                call = call[0]
            if not (isinstance(call, dict) and call.get("tmpl_name") == nm.T_VERSE):
                raise MamLabelError(
                    f"{where}: a variant call whose reading is not a verse call"
                )
        else:
            raise MamLabelError(f"{where}: unexpected column D item {name!r}")
        aliyah = _read_verse_call(call, verse)
        if aliyah is not None:
            found += 1
            keys += _read_aliyah(aliyah, where)
    if found != _count_named(row, nm.T_ALIYAH):
        raise MamLabelError(
            f"{where}: an aliyah call outside the places this reader looks"
        )
    return keys


def _read_verse_call(call, verse):
    """The verse call's aliyah call, or None.  Its seder parameter is not read."""
    where = fmt_verse(verse)
    params = _params(
        call,
        {nm.P_BOOK, nm.P_CHAPTER, nm.P_VERSE},
        {nm.P_SEDER, nm.P_ALIYAH},
        where,
    )
    numbers = (
        _numeral(params[nm.P_CHAPTER], where),
        _numeral(params[nm.P_VERSE], where),
    )
    if numbers != verse[1:]:
        raise MamLabelError(f"{where}: the verse call is numbered {numbers}")
    return params.get(nm.P_ALIYAH)


def _read_aliyah(call, where):
    """The label keys of one aliyah call."""
    if not (isinstance(call, dict) and call.get("tmpl_name") == nm.T_ALIYAH):
        raise MamLabelError(f"{where}: the aliyah parameter holds no aliyah call")
    params = _params(call, {nm.F_DISPLAY, nm.F_S_NAME}, _OPTIONAL_FIELDS, where)
    for field, value in params.items():
        if not (isinstance(value, str) and value):
            raise MamLabelError(
                f"{where}: aliyah field {field} is not a non-empty string"
            )
    keys = _labels_of(
        params,
        (nm.F_S_NAME, nm.F_S_ORD, nm.F_S_WEEKDAY, nm.F_S_MAFTIR),
        _SINGLE_KEY,
        "",
        where,
    )
    if not keys:
        raise MamLabelError(f"{where}: an aliyah call with no single parashah's label")
    if nm.F_D_NAME in params:
        dual = _labels_of(
            params,
            (nm.F_D_NAME, *_D_FIELDS),
            _DUAL_KEY,
            "combined ",
            where,
        )
        if not dual:
            raise MamLabelError(f"{where}: a combined pair's name with no label")
        keys += dual
    elif any(field in params for field in _D_FIELDS):
        raise MamLabelError(f"{where}: combined labels with no combined pair's name")
    return keys


def _labels_of(params, fields, name_table, prefix, where):
    f_name, f_ord, f_weekday, f_maftir = fields
    parashah = _lookup(name_table, params[f_name], where, "parashah name")
    keys = []
    if f_ord in params:
        number = _lookup(nm.ORDINALS, params[f_ord], where, "ordinal")
        keys.append((prefix + "aliyah", parashah, number))
    if f_weekday in params:
        part = _lookup(
            nm.WEEKDAY_PARTS, params[f_weekday], where, "weekday-reading part"
        )
        keys.append((prefix + "weekday", parashah, part))
    if f_maftir in params:
        if params[f_maftir] != nm.MAFTIR:
            raise MamLabelError(f"{where}: unknown maftir value {params[f_maftir]!r}")
        keys.append((prefix + "maftir", parashah, "maftir"))
    return keys


def _count_named(node, name):
    """Census walk: the calls of the named template anywhere below node."""
    if isinstance(node, dict):
        own = 1 if node.get("tmpl_name") == name else 0
        return own + sum(_count_named(child, name) for child in node.values())
    if isinstance(node, list):
        return sum(_count_named(child, name) for child in node)
    return 0


def _params(call, required, optional, where):
    if not (isinstance(call, dict) and set(call) == {"tmpl_name", "tmpl_params"}):
        raise MamLabelError(f"{where}: unexpected template shape")
    params = call["tmpl_params"]
    if not isinstance(params, dict):
        raise MamLabelError(f"{where}: {call['tmpl_name']} has no parameter mapping")
    if not required <= set(params) <= required | optional:
        raise MamLabelError(f"{where}: {call['tmpl_name']} has fields {sorted(params)}")
    return params


def _int_key(key, where):
    if not (isinstance(key, str) and key.isascii() and key.isdigit() and key[0] != "0"):
        raise MamLabelError(f"{where}: unexpected key {key!r}")
    return int(key)


def _numeral(text, where):
    if not isinstance(text, str) or text not in hvn.STR_TO_INT_DIC:
        raise MamLabelError(f"{where}: unexpected verse numeral {text!r}")
    return hvn.STR_TO_INT_DIC[text]


def _lookup(table, value, where, what):
    if value not in table:
        raise MamLabelError(f"{where}: unknown {what} {value!r}")
    return table[value]
