"""Text with an explanation that a pointer over it shows, as a term or a siglum has, a correction's
note, and what only the English has.

The English edition of MAM's introduction (inline.py) and the English of MAM's doc-notes
(mb_misc/doc_note_english.py) share these, so that a correction looks and works alike in both, and
an addition has one class in both.
"""

from mb_misc import mb_html, printed_tradition


def explained(contents, explanation):
    """contents with an explanation that a pointer over them shows."""
    attr = {"class": printed_tradition.CLASS, "title": explanation}
    return mb_html.abbr(contents, attr)


def added(contents):
    """contents that only the English has, which run left to right even within Hebrew."""
    return mb_html.span(contents, {"class": "added", "dir": "ltr"})


def corrected(contents, note):
    """contents with a correction's note.  A term or a siglum in them has an explanation of its
    own, which a pointer over it would show in place of the note, so the note takes it in.
    """
    contents, inner = _without_explanations(contents)
    # An explanation that is a sentence, as WLC's is, has its period already.
    shown = "; ".join(dict.fromkeys(inner)).removesuffix(".")
    return explained(contents, f"{shown}. {note}" if shown else note)


def _without_explanations(parts):
    """parts with no explained element round any of them, and the explanations taken off."""
    out, explanations = [], []
    for part in parts:
        if isinstance(part, str):
            out.append(part)
            continue
        attr = part.get("attr") or {}
        contents, inner = _without_explanations(part.get("contents") or ())
        is_explained = attr.get("class") == printed_tradition.CLASS
        if part["_htel_tag"] == "abbr" and is_explained:
            out.extend(contents)
            explanations.append(attr["title"])
        else:
            out.append({**part, "contents": contents} if contents else part)
        explanations.extend(inner)
    return out, explanations
