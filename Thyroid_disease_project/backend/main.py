from flask import Flask, request, jsonify, render_template
import joblib
import numpy as np

# Initialize Flask app
app = Flask(__name__)

# Load trained model and scaler
model = joblib.load("thyroid_model.pkl")
scaler = joblib.load("scaler.pkl")

@app.route("/")
def home():
    # Render frontend (index.html)
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        # Get JSON data from frontend
        data = request.get_json()

        # Extract features (same order as training)
        features = [
            float(data["age"]),
            float(data["sex"]),
            float(data["TSH"]),
            float(data["T3"]),
            float(data["TT4"]),
            float(data["FTI"])
        ]

        # Scale features
        features_scaled = scaler.transform([features])

        # Predict
        prediction = model.predict(features_scaled)[0]

        return jsonify({"prediction": int(prediction)})

    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == "__main__":
    # Force Flask to run on port 5000
    app.run(debug=True, port=5000)
