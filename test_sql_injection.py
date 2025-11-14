# test_sql_injection.py
import requests

BASE = "http://127.0.0.1:5000"

def test_vulnerable_injection():
    url = f"{BASE}/login_vuln"
    payload = {"username": "' OR 1=1 --", "password": "whatever"}
    res = requests.post(url, json=payload)
    print("VULN status:", res.status_code, "body:", res.text)
    # 对脆弱接口，注入通常能绕过认证 -> 期望 200 并包含 "Welcome"
    assert res.status_code == 200 and "Welcome" in res.text

def test_safe_not_injected():
    url = f"{BASE}/login_safe"
    payload = {"username": "' OR 1=1 --", "password": "whatever"}
    res = requests.post(url, json=payload)
    print("SAFE status:", res.status_code, "body:", res.text)
    # 对安全接口，注入应当失败 -> 401 或 返回 invalid credentials
    assert res.status_code != 200 and "invalid credentials" in res.text.lower()

if __name__ == "__main__":
    test_vulnerable_injection()
    test_safe_not_injected()
    print("Tests ran.")
