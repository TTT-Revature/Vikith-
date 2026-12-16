import { getCart, updateQuantity, removeFromCart } from "./cart.js";
import { formatINR } from "./currency.js";
import "./common.js";

const container = document.querySelector("#cart-content");

const renderCart = () => {
  const items = getCart();
  container.innerHTML = "";
  if (!items.length) {
    container.innerHTML = `<div class="empty-state"><h2 class="h4">Your cart is waiting for something good.</h2><p class="mb-3">Browse the collection and add your favorites.</p><a class="btn btn-primary" href="./products.html">Explore products</a></div>`;
    return;
  }

  const layout = document.createElement("div");
  layout.className = "cart-layout";
  const list = document.createElement("section");
  list.className = "cart-list";
  list.setAttribute("aria-label", "Cart items");
  items.forEach((item) => {
    const row = document.createElement("article");
    row.className = "cart-item";
    row.innerHTML = `
      <div class="cart-item-image"><img loading="lazy" alt=""></div>
      <div><h2></h2><span class="cart-item-price"></span><div class="quantity-control" aria-label="Quantity controls">
        <button type="button" aria-label="Decrease quantity">−</button><span></span><button type="button" aria-label="Increase quantity">+</button>
      </div></div>
      <div class="cart-item-side"><span class="cart-item-total"></span><button class="remove-item" type="button">Remove</button></div>`;
    const image = row.querySelector("img");
    image.src = item.image;
    image.alt = item.title;
    row.querySelector("h2").textContent = item.title;
    row.querySelector(".cart-item-price").textContent = `${formatINR(item.price)} each`;
    row.querySelector(".quantity-control span").textContent = item.quantity;
    row.querySelector(".cart-item-total").textContent = formatINR(item.price * item.quantity);
    row.querySelectorAll(".quantity-control button")[0].addEventListener("click", () => updateQuantity(item.id, item.quantity - 1));
    row.querySelectorAll(".quantity-control button")[1].addEventListener("click", () => updateQuantity(item.id, item.quantity + 1));
    row.querySelector(".remove-item").addEventListener("click", () => removeFromCart(item.id));
    list.append(row);
  });

  const total = items.reduce((sum, item) => sum + Number(item.price) * item.quantity, 0);
  const summary = document.createElement("aside");
  summary.className = "cart-summary";
  summary.innerHTML = `
    <h2>Order summary</h2>
    <div class="summary-row"><span>Subtotal</span><span class="subtotal"></span></div>
    <div class="summary-row"><span>Delivery</span><span>Free</span></div>
    <div class="summary-row summary-total"><span>Total</span><span class="total"></span></div>
    <button class="btn btn-primary w-100 mt-2" type="button">Continue to checkout</button>
    <p class="checkout-note">Checkout is a UI demo only; no payment will be collected.</p>`;
  summary.querySelector(".subtotal").textContent = formatINR(total);
  summary.querySelector(".total").textContent = formatINR(total);
  summary.querySelector("button").addEventListener("click", () => window.alert("Thanks for shopping with Shoply! Checkout is not connected in this demo."));
  layout.append(list, summary);
  container.append(layout);
};

window.addEventListener("shoply:cart-updated", renderCart);
renderCart();
