# Dependent refresh after MAM Wikisource data changes

Use this procedure only after `SKILL.md`'s download step, or the post-run download of a live
Wikisource bot run, leaves audited tracked changes in the verified MAM-basics development
checkout. Coordinate the existing entry points under the surrounding authorization.

## Preconditions

- Read the instructions of MAM-basics and MAM-private and the applicable worktree procedure.
- Record every selected checkout's absolute path, branch, HEAD, remote relationship and
  NUL-delimited status. Recheck HEAD and task-owned status before each commit.
- Use each full clone's own environment, or the development worktree's home-clone environment.
  Run each command from the root whose files it changes.
- Assign a clean, current MAM-private development checkout for its retained regeneration
  before starting the sequence, and recheck that assignment before every private write.
  A known active writer or ambiguous ownership requires a handoff. A linked private worktree
  is supported: all retained private generators write within MAM-private.
- Select the public input checkout through `REPO_MAM_BASICS_DIR` for private commands.
  Required sources and owning interpreters must exist.
- Do not push either repository until the local refresh sequence and its gates pass.
  phonetic-hbo is a frozen redirect and historical issue host; this refresh never reads,
  preflights, writes or restores its clone.

## Refresh sequence

1. **Commit the source change, then run the public mega.** In the MAM-basics development
   checkout, commit the source change first: `Refresh MAM from Wikisource`, or the saving bot
   run's own record as `SKILL.md` specifies. It also takes every change the download made under
   `in/mam-ws-special/`, as a bot run's record does. Then revise the doc-notes' English, as
   `SKILL.md` says. Write the prediction, reading the change with:

   ```powershell
   ./.venv/Scripts/python.exe py/main_diff.py mpplus --old <starting HEAD> --new HEAD --output <absolute .html path in a scratch directory>
   ```

   A bare filename raises, and the report covers only MAM-parsed plus, so predict special-page
   and revision-metadata changes from `git diff`. Then run:

   ```powershell
   ./.venv/Scripts/python.exe py/main_0_mega.py
   ```

   The public mega exports `Phonetic-MAM/` from MAM-parsed plus and the maintained shewa
   and dagesh sidecar, then renders and analyzes the tracked public release. Judge every diff against the
   prediction, run whitespace checks, verify the recorded HEAD and commit the explained products
   as `Regenerate MAM products from the Wikisource refresh`, with the prediction and its
   confirmation in the message. If the mega stops at a check, "Checks that a text change can
   trip" says what to do before committing. The mega's `diff-mpplus` step rewrites
   `gh-pages/MAM-with-doc/change-log/` from committed `HEAD`, which now holds the source change:
   after the product commit, restore those paths
   (`git restore -- gh-pages/MAM-with-doc/change-log/`) so that the public checkout is clean for
   steps 2 and 3; step 4's mega rewrites them and step 5 commits them. Between the source commit
   and step 5, `py/tests/test_diff_mpplus_unpinned_latest.py` and
   `py/tests/test_mpplus_alternative_oracle.py` fail by design.

   The mega's `phonetic-mam-change-log` step, after `diff-mpplus` and the export, rewrites
   Phonetic MAM's change log, `gh-pages/phonetic-mam/change-log/unpinned-latest.html` and
   `.json` with `index.html`, from the working tree's Phonetic MAM and the marks SDS gives
   now. It is one of the products: judge its diff with them and commit it with them. Each
   changed word of `Phonetic-MAM/data/` must appear there, and a word whose verse changed in
   MAM's text has the cause "MAM's text" and links to that verse's card in MAM's change log;
   a word with any other cause, or a change of SDS's marks in the section of changes that
   the display does not show, needs its own explanation before the commit. The link stays
   correct when MAM's change log is restored below, since step 4 and step 5 write MAM's
   cards again from the same data. Its named releases must not change;
   `py/tests/test_phonetic_mam_change_log.py` checks the log against the stored boundaries,
   and `./.venv/Scripts/python.exe py/main_phonetic_mam.py change-log --check` checks that the
   tracked pages are current.

2. **Recheck private ownership and inputs before writing.** Require the selected private
   checkout clean and assigned to this workflow. `REPO_MAM_BASICS_DIR` must name the just
   committed public checkout. Stop on stale input or an unrelated writer; do not borrow,
   stash or discard another task's state.

3. **Regenerate retained private products.** From the MAM-private development root, run:

   ```powershell
   ./.venv/Scripts/python.exe py/main_0_mega.py --profile mam-refresh
   ```

   Use the private home-clone interpreter by absolute path in a worktree. This updates private
   source diagnostics, comparisons and research products. Judge every diff and run the
   repository's required checks. Commit explained changes locally; a legitimate no-op
   needs no empty commit. The profile has no publication ownership in phonetic-hbo.

4. **Rerun the public mega.** From the MAM-basics development root, run:

   ```powershell
   ./.venv/Scripts/python.exe py/main_0_mega.py
   ```

   The exporter uses public inputs. Phonetic rendering, both meteg surveys, the Breuer
   survey and the Yeivin claims/rendering consume public data.
   The mega's `diff-mpplus` step rewrites the MAM change log under
   `gh-pages/MAM-with-doc/change-log/` from committed `HEAD`, which now includes step 1's
   commit, so this run leaves the change-log diff that step 5 audits and commits. Judge every
   other diff against step 1's prediction and commit the explained dependent changes, leaving
   every path under `gh-pages/MAM-with-doc/change-log/` uncommitted for step 5. Unresolved
   failed checks, stale inputs and unexplained output changes stop the workflow; "Checks that a
   text change can trip" says how each is resolved.

5. **Generate change logs from final committed public data.** Run:

   ```powershell
   ./.venv/Scripts/python.exe py/main_diff.py mpplus --all
   ```

   This rewrites the change log from committed `HEAD`, so it reproduces what step 4's mega
   left uncommitted. Audit every change-log diff; named historical-release reports must
   remain unchanged. In an ordinary refresh only `unpinned-latest.html` and
   `unpinned-latest.json` change, with `index.html` when the count of unreleased changes
   moves. Then run:

   ```powershell
   ./.venv/Scripts/python.exe py/main_diff.py mpplus --check
   ```

   If book data changed but no change-log diff results, stop and resolve the discrepancy.
   Otherwise commit audited logs separately as `Regenerate MAM change logs` and repeat the
   freshness guard. Do not create an empty commit.

6. **Run final gates, integrate and push.** Follow both repositories' current integration
   rules. Merge moved origin/main in the development worktree, repeat affected checks and
   fast-forward its clean home clone only after gates pass. Run the full suite after the last
   change likely to break it; later documentation does not expire that result. Generator/data
   branches still owe the final mega after current main is incorporated. Require clean,
   explained results in both repositories. Push normal fast-forwards in dependency order:
   MAM-private, then MAM-basics. If a push rejects, incorporate the moved origin in development,
   repeat affected generators and checks, and audit new diffs before retrying.

7. **Verify completion.** Fetch both origins. Require each home clone clean on main and equal
   to origin/main. Any ahead/behind commit or tracked residue means the refresh is incomplete.

## Checks that a text change can trip

A refresh is judged by its diffs, as `SKILL.md`'s "Judge every diff: the expected changes, and
only them" says. These checks remain, and a refresh that changes MAM's text can trip each of
them. Approval of the refresh approves nothing that they protect.

1. **Closed dispatch.** A parser, renderer, survey or build raises on a template or shape that it
   does not recognize. Stop: the repair is code, a new case in the named dispatch whose semantics
   come from an existing explicit policy or from Ben. If the download's parse stops at
   `py/ws/ws_get_bk_in_fmt_2.py`'s header or category assertion, a chapter page no longer names
   the chapter it was fetched as: inspect the page, then record a deliberate layout change in a
   reviewed commit of its own, or report the page on Wikisource and download again once it is
   fixed; commit nothing from the stopped run.
2. **The two grammar locks**, closed dispatch over template nesting: the parser-stage lock
   (`py/verify_mp/expanded_stack_grammar_parser_stage.lock.json`, Ben, 2026-09-30) and the
   plus-survey lock (`py/tmpl_survey/expanded_stack_grammar_plus.lock.json`, accepted
   2026-09-10). When one stops on an edge: read the edge and its example stack from the error
   (for the plus lock, `--find-stack-path <stack>` lists where it occurs); decide whether the
   nesting is legitimate MAM markup that every dispatcher handles; if it is, rewrite that lock
   with `./.venv/Scripts/python.exe py/main_parse.py ws --write-parser-stage-grammar-lock` or
   `./.venv/Scripts/python.exe py/main_tmpl_survey.py --write-expanded-stack-grammar-lock`,
   confirm that the lock's diff adds only that edge, commit it on its own with the reason, and
   rerun; if it is not, report the page on Wikisource.
3. **Statement checks**: the MAM-parsed claims that `doc/mp-claims.md` indexes, the accgram and
   post-stress-meteg page checks, Holman's table, and the like. Repair the statement, or the
   derived record and what it records, in one reviewable edit, naming in the commit message the
   change in MAM's text that made it false.
4. **Near-Aleppo's note-review ledger**, `in/near-aleppo/doc-note-review.json`, keeps a reviewed
   presentation of each MAM note whose target near-Aleppo changes, with a hash of that note's
   evidence. When a refresh changes such a note, the mega's `near-aleppo-build` step resets the
   note's row to pending and stops. If the row's committed review does not depend on the changed
   text, carry it across the edit; if it does, review the row again under the ledger's existing
   rules, as its other rows of the same shape are reviewed. Commit the ledger on its own, with
   the reason, check it with
   `./.venv/Scripts/python.exe py/main_near_aleppo.py --check-note-review`, and resume with
   `./.venv/Scripts/python.exe py/main_0_mega.py --resume-from near-aleppo-build`. The ledger is
   not one of Ben's published claims.
5. **Ben's published claims wait for him.** (a) The Yeivin fraction pins and quoted forms: if the
   mega stops at `yeivin-itm-survey-meteg-claims`, leave `claim_schema.py`, `quoted_forms.py`,
   the footnote modules, `Yeivin-ITM/meteg-claims.json` and `gh-pages/yeivin-itm/` unchanged,
   give Ben `py/main_yeivin_itm.py review-claims`'s report, and finish the refresh locally with
   `./.venv/Scripts/python.exe py/main_0_mega.py --resume-from yeivin-itm-render`; until he
   approves new pins or footnote edits in his own message, `check` and the Yeivin tests that
   compare the claims with the analysis fail, and nothing is pushed; with his approval, change only what he approved, rerun with
   `--resume-from yeivin-itm-survey-meteg-claims`, and commit those changes on their own, quoting
   his approval. (b) Near-Aleppo's stored pointed ketiv forms (Ben, 2026-10-07): when the build stops
   because a target's ketiv or qere differs from its record, ask Ben, giving the verse, the
   recorded and current ketiv and qere, the stored pointed ketiv, and the Aleppo Codex links that
   the `verse-links` skill produces. Do not write a new pointed ketiv yourself. After his
   decision, change the record's value and parameters as he says, in a commit of their own
   quoting him, and resume from `near-aleppo-build`.
6. **Taamey D's corpus waits for Ben.** A refresh that changes `out/mam-qere-words.json` can
   leave the shaping-check corpus in `Taamey-D/qa-in/` due a refresh. The mega's last step,
   `taamey-d-corpus`, then prints each corpus file's drop, add and relabel counts and ends the
   run with a `REFRESH PENDING` banner, without failing it: by Ben's decision of 2026-10-28, a
   refresh of MAM's text does not oblige refreshing that corpus. Finish the MAM refresh without
   touching `Taamey-D/`, and give Ben those counts. Refreshing the corpus
   (`py/main_taamey_d.py corpus`) and accepting the new test cases' expected outputs
   (`py/main_taamey_d.py accept-baseline`) wait for his approval, as `Taamey-D/README.md` says.
   The step does fail on a word that no corpus refresh could take: a ZWJ in a use that
   `py/taamey_d/qa/corpus_refresh.py` does not accept, or an SLH word that the multirun check
   cannot split. Give Ben the word, its verse and its forms, and wait for his decision on its
   encoding; commit the resulting change to the corpus refresh on its own, quoting him, then
   resume with `./.venv/Scripts/python.exe py/main_0_mega.py --resume-from taamey-d-corpus`.
7. **The change logs' credits.** `py/main_diff.py mpplus --all` stops when a record of
   `in/mam-change-log-credits.json` matches no entry of the change logs, or more than one.
   A refresh trips it when it changes a credited form again before the release is pinned.
   Show Ben the record and the entry's new forms; change the record as he says, in a commit
   of its own that quotes him, then resume. A change to the credits file legitimately
   changes the named releases that hold its entries; an ordinary refresh changes no record.
8. **Shewa and dagesh sidecar entries.** `phonetic-mam-export` matches the source-shaped
   sidecar, `Sheva-dagesh-sidecar/`, to MAM-parsed plus. It stops when entries no longer match,
   and lists each such entry with its verse, its path and offset, the recorded form, MAM's
   current form and a suggested path and offset when the match is unique. Move an entry if only
   its position changed, or update it if its judgment plainly carries over. Ask Ben when the
   judgment may change, for example when a vowel or varika next to the shewa changed. Run
   `./.venv/Scripts/python.exe py/main_phonetic_mam.py check`, which matches the sidecar, until
   it passes; commit the explained repair in MAM-basics and resume with
   `./.venv/Scripts/python.exe py/main_0_mega.py --resume-from phonetic-mam-export`.
9. **Torah break anchors.** `Torah-breaks/breaks.json` stores, with each anchor, the letters of
   the token at which the anchor starts in each reading. The mega does not read the sidecar, so
   after a refresh run `./.venv/Scripts/python.exe py/main_test.py py/tests/test_torah_breaks.py`.
   The sidecar's reader raises when a text change leaves an anchor on a token without the stored
   letters, naming each such anchor's column, line, address, and stored and current letters.
   For each anchor it names, compare the affected lines with the layout, move the address to the
   token that now holds the stored letters, and change the stored letters only when MAM's text
   changed the letters of the anchored token itself. Commit the explained repair in MAM-basics
   on its own, naming in the message the change in MAM's text that moved each anchor, and rerun
   the test.

## Required scenario behavior

1. Unchanged Wikisource data stops after the download, without downstream writes.
2. Changed chapter data requires the complete two-repository refresh before any push.
3. A dirty or actively owned private checkout blocks the retained private regeneration.
4. A legitimate generator no-op continues without an empty commit.
5. A one-repository cloud checkout lacks the inputs for retained private regeneration.
   A public mega run alone does not complete a changed-data refresh.
6. A moved Yeivin fraction, a broken quoted form in Ben's footnotes, or a changed ketiv or
   qere at a stored near-Aleppo pointed ketiv waits for Ben's approval before the push; the
   rest of the refresh proceeds.
7. A failed statement check on a record that is not Ben's published claim is repaired, with
   what it records, in one reviewable edit, and the refresh continues.
