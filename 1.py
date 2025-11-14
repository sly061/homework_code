# app.py
from flask import Flask, request, jsonify

app = Flask(__name__)
users = {}  # 简单内存存储，不用数据库

@app.route("/register", methods=["POST"])
def register():
    data = request.json
    username = data.get("username")
    password = data.get("password")
    if not username or not password:
        return jsonify({"status": "fail", "message": "缺少用户名或密码"}), 400
    if username in users:
        return jsonify({"status": "fail", "message": "用户名已存在"}), 400
    users[username] = password
    return jsonify({"status": "success"}), 201

if __name__ == "__main__":
    app.run(debug=True)
