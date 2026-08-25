import os
from functools import wraps

import mysql.connector
from dotenv import load_dotenv
from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import check_password_hash

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")


def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", 3306)),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        connection_timeout=5,
    )


def login_required(view):
    @wraps(view)
    def wrapped_view(*args, **kwargs):
        if "user_id" not in session:
            return redirect(url_for("login"))
        return view(*args, **kwargs)

    return wrapped_view


def admin_required(view):
    @wraps(view)
    def wrapped_view(*args, **kwargs):
        if session.get("role") != "admin":
            return redirect(url_for("login"))
        return view(*args, **kwargs)

    return wrapped_view


@app.route("/")
def index():
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"].strip()
        password = request.form["password"]

        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            "SELECT id, username, password_hash, role FROM users WHERE username = %s",
            (username,),
        )

        user = cursor.fetchone()

        cursor.close()
        connection.close()

        if user and check_password_hash(user["password_hash"], password):
            session.clear()
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            session["role"] = user["role"]

            if user["role"] == "admin":
                return redirect(url_for("admin"))

            return redirect(url_for("user_portal"))

        flash("Invalid username or password.")

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/user")
@login_required
def user_portal():
    if session.get("role") != "user":
        return redirect(url_for("admin"))

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute(
        """
        SELECT id, title, description, category, priority,
               status, resolution, created_at, updated_at
        FROM tickets
        WHERE user_id = %s
        ORDER BY created_at DESC
        """,
        (session["user_id"],),
    )

    tickets = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template("user.html", tickets=tickets)


@app.route("/ticket/new", methods=["GET", "POST"])
@login_required
def new_ticket():
    if session.get("role") != "user":
        return redirect(url_for("admin"))

    if request.method == "POST":
        title = request.form["title"].strip()
        description = request.form["description"].strip()
        category = request.form["category"]
        priority = request.form["priority"]

        allowed_categories = {"Network", "Web", "Database", "Access", "Other"}
        allowed_priorities = {"Low", "Medium", "High", "Critical"}

        if (
            not title
            or not description
            or category not in allowed_categories
            or priority not in allowed_priorities
        ):
            flash("Please complete the form correctly.")
            return redirect(url_for("new_ticket"))

        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO tickets
            (user_id, title, description, category, priority)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (
                session["user_id"],
                title,
                description,
                category,
                priority,
            ),
        )

        connection.commit()
        cursor.close()
        connection.close()

        flash("Ticket created successfully.")
        return redirect(url_for("user_portal"))

    return render_template("new_ticket.html")


@app.route("/admin")
@admin_required
def admin():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute(
        """
        SELECT tickets.*, users.username
        FROM tickets
        JOIN users ON tickets.user_id = users.id
        ORDER BY tickets.created_at DESC
        """
    )

    tickets = cursor.fetchall()

    cursor.execute(
        """
        SELECT
            SUM(status = 'Open') AS open_count,
            SUM(status = 'In Progress') AS progress_count,
            SUM(status = 'Resolved') AS resolved_count
        FROM tickets
        """
    )

    counts = cursor.fetchone()

    cursor.close()
    connection.close()

    return render_template(
        "admin.html",
        tickets=tickets,
        counts=counts,
    )


@app.route("/admin/ticket/<int:ticket_id>", methods=["POST"])
@admin_required
def update_ticket(ticket_id):
    status = request.form["status"]
    priority = request.form["priority"]
    resolution = request.form.get("resolution", "").strip()

    allowed_statuses = {"Open", "In Progress", "Resolved"}
    allowed_priorities = {"Low", "Medium", "High", "Critical"}

    if status not in allowed_statuses or priority not in allowed_priorities:
        flash("Invalid ticket update.")
        return redirect(url_for("admin"))

    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        UPDATE tickets
        SET status = %s,
            priority = %s,
            resolution = %s
        WHERE id = %s
        """,
        (status, priority, resolution, ticket_id),
    )

    connection.commit()
    cursor.close()
    connection.close()

    flash("Ticket updated.")
    return redirect(url_for("admin"))


@app.route("/system-status")
def system_status():
    database_online = False
    database_message = "Unavailable"

    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT 1")
        result = cursor.fetchone()

        if result and result[0] == 1:
            database_online = True
            database_message = "Connection successful"

        cursor.close()
        connection.close()

    except mysql.connector.Error:
        database_message = "Database connection failed"

    return render_template(
        "status.html",
        database_online=database_online,
        database_message=database_message,
    )


@app.route("/architecture")
def architecture():
    return render_template("architecture.html")


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=8000,
        debug=False,
    )
