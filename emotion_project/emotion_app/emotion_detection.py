def emotion_detector(text):
    if not text or text.strip() == "":
        return {"error": "Empty input", "status_code": 400}

    # simple rule-based emotions
    text_lower = text.lower()
    if "happy" in text_lower or "joy" in text_lower or "love" in text_lower:
        emotion = "joy"
        score = 0.95
    elif "angry" in text_lower or "hate" in text_lower:
        emotion = "anger"
        score = 0.92
    elif "sad" in text_lower or "cry" in text_lower:
        emotion = "sadness"
        score = 0.90
    elif "fear" in text_lower or "scared" in text_lower:
        emotion = "fear"
        score = 0.88
    else:
        emotion = "neutral"
        score = 0.50

    return {
        "emotion": emotion,
        "score": score,
        "status_code": 200
    }

def emotion_predictor(text: str) -> dict:
    """
    Wraps emotion detection in required output format.
    """
    result = emotion_detector(text)
    return {
        "input_text": text,
        "emotion": result["emotion"],
        "score": result["score"]
    }

