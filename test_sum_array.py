def sum_array(arr):
    total = 0
    # 简单循环开始
    for i in range(len(arr)):
        total += arr[i]
    # 简单循环结束
    return total
# 测试用例集：覆盖不同循环次数（0次、1次、2次、n次、边界）
test_cases = [
    ([], 0, "T1 - 0次迭代（空数组）"),
    ([5], 5, "T2 - 1次迭代（单元素）"),
    ([1, 2], 3, "T3 - 2次迭代"),
    ([1, 2, 3, 4], 10, "T4 - 4次迭代"),
    ([1, 2, 3, 4, 5], 15, "T5 - 5次迭代（边界）"),
]
def run_tests():
    for arr, expected, desc in test_cases:
        result = sum_array(arr)
        status = "通过" if result == expected else "失败"
        print(f"{desc}: 输入{arr}, 预期{expected}, 实际{result} -> {status}")

if __name__ == "__main__":
    run_tests()
