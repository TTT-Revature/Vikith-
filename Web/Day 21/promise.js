Promise.resolve()

    .then(() => {
        console.log("Step 1");
        throw new Error("Something went wrong");
    })

    .then(() => {
        console.log("Step 2");
    })

    .catch(error => {
        console.log(error.message);
    });