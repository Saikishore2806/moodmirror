from flask import Flask, request, jsonify
from textblob import TextBlob
from flask_cors import CORS
from datetime import datetime
import os

app = Flask(__name__)
CORS(app)

mood_history = []

def analyze_mood(text):
    analysis = TextBlob(text)
    polarity = analysis.sentiment.polarity

    if polarity < -0.2:
        return "Negative", "You seem overwhelmed. Take 3 deep breaths. This moment will pass."
    elif polarity > 0.2:
        return "Positive", "That’s wonderful energy! Keep spreading positivity."
    else:
        return "Neutral", "It’s okay to feel neutral. Pause and take a mindful breath."

@app.route("/")
def home():
    return "MoodMirror Backend Running"

@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.json
    user_input = data.get("text", "")

    mood, response = analyze_mood(user_input)

    mood_entry = {
        "time": datetime.now().strftime("%H:%M"),
        "mood": mood
    }

    mood_history.append(mood_entry)

    return jsonify({
        "mood": mood,
        "message": response,
        "history": mood_history[-5:]
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
