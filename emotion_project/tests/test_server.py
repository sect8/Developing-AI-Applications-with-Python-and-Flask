import json
from server import app

def test_flask_endpoint():
    tester = app.test_client()
    response = tester.post("/emotion", 
        data=json.dumps({"text": "I am sad"}),
        content_type="application/json"
    )
    data = response.get_json()
    assert response.status_code == 200
    assert "emotion" in data
