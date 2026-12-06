import os
import time
import psycopg2
from flask import Flask, jsonify

app = Flask(__name__)

def query(sql):
    for _ in range(10):
        try:
            conn = psycopg2.connect(
                host=os.environ["DB_HOST"], port=os.environ["DB_PORT"],
                dbname=os.environ["DB_NAME"], user=os.environ["DB_USER"],
                password=os.environ["DB_PASSWORD"],
            )
            break
        except psycopg2.OperationalError:
            time.sleep(2)
    cur = conn.cursor()
    cur.execute(sql)
    rows = cur.fetchall()
    conn.close()
    return rows

@app.route("/health")
def health():
    return "ok"

@app.route("/api/data")
def data():
    return jsonify([{"id": r[0], "name": r[1]} for r in query("SELECT id, name FROM items")])

@app.route("/api/items/count")
def count():
    return str(query("SELECT COUNT(*) FROM items")[0][0])

app.run(host="0.0.0.0", port=5000)
