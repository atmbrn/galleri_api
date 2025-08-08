import os
from fastapi.testclient import TestClient
from main import app
from config import UPLOAD_DIR

client = TestClient(app)

def test_upload_valid_image():
    with open("tests/sample.jpg", "rb") as f:
        response = client.post("/upload", files={"files": ("sample.jpg", f, "image/jpeg")})
    assert response.status_code == 200
    uploaded = response.json()["uploaded"]
    assert len(uploaded) == 1
    assert os.path.exists(uploaded[0])
    os.remove(uploaded[0])

def test_upload_invalid_format():
    with open("tests/invalid.txt", "rb") as f:
        response = client.post("/upload", files={"files": ("invalid.txt", f, "text/plain")})
    assert response.status_code == 400
