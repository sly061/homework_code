# init_db.py
import sqlite3

def init_db():
    conn = sqlite3.connect("users.db")
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT
    )""")
    # 插入一个示例用户（用户名：alice 密码：wonderland）
    try:
        c.execute("INSERT INTO users (username, password) VALUES (?, ?)", ("alice", "wonderland"))
        conn.commit()
    except Exception:
        pass
    conn.close()

if __name__ == "__main__":
    init_db()
    print("DB initialized.")
