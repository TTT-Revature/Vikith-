import { clearCart, getCart, getCartTotal } from "./cart.js";
import { formatINR } from "./currency.js";
import { getSession } from "./services/auth-storage.js";
import "./common.js";

const container = document.querySelector("#checkout-content");
const PENDING_BILLING_KEY = "shoplyPendingBilling";
let billingDetails = null;

const showEmptyCart = () => {
  container.innerHTML = `
    <div class="empty-state">
      <h2 class="h4">Your cart is empty.</h2>
      <p class="mb-3">Add something to your cart before checking out.</p>
      <a class="btn btn-primary" href="./products.html">Explore products</a>
    </div>`;
};

const createOrderSummary = () => {
  const summary = document.createElement("aside");
  summary.className = "cart-summary";
  summary.innerHTML = `
    <h2>Order summary</h2>
    <div class="checkout-items"></div>
    <div class="summary-row"><span>Delivery</span><span>Free</span></div>
    <div class="summary-row summary-total"><span>Total</span><span class="checkout-total"></span></div>
    <p class="checkout-note">Demo checkout only. No payment will be collected.</p>`;

  const itemList = summary.querySelector(".checkout-items");
  getCart().forEach((item) => {
    const row = document.createElement("div");
    row.className = "summary-row checkout-item-row";

    const itemName = document.createElement("span");
    itemName.textContent = `${item.title} × ${item.quantity}`;

    const itemTotal = document.createElement("span");
    itemTotal.textContent = formatINR(item.price * item.quantity);

    row.append(itemName, itemTotal);
    itemList.append(row);
  });

  summary.querySelector(".checkout-total").textContent = formatINR(getCartTotal());
  return summary;
};

const renderReview = (details) => {
  const review = document.createElement("section");
  review.className = "checkout-panel";
  review.innerHTML = `
    <p class="eyebrow">Final check</p>
    <h2 class="h4 mb-3">Review billing and delivery details</h2>
    <div class="checkout-review-details">
      <p class="mb-1"><strong>Name:</strong> <span data-review="name"></span></p>
      <p class="mb-1"><strong>Phone:</strong> <span data-review="phone"></span></p>
      <p class="mb-1"><strong>Address:</strong> <span data-review="address"></span></p>
      <p class="mb-1"><strong>City and postal code:</strong> <span data-review="cityPostal"></span></p>
      <p class="mb-0"><strong>Delivery instructions:</strong> <span data-review="instructions"></span></p>
    </div>
    <div class="checkout-buttons mt-4">
      <button class="btn btn-outline-success" data-action="edit" type="button">Back to details</button>
      <button class="btn btn-primary" data-action="place-order" type="button">Place order</button>
    </div>`;

  review.querySelector('[data-review="name"]').textContent = details.name;
  review.querySelector('[data-review="phone"]').textContent = details.phone;
  review.querySelector('[data-review="address"]').textContent = details.address;
  review.querySelector('[data-review="cityPostal"]').textContent = `${details.city}, ${details.postalCode}`;
  review.querySelector('[data-review="instructions"]').textContent = details.instructions || "None";

  review.querySelector('[data-action="edit"]').addEventListener("click", renderBillingForm);
  review.querySelector('[data-action="place-order"]').addEventListener("click", () => {
    if (!getSession()) {
      sessionStorage.setItem(PENDING_BILLING_KEY, JSON.stringify(details));
      window.location.href = "./login.html?next=checkout-review";
      return;
    }

    const orderNumber = `SH-${Date.now().toString().slice(-8)}`;
    const orderTotal = formatINR(getCartTotal());
    clearCart();
    renderConfirmation(orderNumber, orderTotal);
  });

  return review;
};

const renderConfirmation = (orderNumber, orderTotal) => {
  container.classList.remove("cart-layout", "checkout-layout");
  container.innerHTML = `
    <section class="checkout-panel text-center">
      <p class="eyebrow">Order confirmed</p>
      <h2 class="h3">Thank you for your order.</h2>
      <p class="muted-copy">Your demo order has been placed. No payment was collected.</p>
      <p><strong>Order number:</strong> <span data-order-number></span></p>
      <p><strong>Order total:</strong> <span data-order-total></span></p>
      <a class="btn btn-primary mt-2" href="../pages/products.html">Continue shopping</a>
    </section>`;
  container.querySelector("[data-order-number]").textContent = orderNumber;
  container.querySelector("[data-order-total]").textContent = orderTotal;
};

const showReview = (details) => {
  container.classList.add("cart-layout", "checkout-layout");
  container.innerHTML = "";
  container.append(renderReview(details), createOrderSummary());
};

const renderBillingForm = () => {
  container.classList.remove("cart-layout", "checkout-layout");
  container.innerHTML = `
    <div class="cart-layout checkout-layout">
      <section class="checkout-panel">
        <p class="eyebrow">Delivery details</p>
        <h2 class="h4 mb-4">Where should we send your order?</h2>
        <form id="billing-form">
          <div class="checkout-form-grid">
            <label class="checkout-field checkout-field-wide" for="billing-name">
              Full name
              <input class="form-control" id="billing-name" name="name" autocomplete="name" required minlength="2">
            </label>
            <label class="checkout-field" for="billing-phone">
              Phone number
              <input class="form-control" id="billing-phone" name="phone" type="tel" autocomplete="tel" required minlength="7">
            </label>
            <label class="checkout-field checkout-field-wide" for="billing-address">
              Street address
              <input class="form-control" id="billing-address" name="address" autocomplete="street-address" required>
            </label>
            <label class="checkout-field" for="billing-city">
              City
              <input class="form-control" id="billing-city" name="city" autocomplete="address-level2" required>
            </label>
            <label class="checkout-field" for="billing-postal-code">
              Postal code
              <input class="form-control" id="billing-postal-code" name="postalCode" autocomplete="postal-code" required>
            </label>
            <label class="checkout-field checkout-field-wide" for="delivery-instructions">
              Delivery instructions <span class="muted-copy">(optional)</span>
              <textarea class="form-control" id="delivery-instructions" name="instructions" rows="3"></textarea>
            </label>
          </div>
          <button class="btn btn-primary mt-4" type="submit">Review order</button>
        </form>
      </section>
      <div data-order-summary></div>
    </div>`;

  if (billingDetails) {
    Object.entries(billingDetails).forEach(([fieldName, value]) => {
      const field = container.querySelector(`[name="${fieldName}"]`);
      if (field) field.value = value;
    });
  }

  container.querySelector("[data-order-summary]").append(createOrderSummary());
  container.querySelector("#billing-form").addEventListener("submit", (event) => {
    event.preventDefault();
    const form = event.currentTarget;
    if (!form.reportValidity()) return;

    const formData = new FormData(form);
    const details = {
      name: String(formData.get("name")).trim(),
      phone: String(formData.get("phone")).trim(),
      address: String(formData.get("address")).trim(),
      city: String(formData.get("city")).trim(),
      postalCode: String(formData.get("postalCode")).trim(),
      instructions: String(formData.get("instructions")).trim()
    };

    billingDetails = details;
    if (!getSession()) {
      sessionStorage.setItem(PENDING_BILLING_KEY, JSON.stringify(details));
      window.location.href = "./login.html?next=checkout-review";
      return;
    }

    showReview(details);
  });
};

if (!getCart().length) {
  showEmptyCart();
} else {
  const isReviewingOrder = new URLSearchParams(window.location.search).get("review") === "1";
  if (isReviewingOrder && getSession()) {
    try {
      billingDetails = JSON.parse(sessionStorage.getItem(PENDING_BILLING_KEY) || "null");
    } catch {
      billingDetails = null;
    }
    sessionStorage.removeItem(PENDING_BILLING_KEY);
  }

  if (billingDetails) showReview(billingDetails);
  else renderBillingForm();
}
