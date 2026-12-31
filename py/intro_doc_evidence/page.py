"""What one page of gh-pages/intro-doc-evidence/ holds, and the small pieces that its prose is written with.

torah.py, prophets.py, writings.py and twenty_doc_notes.py hold the pages.  In their strings, [[x]] is unpointed
Hebrew, which keeps the font of the text around it.  Pointed Hebrew never stands there: build.py takes it from the
data under in/intro-doc-evidence/.
"""

from dataclasses import dataclass

ISSUES = "https://github.com/bdenckla/MAM-basics/issues/"


@dataclass(frozen=True)
class Image:
    """An image of images.json, with its caption and, for a printed passage, its text and translation."""

    name: str


@dataclass(frozen=True)
class Page:
    """One question.  A section is a tuple of paragraphs (strings), images, and functions that return HTML."""

    slug: str
    place: str
    question: str  # what the heading asks, after the place and a colon
    gist: str  # what does not agree, in the index's table
    brief: str  # the answer in the index's table
    wrong: tuple  # above the forms and the passages
    answer: tuple
    issues: tuple  # the numbers of those that ask the question, not of those that only name the verse
    forms: (
        tuple
    ) = ()  # (label, name in passages.json) of each atom in question, MAM's own first
    key: (
        tuple
    ) = ()  # what a sign in this page's passages means, where notes.key does not say it
    change: (
        tuple
    ) = ()  # above the passages as they are and as proposed; empty where nothing is proposed
    enlarged: (
        tuple
    ) = ()  # which of the changed passages has its atom shown enlarged, from 0, and the words above it
    second: tuple = ()  # a second question: its heading, then its section
    left: tuple = ()  # what is left to decide
    more: tuple = ()
    unchecked: tuple = ()
    related: tuple = ()  # its heading, then its section
    uxlc: (
        tuple
    ) = ()  # change records, such as 2021.04.01/2020.12.29-1, perhaps with a remark after a space
    signs: (
        tuple
    ) = ()  # (sign, what it means) where the table of signs lacks it, or would say something else
    written: str = ""  # the day it was written, if not the day of build.WRITTEN
    revised: str = ""  # the day of its last revision, if it had one
    settled: str = ""  # the day on which its question was settled, if it was
    decision: tuple = ()  # what was decided, above the passages changed, if any were


def images(*names):
    return tuple(Image(name) for name in names)


def link(address, words):
    return f'<a href="{address}">{words}</a>'


def issue(number):
    return link(f"{ISSUES}{number}", f"issue {number}")
