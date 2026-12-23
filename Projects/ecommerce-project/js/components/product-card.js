import { addToCart } from "../cart.js";
import { formatINR } from "../currency.js";

export const createProductCard = (product, options) => {
  const { columnClass, detailsUrl, headingTag, addedLabel, resetDelay } = options;
  const column = document.createElement("div");
  column.className = columnClass;
  column.innerHTML = `
    <article class="product-card">
      <a class="product-image-wrap" aria-label="View product details">
        <img class="product-image" loading="lazy" alt="">
      </a>
      <div class="product-info">
        <div class="product-category"></div>
        <${headingTag} class="product-title"></${headingTag}>
        <div class="d-flex align-items-center justify-content-between">
          <span class="product-price"></span>
          <span class="product-rating"></span>
        </div>
        <div class="product-actions">
          <a class="btn btn-outline-success btn-sm">Details</a>
          <button class="btn btn-primary btn-sm" type="button">Add to cart</button>
        </div>
      </div>
    </article>`;

  const image = column.querySelector("img");
  const imageLink = column.querySelector(".product-image-wrap");
  const rating = Number(product.rating?.rate || 0).toFixed(1);
  const addButton = column.querySelector("button");

  image.src = product.image;
  image.alt = product.title;
  imageLink.href = detailsUrl;
  imageLink.setAttribute("aria-label", `View ${product.title}`);
  column.querySelector(".product-category").textContent = product.category;
  column.querySelector(".product-title").textContent = product.title;
  column.querySelector(".product-price").textContent = formatINR(product.price);
  column.querySelector(".product-rating").textContent = `★ ${rating}`;
  column.querySelector(".product-rating").setAttribute("aria-label", options.ratingLabel || `Rated ${rating} out of 5`);
  column.querySelector(".product-actions a").href = detailsUrl;

  addButton.addEventListener("click", () => {
    addToCart(product);
    addButton.textContent = addedLabel;
    window.setTimeout(() => {
      addButton.textContent = "Add to cart";
    }, resetDelay);
  });

  return column;
};
