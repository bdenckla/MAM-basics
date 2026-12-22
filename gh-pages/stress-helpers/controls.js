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
const crops = document.querySelectorAll("#observations .scan");
toggle.addEventListener("click", () => {
    const show = toggle.getAttribute("aria-expanded") === "false";
    for (const crop of crops) crop.hidden = !show;
    toggle.textContent = show ? "Hide images" : "Show images";
    toggle.setAttribute("aria-expanded", show);
});

const input = document.querySelector("#find");
const menu = document.querySelector("#filter");
const batchMenu = document.querySelector("#batch");
const visible = document.querySelector("#visible");
const rows = Array.from(document.querySelectorAll("#observations tbody tr"));
function searchKey(text) {
    return text.toLowerCase().replace(/[\u0591-\u05bd\u05bf-\u05c7]/g, "");
}
const searchable = rows.map(row => Array.from(row.cells, cell => searchKey(cell.textContent)));
const filters = new Map(rows.map(row => [row, row.dataset.filter.split(" ")]));
function matchesFilter(row, key, value) {
    if (!value) return true;
    return key === "filter" ? filters.get(row).includes(value) : row.dataset.batch === value;
}
// Each menu counts the rows that the other menu's choice leaves, and greys out a choice
// that would leave none.  The search box affects only the table and the readout.
function recount(target, key, other, otherKey) {
    const pool = rows.filter(row => matchesFilter(row, otherKey, other.value));
    for (const option of target.options) {
        const count = pool.filter(row => matchesFilter(row, key, option.value)).length;
        option.textContent = `${option.dataset.label} (${count})`;
        option.disabled = option.value !== "" && count === 0;
    }
}
function linkedRow() {
    return document.getElementById(location.hash.slice(1));
}
function filter() {
    const query = searchKey(input.value.trim());
    const linked = linkedRow();
    let count = 0;
    let linkedOutsideFilters = false;
    for (const [index, row] of rows.entries()) {
        const matches = searchable[index].some(cell => cell.includes(query))
            && matchesFilter(row, "filter", menu.value)
            && matchesFilter(row, "batch", batchMenu.value);
        row.hidden = !matches && row !== linked;
        if (matches) count++;
        else if (row === linked) linkedOutsideFilters = true;
    }
    visible.textContent = count + (count === 1 ? " difference" : " differences");
    if (linkedOutsideFilters) visible.textContent += " · Linked row shown outside filters";
}
// A menu's choice changes the other menu's counts as well as the table.
function choose() {
    recount(menu, "filter", batchMenu, "batch");
    recount(batchMenu, "batch", menu, "filter");
    filter();
}
input.addEventListener("input", filter);
menu.addEventListener("change", choose);
batchMenu.addEventListener("change", choose);
choose();

function scrollToLinkedRow() {
    const row = linkedRow();
    if (filters.has(row)) row.scrollIntoView();
}
window.addEventListener("hashchange", () => {
    filter();
    scrollToLinkedRow();
});
scrollToLinkedRow();
