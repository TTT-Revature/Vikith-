import { readStoredCart, writeStoredCart } from "./services/cart-storage.js";

export const CART_UPDATED = "shoply:cart-updated";

const saveCart = (cart) => {
  writeStoredCart(cart);
  window.dispatchEvent(new CustomEvent(CART_UPDATED, { detail: { count: getCartCount() } }));
};

export const getCart = () => readStoredCart();

export const getCartCount = () => readStoredCart()
  .reduce((total, item) => total + item.quantity, 0);

export const getCartTotal = () => readStoredCart()
  .reduce((total, item) => total + Number(item.price) * item.quantity, 0);

export const addToCart = (product) => {
  const cart = readStoredCart();
  const existingItem = cart.find((item) => Number(item.id) === Number(product.id));

  if (existingItem) {
    existingItem.quantity += 1;
  } else {
    cart.push({
      id: Number(product.id),
      title: product.title,
      price: Number(product.price),
      image: product.image,
      category: product.category,
      quantity: 1
    });
  }

  saveCart(cart);
};

export const updateQuantity = (id, quantity) => {
  const cart = readStoredCart();
  const item = cart.find((cartItem) => Number(cartItem.id) === Number(id));
  if (!item) return;

  if (quantity < 1) {
    removeFromCart(id);
    return;
  }

  item.quantity = quantity;
  saveCart(cart);
};

export const removeFromCart = (id) => {
  const remainingItems = readStoredCart()
    .filter((item) => Number(item.id) !== Number(id));
  saveCart(remainingItems);
};

export const clearCart = () => saveCart([]);
