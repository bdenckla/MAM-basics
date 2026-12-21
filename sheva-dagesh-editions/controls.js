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
toggle.addEventListener("click", () =>
    showImages(toggle.getAttribute("aria-expanded") === "false"));

// At first the table has the class brief, which hides every column after the verse.
const columns = document.querySelector("#toggle-columns");
const table = document.querySelector("#observations");
function showColumns(show) {
    table.classList.toggle("brief", !show);
    columns.textContent = show ? "Show fewer columns" : "Show all columns";
    columns.setAttribute("aria-expanded", show);
}
columns.addEventListener("click", () =>
    showColumns(columns.getAttribute("aria-expanded") === "false"));

const input = document.querySelector("#find");
const visible = document.querySelector("#visible");
const body = document.querySelector("#observations tbody");
const rows = Array.from(body.rows);
// Each menu filters on the data attribute of its own name.
const menus = ["edition", "outcome", "mark", "varika", "next", "pattern", "weinberg"].map(key => ({
    key,
    select: document.querySelector("#" + key),
}));
function searchKey(text) {
    return text.toLowerCase().replace(/[֑-ֽֿ-ׇ]/g, "");
}
const searchable = new Map(
    rows.map(row => [row, Array.from(row.cells, cell => searchKey(cell.textContent))]));
function passes(row, except) {
    return menus.every(menu => menu === except || !menu.select.value
        || row.dataset[menu.key] === menu.select.value);
}
// Each menu counts the rows that the other menus' choices leave, and greys out a choice
// that would leave none.  The search box affects only the table and the readout.
function recount(menu) {
    const pool = rows.filter(row => passes(row, menu));
    for (const option of menu.select.options) {
        const count = option.value
            ? pool.filter(row => row.dataset[menu.key] === option.value).length
            : pool.length;
        option.textContent = `${option.dataset.label} (${count})`;
        option.disabled = option.value !== "" && count === 0;
    }
}
function filter() {
    const query = searchKey(input.value.trim());
    let count = 0;
    for (const row of rows) {
        row.hidden = !searchable.get(row).some(cell => cell.includes(query))
            || !passes(row, null);
        if (!row.hidden) count++;
    }
    visible.textContent = count + (count === 1 ? " site" : " sites");
}
function choose() {
    for (const menu of menus) recount(menu);
    filter();
}
input.addEventListener("input", filter);
for (const menu of menus) menu.select.addEventListener("change", choose);
choose();

// The Sort menu orders the rows by one key and then by verse, the extract's order.
function rank(key) {
    const values = Array.from(document.querySelector("#" + key).options, o => o.value);
    return row => values.indexOf(row.dataset[key]);
}
const sortKeys = {
    verse: () => 0,
    edition: rank("edition"),
    outcome: rank("outcome"),
    letters: row => row.dataset.letters,
};
const sort = document.querySelector("#sort");
function sortRows() {
    const key = sortKeys[sort.value];
    const order = row => Number(row.dataset.order);
    const sorted = rows.slice().sort((a, b) => {
        const ka = key(a), kb = key(b);
        if (ka < kb) return -1;
        if (ka > kb) return 1;
        return order(a) - order(b);
    });
    body.append(...sorted);
}
sort.addEventListener("change", sortRows);

// The page's address can set each control, so that a link shows a chosen view, as
// index.html?mark=shewa&next=dagesh-qal&images=show does; the introduction lists the
// names and values.  A name or value not listed stops here, with a message in place of
// the count of sites, rather than show a view that the link did not ask for.
const selects = new Map(menus.map(menu => [menu.key, menu.select]));
selects.set("sort", sort);
const switches = new Map([["images", ["show", showImages]], ["columns", ["all", showColumns]]]);
for (const [name, value] of new URLSearchParams(location.search)) {
    const select = selects.get(name);
    const toggler = switches.get(name);
    if (select && Array.from(select.options, o => o.value).includes(value)) {
        select.value = value;
    } else if (name === "find") {
        input.value = value;
    } else if (toggler && value === toggler[0]) {
        toggler[1](true);
    } else {
        const message = `The page’s address has a setting this page does not know: ${name}=${value}`;
        visible.textContent = message;
        throw new Error(message);
    }
}
choose();
sortRows();
