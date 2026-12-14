document.fonts.ready.then(() => {
  const leaf = document.querySelector(".jeremiah-leaf");
  const lines = leaf.querySelectorAll(".leaf-text");
  leaf.classList.add("leaf-measuring");
  let requiredWidth = 0;
  for (const line of lines) {
    const indent = parseFloat(getComputedStyle(line).paddingInlineStart);
    const naturalWidth = line.getBoundingClientRect().width - indent;
    requiredWidth = Math.max(requiredWidth, indent + naturalWidth / 0.95);
  }
  leaf.classList.remove("leaf-measuring");

  // Retain the proportion to the page font and round up to leave the full allowance.
  const em = parseFloat(getComputedStyle(leaf).fontSize);
  const widthInEm = Math.ceil((requiredWidth / em) * 100) / 100;
  leaf.style.setProperty("--leaf-text-width", `${widthInEm}em`);
});
