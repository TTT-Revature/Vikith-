const productPromise = fetch("https://dummyjson.com/products/1");

productPromise
    .then(response => {
        if (!response.ok) {
            throw new Error("Failed to fetch products");
        }

        return response.json();
    })
    .then(product => {
        console.log("Product:", product.title);
    })
    .catch(error => {
        console.log("Error:", error.message);
    });