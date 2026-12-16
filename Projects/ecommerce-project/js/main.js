import { getCategories, getProducts } from "./api.js";
import { addToCart } from "./cart.js";
import { formatINR } from "./currency.js";
import "./common.js";

const categoryContainer = document.querySelector("#home-categories");
const featuredContainer = document.querySelector("#featured-products");

const makeProductCard = (product) => {
  const col = document.createElement("div");
  col.className = "col-12 col-sm-6 col-lg-3";
  col.innerHTML = `
    <article class="product-card">
      <a class="product-image-wrap" href="./pages/product-details.html?id=${encodeURIComponent(product.id)}">
        <img class="product-image" alt="" loading="lazy">
      </a>
      <div class="product-info">
        <div class="product-category"></div><h3 class="product-title"></h3>
        <div class="d-flex align-items-center justify-content-between">
          <span class="product-price"></span><span class="product-rating" aria-label="Rating"></span>
        </div>
        <div class="product-actions">
          <a class="btn btn-outline-success btn-sm" href="./pages/product-details.html?id=${encodeURIComponent(product.id)}">Details</a>
          <button class="btn btn-primary btn-sm" type="button">Add to cart</button>
        </div>
      </div>
    </article>`;
  const image = col.querySelector("img");
  image.src = product.image;
  image.alt = product.title;
  col.querySelector(".product-image-wrap").setAttribute("aria-label", `View ${product.title}`);
  col.querySelector(".product-category").textContent = product.category;
  col.querySelector(".product-title").textContent = product.title;
  col.querySelector(".product-price").textContent = formatINR(product.price);
  col.querySelector(".product-rating").textContent = `★ ${Number(product.rating?.rate || 0).toFixed(1)}`;
  col.querySelector("button").addEventListener("click", () => {
    addToCart(product);
    col.querySelector("button").textContent = "Added!";
    window.setTimeout(() => { col.querySelector("button").textContent = "Add to cart"; }, 1100);
  });
  return col;
};

const showError = (element, message) => {
  element.innerHTML = "";
  const error = document.createElement("p");
  error.className = "empty-state";
  error.textContent = message;
  element.append(error);
};

const loadHome = async () => {
  try {
    const [categories, products] = await Promise.all([getCategories(), getProducts()]);
    categoryContainer.innerHTML = "";
    categories.forEach((category, index) => {
      const link = document.createElement("a");
      link.className = "category-tile";
      link.href = `./pages/products.html?category=${encodeURIComponent(category)}`;
      const icon = document.createElement("span");
      icon.className = "category-icon";
      icon.setAttribute("aria-hidden", "true");
      icon.textContent = ["◈", "⌚", "✧", "◉"][index % 4];
      const label = document.createElement("span");
      label.textContent = category.replace(/\b\w/g, (letter) => letter.toUpperCase());
      link.append(icon, label);
      categoryContainer.append(link);
    });

    const popular = [...products].sort((a, b) => Number(b.rating?.rate || 0) - Number(a.rating?.rate || 0)).slice(0, 4);
    featuredContainer.innerHTML = "";
    popular.forEach((product) => featuredContainer.append(makeProductCard(product)));
  } catch (error) {
    showError(categoryContainer, `We couldn't load categories. ${error.message}`);
    showError(featuredContainer, `We couldn't load products. ${error.message}`);
  }
};

loadHome();
