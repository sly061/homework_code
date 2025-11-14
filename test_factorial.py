import pytest
import math

# 测试1：正整数，阶乘计算
def test_factorial_positive():
    assert math.factorial(5) == 120
    assert math.factorial(3) == 6

# 测试2：0的阶乘
def test_factorial_zero():
    assert math.factorial(0) == 1

# 测试3：负数或非整数参数，期望抛出 ValueError
@pytest.mark.parametrize("invalid_input", [-1, -5])
def test_factorial_negative(invalid_input):
    with pytest.raises(ValueError):
        math.factorial(invalid_input)
