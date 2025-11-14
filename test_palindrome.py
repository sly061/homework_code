import pytest
from palindrome import is_palindrome

def test_simple_palindrome():
    assert is_palindrome("madam")

def test_with_spaces_and_case():
    assert is_palindrome("A man a plan a canal Panama")

def test_non_palindrome():
    assert not is_palindrome("hello")

def test_empty_string():
    assert is_palindrome("")

def test_invalid_input():
    with pytest.raises(TypeError):
        is_palindrome(12321)

