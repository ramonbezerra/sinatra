from fastapi.testclient import TestClient
from app.main import app  # Import your FastAPI app

client = TestClient(app)

# Test for the /hello endpoint
def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, World!"}