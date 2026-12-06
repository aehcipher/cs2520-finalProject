
const form = document.getElementById("prediction-form");

// Run when the user submits the form
form.addEventListener("submit", async (event) => {
    event.preventDefault();

    // Collect user information
    const userInfo = {
        age: Number(document.getElementById("age").value),
        bmi: Number(document.getElementById("bmi").value),
        children: Number(document.getElementById("children").value),
        smoker: document.getElementById("smoker").value === "true",
        sex: document.getElementById("sex").value,
        region: document.getElementById("region").value
    };

    const prediction = document.getElementById("prediction");
    const comparisons = document.getElementById("comparisons");

    prediction.textContent = "Calculating...";
    comparisons.replaceChildren();

    try {
        // Send information to FastAPI
        const response = await fetch("/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(userInfo)
        });

        if (!response.ok) {
            throw new Error("Prediction failed");
        }

        // Receive the model predictions
        const data = await response.json();

        // Display the original prediction
        prediction.textContent = formatMoney(data.prediction);

        // Display what-if comparisons
        const labels = {
            smoking_status: "Changing smoking status",
            lower_bmi: "BMI decreases by 5",
            older_age: "Age increases by 10 years"
        };

        for (const [name, result] of Object.entries(data.comparisons)) {
            const item = document.createElement("li");

            const sign = result.difference > 0 ? "+" : "";

            item.textContent =
                `${labels[name] || name}: ` +
                `${formatMoney(result.cost)} ` +
                `(${sign}${formatMoney(result.difference)})`;

            comparisons.appendChild(item);
        }

    } catch (error) {
        prediction.textContent = error.message;
    }
});

// Format numbers as dollar amounts
function formatMoney(amount) {
    return amount.toLocaleString("en-US", {
        style: "currency",
        currency: "USD"
    });
}
