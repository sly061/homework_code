from age_validator import validate_age

test_cases = [
    ("18", "年龄有效", "有效边界下限"),
    ("19", "年龄有效", "有效边界下限+1"),
    ("59", "年龄有效", "有效边界上限-1"),
    ("60", "年龄有效", "有效边界上限"),
    ("17", "年龄无效", "无效边界下限外"),
    ("61", "年龄无效", "无效边界上限外"),
    ("abc", "输入错误", "非数字输入"),
    ("-5", "输入错误", "负数输入"),
    ("20.5", "输入错误", "浮点数字符串"),
]

def run_tests():
    print("=== 年龄输入框 - 边界值分析测试 ===")
    for i, (input_val, expected, description) in enumerate(test_cases, start=1):
        result = validate_age(input_val)
        status = "✅通过" if result == expected else "❌失败"
        print(f"TC{i}: 输入='{input_val}'({description}) → 预期:{expected}, 实际:{result}, 结果:{status}")

if __name__ == "__main__":
    run_tests()
