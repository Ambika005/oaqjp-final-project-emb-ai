"""Emotion detection client for the Watson NLP service."""

import requests


EMOTION_KEYS = ("anger", "disgust", "fear", "joy", "sadness")
EMOTION_URL = (
    "https://sn-watson-emotion.labs.skills.network/"
    "v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"
)
MODEL_ID = "emotion_aggregated-workflow_lang_en_stock"


def emotion_detector(text_to_analyze):
    """Return Watson emotion scores and the dominant emotion for some text.

    A service response with HTTP 400 is represented by ``None`` scores, which
    allows callers to report invalid input without attempting to rank it.
    """
    response = requests.post(
        EMOTION_URL,
        json={"raw_document": {"text": text_to_analyze}},
        headers={"grpc-metadata-mm-model-id": MODEL_ID},
        timeout=30,
    )

    if response.status_code == 400:
        return {
            **{emotion: None for emotion in EMOTION_KEYS},
            "dominant_emotion": None,
        }

    response.raise_for_status()
    predictions = response.json()["emotionPredictions"]
    scores = predictions[0]["emotion"]
    result = {emotion: scores[emotion] for emotion in EMOTION_KEYS}
    result["dominant_emotion"] = max(result, key=result.get)
    return result
