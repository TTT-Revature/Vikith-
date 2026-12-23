import { getCartCount, CART_UPDATED } from "./cart.js";
import { clearSession, getSession } from "./services/auth-storage.js";

const root = document.body.dataset.root || ".";
const header = document.querySelector("#site-header");
const footer = document.querySelector("#site-footer");

if (header) {
  header.innerHTML = `
    <header class="site-nav">
      <div class="container nav-inner">
        <a class="brand-mark" href="${root}/index.html" aria-label="Shoply home"><span class="brand-symbol">S</span>shoply</a>
        <nav class="main-nav-links" aria-label="Main navigation">
          <a href="${root}/index.html">Home</a><a href="${root}/pages/products.html">Shop</a>
        </nav>
        <form class="nav-search" role="search" action="${root}/pages/products.html">
          <input class="form-control" type="search" name="search" placeholder="Search products…" aria-label="Search products">
        </form>
        <div class="nav-actions">
          <a class="account-link" data-auth-link data-signed-out-label="Sign in" href="${root}/pages/login.html">Sign in</a>
          <a class="cart-link" href="${root}/pages/cart.html" aria-label="Shopping cart">
            <span class="cart-icon" aria-hidden="true">♧</span><span>Cart</span><span class="cart-count" data-cart-count>${getCartCount()}</span>
          </a>
        </div>
        <button class="nav-toggle" type="button" aria-expanded="false" aria-label="Open navigation menu">☰</button>
        <nav class="nav-mobile-panel" aria-label="Mobile navigation">
          <a href="${root}/index.html">Home</a><a href="${root}/pages/products.html">Shop all products</a>
          <a data-auth-link data-signed-out-label="Sign in or create account" href="${root}/pages/login.html">Sign in or create account</a>
        </nav>
      </div>
    </header>`;

  const toggle = header.querySelector(".nav-toggle");
  const mobilePanel = header.querySelector(".nav-mobile-panel");
  toggle.addEventListener("click", () => {
    const isOpen = mobilePanel.classList.toggle("is-open");
    toggle.setAttribute("aria-expanded", String(isOpen));
    toggle.setAttribute("aria-label", isOpen ? "Close navigation menu" : "Open navigation menu");
  });
}

const updateAuthLinks = () => {
  const session = getSession();
  document.querySelectorAll("[data-auth-link]").forEach((link) => {
    link.textContent = session ? "Sign out" : link.dataset.signedOutLabel;
    link.href = session ? "#" : `${root}/pages/login.html`;
  });
};

document.querySelectorAll("[data-auth-link]").forEach((link) => {
  link.addEventListener("click", (event) => {
    if (!getSession()) return;

    event.preventDefault();
    clearSession();
    updateAuthLinks();
    window.location.href = `${root}/pages/login.html`;
  });
});
updateAuthLinks();

if (footer) {
  footer.innerHTML = `
    <footer class="site-footer"><div class="container footer-inner">
      <a class="footer-brand" href="${root}/index.html">shoply</a>
      <p>Good finds. Good days. &copy; ${new Date().getFullYear()} Shoply</p>
      <p>Product data by Fake Store API </p>
    </div></footer>`;
}

const updateCount = () => {
  document.querySelectorAll("[data-cart-count]").forEach((badge) => { badge.textContent = getCartCount(); });
};
window.addEventListener(CART_UPDATED, updateCount);
window.addEventListener("storage", updateCount);
window.addEventListener("storage", updateAuthLinks);
