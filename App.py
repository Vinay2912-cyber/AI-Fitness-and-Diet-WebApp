import os
from flask import Flask, render_template, request
from textblob import TextBlob

app = Flask(__name__)

# Predefined mapping of keywords -> (Workout, Diet, Short explanation)
fitness_goals = {
    "weight loss": (
        "Cardio + HIIT (5 days/week)",
        "Low-carb diet + high protein (lean meats, pulses). Reduce sugar & processed food.",
        "Focus on calorie deficit, HIIT for fat burning, protein to retain muscle."
    ),
    "lose weight": (
        "Cardio + HIIT (5 days/week)",
        "Low-carb diet + high protein (lean meats, pulses). Reduce sugar & processed food.",
        "Focus on calorie deficit, HIIT for fat burning, protein to retain muscle."
    ),
    "muscle": (
        "Strength training (Push-Pull-Legs split)",
        "High-protein diet with calorie surplus (eggs, chicken, dairy, pulses).",
        "Progressive overload + protein for muscle synthesis."
    ),
    "muscle gain": (
        "Strength training (Push-Pull-Legs split)",
        "High-protein diet with calorie surplus (eggs, chicken, dairy, pulses).",
        "Progressive overload + protein for muscle synthesis."
    ),
    "endurance": (
        "Long-distance running / cycling / swimming (4-6 days/week)",
        "Carb-focused meals + electrolytes (bananas, sports drinks).",
        "Build aerobic base; fuel workouts with carbs and hydrate well."
    ),
    "yoga": (
        "Daily Yoga + Breathing (Pranayama) routine",
        "Light vegetarian diet, fruits, nuts, and hydration.",
        "Focus on flexibility, breath control, and mindfulness."
    ),
    "strength": (
        "Compound lifts (Squats, Deadlifts, Bench Press)", 
        "Protein-rich diet + complex carbs (rice, oats, potatoes).",
        "Lift heavy with proper form; eat to support recovery."
    ),
    "heart": (
        "Brisk walking, light cardio, low-impact aerobics",
        "Heart-healthy diet: oats, nuts, olive oil, green vegetables, low salt.",
        "Prioritize low-intensity steady-state and heart-safe diet."
    ),
    "stress": (
        "Yoga, breathing exercises, short daily walks",
        "Magnesium-rich foods, green tea, balanced meals.",
        "Stress reduction via breath-work and light physical activity."
    ),
    "general": (
        "Daily brisk walk + 3 gym sessions weekly",
        "Balanced diet with veggies, proteins, whole grains.",
        "Good starter plan for overall fitness and wellbeing."
    )
}

def analyze_text(text: str):
    # Sentiment using TextBlob
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    if polarity > 0.2:
        tone = "Positive"
    elif polarity < -0.2:
        tone = "Negative"
    else:
        tone = "Neutral"

    # Keyword matching -> best match
    text_lower = text.lower()
    selected = None
    for key in fitness_goals.keys():
        if key in text_lower:
            selected = key
            break

    if not selected:
        # fallback detection by searching single-word keywords
        for key in fitness_goals.keys():
            words = key.split()
            for w in words:
                if w in text_lower:
                    selected = key
                    break
            if selected:
                break

    if selected:
        workout, diet, note = fitness_goals[selected]
    else:
        # default suggestion
        workout, diet, note = fitness_goals["general"]

    return {
        "tone": tone,
        "workout": workout,
        "diet": diet,
        "note": note,
        "matched_keyword": selected or "general"
    }

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/recommend", methods=["POST"])
def recommend():
    user_text = request.form.get("goal_text", "").strip()
    if not user_text:
        return render_template("index.html", error="Please enter your fitness goal or concern.")

    result = analyze_text(user_text)
    return render_template("result.html", user_text=user_text, result=result)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)