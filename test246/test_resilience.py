import requests
import time

def test_db_failure_recovery():
    print("🟢 启动数据库...")
    requests.post("http://127.0.0.1:5000/simulate_db_reconnect")
    time.sleep(1)

    print("🧱 模拟断开数据库连接...")
    requests.post("http://127.0.0.1:5000/simulate_db_disconnect")
    time.sleep(2)

    print("🚨 发送订单请求（应失败）...")
    res = requests.post("http://127.0.0.1:5000/order", json={"item": "book", "qty": 1})
    print("响应状态码:", res.status_code)
    assert res.status_code == 503

    print("🔁 恢复数据库连接...")
    requests.post("http://127.0.0.1:5000/simulate_db_reconnect")
    time.sleep(2)

    print("✅ 再次发送订单请求（应成功）...")
    res2 = requests.post("http://127.0.0.1:5000/order", json={"item": "pen", "qty": 2})
    print("响应状态码:", res2.status_code)
    assert res2.status_code == 200

if __name__ == "__main__":
    test_db_failure_recovery()
