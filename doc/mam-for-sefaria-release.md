# Releasing MAM for Sefaria

State: runbook

Use this procedure when Ben requests a release of `MAM-for-Sefaria/` to Sefaria. It covers the
refresh and regeneration, the version details, the release notes, the one attachment,
`MAM-for-Sefaria.zip`, and GitHub publication. Ben approved this maintained runbook on
2026-12-08 when he chose route A, "A release from MAM-basics", for MAM's next update to Sefaria;
it was adapted from [the near-Aleppo runbook](near-aleppo-release.md) for the first release made
under it, `mam-for-sefaria-2026-12-14`.

Sefaria's staff load each release themselves. The 2023 and 2025 releases were made in
[`bdenckla/MAM-for-Sefaria`](https://github.com/bdenckla/MAM-for-Sefaria/releases), a redirect
host since the product moved into MAM-basics on 2026-09-06; that repository takes no new
release.

## 1. Establish the checkout and release identity

Follow `AGENTS.md` and [the review trial](review-trial.md). Verify the checkout's root, `HEAD`,
branch or detached state, and status before editing. Use the `linked-worktrees` skill if
working in a linked worktree; its home clone provides its interpreter and receives final
integration.

Use PowerShell 7. The command examples below assume a full clone at `$HOME/GitRepos/MAM-basics`;
substitute the verified paths for another clone or a linked worktree. Run the Python commands
from the repository root.

```powershell
$releaseRoot = "$HOME/GitRepos/MAM-basics"
```

```powershell
$releasePython = "$releaseRoot/.venv/Scripts/python.exe"
```

Choose the release date and record it as `$releaseDate`, in `YYYY-MM-DD` form. The naming scheme
is tag `mam-for-sefaria-YYYY-MM-DD`, title `MAM for Sefaria — YYYY-MM-DD`, attachment
`MAM-for-Sefaria.zip`, and notes `doc/mam-for-sefaria-release-notes-YYYY-MM-DD.md`:

```powershell
$releaseTag = "mam-for-sefaria-$releaseDate"
```

Inspect published GitHub releases and remote tags, and verify that the chosen identity is
unused. GitHub's
[`releases/latest` URL](https://docs.github.com/en/repositories/releasing-projects-on-github/linking-to-releases)
selects a release for the whole repository, which also releases other products: find this
product's releases by their tags.

Select as the comparison anchor the release that Sefaria serves, which need not be the latest:
in December 2026 Sefaria served `v2025-03-15`, never having loaded `v2025-03-19`. Establish it
from Sefaria's own export, compared with each candidate release's files.

## 2. Refresh, regenerate and read the version details

`MAM-for-Sefaria/` is regenerated only by hand, so bring it up to date first. Unless MAM was
refreshed from Wikisource on the release day, run the `mam-wikisource-refresh` skill's runbook,
which regenerates `MAM-simple/` among the other products. Then regenerate this product and its
three encoding pages, `gh-pages/MAM-for-Sefaria/`, which are generated from the product's files:

```powershell
& $releasePython "$releaseRoot/py/main_mam4sef.py" --both-sef-and-ajf
```

```powershell
& $releasePython "$releaseRoot/py/main_authored.py" gen-mam-for-sefaria-doc
```

Read every changed row of `csv/` and `csv-ajf/`, and every changed line of `misc/`, and find each
changed verse in MAM's change log. Any change outside `MAM-for-Sefaria/` and
`gh-pages/MAM-for-Sefaria/` is a finding: stop. Measure the release against the comparison
anchor, verse by verse, and take every figure in the release notes from that measurement.

The five header rows of each CSV are the version details: Index Title, Version Title,
Language, Version Source and Version Notes. Read Sefaria's record of each book's versions,
`https://www.sefaria.org/api/texts/versions/<Index Title>`, after reading
`https://www.sefaria.org/robots.txt`, through MAM-basics' polite downloader with robots.txt
obeyed and at least a second between requests. Compare each header row with MAM's record there,
and check that MAM still has the highest priority among each book's Hebrew versions.

As read in Sefaria's code in December 2026, Sefaria's CSV import finds the version to update by
its Index Title, Version Title and Language, replaces its text in place and keeps its priority;
it takes Version Source and Version Notes from the file only when it creates a version. So the
first three details must equal Sefaria's record, or the import makes a new version, which loses
MAM's priority. Before a release changes Version Source or Version Notes, ask Sefaria whether it
may. For the release of 2026-12-14, Sefaria said that the release could update both. Its upload
left both as they were, as that reading predicts, and Sefaria then updated both by hand on
2026-12-17. So a release that changes either also needs Sefaria to change it by hand after the
upload.

## 3. Write the release notes

Write `doc/mam-for-sefaria-release-notes-YYYY-MM-DD.md`, whose body becomes the release's
description on GitHub. Give the changes since the comparison anchor, with figures read from the
measurement, any change to the version details, and what the attachment holds. Load the
`hebrew-prose` skill with its MAM-basics reference before writing about Hebrew, and the
`github-issues` skill before drafting text that GitHub will show: GitHub drops every mark of a
letter that carries four or more combining characters, so check the notes for such a letter.
Give Ben the draft to edit; an existing instruction to publish needs no repeat approval.

Run the prose mark-order lint after the new Markdown is staged, so that the tracked-file
inventory includes it:

```powershell
& $releasePython "$releaseRoot/py/main_test.py" py/tests/test_prose_mark_order.py -q
```

```powershell
git -c "safe.directory=$releaseRoot" -C $releaseRoot diff --cached --check
```

The review trial controls broad-check timing; release preparation does not automatically
require the mega or the full suite. Commit the finished preparation. Fetch origin, integrate
incoming `main` changes, repeat affected checks, and push normally. Select the exact pushed commit
as `$releaseCommit` and require a clean checkout.

## 4. Package and verify the attachment

Choose a fresh `$releaseAssets` directory under the checkout's ignored `.novc/`. There is no
maintained packaging command: write a uniquely named UTF-8 scratch script there that reads Git
blob bytes through a binary subprocess and lists the files with `git ls-tree -z`, split on
`"\0"`.

`MAM-for-Sefaria.zip` keeps the layout of the 2025 releases' attachment, read on 2026-12-13:
first a directory entry `csv/`, then one deflated member `csv/<Book>.csv` for each of the 39 CSV
files of `MAM-for-Sefaria/csv/` at `$releaseCommit`, in order of name. `csv/_provenance.md` stays
out, as the 2025 attachment had no such file. Mind the line endings:
`MAM-for-Sefaria/.gitattributes` says `*.csv text eol=crlf`, so Git stores each CSV with LF
endings while the generator and every checkout write CRLF, and Sefaria's earlier files were CRLF.
So each member is its blob with every LF made CRLF, and must equal the checked-out file byte for
byte. Near-Aleppo's rule to build directly from blob bytes applies to its LF JSON and does not
carry over unchanged.

Verify the member names, the one directory entry and no duplicates, the CRCs, and every member's
bytes against the blob made CRLF and against the checked-out file. Record the attachment's size
and SHA-256.

## 5. Upload a draft and verify the downloaded attachment

After publication has been authorized, write an annotated-tag message to a UTF-8 file with LF
endings at `$releaseAssets/tag-message.txt`. Create the tag at the selected commit and push only
that tag:

```powershell
git -c "safe.directory=$releaseRoot" -C $releaseRoot tag -a $releaseTag $releaseCommit -F "$releaseAssets/tag-message.txt"
```

```powershell
git -c "safe.directory=$releaseRoot" -C $releaseRoot push origin "refs/tags/$releaseTag"
```

Verify that the remote tag peels to `$releaseCommit`. Create a draft release with the one
verified attachment and the committed notes as its body;
[`gh release create`](https://cli.github.com/manual/gh_release_create)'s `--verify-tag` prevents
automatic creation of a tag at a different commit:

```powershell
gh release create $releaseTag "$releaseAssets/MAM-for-Sefaria.zip" --repo bdenckla/MAM-basics --draft --verify-tag --title "MAM for Sefaria — $releaseDate" --notes-file "$releaseRoot/doc/mam-for-sefaria-release-notes-$releaseDate.md"
```

Choose a fresh `$releaseDownloads` directory under `.novc/`, download the uploaded attachment
and repeat the whole verification on it, size and digest included:

```powershell
gh release download $releaseTag --repo bdenckla/MAM-basics --dir $releaseDownloads --pattern MAM-for-Sefaria.zip
```

Verify that the draft's body equals the committed notes and that its tag and title identify the
intended release.

## 6. Publish, announce and record

Publish the verified draft with [`gh release edit`](https://cli.github.com/manual/gh_release_edit):

```powershell
gh release edit $releaseTag --repo bdenckla/MAM-basics --draft=false
```

Read the published release back: its tag-specific URL, title, body, published and prerelease
state, peeled tag commit, and attachment metadata.

Ben announces the release to Sefaria himself, by email; draft it for him as the user-wide
instructions' "Emails written for Ben to send" says, with the release's tag-specific URL under
English words.

When Sefaria says the update is live, compare Sefaria's text of every changed verse and each
book's version record with the release, one request a second after reading robots.txt, and check
MAM's priority again. Then finish a dated receipt,
`doc/mam-for-sefaria-release-record-YYYY-MM-DD.md`, recording authorization, comparison
anchor, release commit, release URL and ID, tag object, verification results, and the
attachment's size and SHA-256. Commit and push that record without moving the release tag.
Follow the `iterative-document-editing` skill for finished receipts and later corrections; keep
this runbook current in place.

The product scope is distributed data, `MAM-for-Sefaria/`, with its encoding pages in published
`gh-pages/`. Tag pushes and GitHub publication are separate outward-facing acts. Replacing a
published attachment, moving a tag, or rewriting history requires Ben's authorization for that
specific act; a mistake found after publication is fixed by a new dated release.
