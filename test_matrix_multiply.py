def matrix_multiply(A, B):
    # 输入有效性检查（避免空矩阵或维度不匹配）
    if not A or not B or len(A[0]) != len(B):
        return []
    # 结果矩阵初始化
    result = [[0 for _ in range(len(B[0]))] for _ in range(len(A))]
    # 嵌套循环开始
    for i in range(len(A)):           # 外层循环（行）
        for j in range(len(B[0])):    # 中层循环（列）
            for k in range(len(B)):   # 内层循环（乘加次数）
                result[i][j] += A[i][k] * B[k][j]
    # 嵌套循环结束
    return result
# -------------------------------
# 测试策略应用部分
# -------------------------------
test_cases = [
    # 步骤1：固定外层，测试内层（先外后内）
    # i=0, j=0, 内层k循环两次
    (
        [[1, 2]],        # A 1x2
        [[3], [4]],      # B 2x1
        [[11]],          # 1*3 + 2*4 = 11
        "T1 - 固定外层测试内层（i=0, j=0, k循环2次）"
    ),
    # 步骤2：边界组合测试
    # 最小矩阵（1x1 * 1x1）
    (
        [[1]],
        [[1]],
        [[1]],
        "T2 - 最小矩阵（1x1 * 1x1）"
    ),
    # 非方阵（2x3 * 3x2）
    (
        [[1, 2, 3], [4, 5, 6]],
        [[7, 8], [9, 10], [11, 12]],
        [[58, 64], [139, 154]],   # 手算结果
        "T3 - 非方阵（2x3 * 3x2）"
    ),
    # 步骤3：交互测试 - 循环依赖测试
    # 不同行列组合
    (
        [[1, 0], [0, 1]],          # 单位矩阵
        [[5, 6], [7, 8]],
        [[5, 6], [7, 8]],          # A*B = B
        "T4 - 循环交互（单位矩阵验证）"
    ),
    # 特殊边界：空矩阵
    (
        [],
        [],
        [],
        "T5 - 空矩阵（边界情况）"
    ),
]
def run_tests():
    for A, B, expected, desc in test_cases:
        result = matrix_multiply(A, B)
        status = "通过" if result == expected else "失败"
        print(f"{desc}:\nA={A}, B={B}\n预期={expected}, 实际={result} -> {status}\n")
if __name__ == "__main__":
    run_tests()
