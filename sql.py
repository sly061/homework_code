from flask import Flask, request, jsonify
from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError, OperationalError
import time

app = Flask(__name__)

# SQLite 内存数据库或文件数据库
DATABASE_URL = "sqlite:///inventory.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False}, pool_pre_ping=True)

# 初始化库存
def ensure_tables():
    with engine.begin() as conn:
        conn.execute(text("""
        CREATE TABLE IF NOT EXISTS inventory (
            item TEXT PRIMARY KEY,
            qty INTEGER NOT NULL
        )
        """))
        conn.execute(text("""
        INSERT OR IGNORE INTO inventory (item, qty) VALUES ('book', 10)
        """))

ensure_tables()

def safe_db_execute(fn, retries=2, backoff=1):
    last_exc = None
    for i in range(retries):
        try:
            return True, fn()
        except OperationalError as e:
            last_exc = e
            time.sleep(backoff * (i + 1))
        except SQLAlchemyError as e:
            return False, e
    return False, last_exc

@app.route("/order", methods=["POST"])
def order():
    data = request.get_json(force=True) or {}
    item = data.get("item")
    qty = int(data.get("qty", 1))

    def tx():
        with engine.begin() as conn:
            r = conn.execute(text("SELECT qty FROM inventory WHERE item = :item"), {"item": item}).fetchone()
            if not r:
                return {"error": "item not found"}, 400
            if r[0] < qty:
                return {"error": "not enough inventory"}, 400
            conn.execute(text("UPDATE inventory SET qty = qty - :qty WHERE item = :item"), {"qty": qty, "item": item})
            return {"success": True, "remaining": r[0] - qty}, 200

    ok, res = safe_db_execute(tx)
    if not ok:
        return jsonify({"error": "database unavailable", "detail": str(res)}), 503
    if isinstance(res, tuple):
        return jsonify(res[0]), res[1]
    return jsonify(res), 200

if __name__ == "__main__":
    app.run(debug=True)
