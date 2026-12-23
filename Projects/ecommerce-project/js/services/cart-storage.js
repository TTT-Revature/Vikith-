const CART_KEY = "shoplyCart";

export const readStoredCart = () => {
  try {
    const storedCart = JSON.parse(localStorage.getItem(CART_KEY) || "[]");
    if (!Array.isArray(storedCart)) return [];

    return storedCart.filter((item) => {
      const hasValidId = item && Number.isInteger(Number(item.id));
      const hasValidQuantity = Number.isInteger(item?.quantity) && item.quantity > 0;

      return hasValidId && hasValidQuantity;
    });
  } catch {
    return [];
  }
};

export const writeStoredCart = (cart) => {
  localStorage.setItem(CART_KEY, JSON.stringify(cart));
};
