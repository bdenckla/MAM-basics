"""Write gh-pages/intro-doc-evidence/: an index, and one page for each question.

    main_authored.py gen-intro-doc-evidence

Each page is about a place where MAM's Introduction and MAM's doc-notes do not agree, or where one of them
seems wrong.  It quotes both, shows the evidence, and says what Claude proposes, or what was decided once its
question was settled.  The questions come from the audit of doc/intro-doc-audit/, or came up in the work on them.
Ben, 2026-12-29: "I suggest that each one of them be made a GitHub Pages-served web page of its own, pointed to
from the relevant github issue".  No page here links to the audit's page, since Ben asked on 2026-10-31 that no
other page do so.

torah.py, prophets.py, writings.py and twenty_doc_notes.py have the pages' words.  in/intro-doc-evidence/ has what
the pages quote: the passages, frozen as they were on one day, the transcriptions of the printed books, and the
images' captions.  The images themselves are tracked only in gh-pages/intro-doc-evidence/img/.
"""

import re
from pathlib import Path

from intro_doc_evidence import (
    data,
    lint,
    notes,
    prophets,
    torah,
    twenty_doc_notes,
    writings,
)
from intro_doc_evidence import html_parts as H
from intro_doc_evidence.page import Image, issue
from mb_cmn import paths, provenance, site_links
from near_aleppo import link_presentation

SITE = paths.gh_pages_dir()
PAGES = (*torah.PAGES, *prophets.PAGES, *writings.PAGES, twenty_doc_notes.PAGE)
WRITTEN = "2026-12-29"
# the audit's 28 cases: these have no page, and one of the others has two
NO_CONTRADICTION = (
    "Exodus 7:13",
    "2 Kings 18:27",
    "Isaiah 44:14",
    "Jeremiah 31:27",
    "Daniel 5:16",
)
CASES = 28
SHEETS = tuple(
    site_links.site_href_from_folder(H.FOLDER, target)
    for target in (
        "document.css",
        "MAM-with-doc/misc/style.css",
        f"{H.FOLDER}/style.css",
    )
)
ARROWS = site_links.site_href_from_folder(
    H.FOLDER, f"near-aleppo/{link_presentation.STYLESHEET}"
)
CAVEAT = (
    "<em>AI-generated page, not yet reviewed by a human.</em> Claude, an AI model, "
)
NUMBERS = ("no", "one", "two", "three", "four", "five")


def section(parts):
    """A section's paragraphs, images and tables, in their order."""
    out = []
    for part in parts:
        if isinstance(part, Image):
            out.append(H.figure(part.name))
        elif isinstance(part, str):
            out.append(f"<p>{H.relinked(H.rich(part))}</p>")
        else:
            out.append(part())
    return "\n".join(out)


def document(title, body, name, wide=False):
    """The whole page, with an arrow at each of its links but those from an image to its own file."""
    sheets = "\n".join(f'<link rel="stylesheet" href="{href}">' for href in SHEETS)
    text = (
        "<!doctype html>\n"
        '<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f"<title>{title}</title>\n{sheets}\n</head>\n<body{' class="wide"' if wide else ''}>\n{body}\n</body>\n</html>\n"
    )
    return link_presentation.apply(
        text,
        name,
        css_href=ARROWS,
        site_directory=H.FOLDER,
        is_unmarked=lambda href: href.startswith("img/"),
    )


def _listed(items):
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def caveat(page):
    """Who wrote the page, and when."""
    revised = f" and revised it on {page.revised}" if page.revised else ""
    return f"{CAVEAT}wrote it on {page.written or WRITTEN}{revised}"


def where_followed(page):
    """Links to the issue and to the change records of UXLC."""
    out = ["On GitHub: " + ", ".join(issue(number) for number in page.issues) + "."]
    if page.uxlc:
        records = ", ".join(H.uxlc_change(*ref.split(" ", 1)) for ref in page.uxlc)
        out.append(f"About the same place, in the change records of UXLC: {records}.")
    return "<ul>\n" + "".join(f"<li>{item}</li>\n" for item in out) + "</ul>"


def _decided(page, both):
    """What was decided on a settled question, and the passages that were changed, with the key to all passages."""
    made = H.made(page.slug)
    return "\n".join(
        (section(page.decision), made, notes.key("", both + made, list(page.key)))
    )


def page_body(page):
    quoted = data.quoted(page.slug)
    both = H.both(page.slug)
    passages = both + (H.changes(page.slug) if page.change else "")
    assert bool(page.forms) == bool(quoted.get("forms")), page.slug
    made = "made" in quoted  # whether MAM was changed once the question was settled
    assert bool(page.settled) == bool(page.decision), page.slug
    assert page.settled or not made, page.slug
    wrong = [section(page.wrong)]
    if page.forms:
        wrong.append(H.in_question(page.slug, page.forms))
    if made:
        # the key to the signs stands under the first table, which is that of the changes
        wrong += [both, notes.key(both, "", [])]
        parts = [("What did not agree", "\n".join(wrong))]
    else:
        wrong += [both, notes.key(both, passages, list(page.key))]
        parts = [("What does not agree", "\n".join(wrong))]
    if page.settled:
        assert not page.change and not page.left and "changes" not in quoted, page.slug
        since = "MAM has been changed" if made else "nothing has been changed in MAM"
        state = (
            f"{caveat(page)}. The question was settled on {page.settled}, and {since}."
        )
        decision = _decided(page, both) if made else section(page.decision)
        answer = "Claude’s answer" if made else "What the sources say"
        parts = [
            ("What was decided", decision),
            *parts,
            (answer, section(page.answer)),
        ]
    elif page.change:
        assert not page.left and quoted["changes"], page.slug
        state = f"{caveat(page)}, and proposes a change. Nobody has decided on it, and nothing has been changed in MAM."
        change = (
            "<p>Claude proposes this change. What changes is highlighted.</p>\n"
            + section(page.change)
        )
        change += "\n" + H.changes(page.slug)
        if page.enlarged:
            change += "\n" + H.enlarged(page.slug, *page.enlarged)
        parts += [
            ("Claude’s answer", section(page.answer)),
            ("The proposed change", change),
        ]
    else:
        assert page.left and "changes" not in quoted, page.slug
        state = (
            f"{caveat(page)}. The question is open: nothing has been changed in MAM."
        )
        parts += [
            ("What the sources say", section(page.answer)),
            ("What is left to decide", section(page.left)),
        ]
    if page.second:
        parts.append((page.second[0], section(page.second[1:])))
    parts += [
        ("More evidence", section(page.more)),
        ("What was not checked", section(page.unchecked)),
    ]
    if page.related:
        parts.append((page.related[0], section(page.related[1:])))
    followed = "was" if page.settled else "is"
    parts.append((f"Where this question {followed} followed", where_followed(page)))
    body = "\n".join(
        f"<h2>{H.rich(heading)}</h2>\n{text}" for heading, text in parts if text
    )
    signs = notes.signs(body, page.signs)
    assert signs or "#signs" not in body, page.slug
    images = re.findall(r'<img src="img/([^"]+)\.jpg"', body)
    shown = re.sub(r"<[^>]+>", "", body)
    return "\n".join(
        (
            f'<p>{H.link("index.html", f"All {len(PAGES)} questions")}</p>',
            f"<h1>{H.rich(f'{page.place}: {page.question}')}</h1>",
            f'<p class="ai-caveat">{state}</p>',
            body,
            signs,
            "<h2>Sources, and how this page was made</h2>",
            notes.named(shown),
            notes.about(
                shown,
                bool(images),
                'class="arrow' in body,
                any(map(data.transcription, images)),
                data.quoted_on(page.slug),
                made,
            ),
        )
    )


# ---------------------------------------------------------------- the index


def index_body():
    proposals = [page for page in PAGES if page.change]
    settled = [page for page in PAGES if page.settled]
    changed = [page for page in settled if "made" in data.quoted(page.slug)]
    unchanged = twenty_doc_notes.PAGE
    assert [page for page in settled if page not in changed] == [unchanged]
    left = len(PAGES) - len(proposals) - len(settled)
    rows = []
    for page in PAGES:
        place = H.link(f"{page.slug}.html", page.place)
        issues = ", ".join(
            f'<span class="unbroken">{issue(number)}</span>' for number in page.issues
        )
        rows.append((f"{place}: {page.question}", page.gist, page.brief, issues))
    revised = ""
    for day in sorted({page.revised for page in PAGES if page.revised}):
        places = [page.place for page in PAGES if page.revised == day]
        noun = "page" if len(places) == 1 else "pages"
        revised += f" It revised the {noun} on {_listed(places)} on {day}."
    others = CASES - len(NO_CONTRADICTION)
    assert (
        len(PAGES) == others + 3
    )  # one case has two pages, and Psalm 17:14 and the twenty doc-notes are none of the 28
    about = (
        "<p>An AI-made comparison of the Introduction with the doc-notes found cases where the two might not agree. For"
        f" {CASES} of them Claude, an AI model, looked for evidence outside MAM: in photographs of manuscripts, in"
        " printed books, and in digital transcriptions and their change records. In"
        f" {NUMBERS[len(NO_CONTRADICTION)]} of the {CASES} nothing needs to change, since the two do not contradict each other:"
        f" {_listed(NO_CONTRADICTION)}. The other {others} are here, and one of them has two pages, at Numbers 1:10 and at"
        " Numbers 10:19. Two more questions came up on the way: the one at Psalm 17:14, and the one on twenty doc-notes"
        f" without an exclamation mark. That makes {len(PAGES)} pages.</p>",
        "<p>At five of these places the Introduction and a doc-note do not contradict each other, and something else is"
        " wrong: at Leviticus 3:17 the doc-note contradicts itself, at 2 Samuel 16:23 it leaves something out, at Psalm 17:14"
        " it disagrees with the source that it quotes, and at 2 Samuel 6:5 and in chapter 2’s footnote 53 the Introduction"
        " disagrees with MAM’s text.</p>",
        f"<p>{NUMBERS[len(settled)].capitalize()} of the {len(PAGES)} questions are settled. MAM has been changed at"
        f" {_listed([page.place for page in changed])}, and the twenty doc-notes without an exclamation mark stay as they"
        f" are. On {len(proposals)} pages Claude proposes a change, and shows the passage as it is and as proposed. The other"
        f" {NUMBERS[left]} leave a question open. Nobody has decided on any of these {len(proposals) + left}, and nothing"
        " has been changed in MAM because of them.</p>",
        '<p class="ai-caveat"><em>AI-generated pages, not yet reviewed by a human.</em> Claude, an AI model, wrote them'
        f" on {WRITTEN}, and the one on the twenty doc-notes on {unchanged.written}.{revised}</p>",
    )
    return "\n".join(
        (
            f"<h1>{len(PAGES)} questions about the Introduction and the doc-notes of MAM, an edition of the Hebrew Bible</h1>",
            "<details>\n<summary>What these pages are (AI-generated, not yet reviewed by a human)</summary>",
            *about,
            "</details>",
            H.cards(
                (
                    "Question",
                    "What does not agree",
                    "Claude’s answer in brief",
                    "Issue",
                ),
                *rows,
                kind="questions",
            ),
        )
    )


def gen_html_files():
    """Write the pages and their stylesheet, and check them as they were written."""
    data.check()
    folder = Path(SITE) / H.FOLDER
    folder.mkdir(parents=True, exist_ok=True)
    slugs = [page.slug for page in PAGES]
    assert len(set(slugs)) == len(slugs) and set(slugs) == set(
        data.load("passages.json")["pages"]
    ), slugs
    banner = "/* " + provenance.generated_html_comment(__file__) + " */\n"
    style = Path(__file__).with_name("style.css").read_text(encoding="utf-8")
    (folder / "style.css").write_text(banner + style, encoding="utf-8", newline="\n")
    for page in PAGES:
        title = f"{page.place}: MAM’s Introduction and doc-notes"
        name = f"{page.slug}.html"
        (folder / name).write_text(
            document(title, page_body(page), name), encoding="utf-8", newline="\n"
        )
    title = "Questions about MAM’s Introduction and doc-notes"
    index = document(title, index_body(), "index.html", wide=True)
    (folder / "index.html").write_text(index, encoding="utf-8", newline="\n")
    pages, images, links = lint.check(folder, (*SHEETS, ARROWS))
    print(f"{H.FOLDER}: {pages} pages, {images} images, {links} links")
    return folder / "index.html"
