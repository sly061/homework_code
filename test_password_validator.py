from password_validator import validate_password

test_cases = [
    # 有效等价类
    ("Abc123", "输入有效，验证通过", [1, 4, 6]),

    # 无效等价类
    ("A1b2", "密码长度过短", [2]),
    ("A1b2C3d4E5f6G7H8", "密码长度过长", [3]),
    ("Abc12!", "包含非法字符", [5]),
    ("", "密码不能为空", [7])
]

def run_tests():
    print("=== 密码输入框 等价类测试 ===")
    for i, (input_val, expected, classes) in enumerate(test_cases, start=1):
        result = validate_password(input_val)
        status = "✅通过" if result == expected else "❌失败"
        print(f"TC{i}: 输入='{input_val}' → 预期: {expected}，实际: {result}，结果: {status}，覆盖类: {classes}")

if __name__ == "__main__":
    run_tests()
