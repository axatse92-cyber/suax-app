from functools import wraps

from flask import Flask, redirect, render_template, session, url_for

from auth.routes import auth
from config import Config
from models import User, db

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)
app.register_blueprint(auth)


def login_required(view_func):
    @wraps(view_func)
    def wrapped_view(*args, **kwargs):
        user_id = session.get("user_id")
        if not user_id:
            return redirect(url_for("auth.login"))

        user = db.session.get(User, user_id)
        if user is None:
            session.pop("user_id", None)
            return redirect(url_for("auth.login"))

        return view_func(*args, **kwargs)

    return wrapped_view


@app.context_processor
def inject_current_user():
    user_id = session.get("user_id")
    current_user = db.session.get(User, user_id) if user_id else None
    return {"current_user": current_user}


@app.route("/")
@login_required
def index():
    user_id = session.get("user_id")
    if not user_id:
        return redirect(url_for("auth.login"))

    user = db.session.get(User, user_id)
    if user is None:
        session.pop("user_id", None)
        return redirect(url_for("auth.login"))

    return render_template("index.html", username=user.username)


@app.route("/contact")
@login_required
def contact():
    return render_template("contact.html")


@app.route("/gallery")
@login_required
def gallery():
    return render_template("gallery.html")


@app.route("/electrician")
@login_required
def electrician():
    return render_template("electrician.html")


@app.route("/maison")
@login_required
def maison():
    return render_template("maison.html")


@app.route("/painter")
@login_required
def painter():
    return render_template("painter.html")


@app.route("/plumber")
@login_required
def plumber():
    return render_template("plumber.html")


@app.route("/all-users")
@login_required
def all_users():
    users = User.query.all()
    return render_template("all_users.html", users=users)


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
