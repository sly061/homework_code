from flask import Flask, jsonify, request

app = Flask(__name__)

# 测试接口：加法
@app.route('/add', methods=['GET'])
def add_api():
    # 从 URL 参数获取 a 和 b
    a = int(request.args.get('a', 0))
    b = int(request.args.get('b', 0))
    result = a + b
    return jsonify({'result': result})

if __name__ == '__main__':
    app.run(port=5000)
