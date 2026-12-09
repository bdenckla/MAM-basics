from mb_cmn import my_utils
from mb_cmn import bib_locales as tbn
from mb_cmn import ws_tmpl2 as wtp
from mb_cmn import template_names as tmpln
from py_misc import vtrad_helpers as helpers
from py_misc import vtrad_data
from mb_cmn.minirow import MinirowExt


def bk24s_differing_from_mam(vtrad):
    """The bk24 ids whose cv-labels ``vtrad`` places other than where MAM places them.

    A PROPERTY OF THE VERSIFICATION TABLES, NOT OF ANY GENERATED EDITION.  Every MAM
    bcvt absent from both tables below goes through ``_identity``, which is exactly the
    statement that this tradition puts that label where MAM puts it; so the books named
    by the tables' keys are the whole of where the two traditions part company.

    MAM-simple stores its bhs and sef corpora incrementally against its mam one and asks
    this which book groups it must write.  Ben's instruction, 2026-09-12, rejecting an
    earlier design that generated all three editions and diffed them: "It feels like
    your plan generates entire editions and asks where they differ in terms of
    versification, whereas the only question that needs answering is how the
    versifications differ."  It also supplies the ``versification-tradition`` value for
    a mam file, which names every tradition that file's labels are correct for.

    Checked against that earlier design's output on the day it replaced it: the answer
    here is the same six book groups for bhs -- 1Sam-2Sam, Deut, Exod, Jer, Josh, Num --
    and the same five for sef, Num being the one book group where Sefaria agrees with
    MAM and BHS does not.

    Both tables are read, not just ``BCV_DIC_FROM_MAM_TO_YYY``: ``NUMBERS_25_18_MAM`` is
    a key of ``_SPLITTERS_AND_FRIENDS[VT_BHS]`` and of no ``BCV_DIC``.  It changes no
    answer today, Numbers being in the bhs set already through ``NUMBERS_26_1_MAM``, but
    a later entry could name a book the other table does not.
    """
    return _BK24S_DIFFERING_FROM_MAM[vtrad]


def _bk24s_differing_from_mam(vtrad):
    bcvtmams = set(vtrad_data.BCV_DIC_FROM_MAM_TO_YYY[vtrad])
    bcvtmams |= set(_SPLITTERS_AND_FRIENDS[vtrad])
    return frozenset(tbn.bk24id(tbn.bcvt_get_bk39id(bcvtmam)) for bcvtmam in bcvtmams)


def renumbered(bcvt, vtrad):
    """``bcvt`` as ``vtrad`` numbers it: the bcvt of ``vtrad`` whose verse has exactly
    the text of ``bcvt``'s.

    ``bcvt`` and ``vtrad`` may each be MAM's tradition, BHS's or Sefaria's.  Most
    verses keep their number; the tables of ``vtrad_data`` say where a tradition gives
    one another number.  A verse that one tradition splits into parts, as BHS splits two
    of MAM's verses in each Decalogue, has no verse in the other whose text is exactly
    its own, and nor does a verse that a tradition leaves empty, as BHS and Sefaria leave
    Joshua 21:36 and 21:37: for each this raises ValueError rather than choose a part.
    It also raises for a number that ``bcvt``'s tradition does not use because it gives
    MAM's verse of that number another, as BHS has no Jeremiah 30:25, numbering MAM's
    30:25 as 31:1.  It checks no other number for a verse.

    Written on 2026-12-09 for MAM-basics' Aleppo Codex index, whose numbers are MAM's
    at some verses and BHS's at others, so that the index can give a verse's number in
    each tradition wherever they differ.  Ben's words that day: "the index should
    introduce a richer representation of verse, to be used only in "contentious"
    cases, which can represent a verse in multiple "vtrads" (versification
    traditions)."
    """
    from_vtrad = tbn.bcvt_get_vtrad(bcvt)
    if from_vtrad == vtrad:
        return bcvt
    bcvtmam = bcvt if from_vtrad == tbn.VT_MAM else _mam_verse_of(bcvt)
    if vtrad == tbn.VT_MAM:
        return bcvtmam
    return _whole_verse_in(bcvtmam, vtrad)


def _mam_verse_of(bcvtxxx):
    """The MAM bcvt whose verse has exactly the text of ``bcvtxxx``, a BHS or Sefaria
    bcvt; see ``renumbered``."""
    vtrad = tbn.bcvt_get_vtrad(bcvtxxx)
    found = _MAM_VERSES_OF[vtrad].get(bcvtxxx)
    if found is not None:
        bcvtmam, cvve_type = found
        if cvve_type != helpers.CVVE_TYPE_SAME_CONTENTS:
            raise ValueError(
                f"{bcvtxxx} has only part of the text of {bcvtmam}, or none of it"
            )
        return bcvtmam
    bcvtmam = tbn.mk_bcvtmam(*tbn.bcvt_get_bcv_triple(bcvtxxx))
    if bcvtmam in vtrad_data.BCV_DIC_FROM_MAM_TO_YYY[vtrad]:
        raise ValueError(
            f"{vtrad} has no verse {bcvtxxx}, numbering {bcvtmam} otherwise"
        )
    return bcvtmam


def _whole_verse_in(bcvtmam, vtrad):
    """The ``vtrad`` bcvt whose verse has exactly the text of ``bcvtmam``'s; see
    ``renumbered``.  A verse that ``vtrad`` follows with empty verses, as BHS and
    Sefaria follow Joshua 21:35, still has one: the first of its maprec."""
    maprec = _get_maprec(bcvtmam, vtrad)
    types = [helpers.cvve_get_type(cvve) for cvve in maprec]
    if types[0] != helpers.CVVE_TYPE_SAME_CONTENTS or any(
        cvve_type != helpers.CVVE_TYPE_NO_CONTENTS for cvve_type in types[1:]
    ):
        raise ValueError(f"{vtrad} splits {bcvtmam} into parts")
    cvtxxx = helpers.cvve_get_cvv(maprec[0])
    return tbn.mk_bcvt(tbn.bcvt_get_bk39id(bcvtmam), cvtxxx)


def _mam_verses_of(vtrad):
    """Each ``vtrad`` bcvt of ``vtrad_data``'s table for ``vtrad``, with the MAM bcvt
    it comes from and how much of that verse's text it has (a ``CVVE_TYPE``)."""
    found = {}
    for bcvtmam, maprec in vtrad_data.BCV_DIC_FROM_MAM_TO_YYY[vtrad].items():
        for cvve in maprec:
            bk39id = tbn.bcvt_get_bk39id(bcvtmam)
            bcvtxxx = tbn.mk_bcvt(bk39id, helpers.cvve_get_cvv(cvve))
            assert bcvtxxx not in found
            found[bcvtxxx] = bcvtmam, helpers.cvve_get_type(cvve)
    return found


def convert_to_bhs(bkids, books_mpu):
    """Run convert_from_mam targeting the BHS vtrad"""
    return _convert_from_mam(bkids, books_mpu, tbn.VT_BHS)


def convert_to_sef(bkids, books):
    """Run convert_from_mam targeting the Sefaria vtrad"""
    return _convert_from_mam(bkids, books, tbn.VT_SEF)


def _convert_from_mam(bk39ids, books_mpu, vtrad):
    """
    1. Expand the set of book IDs to include "next" books.
    2. For each book in "books" whose ID is in that expanded set of book
       IDs, return the equivalent of that book in the given vtrad.
    """
    ebk39ids = tbn.add_part2_bk39ids(bk39ids)
    return {b: _convert_book(books_mpu[b], vtrad) for b in ebk39ids}


# bcvtmam: a 4-element tuple consisting of:
#     bk39id: tbn bk39 ID
#     chnu: chapter number
#     vrnu: verse number
#     vtrad: expected to be tbn.VT_MAM


def _identity(bcvtmam, vtrad):
    chnu = tbn.bcvt_get_chnu(bcvtmam)
    vrnu = tbn.bcvt_get_vrnu(bcvtmam)
    cvtxxx = tbn.mk_cvt(chnu, vrnu, vtrad)
    return helpers.mk_maprec_1_to_1(cvtxxx)


def _get_minirows(bcvtmam, mam_minirow, vtrad):
    """
    Possibly split up mam_minirow into multiple minirows appropriate for
    the versification.
    """
    if saf_fun := _SPLITTERS_AND_FRIENDS[vtrad].get(bcvtmam):
        return saf_fun(mam_minirow)
    return (mam_minirow,)


def _convert_book(book_mpu, vtrad):
    xxx_verses = {}
    for bcvtmam, mam_minirow in book_mpu["verses_plus"].items():
        maprec = _get_maprec(bcvtmam, vtrad)
        xxx_minirows = _get_minirows(bcvtmam, mam_minirow, vtrad)
        for cvve, xxx_minirow in my_utils.szip(maprec, xxx_minirows):
            cvtxxx = helpers.cvve_get_cvv(cvve)
            bcvtxxx = tbn.mk_bcvt(tbn.bcvt_get_bk39id(bcvtmam), cvtxxx)
            assert bcvtxxx not in xxx_verses
            xxx_verses[bcvtxxx] = xxx_minirow
    out_book_mpu = dict(book_mpu)
    gek = "good_ending_with_bcvt"
    out_book_mpu[gek] = _convert_ge(book_mpu[gek], vtrad)
    out_book_mpu["verses_plus"] = xxx_verses
    return out_book_mpu


def _convert_ge(good_ending, vtrad):
    if good_ending is None:
        return None
    bcvtmam = good_ending["last_bcvt"]
    maprec = _get_maprec(bcvtmam, vtrad)
    cvve = my_utils.first_and_only(maprec)
    cvtxxx = helpers.cvve_get_cvv(cvve)
    # The assert below asserts that we're not actually
    # changing the chnu or vrnu, we're just changing the vtrad.
    # (No vtrads differ in their cv for good endings.)
    assert tbn.eq_mod_vtrad(tbn.bcvt_get_cvt(bcvtmam), cvtxxx)
    bcvtxxx = tbn.mk_bcvt(tbn.bcvt_get_bk39id(bcvtmam), cvtxxx)
    return {**good_ending, "last_bcvt": bcvtxxx}


def _one_to_many_v01decalogue(mam_minirow):
    # v01decalogue: verse 1 of a Decalogue (E 20:2 or D 5:6)
    mra_cde = mam_minirow.CP, None, (mam_minirow.EP[0],)
    assert mam_minirow.EP[1] == " "
    mrb_cde = None, None, (mam_minirow.EP[2],)
    assert len(mam_minirow.EP) == 3
    assert isinstance(mam_minirow, MinirowExt)
    mra = MinirowExt(*mra_cde, tuple())
    mrb = MinirowExt(*mrb_cde, mam_minirow.next_CP)
    return mra, mrb


def _one_to_many_v11decalogue(mam_minirow):
    # v11decalogue: verse 11 of a Decalogue (E 20:12 or D 5:16)
    mr0_e = (mam_minirow.EP[0],)  # Minirow 0, column E
    #
    mr1_c = (mam_minirow.EP[1],)  # Minirow 1, column c
    mr1_e = (mam_minirow.EP[2],)  # Minirow 1, column e
    #
    mr2_c = (mam_minirow.EP[3],)  # Minirow 2, column c
    mr2_e = (mam_minirow.EP[4],)  # Minirow 2, column e
    #
    mr3_c = (mam_minirow.EP[5],)  # Minirow 3, column c
    mr3_e = (mam_minirow.EP[6],)  # Minirow 3, column e
    assert len(mam_minirow.EP) == 7
    assert isinstance(mam_minirow, MinirowExt)
    mr0 = MinirowExt(mam_minirow.CP, None, mr0_e, mr1_c)
    mr1 = MinirowExt(mr1_c, None, mr1_e, mr2_c)
    mr2 = MinirowExt(mr2_c, None, mr2_e, mr3_c)
    mr3 = MinirowExt(mr3_c, None, mr3_e, mam_minirow.next_CP)
    return mr0, mr1, mr2, mr3


def _one_to_many_joshua_21_35(mam_minirow):
    return mam_minirow, None, None


def _one_to_one_numbers_25_18(mam_minirow):
    assert isinstance(mam_minirow, MinirowExt)
    tmpl = wtp.mktmpl([[tmpln.NO_PAR_AT_STA_OF_CHAP21]])
    assert mam_minirow.next_CP == (tmpl,)
    mra = MinirowExt(mam_minirow.CP, mam_minirow.DP, mam_minirow.EP, tuple())
    return (mra,)


def _one_to_many_numbers_26_1(mam_minirow):
    tmpl = wtp.mktmpl([[tmpln.NO_PAR_AT_STA_OF_CHAP21]])
    assert mam_minirow.CP == (tmpl,)
    mra_cde = None, None, (mam_minirow.EP[0],)
    ep1 = mam_minirow.EP[1]
    assert _is_doc_of_double_pe(ep1)
    double_pe = wtp.mktmpl([["פפ"]])
    mrb_cde = (double_pe,), None, (mam_minirow.EP[2],)
    assert len(mam_minirow.EP) == 3
    assert isinstance(mam_minirow, MinirowExt)
    mra = MinirowExt(*mra_cde, mrb_cde[0])
    mrb = MinirowExt(*mrb_cde, mam_minirow.next_CP)
    return mra, mrb


def _is_doc_of_double_pe(wtel):
    # Return whether wtel is doc(pp,...)
    # Or, (אאא added to address RTL issues):
    # אאא {{נוסח|{{פפ}}|...}} אאא
    if not wtp.is_doc_template(wtel):
        return False
    doc_target = wtp.template_i0(wtel, 1)
    if not wtp.is_template_with_name(doc_target, "פפ"):
        return False
    return True


_SPLITTERS_AND_FRIENDS_SEF = {
    vtrad_data.EXODUS_20_2_MAM: _one_to_many_v01decalogue,
    vtrad_data.DEUTER_5_6_MAM: _one_to_many_v01decalogue,
    vtrad_data.JOSHUA_21_35_MAM: _one_to_many_joshua_21_35,
}
_SPLITTERS_AND_FRIENDS_BHS = {
    **_SPLITTERS_AND_FRIENDS_SEF,
    vtrad_data.EXODUS_20_12_MAM: _one_to_many_v11decalogue,
    vtrad_data.NUMBERS_25_18_MAM: _one_to_one_numbers_25_18,
    vtrad_data.NUMBERS_26_1_MAM: _one_to_many_numbers_26_1,
    vtrad_data.DEUTER_5_16_MAM: _one_to_many_v11decalogue,
}
_SPLITTERS_AND_FRIENDS = {
    tbn.VT_SEF: _SPLITTERS_AND_FRIENDS_SEF,
    tbn.VT_BHS: _SPLITTERS_AND_FRIENDS_BHS,
}

# Built once at import, the two tables above them being fixed.  bk24s_differing_from_mam
# is the public reader; see its docstring.
_BK24S_DIFFERING_FROM_MAM = {
    vt: _bk24s_differing_from_mam(vt) for vt in (tbn.VT_SEF, tbn.VT_BHS)
}
# Built once at import, vtrad_data's tables being fixed; renumbered is the public reader.
_MAM_VERSES_OF = {vt: _mam_verses_of(vt) for vt in (tbn.VT_SEF, tbn.VT_BHS)}


def _get_maprec(bcvtmam, vtrad):
    """
    Given bcvtmam (see comment above), returns a maprec.
    A maprec is tuple of pairs where those pairs consist of:
        a cvt
        a boolean telling whether that verse is empty
    (The "empty or not" boolean is only for Joshua 21:36 & 21:37.)
    """
    assert tbn.bcvt_is_tmam(bcvtmam)
    maprec = vtrad_data.BCV_DIC_FROM_MAM_TO_YYY[vtrad].get(bcvtmam)
    return maprec or _identity(bcvtmam, vtrad)
