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
toggle.addEventListener("click", () => {
    const show = toggle.getAttribute("aria-expanded") === "false";
    for (const crop of crops) crop.hidden = !show;
    toggle.textContent = show ? "Hide images" : "Show images";
    toggle.setAttribute("aria-expanded", show);
});

// At first the table has the class brief, which hides every column after the verse.
const columns = document.querySelector("#toggle-columns");
const table = document.querySelector("#observations");
columns.addEventListener("click", () => {
    const show = columns.getAttribute("aria-expanded") === "false";
    table.classList.toggle("brief", !show);
    columns.textContent = show ? "Show fewer columns" : "Show all columns";
    columns.setAttribute("aria-expanded", show);
});

const input = document.querySelector("#find");
const visible = document.querySelector("#visible");
const body = document.querySelector("#observations tbody");
const rows = Array.from(body.rows);
// Each menu filters on the data attribute of its own name.
const menus = ["edition", "outcome", "mark", "varika"].map(key => ({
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
sort.addEventListener("change", () => {
    const key = sortKeys[sort.value];
    const order = row => Number(row.dataset.order);
    const sorted = rows.slice().sort((a, b) => {
        const ka = key(a), kb = key(b);
        if (ka < kb) return -1;
        if (ka > kb) return 1;
        return order(a) - order(b);
    });
    body.append(...sorted);
});
