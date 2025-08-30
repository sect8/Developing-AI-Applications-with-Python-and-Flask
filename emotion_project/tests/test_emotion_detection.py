import pytest
from emotion_app.emotion_detection import emotion_detector

def test_emotion_detector_joy():
    result = emotion_detector("I love this!")
    assert result["emotion"] == "joy"
    assert result["status_code"] == 200

def test_emotion_detector_anger():
    result = emotion_detector("I hate this!")
    assert result["emotion"] == "anger"
    assert result["status_code"] == 200

def test_emotion_detector_neutral():
    result = emotion_detector("The sky is blue.")
    assert result["emotion"] == "neutral"
    assert result["status_code"] == 200

def test_emotion_detector_empty():
    result = emotion_detector("")
    assert result["status_code"] == 400
