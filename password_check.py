def isValidPassword(s: str) -> bool:
    """
    判断密码是否合法：
    1. 长度必须在6到12位之间；
    2. 必须包含至少一个数字；
    3. 必须包含至少一个字母。
    """
    if len(s) < 6 or len(s) > 12:
        return False

    has_digit = any(ch.isdigit() for ch in s)
    has_alpha = any(ch.isalpha() for ch in s)

    return has_digit and has_alpha
