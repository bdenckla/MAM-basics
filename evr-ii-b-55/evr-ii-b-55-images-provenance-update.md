# Evr. II B 55 image provenance: updates

State: open, first entry 2026-09-28.

Written by ChatGPT-Codex on 2026-09-28 under Ben's approved September 26 remediation plan.

The opening "No image is tracked in this repository" is too broad. No image is
tracked in the `evr-ii-b-55` directory. Six crops of this manuscript are tracked
under `gh-pages/img/`. Five of them were renamed on 2026-09-28, and
[the post-stress-meteg provenance update](../doc/post-stress-meteg-image-provenance-update.md)
records their current paths; the sixth, `st-petersburg-evr-ii-b-55-Ps60v10-HFRV33Y.png`, kept its
name, which the finished base
[`doc/post-stress-meteg-image-provenance.md`](../doc/post-stress-meteg-image-provenance.md)
records. The retained source captures and their provenance have not changed.

## Passages of the base changed in place on 2026-09-28, 2026-09-30

Recorded by Claude on 2026-09-30, New York time, under the approved remediation plan for the
2026-09-29 dual-agent review (its finding 9.2). Commit `db152332` (2026-09-28) changed four
passages of the finished base in place, where the rule the 2026-09-26 remediation plan
applied to this base puts later facts in an update rather than the finished base. The base
stays as it stands, and this entry records the four changes:

1. "Who prepared the pCloud folder is not known." became "Ben reports on 2026-09-28 that the
   link belongs to Avi's pCloud directory. A different zip in that directory has the images
   absent from this zip, but Ben does not intend to locate it now. Avi used two zip files to
   separate Prophets from Writings; this manuscript spans both divisions and fits that
   organization awkwardly. The other zip's filename and exact location have not been
   recorded."
2. "so the Prophets, presumably images 005–495, are not in the download." became "so the
   Prophets, presumably images 005–495, are not in this zip. Ben reports that Avi's other zip
   has those images."
3. "They presumably come from whoever prepared the pCloud folder." became "They presumably
   come from whoever prepared this zip."
4. "The download lacks them, so they have no row here." became "This zip lacks them, so they
   have no row here; Ben reports that Avi's other zip has the images."

Also corrected in place in this file: line 3, "State: open; the finished base remains
tracked.", now reads "State: open, first entry 2026-09-28." (finding 9.1); and "Their
current paths and filename changes are recorded in the post-stress-meteg provenance
update." now reads "Five of them were renamed on 2026-09-28, and the post-stress-meteg
provenance update records their current paths; the sixth,
`st-petersburg-evr-ii-b-55-Ps60v10-HFRV33Y.png`, kept its name, which the finished base
`doc/post-stress-meteg-image-provenance.md` records." (finding 4.9).

## The "different zip" of the base, 2026-12-29

Recorded by Claude on 2026-12-29, New York time. Ben had sent the link to Avi's pCloud directory
that evening, and a Claude session listed the names, sizes and hashes of the directory's files,
without downloading any. The listing corrects three passages of the base, which stays as it
stands:

1. "A different zip in that directory has the images absent from this zip" and "Avi used two zip
   files to separate Prophets from Writings": the directory has the images in folders, one for the
   Writings and one for the Prophets, and pCloud makes a zip of a folder when somebody downloads
   it. This zip is the folder for the Writings: the folder's 530 files add up to 2,599,272,011
   bytes, the figure that the base gives for the zip. None of the 24 zips that the directory does
   hold is of this manuscript, by their names.
2. "The other zip's filename and exact location have not been recorded": MAM-private's
   `doc/reference-sources.md` now has the ids of the folders, and the link, which is private.
3. "Ben reports that Avi's other zip has those images" and "Ben reports that Avi's other zip has
   the images": the folder for the Prophets has images 005–495, and so does a third folder, which
   has the whole manuscript in 1,021 images. In both, each of the 495 file ids in
   [`evr-ii-b-55-nli-fl-ids.json`](evr-ii-b-55-nli-fl-ids.json) stands in the name of the image
   with the same number.
