import { getToken } from "./services/auth-storage.js";

const API_BASE = "https://fakestoreapi.com";

export async function request(path, options = {}) {
  const { requiresAuth = false, headers: customHeaders = {}, ...fetchOptions } = options;
  const headers = {
    "Content-Type": "application/json",
    ...customHeaders
  };

  if (requiresAuth) {
    const token = getToken();
    if (!token) throw new Error("Please sign in to continue.");
    headers.Authorization = `Bearer ${token}`;
  }

  let response;
  try {
    response = await fetch(`${API_BASE}${path}`, {
      ...fetchOptions,
      headers
    });
  } catch {
    throw new Error("Unable to reach the store API. Check your connection and try again.");
  }

  if (!response.ok) {
    const error = new Error("The store API request failed.");
    error.status = response.status;
    throw error;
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
