document.addEventListener("DOMContentLoaded", () => {
  const search = document.getElementById("file-search");
  if (!search) return;
  const rows = [...document.querySelectorAll(".file-item")];
  const noResults = document.getElementById("no-results");
  search.addEventListener("input", () => {
    const query = search.value.trim().toLowerCase();
    let visible = 0;
    rows.forEach(row => {
      const match = row.dataset.name.includes(query);
      row.hidden = !match;
      if (match) visible++;
    });
    if (noResults) noResults.hidden = visible !== 0 || rows.length === 0;
  });
});