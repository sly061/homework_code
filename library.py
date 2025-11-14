def borrow_book(user, book):
    """借书函数：检查用户和图书状态"""
    if user is None:
        return "用户不存在"
    if book is None:
        return "图书不存在"
    if "borrowed" not in user:
        return "用户信息不完整"
    if book.get("stock", 0) <= 0:
        return "图书库存不足"
    
    # 正常借书流程
    book["stock"] -= 1
    user["borrowed"].append(book["title"])
    return "借书成功"
