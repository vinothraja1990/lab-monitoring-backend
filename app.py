from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

def get_db():
    return sqlite3.connect("database.db")

@app.route("/logs", methods=["GET"])
def get_logs():
    dept = request.args.get("department")
    db = get_db()
    cursor = db.cursor()

    if dept:
        cursor.execute("SELECT * FROM logs WHERE department=?", (dept,))
    else:
        cursor.execute("SELECT * FROM logs")

    data = cursor.fetchall()
    db.close()
    return jsonify(data)

@app.route("/add", methods=["POST"])
def add_log():
    data = request.json
    db = get_db()
    cursor = db.cursor()

    cursor.execute(
        "INSERT INTO logs (student, department, system) VALUES (?,?,?)",
        (data["student"], data["department"], data["system"])
    )
    db.commit()
    db.close()
    return jsonify({"message": "Log added"})

@app.route("/login", methods=["POST"])
def login():
    data = request.json
    db = get_db()
    c = db.cursor()
    c.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (data["username"], data["password"])
    )
    user = c.fetchone()
    db.close()
    return jsonify({"success": bool(user)})

@app.route("/attendance", methods=["POST"])
def mark_attendance():
    data = request.json
    db = get_db()
    db.cursor().execute(
        "INSERT INTO attendance VALUES (NULL,?,?,datetime('now'))",
        (data["student"], data["system"])
    )
    db.commit()
    db.close()
    return jsonify({"success":True})

import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)