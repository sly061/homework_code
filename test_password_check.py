import pytest
from password_check import isValidPassword

# === 等价类划分测试用例 ===
@pytest.mark.parametrize("password,expected", [
    ("a1b2", False),            # 太短
    ("a1b2c3d4e5f6g", False),    # 太长
    ("abcdef", False),           # 只有字母
    ("123456", False),           # 只有数字
    ("a1b2c3", True),            # 合法
    ("", False)                  # 空字符串
])
def test_equivalence_classes(password, expected):
    assert isValidPassword(password) == expected

# === 边界值分析测试用例 ===
@pytest.mark.parametrize("password,expected", [
    ("a1b2c", False),            # 长度 = 5
    ("a1b2c3", True),            # 长度 = 6
    ("abc123xyz789", True),      # 长度 = 12
    ("abc123xyz7890", False)     # 长度 = 13
])
def test_boundary_values(password, expected):
    assert isValidPassword(password) == expected
