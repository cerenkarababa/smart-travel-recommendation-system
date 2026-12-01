import re

from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import (
    LoginManager,
    login_user,
    logout_user,
    login_required,
    current_user,
)
from werkzeug.security import generate_password_hash, check_password_hash

from app.data_preprocessing import get_connection
from app.models import User


auth = Blueprint("auth", __name__)

login_manager = LoginManager()
login_manager.login_view = "auth.login"
login_manager.login_message = "Please log in to access this page."
login_manager.login_message_category = "info"


@login_manager.user_loader
def load_user(user_id):
    try:
        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    SELECT u.user_id, a.email
                    FROM auth_accounts a
                    JOIN users u ON u.user_id = a.user_id
                    WHERE u.user_id = %s;
                    """,
                    (user_id,),
                )
                account = cursor.fetchone()

        if account is None:
            return None

        return User(account[0], account[1])

    except Exception:
        return None


@auth.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("home"))

    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        if not email or not password or not confirm_password:
            flash("Please fill in all fields.", "error")
            return render_template("register.html")

        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
            flash("Please enter a valid email address.", "error")
            return render_template("register.html")

        if len(password) < 12:
            flash("Password must be at least 12 characters long.", "error")
            return render_template("register.html")

        if password != confirm_password:
            flash("Passwords do not match.", "error")
            return render_template("register.html")

        password_hash = generate_password_hash(password)

        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute(
                        """
                        INSERT INTO users (source_user_key)
                        VALUES (NULL)
                        RETURNING user_id;
                        """
                    )
                    user_id = cursor.fetchone()[0]

                    cursor.execute(
                        """
                        INSERT INTO auth_accounts
                            (user_id, email, password_hash)
                        VALUES (%s, %s, %s);
                        """,
                        (user_id, email, password_hash),
                    )

            flash("Account created successfully. Please log in.", "success")
            return redirect(url_for("auth.login"))

        except Exception:
            flash("Could not create account. This email may already be registered.", "error")
            return render_template("register.html")

    return render_template("register.html")


@auth.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("home"))

    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute(
                        """
                        SELECT user_id, email, password_hash
                        FROM auth_accounts
                        WHERE email = %s;
                        """,
                        (email,),
                    )
                    account = cursor.fetchone()

            if account and check_password_hash(account[2], password):
                user = User(account[0], account[1])
                login_user(user, remember=False)
                return redirect(url_for("home"))

        except Exception as e:
            print("LOGIN ERROR:", e)
            import traceback
            traceback.print_exc()

            flash("An error occurred during login.", "error")
            return render_template("login.html")

        flash("Invalid email or password.", "error")

    return render_template("login.html")


@auth.route("/logout", methods=["POST"])
@login_required
def logout():
    logout_user()
    flash("You have been logged out.", "success")
    return redirect(url_for("home"))
