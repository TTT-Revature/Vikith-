const CART_KEY = "shoplyCart";
const CART_UPDATED_EVENT = "shoply:cart-updated";

const readCart = () => {
  try {
    const stored = JSON.parse(localStorage.getItem(CART_KEY) || "[]");
    if (!Array.isArray(stored)) return [];
    return stored.filter((item) => item && Number.isInteger(Number(item.id)) && Number.isInteger(item.quantity) && item.quantity > 0);
  } catch {
    return [];
  }
};

const saveCart = (cart) => {
  localStorage.setItem(CART_KEY, JSON.stringify(cart));
  window.dispatchEvent(new CustomEvent(CART_UPDATED_EVENT, { detail: { count: getCartCount() } }));
};

export const getCart = () => readCart();
export const getCartCount = () => readCart().reduce((total, item) => total + item.quantity, 0);
export const getCartTotal = () => readCart().reduce((total, item) => total + Number(item.price) * item.quantity, 0);

export const addToCart = (product) => {
  const cart = readCart();
  const existing = cart.find((item) => Number(item.id) === Number(product.id));
  if (existing) existing.quantity += 1;
  else cart.push({
    id: Number(product.id),
    title: product.title,
    price: Number(product.price),
    image: product.image,
    category: product.category,
    quantity: 1
  });
  saveCart(cart);
};

export const updateQuantity = (id, quantity) => {
  const cart = readCart();
  const item = cart.find((entry) => Number(entry.id) === Number(id));
  if (!item) return;
  if (quantity < 1) {
    saveCart(cart.filter((entry) => Number(entry.id) !== Number(id)));
    return;
  }
  item.quantity = quantity;
  saveCart(cart);
};

export const removeFromCart = (id) => saveCart(readCart().filter((item) => Number(item.id) !== Number(id)));
export const clearCart = () => saveCart([]);
export const CART_UPDATED = CART_UPDATED_EVENT;
