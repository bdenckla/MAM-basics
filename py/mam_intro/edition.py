"""The files of the English edition of MAM's introduction, and which sections are behind.

Three texts of a chapter meet here:

* the CURRENT Hebrew, in/mam-ws-intro/, the mirror that a refresh from Hebrew Wikisource
  replaces;
* the English, in/mam-intro-edition/english/;
* the FOLLOWED Hebrew, in/mam-intro-edition/hebrew-followed/, a copy of the Hebrew that the
  English follows, which changes only with the English.

The English goes with the followed Hebrew section by section and unit by unit, and
disagreements() lists where it does not.  A section is BEHIND when its current Hebrew differs
from its followed Hebrew, with the passages that each shows from elsewhere put in their
places.  Ben's decision 328-6 of 2026-12-22, in doc/PLAN-english-intro.md, is that a page shows
the current Hebrew and marks such a section.
"""

import collections
import dataclasses
import difflib
import json
import re

from mam_intro import markup, verse_refs
from mb_cmn import paths, uni_denorm

_MIRROR = "in/mam-ws-intro"
_ENGLISH = "in/mam-intro-edition/english"
_FOLLOWED = "in/mam-intro-edition/hebrew-followed"


@dataclasses.dataclass(frozen=True)
class Pair:
    """A section in each of the three texts, or None in a text that lacks it."""

    english: markup.Section | None
    followed: markup.Section | None
    hebrew: markup.Section | None
    status: str  # "current", "behind", "untranslated" or "removed"


class Edition:
    """The three texts of every chapter, read once."""

    def __init__(self):
        slugs = tuple(markup.CHAPTER_TITLES)
        self.hebrew = {slug: _read(_MIRROR, slug) for slug in slugs}
        self.followed = {slug: _read(_FOLLOWED, slug) for slug in _slugs_in(_FOLLOWED)}
        self.english = {slug: _read(_ENGLISH, slug) for slug in _slugs_in(_ENGLISH)}
        if set(self.english) != set(self.followed):
            raise ValueError(f"{_ENGLISH} and {_FOLLOWED} have different chapters")
        self.manifest = json.loads(
            (paths.repo_root() / _MIRROR / "manifest.json").read_text(encoding="utf-8")
        )["pages"]

    def titles(self, slug):
        """A chapter's title in the English, the followed Hebrew and the current Hebrew."""
        return (
            markup.title_and_sections(self.english[slug], "en")[0],
            markup.title_and_sections(self.followed[slug], "he")[0],
            markup.title_and_sections(self.hebrew[slug], "he")[0],
        )

    def pairs(self, slug):
        """A chapter's sections, in the current Hebrew's order, and those that it no longer
        has where they stood."""
        english = markup.title_and_sections(self.english[slug], "en")[1]
        followed = markup.title_and_sections(self.followed[slug], "he")[1]
        hebrew = markup.title_and_sections(self.hebrew[slug], "he")[1]
        if [s.level for s in english] != [s.level for s in followed]:
            raise ValueError(
                f"{slug}: the English has {len(english)} sections and the Hebrew that it"
                f" follows {len(followed)}, or their levels differ"
            )
        ids = collections.Counter(section.id for section in english)
        if repeated := [x for x, times in ids.items() if times > 1]:
            raise ValueError(f"{slug}: repeated section ids: {repeated}")
        return [
            self._pair(*sections) for sections in _aligned(english, followed, hebrew)
        ]

    def _pair(self, english, followed, hebrew):
        if followed is None:
            return Pair(None, None, hebrew, "untranslated")
        if hebrew is None:
            return Pair(english, followed, None, "removed")
        same = followed.heading == hebrew.heading and self.expanded(
            followed, "followed"
        ) == self.expanded(hebrew, "he")
        return Pair(english, followed, hebrew, "current" if same else "behind")

    def expanded(self, section, text):
        """A section's body, with the passages that it shows from elsewhere, in one of the
        three texts: "en", "followed" or "he"."""
        chapters = {
            "en": self.english,
            "followed": self.followed,
            "he": self.hebrew,
        }[text]
        return markup.expand(section.body, chapters, "en" if text == "en" else "he")

    def units(self, section, text):
        """A section's units in one of the three texts."""
        side = "en" if text == "en" else "he"
        return markup.units(self.expanded(section, text), side)

    def disagreements(self):
        """Where the English and the Hebrew that it follows do not go together."""
        found = []
        for slug in CHAPTERS:
            for pair in self.pairs(slug):
                if pair.english is not None:
                    where = f"{slug}, {pair.english.id}"
                    may_translate = slug in _TRANSLATES_POINTED_HEBREW
                    found.extend(
                        f"{where}: {x}"
                        for x in self._disagreements(pair, may_translate)
                    )
        for slug, text in self.english.items():
            for number, line in enumerate(text.split("\n"), 1):
                if not uni_denorm.has_std_mark_order(line):
                    found.append(
                        f"{_ENGLISH}/{slug}.mediawiki, line {number}: not in MAM's mark order"
                    )
        return found

    def _disagreements(self, pair, may_translate=False):
        english = [
            markup.unit_without_additions(x) for x in self.units(pair.english, "en")
        ]
        hebrew = self.units(pair.followed, "followed")
        shapes = [[_shape(unit) for unit in units] for units in (english, hebrew)]
        if len(english) != len(hebrew):
            yield f"{len(english)} units for the Hebrew's {len(hebrew)}"
            return
        for number, (en_unit, he_unit) in enumerate(zip(english, hebrew), 1):
            if shapes[0][number - 1] != shapes[1][number - 1]:
                yield f"unit {number}: {shapes[0][number - 1]} for {shapes[1][number - 1]}"
                continue
            corrected = markup.corrected_hebrew(en_unit)
            he_text = _with_plain_spaces(markup.all_text(he_unit))
            for words in corrected:
                if _with_plain_spaces(words) not in he_text:
                    yield (
                        f"unit {number}: the English corrects {words!r}, which the"
                        " Hebrew does not have"
                    )
            en_facts = _facts(en_unit, "en", corrected)
            he_facts = _facts(he_unit, "he", corrected)
            if may_translate:
                _allow_translated(en_facts, he_facts)
            for what, en_fact in en_facts.items():
                if en_fact != he_facts[what]:
                    only_en, only_he = (
                        en_fact - he_facts[what],
                        he_facts[what] - en_fact,
                    )
                    yield (
                        f"unit {number}: {what}: only the English has"
                        f" {sorted(only_en.elements())}, only the Hebrew"
                        f" {sorted(only_he.elements())}"
                    )

    def drift_report(self):
        """A line for each section of the edition whose Hebrew has changed since its English
        was made, for the refresh of the mirror to print."""
        lines = []
        for slug in CHAPTERS:
            title, followed_title, hebrew_title = self.titles(slug)
            if followed_title != hebrew_title:
                lines.append(f"  {slug}: the title, {title}")
            for pair in self.pairs(slug):
                if pair.status == "untranslated":
                    lines.append(f"  {slug}: new Hebrew section, {pair.hebrew.heading}")
                elif pair.status != "current":
                    english = pair.english
                    lines.append(
                        f"  {slug}: {pair.status}: #{english.id}, {english.heading},"
                        f" which follows revision {english.revision} of {english.date}"
                    )
        if not lines:
            return [
                "The English edition of the introduction follows the current Hebrew."
            ]
        return ["Sections of the English edition whose Hebrew has changed:", *lines]


def _read(folder, slug):
    path = paths.repo_root() / folder / f"{slug}.mediawiki"
    return path.read_text(encoding="utf-8")


def english_title(slug):
    """A chapter's title in the English, for a page that links to the chapter's."""
    return markup.title_and_sections(_read(_ENGLISH, slug), "en")[0]


def _slugs_in(folder):
    slugs = sorted(p.stem for p in (paths.repo_root() / folder).glob("*.mediawiki"))
    if unknown := set(slugs) - set(markup.CHAPTER_TITLES):
        raise ValueError(f"{folder}: no such chapters: {sorted(unknown)}")
    return slugs


def _aligned(english, followed, hebrew):
    """(English, followed, current) sections, by the headings of the two Hebrew texts.

    A run of sections whose headings have changed goes with a run of the same length.
    """
    matcher = difflib.SequenceMatcher(
        None,
        [(s.level, s.heading) for s in followed],
        [(s.level, s.heading) for s in hebrew],
        autojunk=False,
    )
    result = []
    for _tag, f_start, f_end, h_start, h_end in matcher.get_opcodes():
        old = list(zip(english[f_start:f_end], followed[f_start:f_end]))
        new = hebrew[h_start:h_end]
        if len(old) == len(new):
            result.extend((e, f, h) for (e, f), h in zip(old, new))
        else:
            result.extend((e, f, None) for e, f in old)
            result.extend((None, None, h) for h in new)
    return result


# Chapters that quote the Sages and the medieval writers in pointed Hebrew.  Their English may
# translate it and not show it, but it must still show every word that has an accent, since
# such a word is the Bible's.
_TRANSLATES_POINTED_HEBREW = frozenset(["ch1", "appendices"])
_ACCENT_RE = re.compile("[\N{HEBREW ACCENT ETNAHTA}-\N{HEBREW ACCENT ZINOR}]")


def _allow_translated(en_facts, he_facts):
    """Take the words with no accent that only the Hebrew has out of its facts."""
    shown, there = en_facts["pointed forms"], he_facts["pointed forms"]
    for word in list(there):
        if not _ACCENT_RE.search(word):
            there[word] = min(there[word], shown[word])
    en_facts["pointed forms"], he_facts["pointed forms"] = +shown, +there


def _shape(unit):
    """What a unit and its translation must have alike."""
    rows = [
        (c, [(x.is_header, x.colspan, x.rowspan) for x in cells])
        for c, cells in unit.rows
    ]
    children = len(unit.children), unit.children_kind
    return unit.kind, unit.number, children, rows, unit.image


_LINK_RE = re.compile(r"\[\[([^\[\]|]+)(?:\||\]\])")
_SOURCE_RE = re.compile(r"\{\{source\|([^{}|]+)(?:\|([^{}|]*))?")
_ADDRESS_RE = re.compile(r"(?<!:)(https?://[^ \[\]<>{}|]+)")
_NOTE_RE = {"he": re.compile(r"\{\{הערה\||<ref\b"), "en": re.compile(r"<ref\b")}
# A link to a verse with its label, or with none, where it shows the name of the verse's page.
_HE_VERSE_RE = re.compile(
    rf"\[\[(?:(?:[^\[\]|]+/טעמים(?:#[^\[\]|]*)?|{verse_refs.HE_VERSE_PAGE})\|"
    rf"(?P<label>[^\[\]]+)|(?P<page>{verse_refs.HE_VERSE_PAGE}))\]\]"
)
_EN_VERSE_RE = re.compile(r"\{\{v\|([^{}|]+)(?:\|([^{}|]+))?\}\}")


def _facts(unit, side, corrected=()):
    """What a unit and its translation must have the same of, as counters.

    The two sides write a link to a verse differently, so what is compared is whether it
    gives the book whole, abbreviated or not at all.  A link to a verse's page whose label is
    no reference, such as a weekly portion's name, is the same link on both sides.

    corrected has the words of the Hebrew that the unit's English corrects.  A source that is
    among them has another target in the English, so it counts by those words on both sides.
    """
    text = markup.all_text(unit)
    if side == "he":
        labels = map(_he_verse_label, _HE_VERSE_RE.finditer(text))
        verses = [form for form in map(verse_refs.he_form, labels) if form]
        links = _LINK_RE.findall(_HE_VERSE_RE.sub(_unless_a_reference, text))
    else:
        verses = _en_verse_forms(text)
        links = _LINK_RE.findall(text)
    sources = [
        label if label in corrected else target if label else ""
        for target, label in _SOURCE_RE.findall(_with_corrected_sources(text))
    ]
    return {
        "sources in parentheses": collections.Counter(sources),
        "pointed forms": collections.Counter(markup.pointed_forms(unit)),
        "links": collections.Counter([*links, *_ADDRESS_RE.findall(text)]),
        "links to verses, by the form of the book": collections.Counter(verses),
        "footnotes": collections.Counter(
            {"footnotes": len(_NOTE_RE[side].findall(text))}
        ),
    }


def _with_plain_spaces(text):
    """text with each no-break space plain, since the Hebrew has either one before a paseq."""
    return text.replace("\N{NO-BREAK SPACE}", " ")


def _with_corrected_sources(text):
    """The English with the words of the Hebrew in place of each source that corrects them."""
    for english, hebrew in markup.corrections(text):
        if english.startswith("{{source|"):
            text = text.replace(english, "{{source|%s|%s}}" % (hebrew, hebrew))
    return text


def _he_verse_label(match):
    return match["label"] or match["page"]


def _unless_a_reference(match):
    return "" if verse_refs.he_form(_he_verse_label(match)) else match[0]


def _en_verse_forms(text):
    """The form of each link to a verse in the English.  A corrected one may need the book's
    name where the Hebrew does without it, so it counts as the Hebrew that it corrects.
    """
    corrected = [
        verse_refs.he_form(hebrew)
        for english, hebrew in markup.corrections(text)
        if _EN_VERSE_RE.search(english)
    ]
    others = _EN_VERSE_RE.findall(markup.without_corrections(text))
    return corrected + [verse_refs.en_form(*link) for link in others]


def mark_current(slug, section_id):
    """Record that a section's English has been brought up to date with the current Hebrew.

    The section, and the passages that it shows from elsewhere, are copied from the mirror
    into the followed Hebrew, and the line under the English heading takes the mirror's
    revision and date.  A section added to the Hebrew, or dropped from it, is first added to
    the English and to the followed Hebrew, or dropped from them, by hand.
    """
    edition = Edition()
    pairs = {p.english.id: p for p in edition.pairs(slug) if p.english}
    if section_id not in pairs:
        raise ValueError(f"{slug}: no section {section_id!r} among {sorted(pairs)}")
    pair = pairs[section_id]
    if pair.hebrew is None:
        raise ValueError(f"{slug}: the Hebrew no longer has the section {section_id}")
    followed = dict(edition.followed)
    followed[slug] = _with_section(followed[slug], pair.followed, pair.hebrew)
    for source, label in markup.transclusions(pair.hebrew.body, "he"):
        start, end = markup.passage_span(edition.hebrew[source], label, "he")
        passage = edition.hebrew[source][start:end]
        start, end = markup.passage_span(followed[source], label, "he")
        followed[source] = followed[source][:start] + passage + followed[source][end:]
    old, page = pair.english, edition.manifest[slug]
    new_line = markup.follows_line(old.id, page["revid"], page["timestamp"][:10])
    old_line = markup.follows_line(old.id, old.revision, old.date)
    english = edition.english[slug]
    assert english.count(old_line) == 1, old_line
    _write(_ENGLISH, slug, english.replace(old_line, new_line))
    for source, text in followed.items():
        if text != edition.followed[source]:
            _write(_FOLLOWED, source, text)


def _with_section(text, old, new):
    """text with one section's heading and body replaced by another's."""
    marks = "=" * old.level
    old_whole, new_whole = (
        f"{marks}{section.heading}{marks}\n{section.body}" for section in (old, new)
    )
    if text.count(old_whole) != 1:
        raise ValueError(f"the section {old.heading!r} is not found exactly once")
    return text.replace(old_whole, new_whole)


def _write(folder, slug, text):
    path = paths.repo_root() / folder / f"{slug}.mediawiki"
    with open(path, "w", encoding="utf-8", newline="\n") as out_fp:
        out_fp.write(text)


def _chapters():
    slugs = _slugs_in(_ENGLISH)
    return tuple(
        slug
        for slug in markup.CHAPTER_TITLES
        if slug in slugs and markup.is_chapter(_read(_ENGLISH, slug))
    )


# The chapters that have a page, in the introduction's order: those whose English file opens
# with a chapter line.  Any other English file holds only the passages that these show from it.
CHAPTERS = _chapters()
