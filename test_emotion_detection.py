"""Unit tests for the Watson emotion detector."""

import unittest
from unittest.mock import Mock, patch

from requests.exceptions import ConnectionError as RequestConnectionError

from EmotionDetection.emotion_detection import emotion_detector
from server import app


class EmotionDetectorTests(unittest.TestCase):
    """Verify emotion scores and invalid-response handling."""

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_returns_scores_and_dominant_emotion(self, post):
        response = Mock()
        response.status_code = 200
        response.json.return_value = {
            "emotionPredictions": [
                {
                    "emotion": {
                        "anger": 0.1,
                        "disgust": 0.05,
                        "fear": 0.15,
                        "joy": 0.6,
                        "sadness": 0.1,
                    }
                }
            ]
        }
        post.return_value = response

        result = emotion_detector("I am glad.")

        self.assertEqual(result["joy"], 0.6)
        self.assertEqual(result["dominant_emotion"], "joy")
        response.raise_for_status.assert_called_once_with()
        post.assert_called_once()

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_returns_none_scores_for_bad_request(self, post):
        response = Mock()
        response.status_code = 400
        post.return_value = response

        result = emotion_detector("")

        self.assertEqual(result["dominant_emotion"], None)
        self.assertTrue(
            all(
                result[emotion] is None
                for emotion in ("anger", "disgust", "fear", "joy", "sadness")
            )
        )
        response.raise_for_status.assert_not_called()


class FlaskRouteTests(unittest.TestCase):
    """Verify the HTTP interface reports formatted results and empty input."""

    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_blank_input_returns_bad_request(self):
        response = self.client.get("/emotionDetector?textToAnalyze=%20%20")

        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.get_data(as_text=True), "Please enter text to analyze.")

    @patch("server.emotion_detector")
    def test_valid_input_formats_emotion_scores(self, detector):
        detector.return_value = {
            "anger": 0.1,
            "disgust": 0.05,
            "fear": 0.15,
            "joy": 0.6,
            "sadness": 0.1,
            "dominant_emotion": "joy",
        }

        response = self.client.get("/emotionDetector?textToAnalyze=I%20am%20glad")

        self.assertEqual(response.status_code, 200)
        self.assertIn("'joy': 0.6000", response.get_data(as_text=True))
        self.assertIn("dominant emotion is joy", response.get_data(as_text=True))

    @patch("server.emotion_detector", side_effect=RequestConnectionError("offline"))
    def test_service_connection_error_returns_unavailable(self, detector):
        response = self.client.get("/emotionDetector?textToAnalyze=hello")

        self.assertEqual(response.status_code, 503)
        self.assertIn("service is unavailable", response.get_data(as_text=True))


if __name__ == "__main__":
    unittest.main()
