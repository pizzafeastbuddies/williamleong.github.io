(() => {
  function initializeProjectFilters() {
    const buttons = Array.from(document.querySelectorAll("[data-project-filter]"));
    const cards = Array.from(document.querySelectorAll("[data-project-category]"));
    const status = document.querySelector(".project-filter-status");

    if (!buttons.length || !cards.length || !status) return;

    const filterNames = {
      all: "all categories",
      "ai-ml": "AI & ML",
      security: "Security",
      systems: "Systems",
    };

    function showCategory(category) {
      let visibleCount = 0;
      cards.forEach((card) => {
        const isVisible = category === "all" || card.dataset.projectCategory === category;
        card.hidden = !isVisible;
        if (isVisible) visibleCount += 1;
      });

      buttons.forEach((button) => {
        const isActive = button.dataset.projectFilter === category;
        button.classList.toggle("is-active", isActive);
        button.setAttribute("aria-pressed", String(isActive));
      });

      status.textContent = `Showing ${visibleCount} ${visibleCount === 1 ? "project" : "projects"} in ${filterNames[category]}.`;
    }

    buttons.forEach((button) => {
      button.addEventListener("click", () => showCategory(button.dataset.projectFilter));
    });
    showCategory("all");
  }

  function findRecentPosts() {
    const heading = Array.from(document.querySelectorAll("h2, h3")).find((element) =>
      /\b(?:recent|latest)\s+posts?\b/i.test(element.textContent.trim()),
    );

    if (!heading) return null;

    let container = heading.parentElement;
    while (container && container !== document.body) {
      const postLinks = Array.from(container.querySelectorAll("a[href]")).filter((link) =>
        /\/blog\//i.test(link.getAttribute("href") || ""),
      );

      if (postLinks.length) {
        const candidates = Array.from(
          new Set(
            postLinks.map(
              (link) =>
                link.closest("li, tr, article, .post-entry, .post-item") || link.parentElement,
            ),
          ),
        ).filter(Boolean);
        const items = candidates.filter(
          (item) => !candidates.some((other) => other !== item && item.contains(other)),
        );

        if (items.length) return { heading, items };
      }

      container = container.parentElement;
    }

    return null;
  }

  function initializeRecentPostSearch() {
    const recentPosts = findRecentPosts();
    if (!recentPosts) return;

    const inputId = "homepage-post-search";
    const resultsId = "homepage-post-search-results";
    const controls = document.createElement("div");
    controls.className = "homepage-post-search";

    const label = document.createElement("label");
    label.htmlFor = inputId;
    label.textContent = "Search recent posts";

    const input = document.createElement("input");
    input.id = inputId;
    input.type = "search";
    input.autocomplete = "off";
    input.placeholder = "Search by title or topic";

    const status = document.createElement("p");
    status.className = "homepage-post-search-status";
    status.setAttribute("role", "status");
    status.setAttribute("aria-live", "polite");
    status.setAttribute("aria-atomic", "true");

    const emptyState = document.createElement("p");
    emptyState.className = "homepage-post-search-empty";
    emptyState.hidden = true;
    emptyState.textContent = "No recent posts match your search.";

    controls.append(label, input, status);
    recentPosts.heading.insertAdjacentElement("afterend", controls);

    const results = recentPosts.items[0].parentElement;
    if (!results) return;
    results.id = results.id || resultsId;
    input.setAttribute("aria-controls", results.id);
    let emptyStateAnchor = results;
    if (results.tagName === "TBODY") {
      emptyStateAnchor = results.closest("table") || results;
    }
    if (
      emptyStateAnchor.parentElement &&
      emptyStateAnchor.parentElement.classList.contains("table-responsive")
    ) {
      emptyStateAnchor = emptyStateAnchor.parentElement;
    }
    emptyStateAnchor.insertAdjacentElement("afterend", emptyState);

    function filterPosts() {
      const query = input.value.trim().toLocaleLowerCase();
      let visibleCount = 0;

      recentPosts.items.forEach((item) => {
        const matches = !query || item.textContent.toLocaleLowerCase().includes(query);
        item.hidden = !matches;
        if (matches) visibleCount += 1;
      });

      emptyState.hidden = visibleCount !== 0;
      if (query && visibleCount === 0) {
        emptyState.textContent = `No recent posts match “${input.value.trim()}”.`;
        status.textContent = "No matching recent posts.";
      } else {
        emptyState.textContent = "No recent posts are available.";
        status.textContent = `Showing ${visibleCount} ${visibleCount === 1 ? "recent post" : "recent posts"}.`;
      }
    }

    input.addEventListener("input", filterPosts);
    filterPosts();
  }

  function initializeHomepage() {
    if (!document.querySelector(".homepage-preview")) return;
    initializeProjectFilters();
    initializeRecentPostSearch();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initializeHomepage, { once: true });
  } else {
    initializeHomepage();
  }
})();
