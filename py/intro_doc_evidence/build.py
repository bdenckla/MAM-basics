"""Write gh-pages/intro-doc-evidence/: an index, and one page for each open question.

    main_authored.py gen-intro-doc-evidence

Each page is about a place where MAM's Introduction and MAM's doc-notes do not agree, or where one of them
seems wrong.  It quotes both, shows the evidence, and says what Claude proposes.  The questions come from the
audit of doc/intro-doc-audit/.  Ben, 2026-12-29: "I suggest that each one of them be made a GitHub Pages-served
web page of its own, pointed to from the relevant github issue".  No page here links to the audit's page, since
Ben asked on 2026-10-31 that no other page do so.

torah.py, prophets.py and writings.py have the pages' words.  in/intro-doc-evidence/ has what the pages quote:
the passages, frozen as they were on one day, the transcriptions of the printed books, and the images' captions.
The images themselves are tracked only in gh-pages/intro-doc-evidence/img/.
"""

import re
from pathlib import Path

from intro_doc_evidence import data, lint, notes, prophets, torah, writings
from intro_doc_evidence import html_parts as H
from intro_doc_evidence.page import Image, issue
from mb_cmn import paths, provenance, site_links
from near_aleppo import link_presentation

SITE = paths.gh_pages_dir()
PAGES = (*torah.PAGES, *prophets.PAGES, *writings.PAGES)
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
EDITOR = "https://he.wikisource.org/wiki/%D7%9E%D7%A9%D7%AA%D7%9E%D7%A9:Dovi"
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
MAM = (
    f"MAM, Miqra according to the Masorah, is {H.link(EDITOR, 'Seth (Avi) Kadish')}’s edition of the Hebrew Bible on"
    " Hebrew Wikisource. Its"
    f" {H.link(site_links.SITE_URL + 'mam-intro/index.html', 'Introduction')} describes the edition and lists notable"
    f" places in the manuscripts. Its {H.link(site_links.SITE_URL + 'MAM-with-engdoc/index.html', 'doc-notes')} say,"
    " verse by verse, what manuscripts and printed editions have."
)
CAVEAT = (
    "<em>AI-generated page, not yet reviewed by a human.</em> Claude, an AI model, wrote it on "
    + WRITTEN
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


def intro(text):
    """What a reader of the page needs to know first."""
    out = MAM
    named = re.findall(
        r"\b[Cc]hapters? ([1-5])\b(?:, ([1-5])\b)?(?: and ([1-5])\b)?", text
    )
    if chapters := sorted({number for found in named for number in found if number}):
        out += f" The Introduction has numbered chapters: {_listed([f'“chapter {number}”' for number in chapters])} on this"
        out += (
            " page is one of them"
            if len(chapters) == 1
            else f" page are {NUMBERS[len(chapters)]} of them"
        )
        out += (
            ", not a chapter of the Bible."
            if len(chapters) == 1
            else ", not chapters of the Bible."
        )
    if "doc-part" in text:
        out += " A doc-note may have several parts, which are called doc-parts here."
    if re.search(r"\b(atom|chanted word)s?\b", text):
        out += " An atom is what stands between spaces or maqaf marks"
        out += (
            ", and a chanted word is one atom, or several that maqaf marks join."
            if "chanted word" in text
            else "."
        )
    return f"<p>{out}</p>"


def where_followed(page):
    """Links to the issue and to the change records of UXLC."""
    out = []
    if page.issues:
        out.append(
            "On GitHub: " + ", ".join(issue(number) for number in page.issues) + "."
        )
    if page.uxlc:
        records = ", ".join(H.uxlc_change(*ref.split(" ", 1)) for ref in page.uxlc)
        out.append(f"About the same place, in the change records of UXLC: {records}.")
    return (
        "<ul>\n" + "".join(f"<li>{item}</li>\n" for item in out) + "</ul>"
        if out
        else ""
    )


def page_body(page):
    quoted = data.quoted(page.slug)
    both = H.both(page.slug)
    passages = both + (H.changes(page.slug) if page.change else "")
    assert bool(page.forms) == bool(quoted.get("forms")), page.slug
    wrong = [section(page.wrong)]
    if page.forms:
        wrong.append(H.in_question(page.slug, page.forms))
    wrong += [both, notes.key(both, passages, list(page.key))]
    parts = [("What does not agree", "\n".join(wrong))]
    if page.change:
        assert not page.left and quoted["changes"], page.slug
        state = f"{CAVEAT}, and proposes a change. Nobody has decided on it, and nothing has been changed in MAM."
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
        state = f"{CAVEAT}. The question is open: nothing has been changed in MAM."
        parts += [
            ("What the sources say", section(page.answer)),
            ("What is left to decide", section(page.left)),
        ]
    parts += [
        ("More evidence", section(page.more)),
        ("What was not checked", section(page.unchecked)),
    ]
    if page.related:
        parts.append((page.related[0], section(page.related[1:])))
    parts.append(("Where this question is followed", where_followed(page)))
    body = "\n".join(
        f"<h2>{H.rich(heading)}</h2>\n{text}" for heading, text in parts if text
    )
    signs = notes.signs(body)
    assert signs or "#signs" not in body, page.slug
    images = re.findall(r'<img src="img/([^"]+)\.jpg"', body)
    shown, explained = (re.sub(r"<[^>]+>", "", markup) for markup in (body, signs))
    return "\n".join(
        (
            f'<p>{H.link("index.html", f"All {len(PAGES)} questions")}</p>',
            f"<h1>{H.rich(f'{page.place}: {page.question}')}</h1>",
            f'<p class="ai-caveat">{state}</p>',
            intro(shown + explained),
            body,
            signs,
            "<h2>Sources, and how this page was made</h2>",
            notes.named(shown),
            notes.about(
                shown,
                bool(images),
                'class="arrow' in body,
                any(map(data.transcription, images)),
                data.quoted_on(),
            ),
        )
    )


# ---------------------------------------------------------------- the index


def index_body():
    proposals = [page for page in PAGES if page.change]
    rows = []
    for page in PAGES:
        place = H.link(f"{page.slug}.html", page.place)
        issues = (
            ", ".join(
                f'<span class="unbroken">{issue(number)}</span>'
                for number in page.issues
            )
            or "none yet"
        )
        rows.append((f"{place}: {page.question}", page.gist, page.brief, issues))
    others = CASES - len(NO_CONTRADICTION)
    assert (
        len(PAGES) == others + 2
    )  # one case has two pages, and Psalm 17:14 is none of the 28
    about = (
        f"<p>{MAM} An atom is what stands between spaces or maqaf marks.</p>",
        "<p>An AI-made comparison of the Introduction with the doc-notes found cases where the two might not agree. For"
        f" {CASES} of them Claude, an AI model, looked for evidence outside MAM: in photographs of manuscripts, in"
        " printed books, and in digital transcriptions and their change records. In"
        f" {NUMBERS[len(NO_CONTRADICTION)]} of the {CASES} nothing needs to change, since the two do not contradict each other:"
        f" {_listed(NO_CONTRADICTION)}. The other {others} are here, and one of them has two pages, at Numbers 1:10 and at"
        f" Numbers 10:19. The question at Psalm 17:14 came up on the way. That makes {len(PAGES)} pages.</p>",
        "<p>At five of these places the Introduction and a doc-note do not contradict each other, and something else is"
        " wrong: at Leviticus 3:17 the doc-note contradicts itself, at 2 Samuel 16:23 it leaves something out, at Psalm 17:14"
        " it disagrees with the source that it quotes, and at 2 Samuel 6:5 and in chapter 2’s footnote 53 the Introduction"
        " disagrees with MAM’s text.</p>",
        f"<p>On {len(proposals)} pages Claude proposes a change, and shows the passage as it is and as proposed. The other"
        f" {NUMBERS[len(PAGES) - len(proposals)]} leave a question open. Nobody has decided on any of them, and nothing"
        " has been changed in MAM.</p>",
        '<p class="ai-caveat"><em>AI-generated pages, not yet reviewed by a human.</em> Claude, an AI model, wrote them'
        f" on {WRITTEN}.</p>",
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
