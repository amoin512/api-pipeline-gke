import requests

BASE = "http://127.0.0.1:5000/"

def test_health_check():
    response = requests.get(BASE + "health/")
    assert response.status_code == 200, f"Health check failed with status code: {response.status_code}"
    assert response.json() == {'status': 'healthy'}
    