document.addEventListener("DOMContentLoaded", function () {
  var searchInput = document.querySelector("[data-menu-search]");
  var menuCards = Array.from(document.querySelectorAll("[data-menu-card]"));
  var emptyMessage = document.querySelector("[data-menu-empty]");
  var resultsMessage = document.querySelector("[data-menu-results]");

  function filterMenu() {
    var query = searchInput.value.trim().toLocaleLowerCase();
    var visibleCount = 0;

    menuCards.forEach(function (card) {
      var matches = card.dataset.menuName.indexOf(query) !== -1;
      card.classList.toggle("d-none", !matches);
      if (matches) {
        visibleCount += 1;
      }
    });

    if (emptyMessage) {
      emptyMessage.classList.toggle("d-none", visibleCount > 0);
    }
    if (resultsMessage) {
      resultsMessage.textContent =
        resultsMessage.dataset.resultsPrefix + ": " + visibleCount;
    }
  }

  if (searchInput && menuCards.length) {
    searchInput.addEventListener("input", filterMenu);
    filterMenu();
  }

  document.querySelectorAll("[data-menu-image]").forEach(function (image) {
    image.addEventListener("error", function () {
      image.parentElement.classList.add("image-unavailable");
    }, { once: true });
  });

  document.querySelectorAll("[data-quantity-change]").forEach(function (button) {
    button.addEventListener("click", function () {
      var input = button.closest(".quantity-control").querySelector("input");
      var quantity = Number.parseInt(input.value, 10) || 1;
      var change = Number.parseInt(button.dataset.quantityChange, 10);
      input.value = Math.max(1, quantity + change);
    });
  });

  document.querySelectorAll(".add-to-cart[type='submit']").forEach(function (button) {
    button.form.addEventListener("submit", function () {
      button.disabled = true;
      button.textContent = button.dataset.loadingLabel;
    });
  });
});
