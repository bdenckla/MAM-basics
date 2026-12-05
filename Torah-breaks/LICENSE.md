# Torah break sidecar attribution

The baseline line and column layout is derived from Akiva Gordon's
[tikkun.io](https://github.com/akivajgordon/tikkun.io) at revision
`57ba104e8de055cf92d3cf6aa91245bd92b34d60`, from the Torah column files in
`src/data/pages/torah/`. MAM-basics aligned its breaks to MAM coordinates and
added the Yemenite reflow around Leviticus 7:22 and 7:28, which fits the break
before 7:22 into the 42 lines of column 118. The sidecar's other departures from
tikkun.io's layout are four blank lines, not five, between books; a blank line
before and after the Song of the Sea in column 78; and that column's reflowed
closing lines. The alternate final
line of the Song of the Sea follows the
[MAM alternate layout](../in/mam-ws-special/song-sea-alternates.mediawiki)
on Hebrew Wikisource. tikkun.io credits
the Sefaria API for its source text. This sidecar stores coordinates,
fragment boundaries, layout flags and, with each anchor, the letters of the
MAM token at which it starts in each reading.
For Scripture supplied by MAM, retain [MAM's Hebrew Wikisource
attribution and CC BY-SA 4.0 terms](../MAM-parsed/LICENSE.md).

## tikkun.io license notice

```text
The MIT License (MIT)

Copyright (c) 2015 Akiva Gordon

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
