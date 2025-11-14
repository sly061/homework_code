def calculate(x, y):
    if x > 0 and y > 0:
        return x + y
    elif x < 0 or y < 0:
        return x - y
    else:
        return 0
    
def test_calculate():
    test_cases = [
        ((2, 3), 5),      # 分支1-真
        ((2, -1), 3),     # 分支1-假 → 分支2-真  
        ((-2, 3), -5),    # 分支1-假 → 分支2-真
        ((0, 0), 0),      # 分支1-假 → 分支2-假
    ]
    # 边界值测试用例
    boundary_cases = [
        ((1, 1), 2),      # x>0, y>0 的最小正值    
        ((0, 1), 0),     # x边界：0 → 判定2-真 (y<0为假，但x<0为假，需要检查)    
        ((1, 0), 0),      # y边界：0    
        ((-1, 0), -1),    # x边界：负0    
        ((0, -1), 1),     # y边界：负0    
    ]
 
    
    for i, (input_val, expected) in enumerate(boundary_cases, 1):
        result = calculate(*input_val)
        print(f"测试用例 {i}: 输入{input_val}, 预期:{expected}, 实际:{result}, {'通过' if result == expected else '失败'}")
if __name__ == "__main__":
    test_calculate()
