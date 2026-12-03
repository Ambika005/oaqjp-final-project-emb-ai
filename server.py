"""Flask web application for emotion detection."""

from flask import Flask, render_template, request
import requests

from EmotionDetection.emotion_detection import emotion_detector


app = Flask(__name__)


@app.get("/")
def home():
    """Render the emotion detection interface."""
    return render_template("index.html")


@app.get("/emotionDetector")
def detect_emotion():
    """Analyze the submitted text and return a readable emotion summary."""
    text_to_analyze = request.args.get("textToAnalyze", "").strip()
    if not text_to_analyze:
        return "Please enter text to analyze.", 400

    try:
        result = emotion_detector(text_to_analyze)
    except requests.RequestException:
        app.logger.exception("Watson NLP request failed")
        return "Emotion detection service is unavailable. Please try again later.", 503
    if result["dominant_emotion"] is None:
        return "Invalid text. Please enter a valid statement.", 400

    emotion_summary = ", ".join(
        f"'{emotion}': {result[emotion]:.4f}"
        for emotion in ("anger", "disgust", "fear", "joy", "sadness")
    )
    return (
        f"For the given statement, the system response is {emotion_summary}. "
        f"The dominant emotion is {result['dominant_emotion']}."
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
