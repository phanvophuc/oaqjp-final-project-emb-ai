"""Offline tests of HTTP 400 handling and Flask routes."""
import unittest
from unittest.mock import patch, Mock
from EmotionDetection import emotion_detector
from server import app


class TestErrorHandling(unittest.TestCase):
    def test_http_400(self):
        with patch("EmotionDetection.emotion_detection.requests.post") as post:
            post.return_value = Mock(status_code=400)
            self.assertEqual(emotion_detector("invalid"), {
                "anger": None, "disgust": None, "fear": None, "joy": None,
                "sadness": None, "dominant_emotion": None
            })

    def test_blank(self):
        self.assertIsNone(emotion_detector("  ")["dominant_emotion"])
        response = app.test_client().get("/emotionDetector?textToAnalyze=")
        self.assertEqual(response.get_data(as_text=True), "Invalid text! Please try again!")

    def test_home(self):
        self.assertEqual(app.test_client().get("/").status_code, 200)


if __name__ == "__main__":
    unittest.main()
