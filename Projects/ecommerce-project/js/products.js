import { getCategories, getProducts } from "./api.js";
import { addToCart } from "./cart.js";
import { formatINR } from "./currency.js";
import "./common.js";

const grid = document.querySelector("#products-grid");
const status = document.querySelector("#products-status");
const count = document.querySelector("#result-count");
const searchInput = document.querySelector("#product-search");
const categorySelect = document.querySelector("#category-filter");
const sortSelect = document.querySelector("#sort-filter");
const params = new URLSearchParams(window.location.search);
let allProducts = [];

const createCard = (product) => {
  const col = document.createElement("div");
  col.className = "col-12 col-sm-6 col-lg-4 col-xl-3";
  col.innerHTML = `
    <article class="product-card">
      <a class="product-image-wrap" aria-label="View product details"><img class="product-image" loading="lazy"></a>
      <div class="product-info">
        <div class="product-category"></div><h2 class="product-title"></h2>
        <div class="d-flex align-items-center justify-content-between"><span class="product-price"></span><span class="product-rating"></span></div>
        <div class="product-actions"><a class="btn btn-outline-success btn-sm">Details</a><button class="btn btn-primary btn-sm" type="button">Add to cart</button></div>
      </div>
    </article>`;
  const detailsUrl = `./product-details.html?id=${encodeURIComponent(product.id)}`;
  const image = col.querySelector("img");
  image.src = product.image;
  image.alt = product.title;
  col.querySelector(".product-image-wrap").href = detailsUrl;
  col.querySelector(".product-category").textContent = product.category;
  col.querySelector(".product-title").textContent = product.title;
  col.querySelector(".product-price").textContent = formatINR(product.price);
  col.querySelector(".product-rating").textContent = `★ ${Number(product.rating?.rate || 0).toFixed(1)}`;
  col.querySelector(".product-rating").setAttribute("aria-label", `Rated ${Number(product.rating?.rate || 0).toFixed(1)} out of 5`);
  col.querySelector(".product-actions a").href = detailsUrl;
  col.querySelector("button").addEventListener("click", (event) => {
    addToCart(product);
    event.currentTarget.textContent = "Added!";
    window.setTimeout(() => { event.currentTarget.textContent = "Add to cart"; }, 1000);
  });
  return col;
};

const renderProducts = () => {
  const query = searchInput.value.trim().toLowerCase();
  const category = categorySelect.value;
  let matches = allProducts.filter((product) => {
    const matchesText = `${product.title} ${product.description} ${product.category}`.toLowerCase().includes(query);
    return matchesText && (!category || product.category === category);
  });

  if (sortSelect.value === "price-ascending") matches.sort((a, b) => Number(a.price) - Number(b.price));
  if (sortSelect.value === "price-descending") matches.sort((a, b) => Number(b.price) - Number(a.price));
  if (sortSelect.value === "rating") matches.sort((a, b) => Number(b.rating?.rate || 0) - Number(a.rating?.rate || 0));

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
  matches.forEach((product) => grid.append(createCard(product)));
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
