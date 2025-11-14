def validate_password(pwd: str) -> str:
    """验证密码有效性"""
    if pwd == "":
        return "密码不能为空"                      # 等价类 7
    if len(pwd) < 6:
        return "密码长度过短"                      # 等价类 2
    if len(pwd) > 15:
        return "密码长度过长"                      # 等价类 3
    if not pwd.isalnum():
        return "包含非法字符"                      # 等价类 5
    return "输入有效，验证通过"                   # 等价类 1, 4, 6
