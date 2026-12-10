# MAM-OSIS
This product directory has an extract of MAM in OSIS format.

Its source is MAM's Hebrew Wikisource text, through the Wikisource-derived
`MAM-parsed/plus/` and `MAM-simple/` products in this repository.

This OSIS MAM is intended for conversion to SWORD format, for use by STEPBible &amp; CrossWire.

## How current this product is

**This product is not kept continuously current, and has not been since 2026-09-12.**
Until that date, MAM-basics' whole-pipeline run, "mega", regenerated it on every run,
so it tracked the Wikisource text within a run.
It is now regenerated only when someone runs `py/main_mam_osis.py` deliberately,
which means it can lag `MAM-simple/` and `MAM-parsed/plus/` by any amount.

To bring it up to date, run, from the MAM-basics repository root:

```
.venv/Scripts/python.exe py/main_mam_osis.py
```

That reads the incremental BHS JSON folder with the MAM JSON folder as its base, so regenerate
MAM-simple first if its source changed.

MAM-basics also publishes [documentation for MAM OSIS](https://bdenckla.github.io/MAM-basics/MAM-OSIS/) via GitHub Pages.

## Updates keep this file's form

`mapm.osis.xml` and MAM-morphhb's `MAPM.xml` are both OSIS files of MAM, and both go by
the name MAPM, but their forms differ: this file has no parashot, no poetic lines and no
tagged pairs of ketiv and qere. Ben, 2026-12-10, of the next update for SWORD and
STEPBible: "I plan for it just to be a content update of the original SWORD/StepBible
MAPM.xml, not incorporating the format changes and/or added content of the morphhb
version".

## Meteg after silluq

The exporter supports MAM-simple’s `silluq-before-meteg` element. It preserves
the full marked atom and adds `<note type="x-silluq-before-meteg">סילוק לפני געיה</note>`
immediately after the atom and before sof pasuq. The note records the explicit
presence of a meteg after silluq; it does not reproduce MAM’s detailed source apparatus.
