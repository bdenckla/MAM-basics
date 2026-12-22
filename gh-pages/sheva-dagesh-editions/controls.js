const toggle = document.querySelector("#toggle-images");
const imageAlternatives = [];
function showImages(show) {
    for (const {observation, pairs, allCropped} of imageAlternatives) {
        for (const {crop, label} of pairs) {
            crop.hidden = !show;
            label.hidden = show;
        }
        observation.hidden = show && allCropped;
    }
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
    const sites = [];
    for (const site of row.querySelectorAll(".site")) sites[Number(site.dataset.site)] = site;
    const shared = Array.from(row.querySelectorAll(".mam, .reference"),
        element => searchKey(element.textContent));
    for (const site of sites) {
        // Shared searches can still use the number of a letter in MAM's atom.
        searchable.set(site, [...shared, searchKey(site.dataset.editionName),
            searchKey(site.dataset.sidecarHas), searchKey(site.dataset.letterAddress)]);
    }
    for (const observation of row.querySelectorAll(".observation")) {
        const labels = observation.querySelectorAll("[data-observation-site]");
        const detail = observation.querySelector(".observation-detail").textContent;
        const content = observation.querySelector(".hebrew")?.textContent ?? "";
        const pairs = [];
        for (const label of labels) {
            const site = sites[Number(label.dataset.observationSite)];
            const crop = site.querySelector(".scan");
            // Reconstruct each site's own search text, including its label when it shares
            // the pointed line and whether or not the image is currently visible.
            const text = site.textContent + label.textContent + detail + " " + content;
            searchable.get(site).push(searchKey(text));
            if (crop) pairs.push({crop, label});
        }
        if (pairs.length) {
            imageAlternatives.push({observation, pairs, allCropped: labels.length === pairs.length});
        }
    }
    for (const element of row.querySelectorAll(".outcome [data-site]")) {
        let outcome = element;
        if (element.querySelector(".doc-note-link")) {
            outcome = element.cloneNode(true);
            outcome.querySelector(".doc-note-link").remove();
        }
        searchable.get(sites[Number(element.dataset.site)]).push(searchKey(outcome.textContent));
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
    const linkedRow = document.getElementById(location.hash.slice(1));
    let rowCount = 0;
    let siteCount = 0;
    let linkedOutsideFilters = false;
    for (const row of rows) {
        const matches = rowSites.get(row).filter(site => passes(site, null)
            && searchable.get(site).some(text => text.includes(query)));
        row.hidden = matches.length === 0 && row !== linkedRow;
        if (matches.length) rowCount++;
        else if (row === linkedRow) linkedOutsideFilters = true;
        siteCount += matches.length;
    }
    visible.textContent = `${formatCount.format(rowCount)} ${rowCount === 1 ? "row" : "rows"}`
        + ` · ${formatCount.format(siteCount)} ${siteCount === 1 ? "site" : "sites"}`;
    if (retiredNext) visible.textContent += " · Next letter filter retired";
    if (linkedOutsideFilters) visible.textContent += " · Linked row shown outside filters";
}
function choose() {
    for (const menu of menus) recount(menu);
    filter();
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

document.querySelector("#reset-filters").addEventListener("click", () => {
    for (const {select} of menus) select.selectedIndex = 0;
    input.value = input.defaultValue;
    legacyDagesh = false;
    retiredNext = false;
    choose();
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
    if (!retiredNext) settings.delete("next");
    set("find", input.value.trim());
    settings.delete("sort");
    set("images", toggle.getAttribute("aria-expanded") === "true" ? "show" : "");
    if (address.href !== location.href) history.replaceState(history.state, "", address);
}

// The page's address can set each control, so that a link shows a chosen view, as
// index.html?mark=shewa&images=show does; the introduction lists the
// names and values.  A name or value not listed stops here, with a message in place of
// the count of sites, rather than show a view that the link did not ask for.
const selects = new Map(menus.map(menu => [menu.key, menu.select]));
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
    } else if (name === "sort" && ["verse", "edition", "outcome", "letters"].includes(value)) {
        continue; // Keep the rendered verse order for older links.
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

function scrollToLinkedRow() {
    const row = document.getElementById(location.hash.slice(1));
    if (rowSites.has(row)) row.scrollIntoView();
}
window.addEventListener("hashchange", () => {
    filter();
    scrollToLinkedRow();
});
scrollToLinkedRow();
