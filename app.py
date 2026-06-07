import sqlite3
import os
from pathlib import Path

from flask import Flask, jsonify, redirect, render_template, request, session, url_for


BASE_DIR = Path(__file__).resolve().parent

SPORTS = [
    "Basketball",
    "Soccer",
    "Ultimate Frisbee",
]

app = Flask(__name__)
app.config["SECRET_KEY"] = os.getenv("FLASK_SECRET_KEY", "dev")


def rows_from(db_name, query, args=()):
    with sqlite3.connect(BASE_DIR / db_name) as connection:
        connection.row_factory = sqlite3.Row
        return [dict(row) for row in connection.execute(query, args).fetchall()]


def execute(db_name, query, args=()):
    with sqlite3.connect(BASE_DIR / db_name) as connection:
        connection.execute(query, args)
        connection.commit()


def init_registrants_db():
    with sqlite3.connect(BASE_DIR / "froshims.db") as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS registrants (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                sport TEXT NOT NULL
            )
            """
        )
        connection.commit()


@app.route("/")
def index():
    return render_template("index.html", name=session.get("name"))


@app.route("/greet", methods=["GET", "POST"])
def greet():
    if request.method == "POST":
        name = request.form.get("name") or "world"
        return render_template("greet.html", name=name)
    return render_template("greet_form.html")


@app.route("/register")
def register_form():
    return render_template("register.html", sports=SPORTS)


@app.route("/register", methods=["POST"])
def register():
    name = request.form.get("name", "").strip()
    sports = request.form.getlist("sport")

    if not name:
        return render_template("error.html", message="Missing name"), 400
    if not sports:
        return render_template("error.html", message="Missing sport"), 400
    if any(sport not in SPORTS for sport in sports):
        return render_template("error.html", message="Invalid sport"), 400

    for sport in sports:
        execute(
            "froshims.db",
            "INSERT INTO registrants (name, sport) VALUES (?, ?)",
            (name, sport),
        )

    return redirect(url_for("registrants"))


@app.route("/registrants")
def registrants():
    registrants = rows_from("froshims.db", "SELECT * FROM registrants ORDER BY name, sport")
    return render_template("registrants.html", registrants=registrants)


@app.route("/deregister", methods=["POST"])
def deregister():
    registrant_id = request.form.get("id")
    if registrant_id:
        execute("froshims.db", "DELETE FROM registrants WHERE id = ?", (registrant_id,))
    return redirect(url_for("registrants"))


@app.route("/shows")
def shows():
    return render_template("shows.html")


@app.route("/search")
def search():
    query = request.args.get("q", "").strip()
    if not query:
        return jsonify([])

    shows = rows_from(
        "shows.db",
        "SELECT * FROM shows WHERE title LIKE ? ORDER BY title LIMIT 50",
        (f"%{query}%",),
    )
    return jsonify(shows)


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        if name:
            session["name"] = name
        return redirect(url_for("index"))
    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))


@app.route("/books")
def books():
    books = rows_from("store.db", "SELECT * FROM books ORDER BY title")
    return render_template("books.html", books=books)


@app.route("/cart", methods=["GET", "POST"])
def cart():
    session.setdefault("cart", [])

    if request.method == "POST":
        book_id = request.form.get("id")
        if book_id:
            cart_items = session["cart"]
            cart_items.append(book_id)
            session["cart"] = cart_items
        return redirect(url_for("cart"))

    cart_items = session["cart"]
    if not cart_items:
        return render_template("cart.html", books=[])

    placeholders = ",".join("?" for _ in cart_items)
    books = rows_from(
        "store.db",
        f"SELECT * FROM books WHERE id IN ({placeholders}) ORDER BY title",
        tuple(cart_items),
    )
    return render_template("cart.html", books=books)


@app.route("/cart/clear", methods=["POST"])
def clear_cart():
    session["cart"] = []
    return redirect(url_for("cart"))


init_registrants_db()
