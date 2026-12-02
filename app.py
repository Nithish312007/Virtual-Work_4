
from flask import Flask, render_template, redirect, url_for, request
import sqlite3
import requests
from datetime import datetime

app = Flask(__name__)
DB = "quotes.db"

def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            quote TEXT NOT NULL,
            author TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

@app.route("/")
def home():
    conn = get_db()
    history = conn.execute(
        "SELECT * FROM history ORDER BY id DESC"
    ).fetchall()

    quote_id = request.args.get("id", type=int)
    current_quote = None

    if quote_id:
        current_quote = conn.execute(
            "SELECT * FROM history WHERE id = ?",
            (quote_id,)
        ).fetchone()

    conn.close()
    return render_template(
        "index.html",
        history=history,
        current_quote=current_quote
    )

@app.route("/generate", methods=["POST"])
def generate():
    try:
        response = requests.get(
            "https://dummyjson.com/quotes/random",
            timeout=10
        )
        response.raise_for_status()
        data = response.json()

        quote = data["quote"]
        author = data["author"]

        conn = get_db()
        cursor = conn.execute(
            "INSERT INTO history (quote, author, created_at) VALUES (?, ?, ?)",
            (quote, author, datetime.now().strftime("%d-%m-%Y %I:%M %p"))
        )
        quote_id = cursor.lastrowid
        conn.commit()
        conn.close()

        return redirect(url_for("home", id=quote_id))

    except (requests.RequestException, KeyError, ValueError):
        return redirect(url_for("home", error="API unavailable. Please try again."))

@app.route("/clear", methods=["POST"])
def clear_history():
    conn = get_db()
    conn.execute("DELETE FROM history")
    conn.commit()
    conn.close()
    return redirect(url_for("home"))

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
