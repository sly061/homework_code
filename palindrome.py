def is_palindrome(s: str) -> bool:
    """
    判断字符串是否为回文。
    忽略大小写和空格。
    """
    if not isinstance(s, str):
        raise TypeError("Input must be a string")

    cleaned = ''.join(c.lower() for c in s if c.isalnum())
    return cleaned == cleaned[::-1]
