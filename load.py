from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/login")
def login():
    return render_template_string("""
    <html>
      <head><title>登录页面</title></head>
      <body>
        <h1>登录</h1>
        <form action="/login" method="post">
          用户名: <input type="text" name="username"><br>
          密码: <input type="password" name="password"><br>
          <button type="submit">登录</button>
        </form>
      </body>
    </html>
    """)

if __name__ == "__main__":
    app.run(debug=True)
