from library import borrow_book
import pytest

# 1️⃣ 测试数据
@pytest.fixture
def setup_data():
    user_ok = {"id": 1, "name": "Alice", "borrowed": []}
    user_bad = None
    book_ok = {"id": 101, "title": "Python入门", "stock": 2}
    book_empty = {"id": 102, "title": "C语言", "stock": 0}
    return user_ok, user_bad, book_ok, book_empty

# 2️⃣ 测试用例集
def test_borrow_success(setup_data):
    user, _, book, _ = setup_data
    result = borrow_book(user, book)
    assert result == "借书成功"
    assert book["stock"] == 1
    assert "Python入门" in user["borrowed"]

def test_user_not_exist(setup_data):
    _, user_none, book, _ = setup_data
    result = borrow_book(user_none, book)
    assert result == "用户不存在"

def test_book_not_exist(setup_data):
    user, _, _, _ = setup_data
    result = borrow_book(user, None)
    assert result == "图书不存在"

def test_stock_empty(setup_data):
    user, _, _, book_empty = setup_data
    result = borrow_book(user, book_empty)
    assert result == "图书库存不足"

def test_user_info_incomplete(setup_data):
    user_incomplete = {"id": 2, "name": "Bob"}  # 没有 borrowed 字段
    book = {"id": 103, "title": "Java基础", "stock": 3}
    result = borrow_book(user_incomplete, book)
    assert result == "用户信息不完整"
