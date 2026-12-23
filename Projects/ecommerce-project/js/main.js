import { getCategories, getProducts } from "./api.js";
import { createProductCard } from "./components/product-card.js";
import "./common.js";

const categoryContainer = document.querySelector("#home-categories");
const featuredContainer = document.querySelector("#featured-products");

const showError = (element, message) => {
  element.innerHTML = "";
  const error = document.createElement("p");
  error.className = "empty-state";
  error.textContent = message;
  element.append(error);
};

const loadHome = async () => {
  try {
    const [categories, products] = await Promise.all([getCategories(), getProducts()]);
    categoryContainer.innerHTML = "";
    categories.forEach((category, index) => {
      const link = document.createElement("a");
      link.className = "category-tile";
      link.href = `./pages/products.html?category=${encodeURIComponent(category)}`;
      const icon = document.createElement("span");
      icon.className = "category-icon";
      icon.setAttribute("aria-hidden", "true");
      icon.textContent = ["◈", "⌚", "✧", "◉"][index % 4];
      const label = document.createElement("span");
      label.textContent = category.replace(/\b\w/g, (letter) => letter.toUpperCase());
      link.append(icon, label);
      categoryContainer.append(link);
    });

    const popular = [...products].sort((a, b) => Number(b.rating?.rate || 0) - Number(a.rating?.rate || 0)).slice(0, 4);
    featuredContainer.innerHTML = "";
    popular.forEach((product) => {
      const card = createProductCard(product, {
        columnClass: "col-12 col-sm-6 col-lg-3",
        detailsUrl: `./pages/product-details.html?id=${encodeURIComponent(product.id)}`,
        headingTag: "h3",
        ratingLabel: "Rating",
        addedLabel: "Added!",
        resetDelay: 1100
      });
      featuredContainer.append(card);
    });
  } catch (error) {
    showError(categoryContainer, `We couldn't load categories. ${error.message}`);
    showError(featuredContainer, `We couldn't load products. ${error.message}`);
  }
};

loadHome();
