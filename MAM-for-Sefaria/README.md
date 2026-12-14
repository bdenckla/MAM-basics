# MAM-for-Sefaria in MAM-basics

This product directory contains an extract of MAM (Miqra According to the Masorah) suitable for import into Sefaria.

The source of this data is MAM's Hebrew Wikisource text, through the
Wikisource-derived `MAM-parsed/plus/` and `MAM-simple/` products in this repository.

## How current this product is

**This product is not kept continuously current, and has not been since 2026-09-12.**
Until that date, MAM-basics' whole-pipeline run, "mega", regenerated it on every run,
so it tracked the Wikisource text within a run.
It is now regenerated only when someone runs `py/main_mam4sef.py` deliberately,
which means it can lag `MAM-simple/` and `MAM-parsed/plus/` by any amount.

To bring it up to date, run, from the MAM-basics repository root:

```
.venv/Scripts/python.exe py/main_mam4sef.py --both-sef-and-ajf
```

That reads the incremental Sefaria and BHS JSON folders with the MAM JSON folder as their base,
so regenerate MAM-simple first if its source changed.

Other versions/formats of MAM (each with their tradeoffs) include:

* [MAM-simple](../MAM-simple/)
* [MAM-parsed](../MAM-parsed/README.md)

MAM-basics publishes the [documentation of the MAM-for-Sefaria encoding](https://bdenckla.github.io/MAM-basics/MAM-for-Sefaria/).

The files under `csv/` keep the order of each ketiv/qere pair that MAM's rendered pages on
Hebrew Wikisource have: the qere first in about one pair in eight, mostly where the pair follows
a maqaf. The files under `csv-ajf/` have the ketiv first throughout.

Questions? Email maintainer@miqra.simplelogin.com.

## Releases

Sefaria takes this product from releases of MAM-basics tagged `mam-for-sefaria-YYYY-MM-DD`,
each with one attachment, `MAM-for-Sefaria.zip`, holding the files under `csv/`.
[doc/mam-for-sefaria-release.md](../doc/mam-for-sefaria-release.md) gives the procedure.
The earlier releases, from 2023 to 2025, were made in
[`bdenckla/MAM-for-Sefaria`](https://github.com/bdenckla/MAM-for-Sefaria/releases),
before this product moved into MAM-basics on 2026-09-06.

## Meteg after silluq

When MAM’s source annotation identifies silluq before a later meteg, the Sefaria
and AJF exporters remove every U+05BD after the identified silluq. They retain the
silluq, every other letter and mark, and the following sof pasuq. The two current
cases, 1 Kings 7:37 and Job 4:12, each have exactly one meteg after silluq.
The source template itself has no explanatory-note parameter. Its two calls sit
inside existing `נוסח` annotations. Those detailed source notes are omitted when
MAM-simple is produced; the Sefaria/AJF exporters add no explanatory note.
MAM-simple preserves the full text and
its explicit position metadata; the exporters use that metadata rather than
assuming that the last U+05BD is silluq. This behavior is supported before the
source template’s first use and takes effect when the product is regenerated.
