# tests/test_main.py

from app.main import app

def test_process():
    tester = app.test_client()
    response = tester.post(
        "/process",
        json={"name": "Test", "value": 42}
    )
    assert response.status_code == 200
    assert response.json == {"message": "Received Test with value 42"}

def test_status():
    tester = app.test_client()
    response = tester.get("/status")
    assert response.status_code == 200
    assert response.json == {"status": "Server is running"}