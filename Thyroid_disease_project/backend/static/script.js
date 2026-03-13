// Wait until the DOM is fully loaded
document.addEventListener("DOMContentLoaded", function () {
    const form = document.getElementById("predictForm");
    const resultDiv = document.getElementById("result");

    form.addEventListener("submit", async function (e) {
        e.preventDefault();

        // Collect form data
        const formData = {
            age: document.getElementById("age").value,
            sex: document.getElementById("sex").value,
            TSH: document.getElementById("TSH").value,
            T3: document.getElementById("T3").value,
            TT4: document.getElementById("TT4").value,
            FTI: document.getElementById("FTI").value
        };

        try {
            // Send POST request to Flask backend
            const response = await fetch("/predict", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(formData)
            });

            // Parse response
            const result = await response.json();

            // Show prediction result
            if (result.prediction === 1) {
                resultDiv.innerText = "Thyroid Disease Detected";
                resultDiv.style.color = "red";
            } else {
                resultDiv.innerText = "No Thyroid Disease";
                resultDiv.style.color = "green";
            }
        } catch (error) {
            console.error("Error:", error);
            resultDiv.innerText = "Error connecting to server!";
            resultDiv.style.color = "orange";
        }
    });
});
