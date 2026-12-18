# OCR's Hebrew model for the word index

`heb.traineddata` is Tesseract's Hebrew model from tessdata_best, the Tesseract OCR project's
"best" trained models, <https://github.com/tesseract-ocr/tessdata_best>. Session 295e
downloaded it on 2026-12-18 from that repository's release 4.1.0, commit
`e2aad9b983032bb1beff9133104a67cdbb87ca4d`:
<https://raw.githubusercontent.com/tesseract-ocr/tessdata_best/e2aad9b983032bb1beff9133104a67cdbb87ca4d/heb.traineddata>.

- Size 3,704,077 bytes; Git blob `0fc27335b628e0e7992c58804c0437662ec54b06`; SHA-256
  `dbaa827aea6bc21215638447f17783a1004987c2d0bf5573d111fee397abdae5`.
- tessdata_best has the same blob in its first commit, `9ddc24e750eec0994223a9edc3fcb434a2244f3b`
  of 2017-09-14, "Initial import (on behalf of Ray)", the only commit to touch the file, and at
  its head on 2026-12-18, `e12c65a915945e4c28e237a9b52bc4a8f39a0cec` of 2024-03-09.
- License: the Apache License 2.0, which GitHub reports as tessdata_best's license.
  [LICENSE](LICENSE) is tessdata_best's own `LICENSE` file, downloaded unchanged from the same
  commit: Git blob `d9a10c0d8e868ebf8da0b3dc95bb0be634c34bfe`, 10,173 bytes. MAM-basics
  redistributes the model unchanged.

The word index's OCR pass, `py/scan_pages/words_ocr.py`, reads the model here through
tesserocr, and refuses a file with any other SHA-256. The pass is Ben's 296-8 A of 2026-12-18,
and `doc/scan-pages.md`, "Word-level index of Koren, the Simanim Tanakh and the Simanim
Tiqqun", 5.7, describes it. Ben chose on 2026-12-18 to track the model here, his 295-5 A, so
that every clone has it and every rerun uses the same model. Which boxes OCR flags depends on
this exact model, so replacing it owes a rerun of every page with `py/main_scan_pages.py words`
(5.7).
