from flask import Flask, request, jsonify

app = Flask(__name__)
# 模拟数据库的简单用户表
USERS = {
    "admin": "123456",
    "user1": "abc123",
    "test": "test123"
}

@app.route("/api/login", methods=["POST"])
def login():
    data = request.get_json()

    # 参数校验
    if not data or "username" not in data or "password" not in data:
        return jsonify({"status": "fail", "msg": "Missing username or password"}), 400

    username = data["username"]
    password = data["password"]

    if not username or not password:
        return jsonify({"status": "fail", "msg": "Username or password cannot be empty"}), 400

    # 验证用户名密码
    if username in USERS and USERS[username] == password:
        return jsonify({"status": "success", "token": f"TOKEN_{username}_XYZ"}), 200
    else:
        return jsonify({"status": "fail", "msg": "Invalid credentials"}), 200

@app.route("/")
def index():
    return "<h2>Login API is running!</h2>"
if __name__ == "__main__":
    # 启动服务
    app.run(host="127.0.0.1", port=5000, debug=True)
