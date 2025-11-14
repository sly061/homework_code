def linear_search(arr, target):
    index = -1
    found = False
    i = 0
    n = len(arr)

    while i < n and not found:
        #在此行设置断点，观察循环行为
        if arr[i] == target:
            found = True
            index = i
        i += 1

    return index
# 测试用例集
test_cases = [
    # —— 循环内部测试法（LIT）用例：测试循环体内部逻辑 ——
    (([5], 5), 0,   "LIT1 - 循环内真分支（找到目标）"),
    (([5], 10), -1, "LIT2 - 循环内假分支（未找到目标）"),

    # —— 循环外部测试法（LET）用例：测试循环执行次数 ——
    (([], 5), -1,              "LET1 - 0次循环（空数组）"),
    (([5], 5), 0,              "LET2 - 1次循环（单元素匹配）"),
    (([1, 2, 3], 2), 1,        "LET3 - 2次循环（中间匹配）"),
    (([1, 2, 3, 4, 5], 5), 4,  "LET4 - n次循环（最后匹配）"),
    (([1, 2, 3, 4, 5], 10), -1, "LET5 - n次循环未找到目标"),
]


def run_tests():
    for (arr, target), expected, description in test_cases:
        result = linear_search(arr, target)
        status = "通过" if result == expected else "失败"
        print(f"{description}: 输入{arr}, 目标{target}, 预期{expected}, 实际{result} -> {status}")


if __name__ == "__main__":
    run_tests()
