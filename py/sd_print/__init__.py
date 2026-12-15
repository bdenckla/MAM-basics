"""Read the Sheva-dagesh sidecar's distinctions off scans of three printed editions.

Koren, the Feldheim Simanim Tanakh and the Feldheim Simanim Tiqqun print a vocal shewa
larger than a resting one, and the two Simanim editions print a dagesh ḥazaq larger than a
dagesh qal. These tools find a sidecar word on its scanned page (``word_locator``), measure
its marks (``mark_reader``), and make review sheets of crops for an agent to confirm
(``sheets``). ``sample`` draws a stratified random sample of the sidecar's entries, and
``pilot`` runs the tools on a sample and checks them against the first print pilot.

Ben chose on 2026-12-15 to have the tools built before a second pilot: "2A: Build the tools
first, then pilot again." They live here, beside the scan-pages index they read
(``scan_pages``) and the sidecar they check (``phonetic_mam.sds``), because both are in
this repository. What they read and write about the editions' pages, the samples, results
and crops, lives in MAM-private, under ``shadow/Sheva-dagesh-sidecar/``, since the editions'
scans and crops may not enter a public repository. The scans themselves are outside every
repository, under ``paths.book_scans_root()``.
"""
