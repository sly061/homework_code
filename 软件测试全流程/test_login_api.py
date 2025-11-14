import requests
import pytest

BASE_URL = "http://127.0.0.1:5000"

def test_login_success():
    data = {"username": "admin", "password": "123456"}
    r = requests.post(f"{BASE_URL}/api/login", json=data)
    assert r.status_code == 200
    res = r.json()
    assert res["status"] == "success"
    assert "token" in res

def test_login_fail_wrong_password():
    data = {"username": "admin", "password": "wrong"}
    r = requests.post(f"{BASE_URL}/api/login", json=data)
    res = r.json()
    assert res["status"] == "fail"
    assert res["msg"] == "Invalid credentials"

def test_login_fail_empty_username():
    data = {"username": "", "password": "123456"}
    r = requests.post(f"{BASE_URL}/api/login", json=data)
    assert r.status_code == 400
    assert r.json()["msg"] == "Username or password cannot be empty"

def test_login_fail_missing_fields():
    r = requests.post(f"{BASE_URL}/api/login", json={})
    assert r.status_code == 400
    assert "Missing username or password" in r.json()["msg"]
