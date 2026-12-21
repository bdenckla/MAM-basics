"""Read the Sheva-dagesh sidecar's distinctions off scans of three paper editions.

Koren, the Feldheim Simanim Tanakh and the Feldheim Simanim Tiqqun have a vocal shewa
larger than a resting one, and the two Simanim editions have a dagesh ḥazaq larger than a
dagesh qal. These tools find a sidecar word on its scanned page (``word_locator``), measure
its marks (``mark_reader``), and make review sheets of crops for an agent to confirm
(``sheets``). ``sample`` draws a stratified random sample of the sidecar's entries, or
takes the full check's population, and ``pilot`` runs the tools on a sample and checks
them against the first pilot. ``confirm`` chooses the full check's sites for an agent to
confirm.

Ben chose the full check on 2026-12-16, answering the second pilot's decisions 258-1 to
258-5 with "Proceed with all your recommendations": 258-1 A, an agent looks at the sites
where the tools' answer differs from the sidecar and at 600 other sites chosen at random.
His later answers of that day, "263-1: B. 263-2: B. 263-3: B. 263-4: B.", make a shewa on
a letter with a varika vocal by SDS's rules, a letter the population keeps as a site, add
every site the mark reader flags, and have Codex confirm the sites. None of the tools is run by ``py/main_0_mega.py``: they read the personal
scan archive and write only to MAM-private, and none of them makes a product, with one
exception. ``public_extract``, by Ben's answers of 2026-12-17 to session 287's decision
287-3, "287-3: A", and to session 289's 289-5, "289-5: A", writes the full check's
comparison as a public extract, crops of the scans and a page (``comparison_page``).
The export writes these to ``gh-pages/sheva-dagesh-editions/`` by Ben's decision of
2026-12-21 to publish the full comparison on Pages.

Ben chose on 2026-12-15 to have the tools built before a second pilot: "2A: Build the tools
first, then pilot again." They live here, beside the scan-pages index they read
(``scan_pages``) and the sidecar they check (``phonetic_mam.sds``), because both are in
this repository. What they read and write about the editions' pages, the samples, results
and crops, lives in MAM-private, under ``shadow/Sheva-dagesh-sidecar/``, since the editions'
scans and crops may not enter a public repository, except the crops that Ben chose to
publish with the comparison's page, as ``public_extract`` says. The scans themselves are
outside every repository, under ``paths.book_scans_root()``.
"""
