const slider = document.querySelector("#hebrew-size");
const sizeValue = document.querySelector("#size-value");
function applySize() {
    document.documentElement.style.setProperty("--hebrew-size", slider.value + "px");
    sizeValue.textContent = slider.value + " px";
}
slider.addEventListener("input", applySize);
document.querySelector("#size-reset").addEventListener("click", () => {
    slider.value = slider.defaultValue;
    applySize();
});
applySize();

const toggle = document.querySelector("#toggle-images");
const crops = document.querySelectorAll("#observations .item.scan");
const observationsWithCrops = document.querySelectorAll(
    "#observations .item.scan + .item.observation");
function showImages(show) {
    for (const crop of crops) crop.hidden = !show;
    for (const observation of observationsWithCrops) observation.hidden = show;
    toggle.textContent = show ? "Hide images" : "Show images";
    toggle.setAttribute("aria-expanded", show);
}
toggle.addEventListener("click", () => {
    showImages(toggle.getAttribute("aria-expanded") === "false");
    updateAddress();
});

const input = document.querySelector("#find");
const visible = document.querySelector("#visible");
const body = document.querySelector("#observations tbody");
const rows = Array.from(body.rows);
// Each site's data attributes carry the choices for the filter menus.
const menus = [
    "edition", "outcome", "overlap", "mark", "varika", "pattern", "atom-pattern", "weinberg",
]
    .map(key => ({
        key,
        select: document.querySelector("#" + key),
        valueAt: site => site.getAttribute("data-" + key),
    }));
function searchKey(text) {
    return text.toLowerCase().replace(/[֑-ֽֿ-ׇ]/g, "");
}
const rowSites = new Map();
const searchable = new Map();
for (const row of rows) {
    const sites = Array.from(row.querySelectorAll(".site"));
    const shared = Array.from(row.querySelectorAll(".mam, .reference"),
        element => searchKey(element.textContent));
    for (const site of sites) {
        searchable.set(site, [...shared, searchKey(site.dataset.editionName),
            searchKey(site.dataset.sidecarHas)]);
    }
    for (const element of row.querySelectorAll("[data-site]")) {
        searchable.get(sites[Number(element.dataset.site)]).push(searchKey(element.textContent));
    }
    rowSites.set(row, sites);
}
const allSites = Array.from(rowSites.values()).flat();
const formatCount = new Intl.NumberFormat("en");
let legacyDagesh = false;
let retiredNext = false;
function passes(site, except) {
    if (legacyDagesh && except?.key !== "outcome" && site.dataset.mark !== "dagesh") {
        return false;
    }
    return menus.every(menu => menu === except || !menu.select.value
        || menu.valueAt(site) === menu.select.value);
}
// Each menu counts the sites that the other menus' choices leave, and greys out a choice
// that would leave none.  The search box affects only the table and the readout.
function recount(menu) {
    const pool = allSites.filter(site => passes(site, menu));
    for (const option of menu.select.options) {
        const count = option.value
            ? pool.filter(site => menu.valueAt(site) === option.value).length
            : pool.length;
        option.textContent = `${option.dataset.label} (${count})`;
        option.disabled = option.value !== "" && count === 0;
    }
}
function filter() {
    const query = searchKey(input.value.trim());
    let rowCount = 0;
    let siteCount = 0;
    for (const row of rows) {
        const matches = rowSites.get(row).filter(site => passes(site, null)
            && searchable.get(site).some(text => text.includes(query)));
        row.hidden = matches.length === 0;
        if (!row.hidden) rowCount++;
        siteCount += matches.length;
    }
    visible.textContent = `${formatCount.format(rowCount)} ${rowCount === 1 ? "row" : "rows"}`
        + ` · ${formatCount.format(siteCount)} ${siteCount === 1 ? "site" : "sites"}`;
    if (retiredNext) visible.textContent += " · Next letter filter retired";
}
function choose() {
    for (const menu of menus) recount(menu);
    filter();
    sortRows();
}
input.addEventListener("input", () => {
    filter();
    updateAddress();
});
for (const menu of menus) {
    menu.select.addEventListener("change", () => {
        if (menu.key === "outcome" || menu.key === "mark") legacyDagesh = false;
        choose();
        updateAddress();
    });
}

// The Sort menu orders the rows by one key and then by verse, the extract's order.
function rank(key) {
    const values = Array.from(document.querySelector("#" + key).options, o => o.value);
    return site => values.indexOf(site.dataset[key]);
}
const outcomeRank = rank("outcome");
const editionRank = rank("edition");
function matchingRank(row, rankSite) {
    const sites = rowSites.get(row);
    const matching = sites.filter(site => passes(site, null));
    return Math.min(...(matching.length ? matching : sites).map(rankSite));
}
const sortKeys = {
    verse: () => 0,
    edition: row => matchingRank(row, editionRank),
    outcome: row => matchingRank(row, outcomeRank),
    letters: row => row.dataset.letters,
};
const sort = document.querySelector("#sort");
function sortRows() {
    const key = sortKeys[sort.value];
    const order = row => Number(row.dataset.order);
    const ranks = new Map(rows.map(row => [row, key(row)]));
    const sorted = rows.slice().sort((a, b) => {
        const ka = ranks.get(a), kb = ranks.get(b);
        if (ka < kb) return -1;
        if (ka > kb) return 1;
        return order(a) - order(b);
    });
    body.append(...sorted);
}
sort.addEventListener("change", () => {
    sortRows();
    updateAddress();
});

function updateAddress() {
    const address = new URL(location.href);
    const settings = address.searchParams;
    function set(key, value) {
        if (value) settings.set(key, value);
        else settings.delete(key);
    }
    for (const {key, select} of menus) {
        set(key, key === "outcome" && legacyDagesh ? "agrees" : select.value);
    }
    set("find", input.value.trim());
    set("sort", sort.value === "verse" ? "" : sort.value);
    set("images", toggle.getAttribute("aria-expanded") === "true" ? "show" : "");
    if (address.href !== location.href) history.replaceState(history.state, "", address);
}

// The page's address can set each control, so that a link shows a chosen view, as
// index.html?mark=shewa&images=show does; the introduction lists the
// names and values.  A name or value not listed stops here, with a message in place of
// the count of sites, rather than show a view that the link did not ask for.
const selects = new Map(menus.map(menu => [menu.key, menu.select]));
selects.set("sort", sort);
for (const [name, value] of new URLSearchParams(location.search)) {
    const select = selects.get(name);
    const choice = name === "outcome" && value === "agrees" ? "same" : value;
    if (select && Array.from(select.options, o => o.value).includes(choice)) {
        select.value = choice;
        if (name === "outcome") legacyDagesh = value === "agrees";
    } else if (name === "find") {
        input.value = value;
    } else if (name === "images" && value === "show") {
        showImages(true);
    } else if (name === "columns" && value === "all") {
        continue; // All remaining columns are always visible.
    } else if (name === "next" && ["dagesh-qal", "no-dagesh-qal"].includes(value)) {
        retiredNext = true;
    } else {
        const message = `The page’s address has a setting this page does not know: ${name}=${value}`;
        visible.textContent = message;
        throw new Error(message);
    }
}
if (legacyDagesh && !selects.get("mark").value) {
    selects.get("mark").value = "dagesh";
    legacyDagesh = false;
}
choose();
