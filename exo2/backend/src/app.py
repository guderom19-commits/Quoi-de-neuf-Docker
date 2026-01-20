import os
import sqlite3
from flask import Flask, request, jsonify
from flask_cors import CORS

DB_PATH = os.environ.get("DB_PATH", "/data/app.db")

app = Flask(__name__)
CORS(app)

def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            password TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

@app.get("/api/health")
def health():
    return jsonify(status="ok", db=DB_PATH)

@app.get("/api/users")
def list_users():
    conn = get_conn()
    rows = conn.execute("SELECT id, username, password FROM users").fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])

@app.get("/api/users/<int:user_id>")
def get_user(user_id):
    conn = get_conn()
    row = conn.execute("SELECT id, username, password FROM users WHERE id=?", (user_id,)).fetchone()
    conn.close()
    if not row:
        return jsonify(error="not found"), 404
    return jsonify(dict(row))

@app.post("/api/users")
def create_user():
    data = request.get_json(force=True)
    username = data.get("username", "")
    password = data.get("password", "")

    conn = get_conn()
    cur = conn.cursor()
    cur.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
    conn.commit()
    user_id = cur.lastrowid
    conn.close()

    return jsonify(id=user_id, username=username, password=password), 201

@app.put("/api/users/<int:user_id>")
def update_user(user_id):
    data = request.get_json(force=True)
    username = data.get("username", "")
    password = data.get("password", "")

    conn = get_conn()
    cur = conn.cursor()
    cur.execute("UPDATE users SET username=?, password=? WHERE id=?", (username, password, user_id))
    conn.commit()
    updated = cur.rowcount
    conn.close()

    if updated == 0:
        return jsonify(error="not found"), 404

    return jsonify(id=user_id, username=username, password=password)

@app.delete("/api/users/<int:user_id>")
def delete_user(user_id):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("DELETE FROM users WHERE id=?", (user_id,))
    conn.commit()
    deleted = cur.rowcount
    conn.close()

    if deleted == 0:
        return jsonify(error="not found"), 404

    return jsonify(status="deleted", id=user_id)

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000)
