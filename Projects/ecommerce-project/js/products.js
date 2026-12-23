import { getCategories, getProducts } from "./api.js";
import { createProductCard } from "./components/product-card.js";
import { filterAndSortProducts } from "./product-filter.js";
import "./common.js";

const grid = document.querySelector("#products-grid");
const status = document.querySelector("#products-status");
const count = document.querySelector("#result-count");
const searchInput = document.querySelector("#product-search");
const categorySelect = document.querySelector("#category-filter");
const sortSelect = document.querySelector("#sort-filter");
const params = new URLSearchParams(window.location.search);
let allProducts = [];

const renderProducts = () => {
  const matches = filterAndSortProducts(
    allProducts,
    searchInput.value,
    categorySelect.value,
    sortSelect.value
  );

  grid.innerHTML = "";
  count.textContent = `${matches.length} ${matches.length === 1 ? "product" : "products"}`;
  if (!matches.length) {
    status.textContent = "";
    const empty = document.createElement("div");
    empty.className = "col-12 empty-state";
    empty.textContent = "No products match those filters. Try another search or category.";
    grid.append(empty);
    return;
  }
  status.textContent = "";
  matches.forEach((product) => {
    const card = createProductCard(product, {
      columnClass: "col-12 col-sm-6 col-lg-4 col-xl-3",
      detailsUrl: `./product-details.html?id=${encodeURIComponent(product.id)}`,
      headingTag: "h2",
      addedLabel: "Added!",
      resetDelay: 1000
    });
    grid.append(card);
  });
};

const loadProducts = async () => {
  status.textContent = "Loading products…";
  try {
    const [categories, products] = await Promise.all([getCategories(), getProducts()]);
    allProducts = products;
    categories.forEach((category) => {
      const option = document.createElement("option");
      option.value = category;
      option.textContent = category.replace(/\b\w/g, (letter) => letter.toUpperCase());
      categorySelect.append(option);
    });
    const initialCategory = params.get("category") || "";
    if (categories.includes(initialCategory)) categorySelect.value = initialCategory;
    searchInput.value = params.get("search") || "";
    renderProducts();
  } catch (error) {
    status.textContent = `We couldn't load the products. ${error.message}`;
    status.classList.add("text-danger");
  }
};

searchInput.addEventListener("input", renderProducts);
categorySelect.addEventListener("change", renderProducts);
sortSelect.addEventListener("change", renderProducts);
loadProducts();
