from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Enable cross-origin requests so frontend can connect

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    # Extract user data
    age = float(data.get("age", 0))
    height = float(data.get("height", 0))
    weight = float(data.get("weight", 0))
    bmi = float(data.get("bmi", 0))
    bmi_category = data.get("bmi_category", "")
    bmr = float(data.get("bmr", 0))
    tdee = float(data.get("tdee", 0))
    min_weight = float(data.get("min_weight", 0))
    max_weight = float(data.get("max_weight", 0))
    goal = data.get("goal", "maintenance")
    activity_level = data.get("activity_level", "medium")

    # -----------------------
    # Dummy AI Logic Example
    # -----------------------
    recommended_workout = ""

    if goal == "weight_loss":
        recommended_workout = "🏃‍♂️ 30 min running + 20 min HIIT + Core exercises"
    elif goal == "muscle_gain":
        recommended_workout = "🏋️‍♀️ Full-body strength training + Protein focus"
    else:
        recommended_workout = "🚶‍♀️ 20 min brisk walk + Light resistance exercises"

    # You could enhance this later using BMI, BMR, TDEE, or ML model

    # -----------------------
    # Return JSON response
    # -----------------------
    return jsonify({
        "recommended_workout": recommended_workout,
        "bmi": bmi,
        "bmi_category": bmi_category,
        "bmr": bmr,
        "tdee": tdee,
        "ideal_weight_range": f"{min_weight}-{max_weight} kg"
    })


if __name__ == "__main__":
    app.run(debug=True)
