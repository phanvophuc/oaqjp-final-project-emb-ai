"""Request emotion scores from the Watson NLP service."""

import requests


def emotion_detector(text_to_analyze):
    """Return emotion scores and the dominant emotion, or None for invalid text."""
    url = (
        "https://sn-watson-emotion.labs.skills.network/v1/"
        "watson.runtime.nlp.v1/NlpService/EmotionPredict"
    )
    headers = {
        "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
    }
    if not isinstance(text_to_analyze, str) or not text_to_analyze.strip():
        return {
            "anger": None, "disgust": None, "fear": None,
            "joy": None, "sadness": None, "dominant_emotion": None
        }

    response = requests.post(
        url, json={"raw_document": {"text": text_to_analyze}},
        headers=headers, timeout=30
    )
    if response.status_code == 400:
        return {
            "anger": None,
            "disgust": None,
            "fear": None,
            "joy": None,
            "sadness": None,
            "dominant_emotion": None
        }

    response.raise_for_status()
    emotion = response.json()["emotionPredictions"][0]["emotion"]
    anger = emotion["anger"]
    disgust = emotion["disgust"]
    fear = emotion["fear"]
    joy = emotion["joy"]
    sadness = emotion["sadness"]
    emotions = {
        "anger": anger,
        "disgust": disgust,
        "fear": fear,
        "joy": joy,
        "sadness": sadness
    }
    dominant_emotion = max(emotions, key=emotions.get)
    return {
        "anger": anger,
        "disgust": disgust,
        "fear": fear,
        "joy": joy,
        "sadness": sadness,
        "dominant_emotion": dominant_emotion
    }
