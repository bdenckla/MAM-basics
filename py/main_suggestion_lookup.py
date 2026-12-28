"""Print what MAM and the UXLC have at each verse that a draft names.

Run with a full MAM-basics clone's own interpreter, from any folder:

    ./.venv/Scripts/python.exe py/main_suggestion_lookup.py <draft>

<draft> is the file of an issue's text, or of a comment's, as it goes to GitHub's --body-file.
Run this before filing a suggestion that says what a source has: a siglum such as ל= that it
adds, moves or removes says so too.  dot-claude/skills/github-issues/references/
reading-and-writing.md gives the rule, under "Human-facing issue text".  Ben approved the rule
and this program on 2026-12-28, after a suggestion to MAM's editor had put ל= beside a word
that the Leningrad Codex does not have.

For each line of the draft that names a verse, this prints the line and, for each of its
verses:

  Doc-note
      each doc-note in the verse, and any just before or after it, as MAM's page has it;
  Introduction
      each line of MAM's Introduction that names the verse, on any of its pages, as the page
      has it.  A line of over 400 characters is cut to the parts around the verse's name;
  UXLC
      the verse in the UXLC, with its ketiv and qere, and with its own numbers if MAM's
      differ.

py/verse_evidence/named_verses.py says how a line may name a verse.  At the end this prints
how many verses it found, and which list items and table rows name none, for a reader to look
at.

It decides nothing.  The doc-notes and the Introduction are both MAM's, so neither proves the
other right.  The UXLC is a transcription of the Leningrad Codex, so only the codex itself
settles what the codex has.

It reads only this repository: MAM as last downloaded, in/mam-ws/; the Introduction as last
downloaded, in/mam-ws-intro/; and the UXLC, in/UXLC-39/.  What has changed on Wikisource since
then is not in what it prints.
"""

import argparse
import pathlib
import sys

from verse_evidence import draft


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("draft", type=pathlib.Path, help="the file of the text")
    args = parser.parse_args()
    for line in draft.report(args.draft.read_text(encoding="utf-8")):
        print(line)


if __name__ == "__main__":
    main()
