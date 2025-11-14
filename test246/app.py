from flask import Flask, request, jsonify
import sqlite3
import time

app = Flask(__name__)

# 全局变量模拟数据库连接状态
db_connected = True

def get_db_connection():
    if not db_connected:
        raise ConnectionError("数据库连接断开！")
    conn = sqlite3.connect('test.db')
    return conn

@app.route('/order', methods=['POST'])
def order():
    global db_connected
    try:
        data = request.json
        conn = get_db_connection()
        c = conn.cursor()
        c.execute("CREATE TABLE IF NOT EXISTS orders (item TEXT, qty INTEGER)")
        c.execute("INSERT INTO orders VALUES (?, ?)", (data["item"], data["qty"]))
        conn.commit()
        conn.close()
        return jsonify({"msg": "下单成功"}), 200
    except Exception as e:
        print("❌ 异常：", e)
        return jsonify({"error": str(e)}), 503

@app.route('/simulate_db_disconnect', methods=['POST'])
def simulate_disconnect():
    global db_connected
    db_connected = False
    return jsonify({"msg": "数据库断开"}), 200

@app.route('/simulate_db_reconnect', methods=['POST'])
def simulate_reconnect():
    global db_connected
    db_connected = True
    return jsonify({"msg": "数据库恢复"}), 200

if __name__ == '__main__':
    app.run(debug=True)
