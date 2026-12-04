import os
import sqlite3
from flask import Flask, g, flash, redirect, render_template, request, session
from flask_session import Session
from werkzeug.security import check_password_hash, generate_password_hash

from helpers import apology, login_required


# Configure application
app = Flask(__name__)

# Configure session to use filesystem (instead of signed cookies)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)


def get_db():
    if "db" not in g:
        database_path = os.path.join(os.path.dirname(__file__), "project.db")
        g.db = sqlite3.connect(database_path)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(exception=None):
    connection = g.pop("db", None)
    if connection is not None:
        connection.close()


@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    """Log user in"""

    # Forget any user_id
    session.clear()

    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":
        # Ensure username was submitted
        if not request.form.get("username"):
            return apology("must provide username", 403)

        # Ensure password was submitted
        if not request.form.get("password"):
            return apology("must provide password", 403)

        # Query database for username
        row = get_db().execute(
            "SELECT hash, id FROM users WHERE username = ?",
            (request.form.get("username"),),
        ).fetchone()

        # Ensure username exists and password is correct
        if row is None or not check_password_hash(
            row["hash"], request.form.get("password")
        ):
            return apology("invalid username and/or password", 403)

        # Remember which user has logged in
        session["user_id"] = row["id"]

        # Redirect user to home page
        return redirect("/")

    # User reached route via GET (as by clicking a link or via redirect)
    else:
        return render_template("login.html")


@app.route("/logout")
def logout():
    """Log user out"""

    # Forget any user_id
    session.clear()

    # Redirect user to login form
    return redirect("/")



@app.route("/register", methods=["GET", "POST"])
def register():
    """Register user"""
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        confirmation = request.form.get("confirmation")

        if not username:
            return apology("must provide username", 400)
        if not password:
            return apology("must provide password", 400)
        if not confirmation:
            return apology("must provide password", 400)
        if password != confirmation:
            return apology("passwords do not match", 400)
        password_hash = generate_password_hash(password)
        try:
            connection = get_db()
            cursor = connection.execute(
                "INSERT INTO users (username, hash) VALUES(?, ?)",
                (username, password_hash),
            )
            connection.commit()
        except sqlite3.IntegrityError:
            return apology("username already exists", 400)

        session["user_id"] = cursor.lastrowid
        return redirect("/")

    else:
        return render_template("register.html")



@app.route("/change_password", methods=["GET", "POST"])
@login_required
def change_password():
    if request.method == "POST":
        new_password = request.form.get("new_password")
        confirmation = request.form.get("confirmation")

        if not new_password or not confirmation:
            return apology("must provide password", 400)
        if new_password != confirmation:
            return apology("passwords do not match", 400)

        user_id = session["user_id"]
        hashed_password = generate_password_hash(new_password)
        connection = get_db()
        connection.execute(
            "UPDATE users SET hash = ? WHERE id = ?",
            (hashed_password, user_id),
        )
        connection.commit()
        return redirect("/")

    else:
        return render_template("change_password.html")

@app.route("/catalog")
def catalog():
    return render_template("catalog.html")

@app.route("/material")
def material():
    return render_template("material.html")

@app.route("/history")
@login_required
def history():
    user_id = session["user_id"]
        
    connection = get_db()
    cur = connection.cursor()
    items = cur.execute(
        "SELECT product_id, name, colour, price FROM transactions WHERE user_id = ? AND status = 'bought'", (user_id,),
    )  
    items = cur.fetchall()
    connection.commit()
    return render_template("history.html", items=items)

@app.route("/process")
def process():
    return render_template("process.html")

@app.route("/cart")
@login_required
def cart():
    user_id = session["user_id"]
    
    connection = get_db()
    cur = connection.cursor()
    items = cur.execute(
        "SELECT id, product_id, name, colour, price FROM transactions WHERE user_id = ? AND status = 'cart'", (user_id,),
    )  
    items = cur.fetchall()
    connection.commit()
    total = sum(item["price"] for item in items)
    return render_template("cart.html", items=items, total=total)

@app.route("/add_to_cart", methods=["GET", "POST"])
@login_required
def add_to_cart():
    if request.method == "POST":
        user_id = session["user_id"]
        product_id = (request.form.get("product_id"))
        name = request.form.get("name")
        colour = request.form.get("colour")
        price = float(request.form.get("price"))

        connection = get_db()
        cur = connection.cursor()
        cur.execute(
            "INSERT INTO transactions (user_id, product_id, name, colour, price) VALUES (?, ?, ?, ?, ?)",
            (user_id, product_id, name, colour, price),
        )
        connection.commit()
        return redirect("/cart")
    else:
        return redirect("/catalog")

@app.route("/remove_from_cart", methods=["POST"])
@login_required
def remove_from_cart():
    if request.method == "POST":
        user_id = session["user_id"]
        id = request.form.get("id")
        
        connection = get_db()
        cur = connection.cursor()
        cur.execute(
            "DELETE FROM transactions WHERE user_id = ? AND id = ? AND status = 'cart'", (user_id, id),
        )  
        connection.commit()
        return redirect("/cart")
    else:
        return redirect("/cart")


@app.route("/buy", methods=["POST"])
@login_required
def buy():
    if request.method == "POST":
        user_id = session["user_id"]
        
        connection = get_db()
        cur = connection.cursor()
        cur.execute(
            "UPDATE transactions SET status = 'bought' WHERE user_id = ? AND status = 'cart'", (user_id,),
        )  
        connection.commit()
        return redirect("/history")
    else:
        return redirect("/cart")
        