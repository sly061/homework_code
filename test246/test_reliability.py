import time
import requests

def test_reliability():
    url = "http://127.0.0.1:5000/order"
    success_count = 0
    fail_count = 0
    total = 1000  # 模拟 1000 次下单请求

    start = time.time()

    for i in range(total):
        try:
            res = requests.post(url, json={"item": "book", "qty": 1})
            if res.status_code == 200:
                success_count += 1
            else:
                fail_count += 1
        except Exception as e:
            fail_count += 1
            print(f"请求 {i+1} 出错: {e}")

    end = time.time()
    duration = round(end - start, 2)

    print("\n📊 测试结果")
    print(f"总请求次数: {total}")
    print(f"成功次数: {success_count}")
    print(f"失败次数: {fail_count}")
    print(f"运行时长: {duration} 秒")
    print(f"成功率: {success_count / total * 100:.2f}%")

    # 断言：至少 95% 请求成功
    assert success_count / total >= 0.95, "系统可靠性不足！"

if __name__ == "__main__":
    test_reliability()
