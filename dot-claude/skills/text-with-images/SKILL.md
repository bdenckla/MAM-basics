---
name: text-with-images
description: Ben's rule for composing text with images. Use whenever you compose anything a person will read (an email draft, a page, a report, a decision page, an issue, a plan or a chat answer) that asks the reader to picture something visual, such as a page's layout, where lines break, a gap's size, where a mark stands, a glyph's shape or how something renders, or that compares how two or more sources look. Show it in an image from the source itself, beside the words that point at it, rather than describing it in words.
---

# Composing text with images

Ben, 2026-12-09, of an email that described three Tiqqunim's line breaks in words: "show
the ketiv of both df-tiqqun and of tikkun.io, instead of just talking about it, something
that I've repeatedly asked you to avoid (only describing it words what is very difficult
for a human to make a mental picture of)." He wanted the rule outside AGENTS.md, as a
"composition of text" rule: "(really "composition of text with images", that's the point
here!)".

When a reader would have to build a picture from words, such as a layout, line breaks,
spacing, where a mark stands, a shape or how something renders, show it. Let the words say
what to look at, and give what words do better: sources, definitions, numbers and reasons.

1. **Show the source itself.** Crop the source's own image: a scan of the printed page, a
   rendering of the released PDF, a capture of the live site. Never re-typeset or redraw
   it: that shows a reconstruction, not the source.
2. **Crop to the point**, with an even margin: only what the sentence is about, such as
   the lines in question from one column, and nothing the reader must learn to ignore.
   A crop of a manuscript takes in the whole chanted word, even where only one of its
   letters is in question. An image that shows that no Masoretic note stands beside a word
   takes in the margins on both sides, and its caption says which words the notes in them
   belong to. The caption also explains whatever else in the crop a reader would wonder
   about, such as letters that have run together, or ink that shows through from the other
   side of the leaf.
3. **Put each image right after the sentence that points at it**, and let that sentence
   say what to look at. Do not describe again in words what the image shows.
4. **Stack what is compared**, one image above another at one width, each under a short
   Latin label naming its source and its page or lines, ordered so that the images a
   sentence compares stand next to each other. This is `hebrew-prose`'s "Compared forms
   are stacked" (`references/rendered-prose.md`), applied to images.
5. **Read every image before using it**, and check what the text says about it against
   the source's data wherever there is data.
6. **Give printed Hebrew its text and an English translation, but do not translate the Bible's
   words.** Below an image of a Hebrew passage from a printed book, put a Unicode transcription
   of the passage and an English translation. If the passage cites a note, show the note in the
   same way. Ben, 2026-12-27, of a page that pointed to a note in one of Breuer's lists and did
   not show it: "why not show the the note, including not only a crop of the image but also a
   Unicode transcription and an English translation?"

   Words of the Bible, such as a line of an edition's text, get only the transcription, except in
   the rare case in which their meaning is at issue. Where a passage quotes them, as a Masoretic
   note does, translate the rest and leave them in Hebrew. Ben, 2026-12-30, of a page on the
   spelling of a word: "only translate Bible words in the rare case in which their meaning is at
   issue"; and of “her paths” beside a spelling in the appendix of Dotan's edition: "translation
   superfluous (and therefore should be removed), don't you think? To me, it does not bear on the
   issue at hand."

In an email draft for Ben, embed each image in the HTML page as a data URI at a fixed CSS
width, so that his copy and paste carries it, and link the image files in case one does
not survive. In chat, put the images on a local page or an artifact and link it.

Earlier requests, both recorded in `hebrew-prose`: 2026-07-28, "why would you only
describe in words what can be shown in Unicode? … why ever words alone? I'm stumped by
this favored style of yours." (`references/core-rules.md`); 2026-11-27, of an image set
apart from its Unicode text, "why ask my eye to fly back and forth with the image way over
to the right and the unicode hebrew way over to the left." (`references/rendered-prose.md`).

## Canonical copy

This skill is canonical at `MAM-basics/dot-claude/skills/text-with-images/` and is shared with
Codex through `dot-claude/shared-skills.txt`. Change the canonical copy first, then use the
deployment procedure in `dot-claude/README.md`.
