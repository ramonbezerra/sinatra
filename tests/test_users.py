import random
import string

def test_create_user(client):
    length = 8
    random_string = ''.join(random.choices(string.ascii_letters + string.digits, k=length)) 
    response = client.post("/api/v1/users/", json={"username": random_string, "password": "testpass"})
    assert response.status_code == 200
    assert response.json()["username"] == random_string