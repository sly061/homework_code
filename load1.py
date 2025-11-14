# app.py
from flask import Flask, request, jsonify
import sqlite3
app = Flask(__name__)
DB = "users.db"
def query_db(query, args=(), one=False):
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    cur = con.execute(query, args)
    rv = cur.fetchall()
    cur.close()
    con.close()
    return (rv[0] if rv else None) if one else rv
@app.route("/")
def index():
    return "Flask SQLi demo"
# Vulnerable login (string formatting -> SQL injection possible)
@app.route("/login_vuln", methods=["POST"])
def login_vuln():
    body = request.get_json(force=True, silent=True) or {}
    username = body.get("username", "")
    password = body.get("password", "")
    # ---- 易受注入的查询（演示用途） ----
    sql = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    # 执行原始 SQL（演示，不要在生产中使用）
    con = sqlite3.connect(DB)
    cur = con.cursor()
    try:
        cur.execute(sql)
        row = cur.fetchone()
    except Exception as e:
        cur.close()
        con.close()
        return jsonify({"error": "query error", "detail": str(e)}), 500
    cur.close()
    con.close()
    if row:
        return jsonify({"success": True, "msg": f"Welcome {row[1]} (vulnerable endpoint)"}), 200
    else:
        return jsonify({"success": False, "error": "invalid credentials"}), 401
# Safe login (参数化查询，防注入)
@app.route("/login_safe", methods=["POST"])
def login_safe():
    body = request.get_json(force=True, silent=True) or {}
    username = body.get("username", "")
    password = body.get("password", "")
    # ---- 使用参数化查询防止注入 ----
    con = sqlite3.connect(DB)
    cur = con.cursor()
    cur.execute("SELECT * FROM users WHERE username = ? AND password = ?", (username, password))
    row = cur.fetchone()
    cur.close()
    con.close()
    if row:
        return jsonify({"success": True, "msg": f"Welcome {row[0]} (safe endpoint)"}), 200
    else:
        return jsonify({"success": False, "error": "invalid credentials"}), 401
if __name__ == "__main__":
    app.run(debug=True)
