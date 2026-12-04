from flask import Flask, request, jsonify, send_from_directory
from flask import session, redirect, url_for, flash
from flask_cors import CORS
import sqlite3
from functools import wraps
from werkzeug.security import generate_password_hash, check_password_hash
import os

# Optional: loads a local .env file (only used when running on your own computer)
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

# Recipe database functions (from recipe_db.py)
from recipe_db import (
    init_recipe_db,
    find_by_ingredient,
    cook_with_what_i_have,
    normalize,
)

app = Flask(__name__)
CORS(app)

# SESSION SETTINGS
app.secret_key = os.environ.get(
    "FLASK_SECRET_KEY",
    "pantry-plate-dev-key-change-before-deployment"
)
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

# USER DATABASE SETTINGS
DATABASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "users.db")


def init_db():
    conn = sqlite3.connect(DATABASE)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


init_db()        # creates the users table
init_recipe_db() # creates recipes.db and fills it with starter recipes


# LOGIN REQUIRED DECORATOR
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if "user_id" not in session:
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return decorated_function


# LOGIN PAGE
@app.route("/login", methods=["GET", "POST"])
def login():

    if "user_id" in session:
        return redirect(url_for("index"))

    if request.method == "POST":

        action = request.form.get("action")
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        conn = sqlite3.connect(DATABASE)
        conn.row_factory = sqlite3.Row

        if action == "signup":

            name = request.form.get("name", "").strip()

            if not name or not email or not password:
                flash("Please fill in all fields.")
                conn.close()
                return redirect(url_for("login"))

            if len(password) < 8:
                flash("Password must contain at least 8 characters.")
                conn.close()
                return redirect(url_for("login"))

            hashed_password = generate_password_hash(password)

            try:
                cursor = conn.execute(
                    "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
                    (name, email, hashed_password)
                )
                conn.commit()

                session.clear()
                session["user_id"] = cursor.lastrowid
                session["user_name"] = name

                conn.close()
                return redirect(url_for("index"))

            except sqlite3.IntegrityError:
                flash("This email is already registered. Please log in.")
                conn.close()
                return redirect(url_for("login"))

        elif action == "login":

            user = conn.execute(
                "SELECT * FROM users WHERE email = ?",
                (email,)
            ).fetchone()

            conn.close()

            if user and check_password_hash(user["password"], password):
                session.clear()
                session["user_id"] = user["id"]
                session["user_name"] = user["name"]
                return redirect(url_for("index"))

            flash("Invalid email or password.")
            return redirect(url_for("login"))

        conn.close()
        flash("Invalid request.")
        return redirect(url_for("login"))

    return send_from_directory(".", "login.html")


# LOGIN PAGE CSS
@app.route("/auth.css")
def serve_auth_css():
    return send_from_directory(".", "auth.css")


# LOGOUT
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


# MAIN PAGE
@app.route("/")
@login_required
def index():
    return send_from_directory(".", "pantry.html")


@app.route("/style.css")
def serve_css():
    return send_from_directory(".", "style.css")


# RECIPE SEARCH: by one ingredient
@app.route("/get_recipe", methods=["POST"])
@login_required
def get_recipe():
    item = normalize(request.form.get("item", ""))
    diet = request.form.get("diet", "all")
    healthy = request.form.get("healthy", "all")

    if not item:
        return jsonify({"error": "Please enter an ingredient!"}), 400

    diet_f = None if diet == "all" else diet
    healthy_f = None if healthy == "all" else (healthy == "healthy")

    recipes = find_by_ingredient(item, diet_f, healthy_f)
    if not recipes:
        return jsonify({
            "error": f'No recipes for "{item}" yet with these filters. Try potato, paneer, egg, or another ingredient.'
        }), 404

    return jsonify({"recipes": recipes})


# RECIPE SEARCH: by what you already have
@app.route("/what_can_i_make", methods=["POST"])
@login_required
def what_can_i_make():
    items = request.form.get("items", "").split(",")
    diet = request.form.get("diet", "all")
    healthy = request.form.get("healthy", "all")

    diet_f = None if diet == "all" else diet
    healthy_f = None if healthy == "all" else (healthy == "healthy")

    recipes = cook_with_what_i_have(items, diet_f, healthy_f)
    if not recipes:
        return jsonify({
            "error": "Nothing matches those ingredients yet. Try adding one more item."
        }), 404

    return jsonify({"recipes": recipes})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
