const getRating = (product) => Number(product.rating?.rate || 0);

export const filterAndSortProducts = (products, query, category, sortOrder) => {
  const normalizedQuery = query.trim().toLowerCase();
  const matchingProducts = products.filter((product) => {
    const searchableText = `${product.title} ${product.description} ${product.category}`.toLowerCase();
    const matchesQuery = searchableText.includes(normalizedQuery);
    const matchesCategory = !category || product.category === category;

    return matchesQuery && matchesCategory;
  });

  if (sortOrder === "price-ascending") {
    return matchingProducts.sort((first, second) => Number(first.price) - Number(second.price));
  }

  if (sortOrder === "price-descending") {
    return matchingProducts.sort((first, second) => Number(second.price) - Number(first.price));
  }

  if (sortOrder === "rating") {
    return matchingProducts.sort((first, second) => getRating(second) - getRating(first));
  }

  return matchingProducts;
};
