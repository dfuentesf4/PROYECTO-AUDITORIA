from flask import Flask, request, jsonify
import sqlite3
import datetime

app = Flask(__name__)
DATABASE = "database.db"

def get_db():
    return sqlite3.connect(DATABASE)

@app.route("/login", methods=["POST"])
def login():
    username = request.json.get("username")
    password = request.json.get("password")

    conn = get_db()
    cursor = conn.cursor()

    # SQL Injection (vulnerable a propósito)
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    cursor.execute(query)

    user = cursor.fetchone()
    conn.close()

    if user:
        return jsonify({"message": "Login successful"})
    return jsonify({"message": "Invalid credentials"}), 401

@app.route("/admin/users", methods=["GET"])
def get_users():
    # Sin control de roles
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT id, username, role FROM users")
    users = cursor.fetchall()
    conn.close()
    return jsonify(users)

@app.route("/transfer", methods=["POST"])
def transfer():
    from_acc = request.json.get("from")
    to_acc = request.json.get("to")
    amount = request.json.get("amount")

    conn = get_db()
    cursor = conn.cursor()

    # Vulnerable (a propósito)
    cursor.execute(f"UPDATE accounts SET balance = balance - {amount} WHERE account='{from_acc}'")
    cursor.execute(f"UPDATE accounts SET balance = balance + {amount} WHERE account='{to_acc}'")

    conn.commit()
    conn.close()

    print("Transfer executed")  # Logging deficiente
    return jsonify({"message": "Transfer completed"})

if __name__ == "__main__":
    app.run(debug=True)