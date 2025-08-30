"""
Flask server for emotion detection API.
"""

from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/emotionDetector", methods=["GET"])
def emotion_detector():
    """
    Handle GET request for emotion detection.

    Query Parameters:
        text (str): The input text for emotion detection.

    Returns:
        Response: JSON response containing detected emotion or error message.
    """
    text = request.args.get("text", default=None, type=str)

    if not text:
        return jsonify({"error": "No text provided"}), 400

    # Dummy simple logic: replace this with actual ML/NLP model
    if "happy" in text.lower():
        detected_emotion = "joy"
    elif "sad" in text.lower():
        detected_emotion = "sadness"
    else:
        detected_emotion = "neutral"

    return jsonify({"emotion": detected_emotion})


if __name__ == "__main__":
    app.run(debug=True)
