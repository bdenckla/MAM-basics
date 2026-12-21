"""Supply the missing Koren and Simanim Tanakh observations for selected atoms."""

from collections import defaultdict

EDITIONS = ("koren", "simanim-tanakh")
TIQQUN = "simanim-tiqqun"
SCAN = "scan"
SOFTWARE = "software"
UNAVAILABLE = "unavailable"
ONE_DAGESH_SIZE = "Koren uses one size of dagesh."
TIQQUN_DAGESH_SIZE = "The Simanim Tiqqun uses one size of dagesh in this type."
QAMATS_UNCHECKED = "Qamats size has yet to be checked here."
NO_DEFINITE_MARK = "The full run did not establish the mark at this site."

_RUN_MARK = {"shewa": "shewa", "dagesh": "dot"}
_DEFINITE = {"shewa": {"resting", "vocal"}, "dagesh": {"qal", "hazaq"}}


def atom_address(site):
    return site["book"], site["chapter"], site["verse"], site["atom"]


def mark_address(site):
    return (*atom_address(site), site["letter_number"], site["mark"])


def _word_address(word):
    return word["book"], word["chapter"], word["verse"], word["atom_in_verse"]


def _printed_page(word, edition, scan):
    [page] = [p for p in word["pages"][edition] if p["page"] == scan]
    return page.get("printed_page")


def _measurements(words, run):
    """Index the full run by physical site so source alternatives can share an observation."""
    by_site = defaultdict(list)
    for (site_id, edition), result in run.items():
        if not result["located"]:
            continue
        word = words[site_id]
        for mark in result["sites"]:
            key = *_word_address(word), mark["letter_number"], mark["mark"]
            by_site[key, edition].append((word, result, mark))
    return by_site


def _forms(site):
    forms = {site["word"]}
    forms.update(v["word"] for v in (site["qamats_variants"] or {}).values())
    return forms


def _measured(site, edition, candidates):
    """Use a definite mark only at a known form and with a consistent placement."""
    forms = _forms(site)
    definite = {
        (result["page"], result["line"], mark["edition_has"]): word
        for word, result, mark in candidates
        if word["word"] in forms and mark["edition_has"] in _DEFINITE[site["mark"]]
    }
    if len(definite) != 1:
        reason = NO_DEFINITE_MARK
        if any(mark["edition_has"] == "undistinguished" for _, _, mark in candidates):
            reason = TIQQUN_DAGESH_SIZE
        return {"evidence": UNAVAILABLE, "reason": reason}
    (((scan, line, has), word),) = definite.items()
    return {
        "evidence": SOFTWARE,
        "edition_has": has,
        "scan": scan,
        "printed_page": _printed_page(word, edition, scan),
        "line": line,
    }


def _reviewed(words, observations):
    reviewed = {}
    allowed = _DEFINITE | {"qamats": {"qamats qatan", "qamats gadol"}}
    for site_id, edition, number, mark, scan, line, has, location in observations:
        word = words[site_id]
        key = (*_word_address(word), number, mark), edition
        single_size = (edition, mark, has) == ("koren", "dagesh", "dagesh")
        if key in reviewed or not (single_size or has in allowed[mark]):
            raise ValueError(f"{site_id}: invalid scan observation at {key}")
        if location not in ("body", "marginal qere"):
            raise ValueError(f"{site_id}: unknown scan location {location!r}")
        observed = {
            "evidence": SCAN,
            "edition_has": has,
            "scan": scan,
            "printed_page": _printed_page(word, edition, scan),
            "line": line,
        }
        if single_size:
            observed["reason"] = ONE_DAGESH_SIZE
        if location == "marginal qere":
            observed["placement"] = location
        reviewed[key] = word["word"], observed
    return reviewed


def _observation(site, edition, measurements, reviewed):
    address = mark_address(site)
    where = dict(
        zip(("book", "chapter", "verse", "atom", "letter_number", "mark"), address)
    )
    mark = site["mark"]
    if (address, edition) in reviewed:
        form, observed = reviewed.pop((address, edition))
        if form not in _forms(site):
            raise ValueError(f"{address} in {edition}: scan check names another form")
        if mark == "shewa" and site["qamats_pattern"] in ("follows", "against"):
            number = site["letter_number"] - 1
            qamats_key = (*atom_address(site), number, "qamats"), edition
            if qamats_key in reviewed:
                qamats_form, qamats = reviewed.pop(qamats_key)
                if qamats_form != form or any(
                    qamats.get(field) != observed.get(field)
                    for field in ("scan", "line", "placement")
                ):
                    raise ValueError(
                        f"{qamats_key}: qamats and shewa have different locations"
                    )
                observed["preceding_qamats"] = {
                    "letter_number": number,
                    "edition_has": qamats["edition_has"],
                }
    elif mark == "dagesh" and edition == "koren":
        observed = {"evidence": UNAVAILABLE, "reason": ONE_DAGESH_SIZE}
    elif mark == "qamats":
        observed = {"evidence": UNAVAILABLE, "reason": QAMATS_UNCHECKED}
    else:
        key = (*address[:-1], _RUN_MARK[mark]), edition
        observed = _measured(site, edition, measurements[key])
    return where | {"edition": edition} | observed


def derive(sites, words, run, scan_checks):
    """Add each missing edition once per selected letter and mark."""
    measurements = _measurements(words, run)
    reviewed = _reviewed(words, scan_checks)
    by_mark = defaultdict(dict)
    for site in sites:
        by_mark[mark_address(site)][site["edition"]] = site
    companions = []
    for address, editions in by_mark.items():
        mark = address[-1]
        targets = EDITIONS
        if (
            mark in _RUN_MARK
            and ((*address[:-1], _RUN_MARK[mark]), TIQQUN) in measurements
        ):
            targets += (TIQQUN,)
        site = next(iter(editions.values()))
        companions.extend(
            _observation(site, edition, measurements, reviewed)
            for edition in targets
            if edition not in editions
        )
    if reviewed:
        raise ValueError(f"Unused paired scan observations: {sorted(reviewed)}")
    return companions
