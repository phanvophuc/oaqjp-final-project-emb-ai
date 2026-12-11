"""Flask web application for Watson NLP emotion detection."""

from flask import Flask, render_template, request
from requests.exceptions import RequestException
from EmotionDetection import emotion_detector

app = Flask(__name__)


@app.route("/")
def render_index_page():
    """Render the emotion detection interface."""
    return render_template("index.html")


@app.route("/emotionDetector")
def detect_emotion():
    """Analyze text and return formatted emotion scores or an error message."""
    text = request.args.get("textToAnalyze", "")
    try:
        result = emotion_detector(text)
    except (RequestException, KeyError, IndexError, ValueError):
        return "Emotion detection service is unavailable. Please try again.", 502
    if result["dominant_emotion"] is None:
        return "Invalid text! Please try again!"
    return (
        f"For the given statement, the system response is "
        f"'anger': {result['anger']}, 'disgust': {result['disgust']}, "
        f"'fear': {result['fear']}, 'joy': {result['joy']} and "
        f"'sadness': {result['sadness']}. "
        f"The dominant emotion is {result['dominant_emotion']}."
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
