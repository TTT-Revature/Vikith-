const API_BASE = "https://fakestoreapi.com";

async function request(path, options = {}) {
  let response;
  try {
    response = await fetch(`${API_BASE}${path}`, {
      headers: { "Content-Type": "application/json", ...options.headers },
      ...options
    });
  } catch (error) {
    throw new Error("Unable to reach the store API. Check your connection and try again.");
  }

  if (!response.ok) {
    throw new Error(`The store API returned an error (${response.status}). Please try again.`);
  }
  return response.json();
}

export const getProducts = () => request("/products");
export const getProduct = (id) => request(`/products/${encodeURIComponent(id)}`);
export const getCategories = () => request("/products/categories");
export const getProductsByCategory = (category) => request(`/products/category/${encodeURIComponent(category)}`);
export const login = (credentials) => request("/auth/login", {
  method: "POST",
  body: JSON.stringify(credentials)
});
