import { getProduct } from "./api.js";
import { addToCart } from "./cart.js";
import { formatINR } from "./currency.js";
import "./common.js";

const container = document.querySelector("#product-detail");
const productId = new URLSearchParams(window.location.search).get("id");

const showMessage = (message) => {
  container.innerHTML = "";
  const state = document.createElement("div");
  state.className = "empty-state";
  state.textContent = message;
  container.append(state);
};

const loadProduct = async () => {
  if (!productId || !/^\d+$/.test(productId)) {
    showMessage("This product link is missing a valid product ID.");
    return;
  }
  try {
    const product = await getProduct(productId);
    if (!product || !product.id) {
      showMessage("We couldn't find that product.");
      return;
    }
    container.innerHTML = `
      <div class="detail-image"><img alt=""></div>
      <section class="detail-copy">
        <p class="eyebrow detail-category"></p><h1></h1>
        <p class="product-rating"></p><p class="detail-description"></p>
        <p class="detail-price"></p><button class="btn btn-primary btn-lg" type="button">Add to cart</button>
        <p class="small text-secondary mt-3 mb-0">Free delivery on every order.</p>
      </section>`;
    const image = container.querySelector("img");
    image.src = product.image;
    image.alt = product.title;
    container.querySelector(".detail-category").textContent = product.category;
    container.querySelector("h1").textContent = product.title;
    container.querySelector(".product-rating").textContent = `★ ${Number(product.rating?.rate || 0).toFixed(1)} · ${Number(product.rating?.count || 0)} reviews`;
    container.querySelector(".detail-description").textContent = product.description;
    container.querySelector(".detail-price").textContent = formatINR(product.price);
    container.querySelector("button").addEventListener("click", (event) => {
      addToCart(product);
      event.currentTarget.textContent = "Added to cart";
      window.setTimeout(() => { event.currentTarget.textContent = "Add to cart"; }, 1200);
    });
  } catch (error) {
    showMessage(`We couldn't load this product. ${error.message}`);
  }
};

loadProduct();
